"""Create a new directory with native editable Office charts."""
import argparse
import csv
import math
import tempfile
from pathlib import Path


def label(s, limit=36):
    if not s.strip() or len(s) > limit or s.strip()[0] in "=+-@" or not s.isprintable():
        raise ValueError("Invalid label, formula prefix or length")
    return s.strip()


def read(path):
    if path.stat().st_size > 32768:
        raise ValueError("CSV too large")
    with path.open(encoding="utf-8-sig", newline="") as f:
        header, *data = csv.reader(f, strict=True)
    if header != ["category", "value", "source_row_id"] or not 1 <= len(data) <= 8:
        raise ValueError("Expected category,value,source_row_id and 1 to 8 rows")
    rows = [(label(k), float(v), label(r, 64)) for k, v, r in data]
    for i in (0, 2):
        if len({r[i].casefold() for r in rows}) != len(rows):
            raise ValueError("Duplicate category or source ID")
    if not all(math.isfinite(v) and abs(v) <= 1e12 for _, v, _ in rows):
        raise ValueError("Invalid numeric value")
    return header, rows


def create(folder, header, rows, title, source):
    from openpyxl import Workbook, load_workbook
    from openpyxl.chart import BarChart, Reference
    from pptx import Presentation
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE
    from pptx.util import Inches, Pt

    x, p = folder / "series.xlsx", folder / "brief.pptx"
    book = Workbook()
    sheet = book.active
    sheet.title = "Series"
    sheet.append(header)
    for row in rows:
        sheet.append(row)
    sheet.freeze_panes = "A2"
    for col, width in zip("ABC", (42, 22, 70)):
        sheet.column_dimensions[col].width = width
    sheet["A12"] = "Source"
    sheet["C12"] = source
    chart = BarChart()
    chart.type = "bar"
    chart.title = title
    chart.legend = None
    chart.width, chart.height = 24, 13
    chart.add_data(Reference(sheet, min_col=2, min_row=1, max_row=len(rows)+1),
                   titles_from_data=True)
    chart.set_categories(Reference(sheet, min_col=1, min_row=2, max_row=len(rows)+1))
    chart.x_axis.tickLblPos = "low"
    sheet.add_chart(chart, "A14")
    book.save(x)

    deck = Presentation()
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    for text, y, size in [(title, .2, 23), (source, 6.8, 11)]:
        frame = slide.shapes.add_textbox(Inches(.4), Inches(y), Inches(9.2), Inches(.6)).text_frame
        frame.word_wrap = True
        frame.text = text
        frame.paragraphs[0].font.size = Pt(size)
    data = CategoryChartData()
    keys, values, ids = zip(*rows)
    data.categories = keys
    data.add_series("Value", values)
    native = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(.3),
                                    Inches(1), Inches(9.4), Inches(5.6), data).chart
    native.category_axis.tick_labels.font.size = Pt(12)
    from pptx.enum.chart import XL_TICK_LABEL_POSITION
    native.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    native.value_axis.tick_labels.font.size = Pt(12)
    slide.notes_slide.notes_text_frame.text = "\n".join(ids)
    deck.save(p)

    ws = load_workbook(x).active
    saved = Presentation(p).slides[0]
    c, = [s.chart for s in saved.shapes if s.has_chart]
    if (len(ws._charts) != 1 or list(ws.values)[1:1+len(rows)] != rows
            or ws["C12"].value != source or tuple(c.series[0].values) != values
            or tuple(cat.label for cat in c.plots[0].categories) != keys
            or saved.notes_slide.notes_text_frame.text.splitlines() != list(ids)):
        raise ValueError("Round-trip mismatch. Check numeric precision.")


def build(csv_path, dest, title, source):
    header, rows = read(csv_path)
    if dest.exists():
        raise FileExistsError("Choose a new directory")
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        folder = Path(temp)
        create(folder, header, rows, label(title, 42), label(source, 92))
        dest.mkdir()
        for file in folder.iterdir():
            file.rename(dest / file.name)
    print(f"PASS: {len(rows)} rows, two native charts reopened. Visual review pending.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("csv_path", "dest"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("title")
    parser.add_argument("source")
    try:
        build(**vars(parser.parse_args()))
    except (ValueError, OSError, ImportError, csv.Error) as exc:
        raise SystemExit(str(exc))
