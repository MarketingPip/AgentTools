# Paired agent pilot and workflow receipts

Two fresh native agents with no inherited conversation received [the same instructions](trial), [48 prompts](tasks.json) and one [chart input](input.csv). The baseline was directed to use no repo assistance. The other received the [compact policy](../../.agents/skills/agent-operator/assets-policy.txt) and the [chart guide](../../.agents/skills/extract-to-chart/SKILL.md). Each got 150 seconds. The workers reported commands in [baseline notes](baseline/notes.txt) and [kit notes](kit/notes.txt). These are self-reports. The host did not intercept their calls.

| Outcome | Baseline | Assisted |
| --- | ---: | ---: |
| Correct route labels | 24/24 | 24/24 |
| Correct integer answers | 24/24 | 24/24 |
| SVG labels, signs and geometry | Pass | Pass |
| Observation period caveat | Absent | Present |

[Baseline chart](baseline/chart.svg) · [Assisted chart](kit/chart.svg). The last row is a post-run observation outside the requested rubric. The CSV given to each worker omitted the date. Both scripts are archived as written for inspection and assume temporary paths. Use the replay below to check saved outputs without running generated code.

**No measured accuracy lift.** The host supplied the same default agent configuration. Exact weight hashes, sampling parameters and independent isolation were unavailable. Cases were batched per worker. The routing key was finalized after responses became available. These public examples may be familiar to the model. Treat this as a smoke test. The sign statistic is descriptive only. No general improvement or training result follows. See the [earlier routing pilot](../route-trace/README.md) and [dossier runs](../research-dossier/README.md) for separate experiments.

## Recheck and extend

~~~sh
python3 evals/operator/score.py
python3 evals/operator/check_charts.py
python3 evals/operator/run_local.py new-run --model EXACT_SERVER_ID
python3 evals/operator/run_local.py larger-run --model EXACT_SERVER_ID --gsm /path/to/test.jsonl --limit 500
~~~

The first two commands work offline without model access. The latter two need a preexisting [local runtime](../local-model-runner.md). They randomize fresh paired requests, disable HTTP redirects and proxies, enforce the echoed model ID, log normalized responses and timing, and stop after three consecutive transport or response errors. Only supply a trusted local server. Timeouts are per request. A 500-item run plus routes makes 1,048 calls. Start small. This measures constrained answers without tool use. The runner was tested with a local stub here. No Bonsai server was found in this environment.

Math prompts and keys are from [GSM8K test](https://github.com/openai/grade-school-math/blob/master/grade_school_math/data/test.jsonl), rows 1–24, blob e4c2ff4942b9a78bd74f04141224c11e28d12dc9, [MIT notice](LICENSE.gsm8k). Routes were authored for AgentTools. Use unseen tasks for any claim of improvement. For human or agent replays provide only prompts and input, keep keys outside worker access, reset context per case, randomize arms, pin model and tools, predeclare score, cost and blocking rules, then use score.py with --keys, --baseline and --kit. Check missing results and regressions separately. Blind reviewers to the arm for subjective quality and calibrate against labeled examples using the [judge protocol](../local-judge.md).

## Execution evidence

[Chart](traces/chart.jsonl), [PDF](traces/brief.jsonl), [video](traces/video.jsonl), [rules](traces/bowling.jsonl) and [storage refusal](traces/limited.jsonl) are actual separate driver runs. Follow [the commands](../../examples/operator.md). Route selection in this driver is explicit. These events verify execution of the recorded scripts and distinguish a blocked step from a passing one. They cannot prove a model understood a guide. Keep private tool logs out of shared receipts.
