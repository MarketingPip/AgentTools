import csv
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
with open('/tmp/input.csv') as f:
    rows=list(csv.DictReader(f))
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 472" width="1020" height="472" font-family="Arial, sans-serif" fill="#152c41"><title>Year-over-year price changes</title><rect width="1020" height="472" fill="#fff"/><text x="32" y="54" font-size="30" font-weight="bold">Year-over-year price changes</text><text x="32" y="84" fill="#536579" font-size="17">Percent change, unadjusted</text>']
for tick in range(-5,16,5):
    x=480+30*tick
    out.append(f'<path d="M{x} 112V416" stroke="{"#5d6e82" if tick==0 else "#dfe5eb"}"/><text x="{x}" y="444" text-anchor="middle" font-size="15">{tick}%</text>')
for i,row in enumerate(rows):
    y=144+i*60
    v=float(row['percent_yoy_unadjusted'])
    edge=480+30*v
    color='#00766f' if v>0 else '#b3421e'
    anchor='start' if v>0 else 'end'
    out.append(f'<g id="{row["source_row_id"]}" font-size="18"><text x="32" y="{y+6}">{escape(row["category"])}</text><rect x="{min(edge,480)}" y="{y-16}" width="{abs(v)*30:g}" height="32" fill="{color}"/><text x="{edge+(10 if v>0 else -10)}" y="{y+6}" fill="{color}" text-anchor="{anchor}" font-weight="bold">{v:+.1f}%</text></g>')
out.append('</svg>')
svg='\n'.join(out)
assert len(ET.fromstring(svg).findall('{*}g'))==len(rows)
with open('chart.svg','w') as f: f.write(svg)
