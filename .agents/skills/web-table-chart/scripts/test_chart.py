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

    def test_exact_unambiguous_headers(self):
        # Reordered, distinct tokens carry the same meaning; the row values and
        # visual chart must remain exactly the same (input hash will differ).
        header = 'cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6'
        reordered = SAMPLE.replace(header, 'cpipress1.h.2.6 cpipress1.r.1 cpipress1.h.1.6', 1)
        self.assertNotEqual(reordered, SAMPLE)
        result = self.run_cli(reordered)
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ('series.csv', 'chart.svg'):
            self.assertEqual((self.out / name).read_bytes(), (ROOT / 'example' / name).read_bytes())

    def test_reject_conflicting_or_duplicate_headers(self):
        header = 'cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6'
        period = 'headers="cpipress1.h.1.6" id="cpipress1.h.2.6"'
        cases = {
            'annual and monthly period': SAMPLE.replace(header, header + ' cpipress1.h.2.7', 1).replace('>3.7<', '>-0.4<', 1),
            'unadjusted and adjusted measure': SAMPLE.replace(header, header + ' cpipress1.h.1.8', 1).replace('>3.7<', '>-0.1<', 1),
            'extra row header': SAMPLE.replace(header, header + ' cpipress1.r.1.1', 1),
            'unknown header': SAMPLE.replace(header, header + ' nonexistent', 1),
            'duplicate period token': SAMPLE.replace(header, header + ' cpipress1.h.2.6', 1),
            'duplicate row token': SAMPLE.replace(header, header + ' cpipress1.r.1', 1),
            'dual period parent': SAMPLE.replace(period, 'headers="cpipress1.h.1.6 cpipress1.h.1.8" id="cpipress1.h.2.6"', 1),
            'duplicate period parent': SAMPLE.replace(period, 'headers="cpipress1.h.1.6 cpipress1.h.1.6" id="cpipress1.h.2.6"', 1),
            'row ID duplicates period ID': SAMPLE.replace('id="cpipress1.r.1"', 'id="cpipress1.h.2.6"', 1),
        }
        for name, bad in cases.items():
            # Distinct output paths keep one bad acceptance from masking later
            # controls via the existing-destination guard.
            with self.subTest(name=name):
                self.out = self.out.parent / name.replace(' ', '-')
                self.assertNotEqual(bad, SAMPLE)
                self.assertNotEqual(self.run_cli(bad).returncode, 0)
                self.assertFalse(self.out.exists())

    def test_distinct_data_cell_id(self):
        td = '<td headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6">'
        with_id = SAMPLE.replace(td, '<td id="all-items-annual-value" headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6">', 1)
        self.assertNotEqual(with_id, SAMPLE)
        result = self.run_cli(with_id)
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ('series.csv','chart.svg'):
            self.assertEqual((self.out / name).read_bytes(), (ROOT / 'example' / name).read_bytes())

    def test_reject_ambiguous_cell_attributes_and_ids(self):
        td = '<td headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6">'
        th = 'id="cpipress1.h.2.6"'
        next_td = '<td headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.7">'
        cases = {
            'duplicate td headers': SAMPLE.replace(td, '<td headers="wrong-period" headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6">', 1),
            'duplicate th id': SAMPLE.replace(th, 'id="wrong-period" '+th, 1),
            'td aliases th id': SAMPLE.replace(td, '<td id="cpipress1.h.2.6" headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6">', 1),
            'duplicate td id attribute': SAMPLE.replace(td, '<td id="first-value" id="second-value" headers="cpipress1.r.1 cpipress1.h.1.6 cpipress1.h.2.6">', 1),
            'duplicate th headers attribute': SAMPLE.replace('headers="cpipress1.h.1.6" '+th, 'headers="wrong-measure" headers="cpipress1.h.1.6" '+th, 1),
            'td ids alias one another': SAMPLE.replace(td, td.replace('<td ', '<td id="duplicate-value" '), 1).replace(next_td, next_td.replace('<td ', '<td id="duplicate-value" '), 1),
        }
        for name,bad in cases.items():
            with self.subTest(name=name):
                self.out = self.out.parent / name.replace(' ', '-')
                self.assertNotEqual(bad, SAMPLE)
                self.assertNotEqual(self.run_cli(bad).returncode, 0)
                self.assertFalse(self.out.exists())

    def test_reject_duplicate_selected_table_id_attributes(self):
        opening = '<table class="regular" id="cpipress1">'
        for name, replacement in (
            ('target last', '<table class="regular" id="other-table" id="cpipress1">'),
            ('target first', '<table class="regular" id="cpipress1" id="other-table">'),
            ('same target twice', '<table class="regular" id="cpipress1" id="cpipress1">'),
        ):
            with self.subTest(name=name):
                self.out = self.out.parent / name.replace(' ', '-')
                # For the target-first case add a distinct valid selected table;
                # last-wins selection would otherwise refuse only because it
                # ignored the malformed first table, not because it found it.
                bad = SAMPLE.replace(opening, replacement, 1)
                self.assertNotEqual(bad, SAMPLE)
                if name == 'target first':
                    bad += SAMPLE
                self.assertNotEqual(self.run_cli(bad).returncode, 0)
                self.assertFalse(self.out.exists())

    def test_ignore_unrelated_separate_table(self):
        unrelated = '<table id="other-table"><tr><td>unrelated</td></tr></table>'
        result = self.run_cli(unrelated + SAMPLE + unrelated)
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ('series.csv','chart.svg'):
            self.assertEqual((self.out / name).read_bytes(), (ROOT / 'example' / name).read_bytes())

    def test_reject_drift(self):
        for bad in [SAMPLE.replace('2025-', '2024-'), SAMPLE * 2,
                    SAMPLE.replace('>13.9<', '>NA<'), SAMPLE.replace('>Food<', '>Oil<'),
                    SAMPLE.replace('Unadjusted percent change', 'Monthly change'), ' ' * 2_000_001]:
            self.assertNotEqual(self.run_cli(bad).returncode, 0)
            self.assertFalse(self.out.exists())


if __name__ == '__main__':
    unittest.main()
