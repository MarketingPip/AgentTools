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

    @unittest.skipUnless(__import__('os').name == 'posix', 'POSIX permission semantics')
    def test_shared_root_refused_without_remediating_permissions_or_creating_database(self):
        shared = self.root / 'shared'
        shared.mkdir(mode=0o755)
        with self.assertRaises(ValueError):
            execute(shared, 'one', 'add', 'id', 'synthetic fact', 'fixture@1')
        self.assertEqual(shared.stat().st_mode & 0o777, 0o755)
        self.assertEqual(list(shared.iterdir()), [])

    @unittest.skipUnless(__import__('os').name == 'posix', 'POSIX permission semantics')
    def test_shared_database_refused_for_read_and_write_without_chmod(self):
        path = self.root / 'memory-one.sqlite'
        path.chmod(0o644)
        before = path.read_bytes()
        for args in [('find','A4'),('correct','brief','changed','draft@2'),('forget','brief'),('prune',)]:
            with self.assertRaises(ValueError): self.call(*args)
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(path.stat().st_mode & 0o777, 0o644)

    @unittest.skipUnless(__import__('os').name == 'posix', 'hardlink semantics')
    def test_hardlink_database_refused_for_both_project_aliases(self):
        import os
        path = self.root / 'memory-one.sqlite'; alias = self.root / 'memory-two.sqlite'
        os.link(path, alias)
        before=path.read_bytes()
        for project in ['one','two']:
            with self.assertRaises(ValueError): self.call('find','A4',project=project)
            with self.assertRaises(ValueError): self.call('add','new','synthetic','fixture@2',project=project)
        self.assertEqual(path.read_bytes(),before);self.assertEqual(path.stat().st_nlink,2)

    @unittest.skipUnless(__import__('os').name == 'posix', 'POSIX permission semantics')
    def test_sqlite_sidecar_symlink_refused_without_touching_target(self):
        target=self.root / 'sentinel';target.write_bytes(b'synthetic sentinel');target.chmod(0o600)
        sidecar=self.root / 'memory-one.sqlite-journal';sidecar.symlink_to(target)
        before=(self.root/'memory-one.sqlite').read_bytes()
        with self.assertRaises(ValueError):self.call('correct','brief','changed','draft@2')
        self.assertEqual(target.read_bytes(),b'synthetic sentinel');self.assertTrue(sidecar.is_symlink())
        self.assertEqual((self.root/'memory-one.sqlite').read_bytes(),before)

    def test_non_regular_database_rejected_before_sqlite_open(self):
        path=self.root/'memory-other.sqlite';path.mkdir()
        with self.assertRaises(ValueError):self.call('find','A4',project='other')
        self.assertTrue(path.is_dir())

    @unittest.skipUnless(__import__('os').name == 'posix', 'POSIX private storage semantics')
    def test_new_private_root_and_file_have_no_group_or_other_access(self):
        newroot=self.root/'private'
        execute(newroot,'one','add','id','synthetic','fixture@1')
        self.assertEqual(newroot.stat().st_mode & 0o077,0)
        self.assertEqual((newroot/'memory-one.sqlite').stat().st_mode & 0o077,0)
        self.assertEqual(execute(newroot,'one','find','synthetic')[0]['id'],'id')

    def test_benchmark_reproducible(self):
        import json
        path = Path(__file__).parents[1] / "assets/results.json"
        self.assertEqual(benchmark(), json.loads(path.read_text()))


if __name__ == "__main__":
    unittest.main()
