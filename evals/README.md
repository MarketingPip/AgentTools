# AgentTools evaluation log

[Restricted host guide](../docs/limited-hosts.md) · [Native capability inventory](../.agents/skills/native-capability-map/SKILL.md) · [Evaluation suite](../evals/frontier/README.md)

[Worked tasks](../examples/operator.md) · [Agent and swarm prompts](../prompts/agent-patterns.md) · [Paired evaluations](../evals/operator/README.md)

## What was checked

- **Frozen local route probe:** [4/10 baseline vs 7/10 kit policy](route-trace/README.md) on ten authored prompts. Labels only, no task completion measured. See the [existing-framework and dataset plan](upstream-eval-plan.md) before building more harness infrastructure.

- **Research dossier regression:** [runnable scorer and raw dossiers](research-dossier/README.md). Baseline and first runbook scored 10/12; a targeted revision scored 12/12 in two fresh repeats on the same cases. Not a held-out uplift estimate.

- **Two-turn executable artifact test:** [archive-resume evidence](archive-resume/README.md). Both workers passed the artifact gates and preserved the old release after a corrupt update; only the kit worker refreshed the canonical handoff by the second turn.

- **Restricted-environment scenario check:** [4/4 vs 4/4](restricted-scenarios.md) on minimum behavior. No hardware or app execution; no uplift demonstrated.

- **Paired native-agent pilot:** identical five examples, two fresh agents under the same model configuration, kit access in one condition only. A fixed acceptance rubric reviewed the short answers. Control 5/5; kit 5/5. No improvement was demonstrated on these five relatively easy cases. The kit condition made some differences in process language, not in verified completion. One model invocation per condition is not a performance estimate. [Cases, raw answers and criteria](paired-pilot.json).
- **Kit usability run:** three independent agents covered an official web lookup, simple arithmetic, short rewriting, blocked PDF handoff, split refactor and real browser smoke. The fresh install found two real blockers: omitted optional lockfile metadata and a Playwright version that did not match the tested browser builds. After pinning 1.66.1 and regenerating the lockfile, a clean dependency install and native Chromium/Firefox/WebKit fixture passed 42 checks; all three rejected the wrong-echo fixture. The browser download itself was reused from the pinned installed cache, not freshly downloaded on another host. Short arithmetic and rewrite jobs skipped the kit or runtime tools after requested orientation.
- **Local execution:** [Unkernel tool adapter](../tools/unkernel-lab/agent-adapter/README.md) passed five integration/negative test groups. [Writing-to-PDF](../examples/writing-to-pdf/README.md) produced a verified synthetic A4 file. These are tool-execution proofs, not kit-vs-control uplift measurements.
- **Local LLM as judge:** not run. OpenCode and the cached Colibri/Bonsai model were found on a follow-up pass; the local OpenCode smoke passed. It was not used as an independent judge. See the [OpenCode and local-model runner checklist](local-model-runner.md) for host-aware verification before retrying. Observable behavior was graded against direct criteria, not by model preference.

- **Health recall evidence:** [offline workflow and tests](health-recall-evidence/README.md) use synthetic notices for exact DIN/lot matching, revision precedence, provenance and fail-closed checks. No live product was assessed.
- **Financial data evidence:** [USD/CAD workflow and tests](finance-data-evidence/README.md) exercise exact rounding, currency direction, missing observations and capture provenance. A separate historical Bank of Canada observation was checked. These are domain-tool checks, not agent uplift or investing advice.

- **Paul Rand logo skills:** [paired frozen-model benchmark](paul-rand-logo/README.md), 5 briefs, blind deterministic gate scoring. Round 1 mean M 70.89 baseline (0/5 all-gates) vs 89.05 with skills (3/5); after one revision 74.92 (0/5) vs 89.67 (5/5). Scorer is the suite's own gates, n=5, one model — proves gate-passing robustness, not aesthetic superiority.

## Next evaluation protocol

Freeze the same model/version, task text, tool access, attempt/token budget and artifact checks. Randomize and blind the condition labels for evaluators. Add hard held-out tasks from writing to true PDF, a failed export, conflicting sources, real browser work, unavailable device/authorization and trivial no-kit questions. Run repeated trials in baseline, kit and kit-with-tool-feedback conditions. Report verified completion, false claims of completion, unnecessary action count, latency/cost and regressions. Use automatic assertions where meaningful. A local language model can judge editorial quality once calibrated on known counterexamples; keep deterministic artifact tests authoritative. Avoid claiming broad gains from one small batch.

Recount the paired rubric labels with python3 evals/summarize.py from repo root. Use the [blinded local-judge prompt](local-judge.md) for subjective future pairs after calibrating the reviewer. Prefer a grade from the final artifact or a deterministic check.

[Skill retrieval tests, decision tools and REA comparison](discovery/README.md)
