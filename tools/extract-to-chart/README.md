# Real example: extract a public BLS table and make a chart

Sample brief: **“Use AgentTools. Extract selected year-over-year CPI-U changes from the public BLS release table. Deliver a source-linked CSV and a horizontal bar chart.”**

[Original source: U.S. BLS CPI Table 1](https://www.bls.gov/news.release/cpi.t01.htm). The captured release is November 2026 (not a live chart). After checking the site's published robots directives, the operator retrieved one public HTML page with curl and independently checked the five cell values and period in cloud Chromium. We reused lxml and Matplotlib, not a new scraper engine. The [BLS public data API](https://www.bls.gov/developers/) may be the better route for recurring series pulls; this assignment was explicitly about the release table and its published, rounded values.

## Reproduce without network

Use Python 3 with the pinned [requirements](requirements.txt) already installed. From the checkout root:
~~~sh
python3 tools/extract-to-chart/test_workflow.py -v
python3 tools/extract-to-chart/chart.py tools/extract-to-chart/snapshot/table.html.txt ./my-cpi-chart
~~~
No browser or network is needed for extraction. The output directory must be new. For a sandbox with a read-only home, use a writable `MPLCONFIGDIR` and `XDG_CACHE_HOME`. To refresh, first verify the updated source/structure, retrieve the permitted release once, and supply that saved HTML to the CLI; do not overwrite the fixture or its golden data. [Acquisition receipt](snapshot/source.json).

## Results and acceptance

[Chart](example/chart.png) · [CSV with row IDs](example/series.csv) · [provenance](example/provenance.json) · [observed tool trace](example/trace.jsonl). The script identifies the same-month year-over-year header via HTML header associations, not a CSS position. It passes when values, signs, units, period and source IDs match the original, the chart opens, and the paired data and image hashes are recorded. Reordered cells still pass; missing value and changed header are intentionally rejected. These are selected categories; rows overlap and are not additive. The trace records deterministic operator/tool actions, not autonomous browser steering or private chain-of-thought.

A fresh native agent was given the task and repository entry point, not the example outputs. Its [workflow receipt](example/receipt.md) records the skills it actually read, skipped tools, executed steps and [independent checks](example/verification.txt). It produced a [source-linked CSV](example/source-linked.csv) and a chart that independently matched the example PNG byte-for-byte. This is one successful kit-arm workflow, not a comparative task benchmark.
