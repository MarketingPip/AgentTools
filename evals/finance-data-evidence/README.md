# Bank of Canada Valet USD/CAD normalization

Run from repo root, with Python 3.11 or newer and no third-party modules:

```sh
python3 -B -m unittest discover -s evals/finance-data-evidence -p test_workflow.py -v
python3 evals/finance-data-evidence/normalize.py \
  evals/finance-data-evidence/synthetic.json \
  evals/finance-data-evidence/synthetic-manifest.json 2025-01-02 CAD USD 10
```

The fixture is **synthetic**. The command returns `8.00` USD with `capture_kind: synthetic`; no fixture value is a published rate. Success (0), missing date (2), and source/input error (1) are separate machine-readable outcomes. Compare an actual run to the [Bank of Canada daily rate definition](https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/) and its [Valet guide](https://www.bankofcanada.ca/valet-api-how-to/).

For an independently captured observation, request the official single-series JSON URL with explicit start/end dates in the same order as the sample manifest, preserve the exact bytes, and record final HTTP status, full URL and timezone-aware retrieval time in a copy of the manifest. Set `kind` to `official_capture` only if that is the genuine acquisition record. The normalizer checks the capture's stated source, bounds and units, plus USD/CAD direction and currency unit in the raw JSON, and reports its SHA-256. It cannot authenticate a manually prepared manifest or prove that the bytes came from that URL. Re-acquire independently if provenance matters. It does not fetch from the Internet, interpolate missing days, handle other series, compare fees or support filing audits.

The suite tests deterministic behavior and one command-line entry point. It is not a comparison of models and does not certify banking decisions.

## Live entry-point spot check

At 2026-12-18 10:08:49 UTC an HTTPS acquisition of the [exact Valet range](https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?start_date=2025-01-02&end_date=2025-01-03) returned HTTP 200. Both commands read the unmodified payload (SHA-256 `16e74fdd08c7550a2c08f590fc5b4c533f426419f0b16b7661152d32e26abdfe`). The January 2, 2025 source rate was 1.4418 CAD per USD; 10 USD normalized to 14.42 CAD, and 10 CAD to 6.94 USD, at two decimals. This historical spot check did not establish recurring acquisition, freshness or coverage of any other series.
