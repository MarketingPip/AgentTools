"""Oracle for the captured release, including two broken inputs."""
import csv, hashlib, json, subprocess, sys, tempfile, unittest
from pathlib import Path
from lxml import html
from chart import extract
ROOT=Path(__file__).resolve().parent
PAGE=ROOT/"snapshot"/"table.html.txt"
EXPECTED=[("All items","3.7"),("Food","3.4"),("Energy","13.9"),("All items less food and energy","2.9"),("Used cars and trucks","-4.9")]
class GraphTests(unittest.TestCase):
    def test_table_and_measure(self):
        _,period,header,rows=extract(PAGE.read_bytes())
        self.assertEqual(period,"Nov 2025 – Nov 2026")
        self.assertEqual(header,"cpipress1.h.2.6")
        self.assertEqual([(name,str(value)) for name,value,_ in rows],EXPECTED)
    def test_reordered_cells_keep_semantic_headers(self):
        root=html.fromstring(PAGE.read_bytes())
        for row in root.xpath(".//tbody/tr"):
            cells=row.xpath("./td")
            if len(cells)>1: row.insert(1,cells[-1])
        _,_,_,rows=extract(html.tostring(root))
        self.assertEqual([(name,str(value)) for name,value,_ in rows],EXPECTED)
    def test_broken_column(self):
        broken=PAGE.read_bytes().replace(b"Unadjusted percent change",b"Unknown adjustment")
        with self.assertRaisesRegex(ValueError,"unadjusted change column"): extract(broken)
    def test_missing_value_is_not_zero(self):
        root=html.fromstring(PAGE.read_bytes())
        row=root.xpath('.//th[@id="cpipress1.r.1.2"]/..')[0]
        cell=next(td for td in row.xpath("./td") if "cpipress1.h.2.6" in td.get("headers","").split())
        for child in list(cell): cell.remove(child)
        cell.text="-"
        with self.assertRaisesRegex(ValueError,"invalid percentage for Energy"): extract(html.tostring(root))
    def test_actual_exports_and_bound_trace(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"result"
            subprocess.run([sys.executable,str(ROOT/"chart.py"),str(PAGE),str(out)],check=True,timeout=30)
            with (out/"series.csv").open() as f: self.assertEqual([(x["category"],x["percent_yoy_unadjusted"]) for x in csv.DictReader(f)],EXPECTED)
            self.assertTrue((out/"chart.png").read_bytes().startswith(b"\x89PNG\x0d\x0a\x1a\x0a"))
            receipt=json.loads((out/"provenance.json").read_text())
            self.assertEqual(receipt["input_sha256"],hashlib.sha256(PAGE.read_bytes()).hexdigest())
            for n in ("series.csv","chart.png"): self.assertEqual(receipt["artifacts_sha256"][n],hashlib.sha256((out/n).read_bytes()).hexdigest())
            trace=[json.loads(x) for x in (out/"trace.jsonl").read_text().splitlines()]
            self.assertEqual([x["event"] for x in trace],["route_used","tool_completed","tool_completed"])
            self.assertEqual(trace[1]["column_id"],receipt["column_id"])
            self.assertEqual(trace[2]["artifacts_sha256"],receipt["artifacts_sha256"])
if __name__=="__main__": unittest.main()
