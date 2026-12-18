---
name: extract-to-chart
description: Extract authorized public or supplied tabular data and produce a reproducible chart with CSV, source locators and verification. Use for requests such as scrape this public table and make a graph.
---

1. State the chart question, required units/period and scope. Prefer a permitted official API/export for recurring collection. For a static public table or saved page use a parser; use a live browser only for required UI state you are authorized to access. Stop rather than circumvent denied access. A saved fixture should not need network or browser.
2. Use [Source Research](../source-research-workflow/SKILL.md) to verify the source, release date, and any distinction between publication and observation. Preserve a small permitted snapshot and provenance, not search snippets.
3. Inspect column semantics. Use stable field/header associations rather than guessing positions; confirm signs, units, denominators, time period, seasonality and suppressed values. Use installed parsers/table readers (e.g. lxml or pandas) rather than reimplementing HTML. Verify against the source independently, and test materially changed/missing fields.
4. Render with Matplotlib or the project's existing visualization library. Deliver chart, plain CSV, acquisition and transformation receipts. Record observed tool calls, short decision summaries, exit states and artifact hashes, not raw private reasoning. If export is unavailable, deliver verified data and mark the chart unrendered.
5. See the [real BLS table example](../../../tools/extract-to-chart/README.md), including a rerunnable offline fixture and negative checks. For a documentary graphic hand the chart and source ledger to [Production Studio](../production-studio/SKILL.md).
