"""Offline UTF-8 brief exporter. Pass an explicit new .html or .pdf output."""
import argparse
import hashlib
import json
import re
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory


def parse(path):
    blocks = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = " ".join(line.split())
        if not line:
            continue
        tag = "p"
        if path.suffix.lower() == ".md":
            for prefix, kind in (("# ", "h1"), ("## ", "h2"), ("- ", "li")):
                if line.startswith(prefix):
                    tag, line = kind, line[len(prefix):]
                    break
        blocks.append((tag, line))
    if not blocks:
        raise ValueError("Empty source")
    return blocks


def html(blocks):
    result = ['<!doctype html><meta charset="utf-8"><title>Brief</title>',
              '<style>@page{size:A4;margin:20mm}body{max-width:40em;margin:auto;'
              'font:12pt/1.5 sans-serif;color:#203140;overflow-wrap:anywhere}'
              'h1,h2{color:#006665;break-after:avoid}</style>']
    listing = False
    for tag, line in blocks:
        if listing != (tag == "li"):
            listing = not listing
            result.append("<ul>" if listing else "</ul>")
        result.append(f"<{tag}>{escape(line)}</{tag}>")
    if listing:
        result.append("</ul>")
    return "\n".join(result).encode()


def pdf(blocks, tmp):
    import pymupdf
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import Paragraph, SimpleDocTemplate

    path = tmp / "draft.pdf"
    story, expected = [], []
    for tag, line in blocks:
        line = ("- " if tag == "li" else "") + line
        line.encode("cp1252")
        expected.append(line)
        size = {"h1": 24, "h2": 15}.get(tag, 11)
        heading = tag.startswith("h")
        style = ParagraphStyle(tag, fontSize=size, leading=size * 1.4,
                               fontName="Helvetica-Bold" if heading else "Helvetica",
                               textColor="#006665" if heading else "#203140",
                               spaceBefore=9 if heading else 0, spaceAfter=7,
                               keepWithNext=heading, leftIndent=10 if tag == "li" else 0)
        story.append(Paragraph(escape(line), style))
    SimpleDocTemplate(str(path), pagesize=A4).build(story)
    with pymupdf.open(path) as doc:
        actual = []
        for page in doc:
            if any(abs(a - b) > 1 for a, b in zip((page.rect.width, page.rect.height), A4)):
                raise ValueError("Wrong page dimensions")
            words = page.get_text("words")
            if not words or any(not page.rect.contains(w[:4]) for w in words):
                raise ValueError("Empty page or out-of-page text")
            actual.append(page.get_text())
        if re.sub(r"\s+", "", "".join(actual)) != re.sub(r"\s+", "", "".join(expected)):
            raise ValueError("Extracted content differs from source")
        return path.read_bytes(), len(doc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    blocks = parse(args.source)
    if args.output.suffix == ".html":
        payload, pages = html(blocks), None
    elif args.output.suffix == ".pdf":
        with TemporaryDirectory() as tmp:
            payload, pages = pdf(blocks, Path(tmp))
    else:
        raise ValueError("Choose .html or .pdf")
    with args.output.open("xb") as target:
        target.write(payload)
    print(json.dumps({"format": args.output.suffix[1:], "pages": pages,
                      "sha256": hashlib.sha256(payload).hexdigest(),
                      "checks": ["A4", "word bounds", "nonspace text"] if pages else [],
                      "visual_review": "pending"}))


if __name__ == "__main__":
    try:
        main()
    except ImportError:
        raise SystemExit("PDF requires ReportLab and PyMuPDF. Choose .html for offline fallback.")
    except FileExistsError:
        raise SystemExit("Output exists. Choose a new filename.")
    except UnicodeEncodeError:
        raise SystemExit("Unsupported PDF glyph. Choose .html with a suitable system font.")
    except ValueError as exc:
        raise SystemExit(f"Validation failed: {exc}")
    except Exception as exc:
        raise SystemExit(f"Export failed ({type(exc).__name__}). Check dependencies, "
                         "input encoding, storage and a fresh output path. "
                         "For Unicode or missing PDF tools, choose .html.")
