---
name: table-to-office
description: Create a spreadsheet and presentation with editable native bar charts from a small verified CSV. Use when both XLSX and PPTX are requested.
---

# Turn a series into two editable charts

You are the data editor. Check units, time range and provenance before importing. Use one numeric series with 1–8 unique categories and unique source row IDs. Keep the original CSV. Never silently truncate extra rows. For larger data, choose a native Office editor or agree on a subset.

Run from this folder with Python 3.9+, openpyxl and python-pptx. No network required. Use a fresh output directory.

```sh
python3 scripts/build.py assets/demo.csv output "Visits per day" "Sample log"
python3 -B scripts/test_build.py
```

Replace [the synthetic CSV](assets/demo.csv) with a reviewed web-table-chart series. Supply a title including units (42 characters maximum) and concise source with date (92 maximum). The [builder](scripts/build.py) rejects formula-like labels, duplicate identifiers, nonfinite values and files above 32 KiB. Values are floating point. Preserve exact financial data separately.

Open output/series.xlsx and output/brief.pptx. The builder checks saved workbook rows, chart presence, slide chart categories and values, and row IDs in speaker notes. Inspect both visually for clipped labels and signed values, edit a value in disposable copies and verify chart refresh. The files are independent. Rebuild both after changes. If packages or storage are unavailable, preserve CSV and a slide outline and identify the missing export.

Replay with openpyxl 3.1.5 and python-pptx 1.0.2 passed on the sample and five-category CPI series including a negative value. Visual Office editing remains unverified.
