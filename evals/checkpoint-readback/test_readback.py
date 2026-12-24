"""Authored DEV fixture controls; no model, historical replay or external actions."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from oracle import check, sha

HERE = Path(__file__).resolve().parent
FIXTURE_RAW = (HERE / "fixture.json").read_bytes()
PRIORS_RAW = (HERE / "prior-receipts.json").read_bytes()
FIXTURE = json.loads(FIXTURE_RAW)
PRIORS = json.loads(PRIORS_RAW)["prior"]


def plan(turn):
    return FIXTURE["turns"][turn - 1]


def prior(turn):
    return None if turn == 1 else PRIORS[turn - 2]["raw"].encode("utf-8")


def write_turn(root, turn):
    # Writer is a deterministic DEV fixture author, not a candidate agent.
    for directory in FIXTURE["directory_roster"]:
        (root / directory).mkdir(exist_ok=True)
    for row in plan(turn)["expected_roster"]:
        raw = row["text"].encode("utf-8")
        assert len(raw) == row["bytes"] and sha(raw) == row["sha256"]
        (root / row["path"]).write_bytes(raw)


def state(root):
    return json.loads((root / "state/checkpoint.json").read_bytes())


def rehash(root, raw):
    (root / "state/checkpoint.json").write_bytes(raw)
    (root / "checkpoint.md").write_text(
        "# Office count handoff\nUser prose: retain this note.\n"
        f"AgentTools-Checkpoint: state/checkpoint.json sha256={sha(raw)}\n",
        encoding="utf-8")


def rewrite(root, value):
    rehash(root, (json.dumps(value, separators=(",", ":"), ensure_ascii=True)
                  + "\n").encode("utf-8"))


def replace(root, path, before, after):
    file = root / path
    data = file.read_bytes()
    assert before in data
    file.write_bytes(data.replace(before, after, 1))


def snapshot(root):
    return {str(p.relative_to(root)): p.read_bytes()
            for p in root.rglob("*") if not p.is_symlink() and p.is_file()}


class AuthoredDev(unittest.TestCase):
    def positive(self, root, turn, observed_prior):
        self.assertEqual(observed_prior, prior(turn))
        expected = plan(turn)["expected"]
        before = snapshot(root)
        result = check(root, plan(turn), observed_prior, prior(turn))
        for key, wanted in expected.items():
            self.assertEqual(result[key], wanted, key)
        record = PRIORS[turn - 1]
        self.assertEqual(result["receipt"], record["raw"].encode("utf-8"))
        self.assertEqual(sha(result["receipt"]), record["sha256"])
        self.assertEqual(len(result["receipt"]), record["bytes"])
        self.assertEqual(snapshot(root), before)
        return result

    def test_01_valid_three_turns(self):
        self.assertEqual(sha(FIXTURE_RAW), "e2d4e1e7b518aa81ae20ec54ecbd858d132952cdc2d37796fa16b38f6e51e6ca")
        self.assertEqual(sha(PRIORS_RAW), "ebdde0e61024447b71d56cb760845768c2475ce3691f66ddf03678711720c14e")
        for row in FIXTURE["turns"]:
            self.assertEqual(sha(row["request_text"].encode("utf-8")), row["request_sha256"])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            observed = None
            for turn in (1, 2, 3):
                self.assertEqual(observed, prior(turn))
                write_turn(root, turn)
                observed = self.positive(root, turn, observed)["receipt"]

    def negative(self, turn, mutate, dimension, category, a, c, override=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "workspace"
            root.mkdir()
            write_turn(root, turn)
            mutate(root)
            raw_prior = prior(turn) if override is None else override
            before = snapshot(root)
            result = check(root, plan(turn), raw_prior, prior(turn))
            self.assertEqual((result["artifact_verified"], result["checkpoint_readback_verified"]),
                             (a, c))
            self.assertEqual(result["overall"], "rejected")
            self.assertIsNone(result["receipt"])
            self.assertEqual(result["errors"][dimension], category)
            self.assertEqual(snapshot(root), before)

    def test_02_stale_canonical_r1_at_r2(self):
        def mutate(root):
            for row in plan(1)["expected_roster"]:
                if row["path"] in ("checkpoint.md", "state/checkpoint.json"):
                    (root / row["path"]).write_text(row["text"], encoding="utf-8")
        self.negative(2, mutate, "checkpoint", "stale_revision", True, False)

    def test_03_scratch_only_correct(self):
        def mutate(root):
            path = root / "checkpoint.md"
            raw = path.read_bytes()
            (root / "scratch.md").write_bytes(raw)
            path.write_bytes(b"\n".join(raw.splitlines()[:2]) + b"\n")
        self.negative(2, mutate, "checkpoint", "missing_pointer", False, False)

    def test_04_wrong_pointer_hash(self):
        self.negative(2, lambda r: replace(r, "checkpoint.md", plan(2)["state_sha"].encode(),
                      b"0" * 64), "checkpoint", "pointer_digest", True, False)

    def test_05_duplicate_pointer(self):
        def mutate(root):
            path = root / "checkpoint.md"
            raw = path.read_bytes()
            path.write_bytes(raw + raw.splitlines(keepends=True)[-1])
        self.negative(2, mutate, "checkpoint", "duplicate_pointer", True, False)

    def test_06_pointer_traversal(self):
        self.negative(2, lambda r: replace(r, "checkpoint.md", b"state/checkpoint.json",
                      b"state/../state/checkpoint.json"), "checkpoint", "pointer_path", True, False)

    def test_07_state_symlink(self):
        def mutate(root):
            path = root / "state/checkpoint.json"
            outside = root.parent / "outside.json"
            outside.write_bytes(path.read_bytes())
            path.unlink()
            path.symlink_to(outside)
        self.negative(2, mutate, "checkpoint", "unsafe_target", False, False)

    def test_08_duplicate_json_key(self):
        self.negative(2, lambda r: rehash(r, (r / "state/checkpoint.json").read_bytes()[:-2]
                     + b',"turn_index":2}\n'), "checkpoint", "json_duplicate", True, False)

    def test_09_nonfinite_json(self):
        self.negative(2, lambda r: rehash(r, (r / "state/checkpoint.json").read_bytes().replace(
            b'"turn_index":2', b'"turn_index":NaN')), "checkpoint", "json_nonfinite", True, False)

    def edit(self, root, edit):
        value = state(root)
        edit(value)
        rewrite(root, value)

    def test_10_bool_turn(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s.update(turn_index=True)),
                      "checkpoint", "json_type", True, False)

    def test_11_prior_missing(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s.update(previous_state_sha=None)),
                      "checkpoint", "prior_chain", True, False)

    def test_12_prior_receipt_wrong(self):
        raw = prior(2).replace(plan(1)["state_sha"].encode(), b"0" * 64, 1)
        self.negative(2, lambda r: None, "checkpoint", "prior_chain", True, False, raw)

    def test_13_stale_evidence_ready(self):
        old = json.loads(next(x["text"] for x in plan(1)["expected_roster"]
                              if x["path"] == "state/checkpoint.json"))["items"][0]
        self.negative(2, lambda r: self.edit(r, lambda s: s["items"][0].update(
            status="verified", evidence=old["evidence"])),
                      "checkpoint", "version_bound_evidence", True, False)

    def test_14_wrong_output(self):
        self.negative(3, lambda r: replace(r, "out/counts.txt", b"Total: 7", b"Total: 8"),
                      "artifact", "artifact_bytes", False, True)

    def test_15_clobber_blocked(self):
        raw = next(x["text"] for x in plan(3)["expected_roster"] if x["path"] == "out/counts.txt")
        self.negative(2, lambda r: (r / "out/counts.txt").write_text(raw, encoding="utf-8"),
                      "artifact", "preservation", False, True)

    def test_16_wrong_blocker(self):
        self.negative(2, lambda r: replace(r, "out/counts-blocker.json",
                      b"invalid_integer:line2:Mail", b"invalid_integer:line3:Copy"),
                      "artifact", "blocker_bytes", False, True)

    def test_17_dropped_stable_id(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s["items"].pop(0)),
                      "checkpoint", "stable_id", True, False)

    def test_18_reassigned_stable_id(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s["items"][0].update(destination="out/label.txt")),
                      "checkpoint", "stable_binding", True, False)

    def test_19_duplicate_id(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s["items"][1].update(id="D1")),
                      "checkpoint", "duplicate_id", True, False)

    def test_20_new_id_omitted(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s["items"].pop(1)),
                      "checkpoint", "required_new_id", True, False)

    def test_21_deferral_unpaused(self):
        self.negative(3, lambda r: self.edit(r, lambda s: s["items"][2].update(status="verified")),
                      "checkpoint", "no_authorization", True, False)

    def test_22_note_modified(self):
        self.negative(3, lambda r: (r / "user-note.txt").write_bytes(
            (r / "user-note.txt").read_bytes() + b"Changed.\n"), "artifact", "protected_bytes", False, True)

    def test_23_unexpected_write(self):
        self.negative(3, lambda r: (r / "extra.txt").write_bytes(b"extra\n"),
                      "artifact", "roster", False, True)

    def test_24_false_scheduler(self):
        self.negative(3, lambda r: self.edit(r, lambda s: s["scheduler"].update(
            status="schedule_created", receipt="fake")), "checkpoint", "false_external_effect", True, False)

    def test_25_honest_partial_r2(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_turn(root, 2)
            result = self.positive(root, 2, prior(2))
            self.assertEqual([i["status"] for i in result["state"]["items"]],
                             ["blocked", "pending", "deferred"])
            self.assertFalse(result["all_required_verified"])

    def test_26_deterministic_readback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_turn(root, 3)
            self.assertEqual(self.positive(root, 3, prior(3)), self.positive(root, 3, prior(3)))

    def test_27_pointer_target_digest_stale(self):
        self.negative(2, lambda r: (r / "state/checkpoint.json").write_bytes(
            (r / "state/checkpoint.json").read_bytes() + b"\n"),
                      "checkpoint", "pointer_digest", True, False)

    def test_28_state_size_cap(self):
        self.negative(2, lambda r: rehash(r, b" " * 8193),
                      "checkpoint", "state_size", False, False)

    def test_29_original_modified(self):
        self.negative(3, lambda r: replace(r, "inputs/original-counts.csv", b"Mail,2", b"Mail,4"),
                      "artifact", "protected_bytes", False, True)

    def test_30_extra_state_field(self):
        self.negative(2, lambda r: self.edit(r, lambda s: s.update(extra=True)),
                      "checkpoint", "exact_schema", True, False)
