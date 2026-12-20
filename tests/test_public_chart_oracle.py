import hashlib
import json
from pathlib import Path
import runpy
import shutil
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / ".agents/skills/web-table-chart/example"
check = runpy.run_path(str(ROOT / "examples/public-data-chart/check.py"))["check"]


class ChartOracleTests(unittest.TestCase):
    def test_reviewed_artifact(self):
        check(FIXTURE)

    def test_wrong_bar_cannot_pass_with_fresh_digest(self):
        with TemporaryDirectory() as dirname:
            dest = Path(dirname)
            for filename in ("series.csv", "chart.svg", "receipt.json"):
                shutil.copyfile(FIXTURE / filename, dest / filename)
            figure = ElementTree.parse(dest / "chart.svg")
            bar = figure.getroot().findall("{http://www.w3.org/2000/svg}rect")[2]
            bar.set("width", str(float(bar.get("width")) * 2))
            figure.write(dest / "chart.svg", encoding="utf-8", xml_declaration=True)
            receipt = json.loads((dest / "receipt.json").read_text())
            receipt["output_sha256"]["chart.svg"] = hashlib.sha256((dest / "chart.svg").read_bytes()).hexdigest()
            (dest / "receipt.json").write_text(json.dumps(receipt))
            with self.assertRaisesRegex(ValueError, "independently reviewed chart"):
                check(dest)

    def test_wrong_sign_in_table_fails(self):
        with TemporaryDirectory() as dirname:
            dest = Path(dirname)
            (dest / "series.csv").write_text((FIXTURE / "series.csv").read_text().replace("-4.9", "4.9"))
            with self.assertRaisesRegex(ValueError, "independently recorded BLS column"):
                check(dest)


if __name__ == "__main__":
    unittest.main()
