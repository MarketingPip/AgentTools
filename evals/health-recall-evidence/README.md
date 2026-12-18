# Canadian drug recall evidence: offline regression

This verifies a normalized public evidence snapshot, **not** live Health Canada results and **not** whether a product is safe. The bundled IDs, lots, cases and example.invalid URLs are fictional. No dependencies, credentials, browser, network, diagnosis, personal health data, purchase, or notification.

From the repo root:

~~~sh
python3 -B -m unittest discover -s evals/health-recall-evidence -p 'test_*.py' -v
python3 .agents/skills/health-recall-evidence/scripts/check.py \
  evals/health-recall-evidence/fixture.json \
  --din 00001234 --lot MATCH-7 --as-of 2026-12-18 --max-age-days 1
~~~

## Snapshot and sources

Use [Health Canada recalls and advisories](https://recalls-rappels.canada.ca/en) and the [Drug Product Database](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html). A real lookup begins with opening the authoritative notice. Save permitted public source records as an evidence bundle without collecting personal data. After manual review, transcribe only exact identifiers and scope.

- At the top level: `schema_version:1`, `jurisdiction:"CA"`, `kind:"operator_transcribed"` (or `"synthetic"` for tests), `captured_on` (YYYY-MM-DD), one exact eight-character `scope_din`, `collection_status` (`complete_for_scope`, `incomplete`, or `unavailable`), and `notices` array. `complete_for_scope` describes the documented search, never guaranteed completeness of all published notices. Actual inputs need `source_bundle_sha256`; the tool records the supplied fingerprint but does not re-hash or authenticate the bundle.
- Every notice: stable `notice_id`, positive integer `revision`, `updated_on` (YYYY-MM-DD), `state` (`active` or explicitly `withdrawn`), canonical notice `url`, and `products` array. Assign the revision sequence from source evidence and record it with the preserved bundle; don't invent a withdrawal or select a newer revision if chronology or provenance are unclear.
- Each active notice revision must identify at least one product. Include one row per DIN per revision; combine explicitly listed lots only when their evidence does not conflict, and mark unresolved product scope incomplete. Every product: string `din`, `lot_scope` (`listed_lots`, `all_lots`, or `unspecified`), and `lots` (nonempty only for listed lots). Preserve exact case, leading zeros and stated identifier punctuation; avoid approximations. Do not flatten ranges or package restrictions you cannot represent; mark the scope incomplete and review the underlying notice separately. Duplicate revisions, conflicting chronology, future snapshots, and malformed identifiers are rejected.

`matched_notice` gives revision-specific citation fields and the exact match basis. `no_exact_match_in_snapshot` never means “all clear.” `unverified` identifies stale, inaccessible, incomplete, ambiguous, or invalid inputs. Exit 0 means the checker processed its input, not a match: inspect `status`. Invalid input uses exit 2. For user-facing use reopen the official record and report source/date/scope limitations; this tool does not fetch, subscribe, perform clinical assessment, or send alerts.

## Acceptance

The actual CLI must match an exact DIN+lot and retain notice ID/link/revision/hash; only explicit all-lots status can match a new lot. It must not accept a different product, similar lot, wrong case, superseded notice, or withdrawn notice. An unknown lot scope, unsearched product, old/failed/partial source, duplicate revision, active empty products, duplicate DIN, malformed enum, chronology conflict, future data, or invalid DIN must never be reported as a match. None of these cases is a live-site acceptance test.
