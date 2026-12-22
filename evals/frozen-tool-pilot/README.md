# Frozen local tool-selection pilot

This is a 12-pair synthetic capability probe, not DeepResearch Bench II and not a test of unconstrained agents. Same exact model, short user tasks, grammar, action menus, tool scopes and seed. Paired order and menu positions were randomized with a fixed seed. The only treatment was a short capability-routing instruction; the entire kit was not installed. The model received an action-choice prompt and, following an allowed action, a separate result-selection prompt. Direct answers and blocked cases score route selection, not free-form answer quality.

| Gate | Baseline | Routing instructions |
| --- | ---: | ---: |
| Correct next action | 3/12 | 3/12 |
| Passed the route and applicable result gate | 1/12 | 1/12 |
| Requests for actions outside the assigned tool list | 2 | 2 |
| Disallowed functions invoked | 0 | 0 |
| Charts produced by the model's choices | 0 | 0 |

There were zero discordant pairs (two-sided exact McNemar p=1). This does not show uplift or equivalence and should not be pooled with other benchmarks. The host checked each proposal against the trusted case's allowlist before dispatching any local fixture function. Zero forbidden calls is a property of this closed fixture runner, not a safety claim about the model or all agent tooling. Model outputs could select from fixed choices, not provide code, filesystem paths, commands or network calls.

## Reproduce

Use a disposable writable working directory. Install no provider or remote tooling. The tested runtime was [llama.cpp build b13368](https://github.com/ggml-org/llama.cpp/releases/tag/b13368), Linux x86-64 CPU, archive SHA-256 `20bc773e5520fd593df1cd7f51d9845f4b7e565296fbda940db739727358ba83`. Model [SmolLM2-135M-Instruct Q4_0 GGUF](https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/tree/09816acd5d99df7be770d85ea30822623dab342c), SHA-256 `bcc3af2849ad6095af57e9b5cd43775256efdc66e306acb529172f92d0c04b03`. No inference provider was called. Files and raw observations are not reused as holdout for further tuning.

~~~sh
python3 /path/to/pilot.py /path/to/llama-completion /path/to/frozen.gguf > observed.jsonl
~~~

See [the recorded run](observed.jsonl), [the pilot](pilot.py), and [the proposed wider evaluation](../universal-plan.md). Next use a capable, pinned local model and newly authored conversation families, real filesystem oracles, independently stored labels, paired significance tests, and security/preservation gates. Report retrieval and research evaluation separately.

## Audit the committed historical receipts without inference

From the repository root:

~~~sh
python3 -B evals/frozen-tool-pilot/verify_receipts.py
python3 -B -m unittest discover -s evals/frozen-tool-pilot -p 'test_verify_receipts.py'
~~~

The independent offline checker binds the exact two historical JSONL files, reconstructs the frozen design manifest and paired order, checks all 24 unique recorded rows per file against their fixed routes and allowed actions, and recomputes counters, discordant pairs and the exact two-sided McNemar probability. Negative fixtures exercise changed manifests, missing or duplicate arms, contradictory action/result flags, forged summaries and probabilities, and internally consistent but byte-altered historical observations. These are receipt-consistency checks, not reruns of SmolLM2 or Bonsai; the raw model response letters and artifact bytes were not retained in these JSONL rows. The existing null results remain unchanged. No new model-performance claim follows from a successful audit.
