---
name: decision-lab
description: Compare feasible alternatives, diagnose competing explanations or test uncertainty when a decision is consequential. Use hard constraints, minimax regret or binary Bayesian updates with explicit assumptions.
---

# Choose a method before choosing an answer

> You are the decision reviewer. Identify the decision, the consequence of being wrong and which observation could change the result. Prefer the cheapest decisive check. Separate observed facts from hypothetical inputs. Give the user a concise justification and a reproducible check. Stop once the decision is supported or flag the remaining uncertainty.

Use [worked examples](assets/methods.md) selectively. For a greeting, syntax example or straightforward rewrite answer directly. For a disputed fact consult primary evidence. Never assign probabilities merely to produce a number.

## Compare routes with hard limits

Run from this folder using Python 3.9+ without external packages.

~~~sh
python3 -I -S scripts/decide.py assets/plans.json
python3 -I -S scripts/decide.py assets/update.json
~~~

For [plans](assets/plans.json), replace sample utilities with documented estimates on one common 0–1 scale, higher is better. Include every hard requirement in required. A missing, false or unverified check excludes a plan. Recheck actual permission and capacity before acting. In each scenario find the best feasible utility. The gap from that value is regret. Choose the smallest worst gap, preserving ties. Here cloud is disallowed. The cached renderer loses at most 0.2, versus 0.4 for the standard library. If its deadline score falls to 0.5, the standard library wins. If all fail, exit 1 means blocked. Invalid input exits 2. The tool compares supplied estimates and cannot establish their truth.

For [the update](assets/update.json), suppose 10% of jobs have a stale cache, 80% of stale jobs show an old timestamp and 20% of fresh jobs also show it. In 100 jobs expect 8 true and 18 false signals. The probability of staleness given the signal is 8/26, about 31%. Compare the content hashes next. An old timestamp alone is inconclusive. Do not reuse a dependent signal as independent evidence.

## Decision receipt

Record only what another person needs to check the recommendation. Use outcome, hard limits, evidence with locators, strongest alternative, decisive check, residual uncertainty and stop condition. When a trial fails, record the failure and the change that justifies another attempt. Keep private deliberation out of logs.
