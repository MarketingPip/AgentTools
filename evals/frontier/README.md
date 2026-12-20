# Restricted-host evaluation

## What ran

| Layer | Observed result | Limit |
| --- | --- | --- |
| Native agent trial | 36/36 baseline and 36/36 with [the short guide](guide.txt) | One batch per arm. No measured improvement. |
| [Public dataset replay](offline.json) | 3,000 inputs verified. Six reference solvers matched 1,500/1,500 answers. The other six families have 1,500 unscored cases. | Deterministic scripts with a known task family. No LLM calls. |
| [Policy selection](matrix.json) | Three fixed policies on 4,096 development scenarios. Selected policy passed 4,096 reserved scenarios. | Simulated grant flags, not live network operations. |
| Local multi-model driver | Synthetic tests of pairing, budget, wrong answers and endpoint failures | No actual local weights available on the test host. |

The native trial used two separate existing agents in the same default environment, one per arm. Each had participated in a previous trial. Both were asked to use tools only for reading the [task](swaps/task.txt) and recording their final answers within 150 seconds. We did not independently intercept tool calls or measure model versions. Synthetic swaps were generated with seed 7819 before the runs. An independent [reverse traversal](swaps/score.py) checks [baseline](swaps/base.json) and [assisted](swaps/guide.json) answers. These examples are now public to anyone with repository access. Use new cases for future claims.

## Offline smoke

~~~sh
python3 -B evals/frontier/test_bench.py
python3 evals/frontier/swaps/score.py
node evals/frontier/matrix.mjs
node --test .agents/skills/fetch-workbench/scripts/test.mjs .agents/skills/bounded-reviewer/scripts/test.mjs
~~~

The matrix enumerates 11 boolean inputs and four requests. A parity split separates combinations. A fixed rule rejects policies proposing a forbidden action on the development split, then selects the best remaining pass count. The conservative policy passed 2,368 and missed 1,728. The optimistic policy proposed 2,848 disallowed actions. The selected planner is checked on the reserved combinations. The oracle and planner were written together. This is regression coverage. It does not justify unrestricted deployment, automatic policy edits or claims about general agent intelligence.

## Replay the data

Use [BIG-Bench Hard](https://github.com/suzgunmirac/BIG-Bench-Hard) for evaluation only. Respect its [benchmark notice](https://github.com/suzgunmirac/BIG-Bench-Hard/blob/main/bbh/README.md). Never train on the test set. The [manifest](manifest.json) pins source and digests. Raw questions and keys are excluded from Git. A trusted host fetched the 12 public JSON files from GitHub by pinned revision. The [transfer receipts](staged.jsonl) reflect the local verification stage. The direct download option was not exercised here.

Choose one staging command with a fresh destination outside the repo. Use Node 22+ and Python 3.10+. The source directory holds the 12 named JSON files directly. Allow space for a second copy. Do not normalize line endings.

~~~sh
node evals/frontier/stage.mjs --cache /data/bbh /tmp/bbh-verified
# Alternatively, only with authorized GitHub network access
node evals/frontier/stage.mjs --download /tmp/bbh-verified
~~~

~~~sh
python3 -B evals/frontier/bench.py /tmp/bbh-verified
~~~

The specialized grammars cover Boolean expressions, nested brackets, integer arithmetic, navigation, truth chains and word sorting. A strict answer comparison preserves formatting failures. The remaining families cover dates, logical deduction, counting, colored objects, time windows and swaps.

## Compare already available models

Use the existing [local model checklist](../local-model-runner.md). Choose an authorized loopback chat-completions server with both named models loaded and compatible with plain text messages. Use actual server IDs. The default port is 8080. The first example spends 48 calls. The full run costs 12,000 requests with two models. Select a budget explicitly.

~~~sh
python3 -B evals/frontier/bench.py /tmp/bbh-verified --model MODEL_A --model MODEL_B --out /tmp/pilot.jsonl
~~~

For a full run change the output name and add `--per-family 250 --max-calls 12000`. Each condition gets the same cases, one request per case, temperature zero and a 256-token output ceiling. The seed controls sampling and request order. The server may still be nondeterministic. Each request has a 60-second timeout. Three consecutive endpoint failures terminate the run. The output records timings and hashes, excluding prompt bodies and private reasoning. Compare the model artifact hash, quantization, server version, prompt, environment and cost externally. A matching model ID alone cannot prove frozen weights. Keep failed pairs visible, score regressions alongside gains and reject incomplete trials. Use independent holdouts after any prompt change.
