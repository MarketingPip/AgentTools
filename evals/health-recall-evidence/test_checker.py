"""Deterministic CLI tests. No browser, network, packages, or real patient/product data."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
CLI = HERE.parents[1] / ".agents/skills/health-recall-evidence/scripts/check.py"
FIXTURE = HERE / "fixture.json"


class RecallChecker(unittest.TestCase):
    def call(self, lot="MATCH-7", *, din="00001234", as_of="2026-12-18", snapshot=None, raw=None, exit_code=0):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "snapshot.json"
            if raw is not None:
                path.write_text(raw)
            elif snapshot is not None:
                path.write_text(json.dumps(snapshot))
            else:
                path = FIXTURE
            result = subprocess.run(
                [sys.executable, str(CLI), str(path), "--din", din, "--lot", lot,
                 "--as-of", as_of, "--max-age-days", "1"], capture_output=True,
                check=False, text=True, timeout=5,
            )
            self.assertEqual(result.returncode, exit_code, result.stderr or result.stdout)
            output = json.loads(result.stdout)
            if exit_code == 0:
                self.assertEqual(output["snapshot_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
            return output

    def snapshot(self):
        return json.loads(FIXTURE.read_text())

    def assert_status(self, value, status, reason=None):
        self.assertEqual(value["status"], status)
        if reason:
            self.assertEqual(value["reason"], reason)

    def test_exact_lot_yields_traceable_latest_revision(self):
        result = self.call()
        self.assert_status(result, "matched_notice")
        self.assertEqual(result["kind"], "synthetic")
        self.assertEqual(result["query"]["din"], "00001234")
        self.assertEqual(result["matches"], [{
            "basis": "listed_lot", "notice_id": "CASE-A", "revision": 2,
            "updated_on": "2026-12-15", "url": "https://example.invalid/en/alert-recall/case-a",
        }])

    def test_no_match_for_superseded_withdrawn_lookalike_or_case_mismatch(self):
        for lot in ("OLD-7", "WITHDRAWN-9", "LOOKALIKE-8", "match-7"):
            with self.subTest(lot=lot):
                result = self.call(lot)
                self.assert_status(result, "no_exact_match_in_snapshot")
                self.assertEqual(result["matches"], [])

    def test_unspecified_scope_is_not_all_lots(self):
        data = self.snapshot()
        data["notices"][1]["products"][0].update(lot_scope="unspecified", lots=[])
        result = self.call(snapshot=data)
        self.assert_status(result, "unverified", "notice_lot_scope_unspecified")
        self.assertEqual(result["uncertain_notices"][0]["notice_id"], "CASE-A")

    def test_explicit_all_lots_can_match(self):
        data = self.snapshot()
        data["notices"][1]["products"][0].update(lot_scope="all_lots", lots=[])
        result = self.call("ANOTHER-7", snapshot=data)
        self.assert_status(result, "matched_notice")
        self.assertEqual(result["matches"][0]["basis"], "explicit_all_lots")

    def test_collection_must_be_available_complete_and_fresh(self):
        for collection_status in ("incomplete", "unavailable"):
            data = self.snapshot()
            data["collection_status"] = collection_status
            result = self.call(snapshot=data)
            self.assert_status(result, "unverified", "source_collection_incomplete_or_unavailable")
            self.assertEqual(result["matches"], [])
        stale = self.call(as_of="2026-12-20")
        self.assert_status(stale, "unverified", "snapshot_stale")
        self.assertEqual(stale["matches"], [])

    def test_unsearched_product_cannot_get_a_global_no_match(self):
        self.assert_status(self.call(din="00001235"), "unverified", "snapshot_outside_requested_scope")

    def test_declared_real_sources_require_bundle_and_official_document_url(self):
        data = self.snapshot()
        data["kind"] = "operator_transcribed"
        result = self.call(snapshot=data, exit_code=2)
        self.assertIn("source bundle SHA-256 required", result["detail"])
        data["source_bundle_sha256"] = "0" * 64
        result = self.call(snapshot=data, exit_code=2)
        self.assertIn("direct, canonical source link", result["detail"])

    def test_active_notice_without_products_fails_closed(self):
        data = self.snapshot()
        data["notices"][1]["products"] = []
        result = self.call(snapshot=data, exit_code=2)
        self.assert_status(result, "unverified", "invalid_or_unreadable_input")
        self.assertIn("active notice must identify at least one product", result["detail"])

    def test_duplicate_din_cannot_upgrade_a_notice_to_all_lots(self):
        data = self.snapshot()
        data["notices"][1]["products"].append({"din": "00001234", "lot_scope": "all_lots", "lots": []})
        result = self.call("UNRELATED-7", snapshot=data, exit_code=2)
        self.assert_status(result, "unverified", "invalid_or_unreadable_input")
        self.assertIn("duplicate DIN in notice revision", result["detail"])

    def test_invalid_enum_elements_emit_structured_unverified(self):
        for target, key, bad, message in (
            ("snapshot", "kind", [], "unknown snapshot kind"),
            ("snapshot", "collection_status", {}, "invalid collection status"),
            ("notice", "state", [], "invalid notice state"),
            ("product", "lot_scope", {}, "invalid lot scope or list"),
        ):
            with self.subTest(target=target, key=key):
                data = self.snapshot()
                row = data["notices"][1]
                {"snapshot": data, "notice": row, "product": row["products"][0]}[target][key] = bad
                result = self.call(snapshot=data, exit_code=2)
                self.assert_status(result, "unverified", "invalid_or_unreadable_input")
                self.assertIn(message, result["detail"])

    def test_reject_conflicts_invalid_ids_and_lookahead(self):
        data = self.snapshot()
        data["notices"].append(copy.deepcopy(data["notices"][0]))
        self.assertIn("duplicate notice revision", self.call(snapshot=data, exit_code=2)["detail"])
        data = self.snapshot()
        third = copy.deepcopy(data["notices"][1])
        third.update(revision=3, updated_on="2026-12-17")
        data["notices"].insert(0, third)
        data["notices"][1]["updated_on"] = "2026-12-16"  # Revision 1 now later than revision 2.
        self.assertIn("contradictory revision chronology", self.call(snapshot=data, exit_code=2)["detail"])
        self.assertIn("eight-character", self.call(din="1234", exit_code=2)["detail"])
        self.assertIn("after as-of date", self.call(as_of="2026-12-17", exit_code=2)["detail"])
        self.assertIn("duplicate JSON key", self.call(raw='{"kind":"synthetic","kind":"operator_transcribed"}', exit_code=2)["detail"])


if __name__ == "__main__":
    unittest.main()
