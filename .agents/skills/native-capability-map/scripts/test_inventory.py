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


class PartialInventory(unittest.TestCase):
    def test_marker_error_preserves_later_verified_packages(self):
        # Model one inaccessible marker; every other lookup uses the real probe.
        import stat
        root = Path("/synthetic-authorized-root")
        seen = []
        def kind(path):
            seen.append(path)
            if path == root or path.parent == root:
                return stat.S_IFDIR
            if path == root / "create-statusline" / "SKILL.md":
                raise PermissionError("synthetic marker inaccessible")
            if path == root / "imagegen" / "SKILL.md":
                return stat.S_IFREG
            return 0

        with patch("inventory.kind", side_effect=kind):
            result = inventory([root])
        self.assertTrue(result["incomplete"])
        self.assertEqual(result["packages"]["imagegen"], "present")
        self.assertEqual(result["packages"]["create-statusline"], "unknown")
        self.assertEqual(result["packages"]["review-agent"], "unknown")
        self.assertIn(root / "skill-installer" / "SKILL.md", seen)
        self.assertNotIn(str(root), json.dumps(result))

    def test_inaccessible_root_preserves_later_root(self):
        import stat
        blocked, available = Path("/synthetic-blocked-root"), Path("/synthetic-authorized-root")
        def kind(path):
            if path == blocked:
                raise PermissionError("synthetic root inaccessible")
            if path == available or path == available / "review-agent":
                return stat.S_IFDIR
            if path == available / "review-agent" / "SKILL.md":
                return stat.S_IFREG
            return 0
        with patch("inventory.kind", side_effect=kind):
            result = inventory([blocked, available])
        self.assertTrue(result["incomplete"])
        self.assertEqual(result["packages"]["review-agent"], "present")
        self.assertEqual(result["packages"]["imagegen"], "unknown")


if __name__ == "__main__":
    unittest.main()
