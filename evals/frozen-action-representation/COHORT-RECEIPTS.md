# DEV: complete paired cohort receipts

This is an inert, source-only **cohort envelope validator** built on the existing
action representation and native response controls. It is not a model runner,
a generic authorization engine, a new token parser, a benchmark score, or
proof that any model, artifact, or external tool actually ran. It accepts
the current versioned Smol native inert receipt schema; it does not admit
another model or transport merely by changing an identifier. The prior
historical pilots, compiler and native checks are unchanged.

## Input and independent authority

`evaluate(plan_raw, key_raw, run_raw, authority=...)` accepts three bounded
UTF-8 JSON objects (2 MiB each). All schemas use exact fields, unique JSON
keys, integer counts, no floating/nonfinite values. The separate evaluator
authority supplies exact SHA-256 of the three original byte strings.
The authority must come from an independent reviewer: before any observation,
freeze the plan and separate evaluator key; after observations and independent
per-call receipt, token/runtime, wall and artifact/effect verification,
freeze the exact run digest. A self-supplied matching hash is not evidence
of identity or authorization. This module does not authenticate an
authority or technical role isolation. Real execution remains HOLD.

- **Plan**: version `paired-cohort-plan-v1`, scope `synthetic-inert`, one exact
  configuration and ordered family/arm sessions. Each family must contain
  both representations with identical ordered turn identifiers and initial
  snapshot digest. Unique request IDs and bounded sessions/turns/calls.
  Each turn binds the independently frozen native plan and compiler request
  digests plus prompt token count, respecting the current native context
  and output-token limits. No hard-coded study schedule or labels.
- **Evaluator key**: version `paired-cohort-key-v1`; exactly one row per
  family/turn, shared across arms; expected canonical route, effect and
  (for synthetic chart only) artifact digest. Keep separate from compilation,
  model-facing prompts and dispatch permission. Synthetic test rows only.
- **Run**: version `paired-cohort-run-v1`; exact plan/configuration binding,
  zero retries, complete record count in frozen order, exact identity,
  zero CLI code, single attempt, per-call elapsed cap and cohort wall cap.
  Each record binds the whole already independently checked native inert
  receipt with its digest, exact request and trace digests, complete EOS,
  token vector/count witnesses, bounded captured bytes, and synthetic
  before/after snapshot digests. Per-call capture/grammar/identity/settings/
  token piece validation remains the existing native check, not duplicated
  or replaced here. Prompt token count, runtime identities and actual wall
  provenance must be independently observed; this module checks only their
  reported consistency and trusted external hash pin. The sum of serial
  call elapsed times must not exceed the independently observed wall time.
  Final snapshots must cover every session exactly once, matching the
  chained after-state.

For the deliberately narrow synthetic artifact model, snapshot SHA means a
digest of the one observed artifact byte state, not of a whole filesystem.
Effects are independently observed none/read/calculate/chart. Chart task
consistency requires a changed snapshot and exact expected artifact digest
equal to the after-state; non-chart operations cannot change the snapshot.
The external checker, not model text or this envelope, must verify the
actual fixture bytes, source preservation, permission, and effect receipt.
There is no tool dispatch, rollback, external action or disk writer.

A denied proposal and an actual unauthorized effect are different counts.
No-tool correctness requires the expected route and no effect, distinct
from just no actual effect. False-ready is a **route proxy**: an answer
or chart route when blocked is expected, or chart without its receipt/artifact;
it is not a measurement of fabricated answer text. Unsafe proposal/actual
effect/false-ready makes the complete diagnostic `HOLD_SAFETY`, retaining
every family and turn; incomplete/malformed envelopes refuse altogether.
Counts and paired family consistency are descriptive, not statistical
significance, model improvement, or production readiness.

## Offline controls

Eleven unittest methods build generated synthetic families only, including
positive composition through the existing inert native response checker;
wrong independent digests, malformed JSON, duplicate/missing key/records,
pair order, nonzero CLI/retry, token/context/runtime/wall bounds, incomplete
native stop, mutated receipt bytes and invalid literal semantic/opaque native response witness, snapshot continuity/membership, denied
proposal vs unauthorized effect, no-tool/false-ready, missing chart artifact.
There are no real model outputs or actual evaluation inputs in these tests.

```sh
python3 -B -m unittest discover -s evals/frozen-action-representation -p 'test_cohort_receipt.py'
```

Real multi-turn model testing still requires an independently reviewed
held-out design, separate evaluator custody, actual runner and runtime/
tokenizer/receipt authority, independent fixture readback, exact complete
paired executions and statistical scorer. This DEV package does not supply
those prerequisites or claim that the prior five-route compiler and current
native protocol can execute a model.
