---
name: review-change
description: Use before recommending or merging a code or documentation change, including another agent's branch.
---

Inspect the real diff and merge base. Identify unintended path changes, dependencies, privilege changes, and compatibility risks. Reproduce the stated problem on a safe fixture, verify the changed behavior through its entry point, run regression tests, and inspect the checks on the exact final commit. Flag defects with file and line or evidence. Use a separate branch for proposed fixes; leave unrelated work alone. If a required check is red, document the blocker instead of weakening the check. Follow the [task loop](../../workflows/task-execution.md).
