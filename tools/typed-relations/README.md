# Typed table relation checks (offline fixture)

A pure Python standard-library API for checking explicit typed snapshots. Use it when an artifact can already be represented as a small typed table and a relation between source and result is meaningful. It accepts no files, paths, network requests, arbitrary predicate code or model prompts. It does not modify the input or publish output. It is not a production controller, task oracle, process sandbox or proof of model improvement.

Run from the repository root:

~~~sh
python3 -B -m unittest discover -s tools/typed-relations -p 'test_*.py' -v
~~~

From this directory, a trusted host can use the module directly:

~~~python
from relations import check

contract = b'[{"kind":"membership","left":"result1","right":"source1","fields":["x"]}]'
source = b'{"columns":[{"name":"x","type":"int64"}],"rows":[[1],[2]]}'
result = b'{"columns":[{"name":"x","type":"int64"}],"rows":[[2]]}'
assert check(contract, {"source1": source, "result1": result}) == (("membership", "PASS"),)
~~~

## Input and semantics

Contract: strict UTF-8 JSON array of 1–16 predicate objects with only the keys below. The trusted host supplies an ordinary dict using up to six named slots (`source1`, `source2`, `result1`, `result2`, `original1`, `original2`) with immutable UTF-8 bytes or None. Missing slots count as absent. All provided non-None slots, including those unused and those checked only for presence or preservation, are limited to 64 KiB. Contract ≤8 KiB. Invalid envelope raises a generic ValueError. Only expose fixed status or sanitized error to an untrusted caller.

Table format: exact JSON object with ordered `columns` (1–32 unique name/type objects) and ordered `rows` (0–512 arrays of exact column width). Types are strictly `string`, `int64`, `bool`, `null`; null is its own column type, not an implicitly nullable string or numeric type. Empty tables retain declared schema. String cells ≤4096 UTF-8 bytes, field names ≤64 bytes without control characters. Duplicate keys, JSON floats/decimals, nonfinite values, overflow, implicit string-to-number coercion and nested cell values are unsupported. Integer equality is mathematical signed 64-bit equality; sum uses exact integer arithmetic and returns UNKNOWN if the final aggregate exceeds that range. Empty int64 sum is zero. Strings compare exact Unicode code points, no normalization/case folding. Booleans never equal integers. A bounded lexical depth check precedes JSON decoding.

| kind | Additional exact keys | Meaning |
| --- | --- | --- |
| presence | slot, present | Actual presence equals Boolean expectation; empty bytes are present |
| preserved | slot, original | Existing result bytes equal existing original bytes, exact, restricted to result/original slots |
| schema | left, right | Exact ordered column names and types, including empty row sets |
| membership | left, right, fields | Projected typed tuples on left form a sub-multiset of right; duplicates consume multiplicity |
| ordered_equal | left, right, fields | Same projected types and identical ordered rows |
| unique | slot, fields | No duplicate projected tuples |
| count_equal | left, right | Equal row counts (not schema/value equality) |
| sum_equal | left, right, left_field, right_field | Equal exact signed int64 sums for typed int64 columns |

Every relation returns only (category, PASS/FAIL/UNKNOWN) in contract order. FAIL means the relation is false, UNKNOWN means it could not be evaluated (missing, malformed or unsupported table/field/aggregate). The predicates do not infer the intended user task. Membership can pass a plausible but wrong filter result; ordered equality may fail a correctly unordered answer. Both negative controls are in the tests. A status is never proof of full task semantics. A caller can still supply an overly informative contract; this API does not establish answer-leakage absence or independent evaluation.

For an artifact workflow, use the [bounded task ledger](../../.agents/skills/bounded-task-loop/SKILL.md) and independent acceptance evidence on actual current bytes. Use the existing [fixture runtime](../fixture-runtime/README.md) for authority/revision/undo tests, not this module. The [artifact release replay](../../evals/artifact-release/README.md) demonstrates a separate no-overwrite publication and semantic check for a specific integer workflow. Never grant mutation rights from relation PASS. Do not reuse a receipt after source, result, contract or permission state changes.

Resource caps bound input sizes and algorithmic work but are not operating-system CPU/RSS/timeout controls. The trusted host owns parsing-to-table adaptation, snapshots, custody, resource isolation and I/O. No external service or launcher is included. The experimental evidence-gated model controller remains operationally unadmitted; these checks are independent, source-only primitives, not a deployment of that controller.
