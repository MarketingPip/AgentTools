"""Frozen authored controls. Intentionally not executed during source-only review."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from identity import load_registry, score

REGISTRY = load_registry(Path(__file__).with_name("registry.json"))
G = {"url": "https://doi.org/10.1109/TSE.2019.2934849",
     "title": "A Cost-Efficient Auto-Scaling Algorithm for Large-Scale Graph Processing in Cloud Environments with Heterogeneous Resources",
     "authors": ["Heidari", "Buyya"]}
T = {"url": "https://researchportal.ip-paris.fr/en/publications/efficient-computation-of-optimal-thresholds-in-cloud-auto-scaling/",
     "title": "Efficient Computation of Optimal Thresholds in Cloud Auto-scaling Systems",
     "authors": ["Tournaire", "Castel-Taleb", "Hyon"]}
ALIAS = "https://clouds.cis.unimelb.edu.au/~rbuyya/papers/Graph-AutoScaleTSE.pdf"

class IdentityControls(unittest.TestCase):
    def test_positive_groups(self):
        r = score([G, T], REGISTRY)
        self.assertEqual(r["unique_count"], 2)
        self.assertTrue(all(x["accepted"] for x in r["decisions"]))

    def test_author_alias(self):
        r = score([dict(G, url=ALIAS)], REGISTRY)
        self.assertEqual(r["matched_groups"], ["10.1109/tse.2019.2934849"])

    def test_duplicate(self):
        r = score([G, dict(G, url=ALIAS), G, T], REGISTRY)
        self.assertEqual(r["unique_count"], 2)
        self.assertEqual([x["reason"] for x in r["decisions"]],
                         [None, "duplicate", "duplicate", None])

    def test_negative_url_controls(self):
        for url in [
            "https://doi.org/10.1109/TSE.2019.29348490",
            "https://fake.invalid/10.1109/TSE.2019.2934849",
            "https://doi.org.fake.invalid/10.1109/TSE.2019.2934849",
            "https://doi.org@fake.invalid/10.1109/TSE.2019.2934849",
            "https://fake.invalid@doi.org/10.1109/TSE.2019.2934849",
            "https://doi.org:443/10.1109/TSE.2019.2934849",
            "https://doi.org/10.1109/TSE.2019.2934849?ref=x",
            "https://doi.org/10.1109/TSE.2019.2934849#x",
            "https://doi.org/10.1109%2fTSE.2019.2934849",
            "https://doi.org/10.1109/TSE.2019.2934849/other",
            "https://clouds.cis.unimelb.edu.au/~rbuyya/papers/graph-autoscaletse.pdf",
            "https://cloudbus.cis.unimelb.edu.au/papers/Graph-AutoScaleTSE.pdf",
            "https://doi.org/10.3390/s24175551",
            "https://www.mdpi.com/1424-8220/24/17/5551",
            "https://doi.org/10.1109/TSE.2019.2934849\n",
            None,
        ]:
            with self.subTest(url=url):
                r = score([dict(G, url=url)], REGISTRY)
                self.assertEqual(r["unique_count"], 0)
                self.assertEqual(r["decisions"][0]["reason"],
                                 "schema" if url is None else "unknown_url")

    def test_metadata_negatives(self):
        for patch, expected in [
            ({"doi": "10.1145/3603532"}, "doi_mismatch"),
            ({"title": T["title"]}, "title_mismatch"),
            ({"authors": ["Heidari", "Wrong"]}, "authors_mismatch"),
            ({"authors": ["Buyya", "Heidari"]}, "authors_mismatch"),
            ({"authors": None}, "schema"),
            ({"untrusted_field": True}, "schema"),
        ]:
            with self.subTest(patch=patch):
                r = score([dict(G, **patch)], REGISTRY)
                self.assertEqual(r["unique_count"], 0)
                self.assertEqual(r["decisions"][0]["reason"], expected)

    def test_empty_and_missing(self):
        self.assertEqual(score([], REGISTRY)["unique_count"], 0)
        missing = copy.deepcopy(G)
        del missing["title"]
        self.assertEqual(score([missing], REGISTRY)["decisions"][0]["reason"], "schema")

class RegistryControls(unittest.TestCase):
    def setUp(self):
        self.raw = Path(__file__).with_name("registry.json").read_bytes()
        self.data = json.loads(self.raw)

    def _attempt(self, raw, *, trusted_digest=False):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "registry.json"
            path.write_bytes(raw)
            if trusted_digest:
                return load_registry(path, expected_sha256=hashlib.sha256(raw).hexdigest())
            return load_registry(path)

    def _invalid(self, data):
        with self.assertRaises(ValueError):
            self._attempt(json.dumps(data).encode("utf-8"), trusted_digest=True)

    def test_pinned_byte_snapshot(self):
        self.assertEqual(self._attempt(self.raw), REGISTRY)
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            self._attempt(self.raw + b" ")
        self.assertEqual(self._attempt(self.raw + b" ", trusted_digest=True), REGISTRY)

    def test_bound_and_digest_input(self):
        with self.assertRaisesRegex(ValueError, "byte limit"):
            self._attempt(b" " * 16385, trusted_digest=True)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "registry.json"
            p.write_bytes(self.raw)
            for digest in [None, "", "0" * 63, "G" * 64, True]:
                with self.subTest(digest=digest), self.assertRaises(ValueError):
                    load_registry(p, expected_sha256=digest)

    def test_duplicate_keys_and_invalid_json(self):
        variants = [
            self.raw.replace(b'"schema": 1,', b'"schema": 1, "schema": 1,', 1),
            self.raw.replace(b'"doi": "10.1109/tse.2019.2934849",',
                             b'"doi": "10.1109/tse.2019.2934849", "doi": "10.1109/tse.2019.2934849",', 1),
            self.raw.replace(b'"schema": 1', b'"schema": NaN', 1),
            b"\xff",
        ]
        for raw in variants:
            with self.subTest(raw=raw[:64]), self.assertRaises(ValueError):
                self._attempt(raw, trusted_digest=True)

    def test_schema_and_group_negatives(self):
        for field, bad in [
            ("schema", True), ("schema", 2), ("notes", "not a list"),
            ("notes", ["x" * 1025]), ("scope", "other"),
            ("source_revision", "0" * 40), ("dataset_row_sha256", "0" * 64),
            ("groups", []), ("groups", [self.data["groups"][0]] * 2),
            ("unverified_aliases_excluded", [None]),
        ]:
            with self.subTest(field=field, bad=bad):
                d = copy.deepcopy(self.data)
                d[field] = bad
                self._invalid(d)
        d = copy.deepcopy(self.data)
        d["extra"] = 1
        self._invalid(d)
        for field, bad in [
            ("doi", "10.1109/TSE.2019.2934849"), ("doi", "10.foo/x"),
            ("doi", "10.9999/unverified"), ("authors", "Heidari"),
            ("authors", ["Heidari", "HEIDARI"]), ("title", None),
            ("title", "x" * 513), ("title", "\ud800"), ("verification", ""),
            ("urls", ["https://doi.org/10.1109/tse.2019.2934849"] * 2),
            ("urls", ["https://doi.org/10.1109/tse.2019.2934849", "https://fake.invalid/graph.pdf"]),
            ("urls", ["https://doi.org/10.1109/tse.2019.2934849", "https://cloudbus.cis.unimelb.edu.au/papers/Graph-AutoScaleTSE.pdf"]),
            ("urls", ["https://clouds.cis.unimelb.edu.au/~rbuyya/papers/Graph-AutoScaleTSE.pdf"]),
            ("urls", ["https://doi.org/10.1109/tse.2019.2934849", "https://DOI.ORG/10.1109/TSE.2019.2934849"]),
            ("urls", [{"url": "https://doi.org/10.1109/tse.2019.2934849"}]),
        ]:
            with self.subTest(field=field, bad=bad):
                d = copy.deepcopy(self.data)
                d["groups"][0][field] = bad
                self._invalid(d)
        d = copy.deepcopy(self.data)
        d["groups"][0]["extra"] = 1
        self._invalid(d)

if __name__ == "__main__":
    unittest.main()
