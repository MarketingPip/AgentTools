from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from benchmark import benchmark
from memory import execute


class MemoryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.call("add", "brief", "Draft A4", "draft@1", days=1, now=2)

    def call(self, *args, project="one", **kwargs):
        kwargs.setdefault("now", 3)
        return execute(self.root, project, *args, **kwargs)

    def test_project_isolation(self):
        self.call("add", "brief", "Draft video", "draft@2", project="two")
        self.assertEqual(self.call("find", "video"), [])
        self.assertEqual(self.call("find", "A4", project="two"), [])
        with self.assertRaises(ValueError):
            self.call("find", "A4", project="../one")

    def test_expiry(self):
        self.assertTrue(self.call("find", "A4", now=86401))
        self.assertFalse(self.call("find", "A4", now=86402))
        self.assertEqual(self.call("prune", now=86402), {"pruned": 1})

    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.call("add", "brief", "Overwrite A4", "draft@2")
        self.assertEqual(self.call("find", "a4")[0]["source"], "draft@1")

    def test_correction(self):
        self.call("correct", "brief", "Use Letter", "draft@2")
        self.assertEqual(self.call("find", "a4"), [])
        self.assertEqual(self.call("find", "letter")[0]["source"], "draft@2")

    def test_forget(self):
        self.call("forget", "brief")
        self.assertEqual(self.call("find", "a4"), [])
        with self.assertRaises(ValueError):
            self.call("correct", "brief", "Replace", "draft@3")

    def test_bounds(self):
        for fact, source, days in [("draft", "", 1), ("", "a", 1), ("a", "a", 0)]:
            with self.assertRaises(ValueError):
                self.call("add", "bad", fact, source, days=days)

    def test_benchmark_reproducible(self):
        import json
        path = Path(__file__).parents[1] / "assets/results.json"
        self.assertEqual(benchmark(), json.loads(path.read_text()))


if __name__ == "__main__":
    unittest.main()
