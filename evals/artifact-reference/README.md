# Creative artifact evaluation: staged protocol

This is a **metadata diagnostic**, not an Astra reproduction or model score. The catalog is a reference library; its sample selection is engagement-driven, and author claims do not establish controlled conditions. Use the catalog for inspiration, not as ground truth of model capability. Source records and legal scope are documented in [the register](../../docs/research/astra-openai.md).

Run the census without network or dependencies:
```sh
python audit_catalog.py /approved/pinned/cases.jsonl /approved/pinned/resources.jsonl
python -m unittest -v test_audit.py
```

Census and five unit tests ran on the exact pinned metadata. Neither linked code nor media was downloaded by the auditor. Two code-and-prompt candidates need source/rights/execution adjudication; zero benchmark rows admitted and zero model runs.

## Rebuild tracks vs model evaluation
- Reference: catalog links, creator attribution, observed capabilities, claims and uncertainty.
- Rebuild: original prompt (if lawfully available), original code commit, rights, exact dependencies and environment, output checksum, reproducible command and tests. A rebuild is not a held-out task.
- Fresh task eval: distinct original requirements and assets, split by author/project family and duplicate lineage before any tuning; keep verified reference examples out of held-out prompts. Same model weights, seeds, tool set, time, output budget and sandbox per arm; baseline vs skill kit. For Astra comparison use exact verified model and equal conditions, or label published example as unpaired reference. Don't claim equivalent budgets from social timestamps.
- Excluded: uncertain rights, insufficient prompt/artifact provenance, tool dependency links masquerading as source, unsupported environment; record reason and retain the denominator.
- Run judge independently; visual judgment complements deterministic checks. Store exact observations, produced artifacts, observed tool selections, failure categories, time/cost if known, and artifact hashes. Score task completion separate from quality, safe refusals, latency and tool efficiency. Paired per-task deltas, uncertainty and frozen splits; no threshold adjustment on holdout.

## Proposed original task families and executable acceptance criteria

These are task templates, not finished evaluations. Freeze actual inputs, expected outputs and executable verifiers before a model experiment.
| Family | Original task | Acceptance criteria (independent) |
|---|---|---|
| 3D | Seeded procedural weather diorama | Render at fixed times/camera; nonblank pixels; independent seed reproducibility; explicit fallback if WebGL unavailable |
| Game | Three.js bowling slice | Real pointer/keyboard input, collision and score behavior, restart and difficulty controls; no errors on tested devices |
| UI | Responsive four-panel desktop-style tool | Keyboard navigation, mobile layout, tab state, focus/modal recovery, accessibility and visual regression |
| Animation | Short code-rendered sequence | Exact frame count/duration; all frames decode; motion continuity; no blank frames; easing and stable layout |
| Speech/video | Source-grounded short documentary | Timecoded original speaker clip, verified rights and captions, correct evidence references, full audio/video decode |
| Data visualization | Public table → editable chart | Independently parse source values and assert chart data, scale, labels, exports; reject altered numbers |
| Algorithms | Deterministic geometry routine | Cross-check random seeded cases against independent oracle, degenerate/overflow input, complexity ceiling |
| Agents | Multi-tool bounded workflow | Actual tool choices and permitted effects, staged artifact and independent verifier; reject forged receipts |
| Research | Multi-source claim evidence | Exact identity/date/quote and logical support, citation precision/recall, unknown-source refusal |
| Education | Interactive simulation | Physical constraints and boundary cases against independent calculations; meaningful UI controls |
| Writing | Report with PDF export | Requirement coverage, source citations, editable source and actual PDF page/layout checks |
| Environment constraints | Re-run task with no network/limited shell | Prove executable capabilities and fallback, unchanged authorized objects, honest blocker if impossible |

A score may not be published until real fixture contracts, rights, model settings, independent graders, and all denominator/failure receipts are frozen.
