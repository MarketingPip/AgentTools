"""Turn a saved HTML table with explicit headers into CSV and a signed bar chart."""
import argparse
import csv
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Table(HTMLParser):
    def __init__(self, target):
        super().__init__()
        self.target = target
        self.rows = []
        self.active = False
        self.found = 0
        self.cell = None

    def handle_starttag(self, tag, attrs):
        raw_attrs = attrs
        attrs = dict(attrs)
        if tag == 'table':
            if self.active:
                raise ValueError('nested table')
            table_ids = [value for name, value in raw_attrs if name == 'id']
            if len(table_ids) > 1 and self.target in table_ids:
                raise ValueError('duplicate selected table id attribute')
            self.active = attrs.get('id') == self.target
            self.found += self.active
        if self.active:
            if tag == 'tr':
                self.rows.append([])
            if tag in ('th', 'td'):
                if not self.rows or self.cell is not None:
                    raise ValueError('malformed row')
                if any(sum(name == key for name, _ in raw_attrs) > 1 for key in ('id', 'headers')):
                    raise ValueError('duplicate cell attribute')
                self.cell = [tag, attrs.get('id'), attrs.get('headers', '').split(), '']
                self.rows[-1].append(self.cell)
            if tag == 'br':
                self.handle_data(' ')

    def handle_data(self, data):
        if self.cell is not None:
            self.cell[3] += data

    def handle_endtag(self, tag):
        if tag == 'table':
            self.active = False
        if self.active and tag in ('th', 'td') and self.cell:
            self.cell[3] = ' '.join(self.cell[3].split())
            self.cell = None


def one(items, field):
    if len(items) != 1 or not items[0]:
        raise ValueError('missing or ambiguous ' + field)
    return items[0]


def extract(data, recipe):
    table = Table(recipe['table'])
    table.feed(data.decode('utf-8'))
    table.close()
    if table.found != 1 or table.active or table.cell:
        raise ValueError('expected one complete table')
    heads = [cell for row in table.rows for cell in row if cell[0] == 'th']
    ids = [cell[1] for row in table.rows for cell in row if cell[1]]
    if len(ids) != len(set(ids)):
        raise ValueError('duplicate cell id')
    group = one([h[1] for h in heads if h[3] == recipe['group']], 'group')
    period = one([h for h in heads if group in h[2] and h[3] == recipe['period']], 'period')
    col = period[1]
    if not col or col == group or period[2] != [group]:
        raise ValueError('ambiguous period header relationship')
    labels = recipe['rows']
    if not 1 <= len(labels) <= 30 or len(set(labels)) != len(labels):
        raise ValueError('expected 1–30 distinct categories')
    result = []
    for name in labels:
        row, key = one([(row, h[1]) for row in table.rows for h in row
                        if h[0] == 'th' and h[3] == name and h[1]], name)
        val = one([c for c in row if c[0] == 'td' and col in c[2]], name)
        required = {key, group, col}
        if len(required) != 3 or len(val[2]) != 3 or set(val[2]) != required:
            raise ValueError('ambiguous source cell headers for ' + name)
        if not re.fullmatch(r'[+-]?[0-9]{1,8}(?:\.[0-9]{1,6})?', val[3]):
            raise ValueError('invalid source cell for ' + name)
        if len(name) > 32 or any(s.startswith(('=', '+', '-', '@')) for s in (name, key)):
            raise ValueError('unsupported label or row id')
        result.append((name, Decimal(val[3]), key))
    return result, col


def render(recipe, rows):
    height = 166 + 52 * len(rows)
    svg = ET.Element('svg', xmlns='http://www.w3.org/2000/svg', viewBox=f'0 0 1000 {height}',
                     width='1000', height=str(height), role='img')
    ET.SubElement(svg, 'title').text = recipe['title']
    ink = '#142d42'

    def text(x, y, label, size=17, bold=False, color=ink, anchor='start'):
        node = ET.SubElement(svg, 'text', x=str(x), y=str(y), fill=color,
                             **{'font-family': 'Arial, sans-serif', 'font-size': str(size),
                                'text-anchor': anchor, 'font-weight': '700' if bold else '400'})
        node.text = label

    ET.SubElement(svg, 'rect', width='100%', height='100%', fill='#f7fafb')
    text(32, 47, recipe['title'], 30, True)
    text(32, 78, recipe['group'] + '   /   ' + recipe['period'], 18, color='#445769')
    values = [float(v) for _, v, _ in rows] + [0]
    scale = 410 / (max(values) - min(values) or 1)
    zero = 410 - min(values) * scale
    ET.SubElement(svg, 'rect', x=str(zero), y='96', width='1', height=str(52 * len(rows)), fill=ink)
    for i, (name, val, _) in enumerate(rows):
        y = i * 52 + 122
        dx = scale * float(val)
        color = '#006e68' if val >= 0 else '#ab4629'
        text(32, y+6, name)
        ET.SubElement(svg, 'rect', x=str(zero + min(dx, 0)), y=str(y-13), width=str(abs(dx)),
                      height='26', fill=color)
        text(zero + dx + (9 if dx >= 0 else -9), y+6, str(val) + recipe['suffix'], 16,
             True, color, 'start' if dx >= 0 else 'end')
    text(32, height-24, 'Source • ' + recipe['publisher'] + '   /   Selected rows', 14, color='#445769')
    return ET.tostring(svg, encoding='utf-8', xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--input', type=Path, default=ASSETS / 'sample.html.txt')
    parser.add_argument('--recipe', type=Path, default=ASSETS / 'recipe.json')
    args = parser.parse_args()
    with args.input.open('rb') as stream:
        data = stream.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError('input exceeds 2 MB')
    if args.input == ASSETS / 'sample.html.txt':
        if digest(data) != json.loads((ASSETS / 'source.json').read_text())['sample_sha256']:
            raise ValueError('sample hash mismatch')
    recipe = args.recipe.read_bytes()
    spec = json.loads(recipe)
    rows, col = extract(data, spec)
    image = render(spec, rows)
    ET.fromstring(image)
    args.out.mkdir()
    with (args.out / 'series.csv').open('x', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['category', 'value', 'source_row_id'])
        writer.writerows(rows)
    (args.out / 'chart.svg').write_bytes(image)
    receipt = dict(mode='offline replay', source_as_declared=spec['source'], table=spec['table'],
                   column=col, period=spec['period'], measure=spec['group'], suffix=spec['suffix'],
                   rows=len(rows), input_sha256=digest(data), recipe_sha256=digest(recipe),
                   output_sha256={f: digest((args.out / f).read_bytes()) for f in ['series.csv','chart.svg']})
    (args.out / 'receipt.json').write_bytes((json.dumps(receipt, indent=2) + '\n').encode())
    print(json.dumps(receipt))


if __name__ == '__main__':
    main()
