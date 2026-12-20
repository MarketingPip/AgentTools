"""Exercise staging with the pinned archives and a disposable destination."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import packages

HERE = Path(__file__).resolve().parent


class PackageTests(unittest.TestCase):
    def test_manifest_and_round_trip(self):
        rows = list(packages.catalog())
        self.assertEqual(rows,json.loads((HERE/"packages.json").read_text()))
        self.assertEqual(len(rows),33)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for row in rows:
                key = row["id"]
                folder = root/key.split("/")[1]
                with self.assertRaises(ValueError):
                    packages.stage(key,root,row["bytes"]-1,True)
                self.assertFalse(folder.exists())
                packages.stage(key,root,row["bytes"],True)
                with self.assertRaises(FileExistsError):
                    packages.stage(key,root,row["bytes"],True)
                self.assertEqual((folder/"SKILL.md").read_bytes().decode(),packages.stage(key,None,0))

    def test_pin(self):
        name,prefix,_ = packages.SOURCES["build"]
        with patch.dict(packages.SOURCES,build=(name,prefix,"0"*64)):
            with self.assertRaisesRegex(ValueError,"pin"):
                packages.load("build")

    def test_discover(self):
        finder = HERE.parent/".agents/skills/skill-discovery/scripts/find.py"
        rows = json.loads(subprocess.check_output([sys.executable,"-I","-S",str(finder),
                           "better-writing","--archives"]))["candidates"]
        self.assertTrue(any(r["source"]=="archive/design" and r["name"]=="better-writing" for r in rows))


if __name__ == "__main__":
    unittest.main()
