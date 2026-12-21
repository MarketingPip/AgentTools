# Public reference artifacts and evaluation resources

## Astra catalog: observed metadata, not an independent model benchmark

Pinned [catalog commit](https://github.com/flowith-ai/awesome-gpt-6.3-astra/tree/1dd424d66cb6e52defe51ad000e5717389ca0492). Raw data SHA pins are in the local [auditor](../../evals/artifact-reference/audit_catalog.py). At that commit, the data census produced 2,896 unique cases and posts, 1,761 case-folded authors, 273 early-access cases and 46 resources. 364 cases list at least one actionable starter. The repository's headline count of 2,908 is not the count in these exact data bytes. Counts can change on refresh. Share fields overlap: 25 code, 106 demo, 224 short prompt, 25 recipe. Only two entries contain both a code label and a nonempty prompt. One links to a concrete project; the other links to eight third-party CAD/render tools as code. A code label is not an output receipt.

- [Cloud Lab](https://github.com/lovisdotio/cloud-lab/tree/ca81df11147cdfc32b9a65cac83fc8c7dc6e5ba3), Lovis Odin, [original post](https://x.com/OdinLovis/status/2131825651758125216): MIT project license verified. Real-time WebGL cloud renderer with seeded forms, selectable lighting and time-dependent movement. Candidate for reproducibility study, not yet run or matched to the original prompt/version.
- [Code-rendered styles](https://github.com/petergpt/cpp-3d-styles/tree/21d98c164488e72c8a36d21b4824247d39ea9118), Peter Gostev: catalog reports a style library of 630 examples. Use visual direction and render pipeline as references; verify the actual file license and source before reuse.
- [Agent Demos](https://github.com/RezAIT00/agent-demos/tree/5086530156c5d8e117bd75a619e2eba9d513232d): shared prompts with saved model outputs are stronger than showcase engagement, but the collection does not by itself establish equivalent environments, cost or permission to redistribute the media. The catalog identifies no declared license. Link, do not vendor.
- [Catalog search skill](https://github.com/flowith-ai/awesome-gpt-6.3-astra/tree/1dd424d66cb6e52defe51ad000e5717389ca0492/skills/gpt-6-3-astra-cases): adapt fields as a discovery mechanism, not as a source of truth about execution. Keep source attribution and don't copy X media.

## OpenAI public repository census and triage

Observed public API inventory: 283 distinct repos; 138 archived, 33 forks. These counts are repository metadata, not evidence of quality or license of individual files. Source pins in [the registry](astra-openai-pins.json). Reviewed READMEs and usage contracts, no upstream suite executed.

| Reference | Useful reusable pattern | Next integration check |
|---|---|---|
| [Frontier Evals](https://github.com/openai/frontier-evals) | Isolated reproducible suites for paper replication and software deliverables | Pin fixture and test-level graders; evaluate authorized tasks, avoid paid API by default |
| [OpenAI Evals](https://github.com/openai/evals) / [simple-evals](https://github.com/openai/simple-evals) | Standardized paired eval records and independent metric code; simple-evals deprecated as a continuously updated leaderboard | Select licensed documented subset, preserve failed rows, run local adapter |
| [Model Spec Evals](https://github.com/openai/model_spec_evals) | Inspect AI harness + explicit behavior dataset | Separate permission/refusal from task success; source rights and companion dataset |
| [Monitorability Evals](https://github.com/openai/monitorability-evals) | Paired interventions, process and outcome checks | Reuse observable trace/receipt comparisons; not private reasoning traces |
| [Python Agents SDK](https://github.com/openai/openai-agents-python) / [JS SDK](https://github.com/openai/openai-agents-js) | Provider adapters, handoffs, session/run lifecycle, tracing, guardrails and human gates | Test lifecycle/cancellation and permission transport in a sandbox |
| [Guardrails](https://github.com/openai/openai-guardrails-python) | Input/output checks and explicit failed validation | Independent artifact/gateway checks; don't treat model compliance as enforcement |
| [Knowledge Retrieval](https://github.com/openai/openai-knowledge-retrieval) | Config-driven ingestion, retrieval, synthesis, citations and evals | Test exact source passage and date, held-out publisher/author, unsupported answer controls |
| [Plugins](https://github.com/openai/plugins) | Current manifest-based packaging: skills, connectors, hooks, agents, platform adapters | Validate public plugin manifests/source and per-file rights. Legacy [skills](https://github.com/openai/skills) is deprecated; individual license checks still required |
| [Testing Agent Demo](https://github.com/openai/openai-testing-agent-demo) | Browser test workflow with Playwright and test case | Independently reproduce fixture interactions, no real account or sensitive environment |
| [Whisper](https://github.com/openai/whisper) | Speech transcription as verifiable footage aid | Pin model and compare timecoded real audio with actual words; not synthetic voice parity |
| [Harmony](https://github.com/openai/harmony) | Correct model-family-specific message/tool protocol for gpt-oss | Use the official formatter where applicable; other models require their own format |
| [Cookbook](https://github.com/openai/openai-cookbook) | Public examples of structured tools, retrieval and multimodal processing | Launch only exact validated dependencies and test artifacts; no assumed API key |
| [MLE-bench](https://github.com/openai/mle-bench) | Real ML-engineering tasks with grading logic | Use scoped licensed tasks/resources, no leaderboard claims; submissions currently paused per README |

OpenAI repository discovery is not permission to extract hidden instructions or proprietary runtime material. Distill published methods and use exact upstream licenses.
