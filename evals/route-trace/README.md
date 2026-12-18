# Frozen-model routing probe

Using the same cached Colibri Ternary Bonsai 2 4B Q2_0 model on CPU, we ran ten task-routing decisions twice: same wording, labels, temperature 0, token cap, one fresh call per condition. A fixed seed shuffles order. The kit arm adds a compressed routing policy derived from three existing files; it does **not** mount full skills or control a browser. The only executed call here is local inference. The ten authored cases are not a published/held-out benchmark.

- Baseline **4/10**, routing policy **7/10**. The policy corrected browser interaction, still animation and game QA selection. Neither passed hello, arithmetic or the packet-only dossier route. In particular, do not rely on this model to consistently skip tools for trivial requests.
- [Raw events](observed.jsonl) include model route outputs, policy provenance, elapsed time, expected actions and result. No internal reasoning was collected. Passing a label is not proof the agent used a tool, completed the task or improved its frozen weights.
- For a separate real end-to-end run, see [public extract-to-chart](../../tools/extract-to-chart/README.md), including tool records tied to output hashes.

## Re-run on an existing local runtime

Follow the [existing local model setup](../local-model-runner.md). Use a known loopback OpenAI-compatible chat base, keep credentials in the process environment, and choose a fresh path:
~~~sh
python3 evals/route-trace/run.py --base http://127.0.0.1:8080/v1 --model YOUR_LOCAL_MODEL_ID --out route-results.jsonl
~~~
There is no cloud fallback or model/tool installation in this runner. Use the actual model ID and version; keep case/config/model fixed per comparison. Use [the upstream eval plan](../upstream-eval-plan.md) for real task evaluation beyond this slice.
