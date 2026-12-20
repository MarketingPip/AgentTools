import json
import tempfile
import unittest
from pathlib import Path

from render import render, validate


class TestDossier(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parents[1] / "assets/web.json").read_text())

    def test_valid(self):
        validate(self.data)

    def test_dangling(self):
        self.data["shots"][0]["source"] = "C"
        with self.assertRaisesRegex(ValueError, "unknown source"):
            validate(self.data)

    def test_unsupported(self):
        self.data["shots"][1]["kind"] = "rumour"
        with self.assertRaisesRegex(ValueError, "evidence type"):
            validate(self.data)

    def test_unlocated(self):
        self.data["sources"]["A"]["locator"] = " "
        with self.assertRaisesRegex(ValueError, "locator"):
            validate(self.data)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as target:
            with self.assertRaisesRegex(ValueError, "unused"):
                render(self.data, Path(target))


if __name__ == "__main__":
    unittest.main()
