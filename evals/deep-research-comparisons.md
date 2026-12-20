# Deep-research comparisons: references, not AgentTools scores

The [official DRB-II GPT-5.5 leaderboard data](https://huggingface.co/spaces/muset-ai/DeepResearch-Bench-Leaderboard/blob/main/data_drb2/leaderboard.csv) lists the following. It uses the 130 scored tasks remaining after two exclusions, but systems have different valid-task counts. Do not compare this table directly with the original Gemini-judge scores.

| System | Total | Info recall | Analysis | Presentation | Valid tasks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gemini 3 Pro Deep Research | 41.52 | 36.72 | 43.95 | 84.86 | 127 |
| GPT-o3 Deep Research | 43.12 | 38.18 | 46.33 | 83.58 | 129 |
| Beane | 60.52 | 56.66 | 66.34 | 87.81 | 130 |

Beane's author [reported the Oct. 28 first-place snapshot and describes source reading, programmatic quote checks, and critique](https://jatinhans.com/lab/researcher/). The newer official table has five systems ahead of it. The point differences versus the two managed products, 19.00 and 17.40, are descriptive; no published ablation here identifies the contribution of quote verification. Checking whether a quotation exists is not checking that a quote supports the whole claim or that the source is independent and credible.

[ReportBench's authors](https://github.com/ByteDance-BandAI/ReportBench) report reference precision of 0.145 for Gemini Deep Research and 0.385 for OpenAI Deep Research on their academic surveys. That is overlap with an expert bibliography, **not** a rate of true claims. [Google's launch results](https://blog.google/innovation-and-ai/technology/developers-tools/deep-research-agent-gemini-api/) reported 46.4% HLE and 66.1% DeepSearchQA for Gemini Deep Research. Those are different benchmarks, not a like-for-like measure of this markdown workflow or a causal test of persistence.

**AgentTools has no DRB-II score or rank.** Its [dossier regression suite](research-dossier/README.md) improved from 10/12 to 12/12 on reused development cases, not held-out performance. The [local frozen-model tool pilot](frozen-tool-pilot/README.md) has an actual null result in a much narrower task. A DRB-II comparison requires a real research runner, comparable tool budgets, the official [evaluation configuration](https://github.com/imlrz/DeepResearch-Bench-II), and the same judge. Use independent held-out controls before generalizing any workflow score.
