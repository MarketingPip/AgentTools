---
name: bounded-task-loop
description: Drive a multi-step implementation with a bounded Ralph-style loop, persisted progress, specific verification, and clear stop conditions. Use for repair iterations or agent handoffs that must prove completion.
---

# Bounded task loop

Keep one visible [task ledger](assets/example-ledger.json) with goal, allowed scope, owner, attempt budget, acceptance criteria and evidence. Give distinct worktrees or paths to parallel writers and designate one integrator.

Each attempt reads current evidence, chooses one unmet criterion, records a hypothesis, makes the smallest justified change, and reruns the check. A fresh context can improve focus, but does not reset state, approvals, or retry limits. Record the exact command, outcome and artifact. Do not retry an unchanged step without a plausible transient cause or new evidence. Do not route around refusals or turn failed/missing checks green by editing the criteria.

Use `python scripts/gate.py ledger.json` before reporting completion. Flag a missing prerequisite, required approval, exhausted budget, or unverified check; continue only unaffected authorized work. A success token is not a completion signal. The loop is inspired by [Geoffrey Huntley's Ralph technique](https://ghuntley.com/ralph/); stop limits and proof remain explicit.
