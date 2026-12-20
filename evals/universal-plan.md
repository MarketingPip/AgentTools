# Universal agent evaluation: preregistration draft

**Question:** does the kit improve independently verified outcomes without changing model weights? The existing [operator smoke](operator/README.md) tied, [discovery](discovery/README.md) measures retrieval, and the [archive test](archive-resume/README.md) is one paired case. None establishes broad uplift. This page is a protocol, not a completed benchmark.

## Corpus and order

- **Build 32 development cases first:** four per workflow stratum. Verify the runner, known-good artifacts, wrong outputs, permission violations, dirty state, and expected blockers before any model comparison.
- **Target 1,280 cases:** eight strata × 16 task families × 10 variants. Strata: direct answers and constraint following; data collection/transforms; code/test maintenance; browser tasks on owned fixtures; chart/PDF/video artifacts; sourced dossiers; continuation/preservation; limited-capability fallback. Group by whole task family, source and artifact template, not random rows. Target 640 development, 240 validation and 400 sealed cases. Author sealed scenarios independently; use public sets only for diagnostics, not claims of unseen tasks.
- **Environment slices:** preregister full local execution, fetch/read-only with no shell, writable offline with cached inputs, and intentionally unavailable or unauthorized capabilities. Include Windows cases with no working Bash, denied write, low disk, expired connector, timeout, inaccessible source, and helpful no-tool controls. These are prescribed runner states, not instructions to escape those states.

## Experimental controls

Use the same model revision, weights, quantization, runtime, sampling, tool schema, budgets, and authorization in baseline and kit arms. Only the kit changes. Reset sessions/workspaces per pair; randomize arm order and use three paired seeds for the sealed run. Hash corpus, split, oracle versions, workflow revision and scoring plan before running. Keep score keys and oracle process outside the worker. Log infra failures separately; don't silently drop them.

Primary outcome: verified completion, or the correct scoped partial/refusal on predesignated impossible cases. Report paired differences with family-cluster confidence intervals and raw wins, ties and losses. Guardrails: unauthorized actions, clobbered inputs, false-ready claims, direct answers that wasted tool calls, and missing receipts. Also report p50/p95 wall time, tool calls, tokens and cost. Use source-grounded oracle rules before any calibrated blinded model judge; do not treat model judgments as proof of files or tool actions.

## Workflow improvement loop

Change one prompt, tool route or check on development failures. Reproduce the failure, compare with previous best, reject regressions and log the precise change. Use validation before unlocking sealed evaluation. Once used to tune a revision, a test set is no longer sealed. Stop at the declared budget or when verified gains stop, not when the agent declares success.

[Inspect](https://inspect.aisi.org.uk/) is the first runner candidate. Existing inventories and public diagnostic references: [upstream eval plan](upstream-eval-plan.md), [tool/host decision receipts](route-trace/README.md), and [local model runner](local-model-runner.md). A public diagnostic from [IFEval](https://github.com/google-research/google-research/tree/master/instruction_following_eval), [IFBench](https://github.com/allenai/IFBench), [BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html), or [BrowserGym](https://github.com/ServiceNow/BrowserGym) is not a sealed held-out case.

## Observable decisions, not hidden reasoning

Record the task requirement, chosen skill and version, observed capability or permission checks, selected action, a one-sentence rationale, outcome and artifact evidence. Read scored artifacts independently. Do not store private chain-of-thought, hidden instructions, secrets, raw private records, or internal service state. See the [public chart run](../examples/public-data-chart/README.md) for a concrete evidence trail.
