import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = all(importlib.util.find_spec(p) for p in ("reportlab", "pymupdf"))


class Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "brief.md"

    def run_cli(self, name, success=True, bare=False):
        out = self.folder / name
        result = subprocess.run([sys.executable, *(["-S"] if bare else []),
                                 str(ROOT / "scripts/export.py"), str(self.source), str(out)],
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        if success:
            return json.loads(result.stdout)

    def test_fallback(self):
        self.source.write_text("# <script>字</script>", encoding="utf-8")
        self.run_cli("preview.html", bare=True)
        preview = self.folder / "preview.html"
        self.assertIn("&lt;script&gt;字", preview.read_text(encoding="utf-8"))
        before = preview.read_bytes()
        self.source.write_text("different")
        self.run_cli("preview.html", False)
        self.assertEqual(before, preview.read_bytes())

    def test_empty(self):
        self.source.write_text("   ")
        self.run_cli("preview.html", False)
        self.assertFalse((self.folder / "preview.html").exists())

    def test_missing_dependencies(self):
        self.source.write_text("hello")
        self.run_cli("report.pdf", False, bare=True)
        self.assertFalse((self.folder / "report.pdf").exists())

    @unittest.skipUnless(PDF, "PDF dependencies unavailable")
    def test_pdf(self):
        self.source.write_bytes((ROOT / "assets/brief.md").read_bytes())
        self.assertEqual(self.run_cli("brief.pdf")["pages"], 1)
        self.source.write_text("Paragraph about a pilot.\n" * 100)
        self.assertGreater(self.run_cli("long.pdf")["pages"], 1)
        self.source.write_text("字", encoding="utf-8")
        self.run_cli("unsupported.pdf", False)
        self.assertFalse((self.folder / "unsupported.pdf").exists())


if __name__ == "__main__":
    unittest.main()
