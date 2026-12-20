"""Independent acceptance check for the November 2026 BLS worked example."""

import csv
import hashlib
import json
from pathlib import Path
import sys
from xml.etree import ElementTree

EXPECTED_SVG_SHA256 = "214004acf9e7fc801df941c3c7754b7ff3172142713830092697b0d1ae92df75"

EXPECTED = [
    ("All items", "3.7", "cpipress1.r.1"),
    ("Food", "3.4", "cpipress1.r.1.1"),
    ("Energy", "13.9", "cpipress1.r.1.2"),
    ("All items less food and energy", "2.9", "cpipress1.r.1.3"),
    ("Used cars and trucks", "-4.9", "cpipress1.r.1.3.1.3"),
]


def check(path: Path) -> None:
    def require(condition, message):
        if not condition:
            raise ValueError(message)

    with (path / "series.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream))
    require(rows == [["category", "value", "source_row_id"], *map(list, EXPECTED)],
            "CSV differs from the independently recorded BLS column")
    receipt = json.loads((path / "receipt.json").read_text(encoding="utf-8"))
    require((receipt["column"], receipt["period"], receipt["measure"], receipt["suffix"], receipt["rows"])
            == ("cpipress1.h.2.6", "Nov. 2025- Nov. 2026", "Unadjusted percent change", "%", len(EXPECTED)),
            "wrong period, series, units or count")
    for file in ("series.csv", "chart.svg"):
        require(receipt["output_sha256"][file] == hashlib.sha256((path / file).read_bytes()).hexdigest(),
                "artifact changed after rendering: " + file)
    require(hashlib.sha256((path / "chart.svg").read_bytes()).hexdigest() == EXPECTED_SVG_SHA256,
            "SVG differs from the pinned independently reviewed chart")
    figure = ElementTree.parse(path / "chart.svg").getroot()
    ns = "{http://www.w3.org/2000/svg}"
    require(figure.tag == ns + "svg", "not an SVG")
    labels = [node.text for node in figure.findall(ns + "text")]
    rects = figure.findall(ns + "rect")
    require(len(rects) == 7, "unexpected number of bars")
    zero = float(rects[1].attrib["x"])
    for (label, value, _), bar in zip(EXPECTED, rects[2:]):
        require(label in labels and value + "%" in labels, "missing label or unit")
        left, width = float(bar.attrib["x"]), float(bar.attrib["width"])
        require(width > 0 and (left == zero if float(value) > 0 else abs(left + width - zero) < 1e-6),
                "wrong bar direction: " + label)


if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]))
    except (IndexError, KeyError, OSError, ValueError, ElementTree.ParseError) as exc:
        raise SystemExit(f"Verification failed: {exc}") from None
    print("Verified five rows, exact column and units, artifact integrity and SVG bar directions.")
