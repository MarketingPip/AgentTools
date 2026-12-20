"""Run the isolated CLI with no site packages and compare source cells and output."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = (ROOT / 'assets/sample.html.txt').read_text(encoding='utf-8')


class Chart(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name) / 'report'

    def run_cli(self, html=None):
        cmd = [sys.executable, '-I', '-S', str(ROOT / 'scripts/chart.py'), str(self.out)]
        if html is not None:
            path = self.out.parent / 'table.txt'
            path.write_text(html, encoding='utf-8')
            cmd.extend(['--input', str(path)])
        return subprocess.run(cmd, capture_output=True, timeout=10)

    def test_receipt_and_direction(self):
        proc = self.run_cli()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        receipt = json.loads((self.out/'receipt.json').read_bytes())
        self.assertEqual(receipt['column'], 'cpipress1.h.2.6')
        for f, expected in receipt['output_sha256'].items():
            self.assertEqual(hashlib.sha256((self.out/f).read_bytes()).hexdigest(), expected)
        with (self.out/'series.csv').open(encoding='utf-8') as f:
            data = list(csv.reader(f))[1:]
        self.assertEqual([r[1] for r in data], ['3.7','3.4','13.9','2.9','-4.9'])
        _, axis, *bars = ET.parse(self.out/'chart.svg').findall('{*}rect')
        self.assertEqual(len(bars), 5)
        self.assertEqual(axis.get('x'), bars[2].get('x'))
        self.assertAlmostEqual(float(axis.get('x')), float(bars[-1].get('x')) + float(bars[-1].get('width')))
        self.assertNotEqual(self.run_cli().returncode, 0)

    def test_reject_drift(self):
        for bad in [SAMPLE.replace('2025-', '2024-'), SAMPLE * 2,
                    SAMPLE.replace('>13.9<', '>NA<'), SAMPLE.replace('>Food<', '>Oil<'),
                    SAMPLE.replace('Unadjusted percent change', 'Monthly change'), ' ' * 2_000_001]:
            self.assertNotEqual(self.run_cli(bad).returncode, 0)
            self.assertFalse(self.out.exists())


if __name__ == '__main__':
    unittest.main()
