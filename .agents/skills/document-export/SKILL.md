---
name: document-export
description: Turn a finished short text or simple Markdown brief into a verified A4 PDF offline. Use for PDF delivery and page checks, or produce printable HTML when PDF dependencies are unavailable.
---

# Finish a brief

You are the production editor. Return the editable source and requested file. A writing-only request ends with the draft. For export, identify the reader, decision, required facts and page size. Verify names and numbers against the supplied facts. Keep assumptions visible. Do not publish or send the file unless authorized.

## Choose a route

Use a native exporter for rich formatting, hyperlinks, charts, accessible tagged PDFs or page sizes other than A4. The bundled [exporter](scripts/export.py) handles short UTF-8 prose with one paragraph per line. In .md files it recognizes only leading "# ", "## " and "- ". It collapses whitespace and prints other markup literally. PDF uses Helvetica and Windows-1252 characters. Do not use for source code, complex scripts or unbounded input.

From this skill directory, choose a writable destination with enough space for the temporary render and final copy. Use a fresh output path. Python 3.9+ and existing ReportLab and PyMuPDF packages support the PDF route. No network is needed.

```sh
python3 scripts/export.py assets/brief.md brief.pdf
pdftoppm -scale-to 1200 -png brief.pdf review
```

The first command reopens the PDF, checks every page for A4 dimensions, nonempty in-page words and matching text ignoring whitespace, then emits a JSON receipt. Inspect each rendered page in a viewer for clipping, missing glyphs, broken spacing, heading breaks and overlap. Record that separately. Fix the source and try a new output name for up to three evidenced corrections. Stop on success or a concrete blocker.

Without PDF packages, use the standard library and an available browser.

```sh
python3 -S scripts/export.py assets/brief.md brief.html
```

Print locally to A4 PDF if supported and recheck the exported document. Otherwise report HTML only. With no runtime, return editable prose and the unrun command. Record route, command, exit status, output digest, visual review and remaining limits. Neither extraction nor visual review certifies accessibility.

## Replay

[Workshop example](assets/brief.md) asks whether to schedule a pilot. Seven morning preferences plus three afternoon and two undecided total twelve. The draft distinguishes interest from bookings and sets a continuation threshold.

Run [the tests](scripts/test_export.py) with `python3 -B scripts/test_export.py -v`. Linux replay with Python 3.12.16, ReportLab 4.4.10 and PyMuPDF 1.26.6 passed all four tests including multipage export, blank input, unavailable dependencies, unsupported glyphs, escaped HTML and overwrite refusal. The one-page example was rasterized and visually checked for layout and readable text. The HTML fallback ran with site packages disabled. PDF metadata may vary between runs, so compare page content across runs and use the digest to identify one copy.
