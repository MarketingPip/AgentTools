# DEV: semantic action identifiers

This is a source-only compiler and synthetic control suite, not an inference
runner, a model benchmark, or an AgentTools performance claim. The two
historical frozen tool pilot results remain unchanged. The prior private
structured/factorial proof source has not been independently recovered; this
mechanism's novelty is provisional. Do not start an actual model run before
that custody gap and the exact model/runtime/tokenizer eligibility checks are
reviewed.

Both representations show the same ordered five actions and descriptions,
including unavailable tools. The opaque arm uses A–E; the semantic arm uses
answer, calculate, read, chart, blocked. Task, allowlist, authority
instruction, sampling and output budget are identical. The only changed
prompt text is the option identifier; the grammar expresses the same five
choices in the selected representation. The model-facing payload is the
messages and grammar, not the provenance mapping.

The public DEV case shape is exactly case_id, task, allowed_tools. Task text
is losslessly JSON-escaped and bounded to 8 KiB UTF-8; the allowlist is a
canonical unique subset of the three fixture tools. The supplied order is an
exact permutation of the five routes. Case IDs are provenance only and are
not shown in the model prompt. No expected action or result is a public
compiler input.

The DEV trace binds canonical sorted-key ASCII JSON (specified by this
version, not RFC 8785) of the exact case/request, exact ASCII grammar, the
captured raw bytes as hexadecimal with byte count and SHA-256, explicit
capture-complete flag, finish status, output token observation, chosen route,
and outcome. A capture is capped at 257 bytes (256-byte budget plus one
overflow witness); raw bytes over 256, tokens above 16, incomplete capture,
length/timeout/error, unknown token count, invalid response, or nonexact
identifier fail closed without a chosen route. Only an optional single final
LF is accepted for a textual transport. No strip, recovery, default, reroll
or hidden answer masking. Every trace explicitly says execution_performed
false. Allowed-tool-proposal means allowlist classification only, not a
grant, execution, artifact or task success. Denied-tool-proposal remains
observable; answer and blocked are route-only. The pure compiler accepts
synthetic metadata, not proof of a real runtime; a future independent
controller must enforce the actual process, time/token budget, single decode,
bounded capture, fixture integrity and trace completeness. It must verify
real artifact and result evidence using a separate independent scorer.

The eight transparent DEV cases and exhaustive permutation controls are
synthetic known inputs, not validation of a model or held-out families.
Eight unittest methods cover public information equivalence, all 120 menu
permutations, route mapping and allowed/denied proposal classification,
strict output decoding, truncation/budgets, receipt byte/digest witnesses
and invalid inputs. Before execution an independent reviewer must inspect
the exact source. Then this isolated source-only test command is available:

~~~sh
python3 -B -m unittest discover -s evals/frozen-action-representation -p 'test_action_representation.py'
~~~

No existing AgentTools runtime or verifier is replaced; no tool dispatch
implementation is added. The existing historical fixture pilot and verifier
remain the source precedents for independent authorization, artifact/result
and evidence checks. Existing CI runs the offline DEV control command only,
not model inference. A future real test must use
60 separately authored fresh intent families, independent sealed labels,
exact frozen Smol/Bonsai weights/runtime, predeclared paired order and scorer,
and report full completion, effect and uncertainty. Until then: **no measured
uplift, no inference, no test benchmark rank**.
