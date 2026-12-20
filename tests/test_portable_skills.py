"""Safe offline fixtures for portable skill tooling."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "scripts" / "audit-agent-skills.py"
INV = ROOT / "scripts" / "inventory-capabilities.py"


class PortableSkillsTests(unittest.TestCase):
    def test_inventory_json_does_not_expose_paths(self):
        data = json.loads(subprocess.check_output([sys.executable, str(INV), "--json"], text=True))
        self.assertEqual(data["schema"], "agenttools.capabilities.v1")
        self.assertIn("python3", data["executables"])
        self.assertTrue(data["project_skills"])
        self.assertNotIn(str(Path.home()), json.dumps(data))

    def test_positive_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sample"
            p.mkdir()
            (p / "SKILL.md").write_text("---\nname: sample\ndescription: Test skill\n---\n\n# Sample\n")
            r = subprocess.run([sys.executable, str(AUDIT), "--root", d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_negative_missing_link(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sample"
            p.mkdir()
            (p / "SKILL.md").write_text("---\nname: sample\ndescription: Test skill\n---\n\n[Bad](missing.md)\n")
            r = subprocess.run([sys.executable, str(AUDIT), "--root", d], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("missing local reference", r.stderr)


if __name__ == "__main__":
    unittest.main()
