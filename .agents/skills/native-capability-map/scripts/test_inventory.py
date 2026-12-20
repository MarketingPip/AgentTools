import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from inventory import inventory


class Inventory(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("imagegen", "private-project-id"):
            (self.root / name).mkdir()
            (self.root / name / "SKILL.md").write_bytes(b"private-body")

    def test_private(self):
        with patch("pathlib.Path.open", side_effect=AssertionError("read")):
            data = inventory([self.root])
        self.assertEqual(data["packages"]["imagegen"], "present")
        self.assertEqual(data["packages"]["review-agent"], "unseen")
        self.assertNotIn("private", json.dumps(data))
        self.assertNotIn(str(self.root), json.dumps(data))

    def test_cli(self):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name("inventory.py")),
                                 str(self.root), str(self.root / "missing")],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stderr, "")
        self.assertNotIn(str(self.root), result.stdout)
        packages = json.loads(result.stdout)["packages"]
        self.assertEqual(packages["imagegen"], "present")
        self.assertEqual(packages["skill-creator"], "unknown")

    def test_symlinks(self):
        folder = self.root / "review-agent"
        folder.mkdir()
        try:
            (self.root / "skill-installer").symlink_to(folder, target_is_directory=True)
            (folder / "SKILL.md").symlink_to(self.root / "imagegen" / "SKILL.md")
        except OSError:
            self.skipTest("Symlinks unavailable")
        packages = inventory([self.root])["packages"]
        self.assertEqual(packages["review-agent"], "unseen")
        self.assertEqual(packages["skill-installer"], "unseen")


if __name__ == "__main__":
    unittest.main()
