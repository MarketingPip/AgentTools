---
name: finance-data-evidence
description: Verify USD/CAD exchange-rate observations and source-backed conversions. Use for a factual historical rate or conversion, not investment, tax or trading decisions.
---

# Financial source data

1. State the requested observation date, both ISO currency codes, amount and rounding convention. Distinguish the underlying data from any recommendation. Do not trade, recommend a security, transmit private records, or mistake an indicative rate for an executable quote.
2. Consult the [Bank of Canada daily FX page](https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/) and [Valet API guide](https://www.bankofcanada.ca/valet-api-how-to/). Verify the actual series metadata and date range. A daily rate describes CAD per one unit of the named foreign currency and is published on business days, subject to delay. This is not a spot quote, bank card rate or transaction price.
3. Retrieve the exact single-series JSON date range from the official source. Preserve response bytes, URL, HTTP result and a timezone-aware retrieval timestamp. Inspect the source label and record the normalized units in the capture manifest; do not infer conflicting metadata away. Run [the checked normalization command](../../../evals/finance-data-evidence/README.md). For foreign → CAD multiply; for CAD → foreign divide. Only round at final presentation.
4. For an absent observation, report the specific date as unavailable. Do not substitute zero, the latest value, or the nearest earlier business day silently. If the user explicitly requests a prior-day policy, disclose the selected observation date separately and verify that policy for their purpose. An inaccessible, stale or invalid source is a separate outcome, not an absent observation.
5. Return series ID, units, observation date, source URL, retrieval time and limitations. For repeatable work keep the raw-byte SHA-256 and actual command. A fixture result is never a source observation.

For filing verification, optional untested routes are the [SEC EDGAR API](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) and [SEDAR+](https://www.sedarplus.ca/) public filings search. Confirm issuer identifier, reporting period, units, original versus amended filing and section; keep each accession and filing date. The checked workflow does not parse filings or validate policy rates.
