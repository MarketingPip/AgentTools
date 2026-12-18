# Bounded completion loop

1. Define the deliverable, allowed operations, acceptance checks, and stop conditions.
2. Inspect inputs and environment. Identify the expected interfaces and run a small baseline check where possible.
3. Execute one scoped change or independent work unit. Never repeat a step with identical inputs and no new evidence.
4. Verify via the real entry point and a representative fixture. Record expected/observed outputs, tool versions, and reproducible commands. Use a negative control when claiming detection or gating.
5. Correct the smallest evidenced failure. Run focused tests, then the relevant regression gate. Default budget: three repair iterations after the baseline. Override explicitly when broader work is justified.
6. Stop when acceptance checks pass, authority is missing, the budget is exhausted, or a blocker cannot be resolved within scope. Save reproducible progress; do not mask failed gates by changing checks.

For parallel work, assign one artifact and path owner to each worker. Include inputs, out-of-scope actions, evidence criteria, and stop conditions. The coordinator integrates once and reruns shared checks before reporting. An independently verified output is stronger than a worker's bill of health.

## Evidence receipt

- Deliverable and exact tag, commit, or artifact hash:
- Environment and dependency versions:
- Verification command and status (pass/fail/unavailable/not run):
- Evidence location and scope:
- Known limitations or remaining action:

## Reuse before rewriting
Write down which capability is missing. Review upstream documentation, platform support, terms, release activity, and known failure modes. Compare an existing tool, a small adapter, and only then a custom implementation. Benchmark the user's real path with the same input and settings. Profile separately: environment/boot, I/O/network, and application CPU. Optimize the largest measured component and prove the same acceptance checks on the new path. A different language is not a success criterion.

Use a [worker brief](../templates/worker-brief.md) for Codex or another coding agent. An example: one worker owns the browser fixture, one researches supported device runners, and the coordinator alone writes or advances the shared Git branch. The workers return evidence, not just a completion label.
