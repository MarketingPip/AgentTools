---
name: reasoning-checks
description: Improve a decision or nontrivial task using explicit assumptions, a short evidence check, tool choice, and a bounded retry. Use when ambiguity, conflicting evidence, or a costly error matters; skip for simple direct answers.
---

1. State the outcome and material constraints. Classify whether this is a direct answer, a lookup, a calculation, or work that requires an artifact or outside action.
2. For simple tasks, answer directly. For uncertain facts use an authoritative source; for error-prone calculations use a calculator; for code or state changes use a real acceptance check. Retrieve the smallest useful prior facts and scope the tool before running it.
3. Separate assumptions from observed results. Look for a plausible alternative or a negative case that could disprove the preferred answer. Use one or two attempts guided by new evidence, not repeated ungrounded reflection.
4. Report the answer or artifact, concise rationale, assumptions that change the outcome, and verification. Avoid private thought traces. Show calculations or replicable evidence when useful. Stop at an approval boundary, a genuine blocker, or an exhausted budget.

For evidence see the [frozen-weight workflow research](https://github.com/MarketingPip/AgentTools/blob/main/docs/frozen-weight-agents.md).

For hard choices use [decision-lab](../decision-lab/SKILL.md). For missing capabilities use [skill discovery](../skill-discovery/SKILL.md).
