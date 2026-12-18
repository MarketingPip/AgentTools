# Use existing eval infrastructure

**Recommendation: adopt [UK AISI Inspect](https://inspect.aisi.org.uk/) for the full agent benchmark and keep AgentTools' small task-specific verifiers.** Inspect already supplies datasets, custom tools, sandboxed tasks, repeat/eval sets and its [log viewer](https://inspect.aisi.org.uk/log-viewer.html). Don't build a competing runner or trace UI. A Codex runner can also emit execution events with `codex exec --json`; redact and attach them as an external trace rather than treating its user-facing summary as tool telemetry. Existing local examples are proof fixtures; this integration has not yet been installed or benchmarked here.

| What to test | Existing source/runner | What it proves |
| --- | --- | --- |
| Explicit instructions: formats, lengths and constraints | [Google IFEval](https://github.com/google-research/google-research/tree/master/instruction_following_eval), [Ai2 IFBench](https://github.com/allenai/IFBench) with their own verifiers | Compliance with labeled constraints, not successful browsing or file delivery |
| Choosing tools and arguments | [Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) | Function selection and structure; don't count a JSON suggestion as executed behavior |
| Agent interaction with websites | [BrowserGym](https://github.com/ServiceNow/BrowserGym) with approved local benchmark sites, or [Playwright](https://playwright.dev/docs/trace-viewer) for the existing synthetic fixtures | Real browser action and state under controlled inputs; no production account or deployment key needed |
| AgentTools' real tasks | [Dossier](research-dossier/README.md), [two-turn archive](archive-resume/README.md), [extract and chart](../tools/extract-to-chart/README.md) | Artifact backing, source semantics, safe recovery and checked completion |

## Add an Inspect evaluation without changing the production agent

1. Pin model, provider, dataset revision, tool permissions, environment, attempt/context budget, seeds and agreed acceptance checks. Split fixtures before prompt tuning. Start with a small stratified public subset; do not train the kit on the held-out task outputs. Check licenses before redistributing datasets.
2. Use Inspect tasks, tools, sandbox and existing scorer patterns. Add a read-only project skill catalog for the kit arm; the control must have identical tools and data affordances. Instrument a skill-read wrapper to distinguish a folder listed, a package opened, and a workflow executed. Record Git commit/config and hash real artifacts. Freeze the grader independently, include wrong-answer and wrong-tool controls, and run baseline vs kit on the same repeated tasks.
3. In the viewer inspect timestamp, chosen skill/version, action and redacted arguments, tool lifecycle/exit, short decision summary, and artifact verifier results. Don't harvest private chain-of-thought, credentials or irrelevant personal data; audit observable behavior. Route logs and artifact logs answer different questions.
4. Report task pass rate and per-family misses, false completion, unnecessary calls, latency and token/cost overhead. Keep the pairing, report dropped/blocked runs, and require improvement on unseen tasks without worsening authorization or direct-answer behavior before adopting a global prompt change.

Arena is useful for external model comparisons and sanitized prompts. The [Arena service notice](https://arena.ai/) says conversations may be shared with providers or publicly disclosed. This private repo and its deploy keys aren't needed to evaluate sanitized cases; keep them out of Arena.
