"""Independent post-run check for the two saved SVG dialects only."""
import csv
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify(svg, rows):
    labels = [node.text for node in svg.findall(".//{*}text")]
    scales, zeros = [], []
    for row in rows:
        name, value, key = row
        v = float(value)
        group = svg.find(f".//*[@id='{key}']")
        if group is None or name not in labels or f"{v:+.1f}%" not in labels:
            raise ValueError("missing label or row")
        rect = group.find("{*}rect")
        if rect is not None:
            width = float(rect.get("width"))
            zero = float(rect.get("x")) + (width if v < 0 else 0)
            scales.append(width / abs(v))
        else:
            d = group.find("{*}path").get("d")
            zero, _, x, _ = map(float, re.findall(r"-?\d+(?:\.\d+)?",d)[:4])
            scales.append((x-zero)/v)
        zeros.append(zero)
    if min(scales) <= 0 or any(not math.isclose(min(a),max(a),abs_tol=1e-5) for a in (scales,zeros)):
        raise ValueError("baseline or scale mismatch")
    return any("period unspecified" in (text or "").lower() for text in labels)


if __name__ == "__main__":
    with (ROOT/"input.csv").open() as f:
        rows = list(csv.reader(f))[1:]
    for arm in ("baseline","kit"):
        svg = ET.parse(ROOT/arm/"chart.svg")
        print(arm, "period caveat:", verify(svg, rows))
