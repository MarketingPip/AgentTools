---
name: task-delivery
description: Use when producing or integrating an artifact that must ship with runnable acceptance checks, clear evidence, and a truthful completion report.
---

Read the requested scope and the owning repository's instructions. Define one observable acceptance test per essential behavior. Choose a bounded repair budget, and do not treat success on a surrogate environment as proof of production or device parity.

Use the repository's [completion loop](../../workflows/task-execution.md) for routing, iteration, and stop conditions. Prefer synthetic fixtures. Capture test commands, version identifiers, actual results, and evidence locations. Check the deliverable at its final destination when possible. Report blocked or unrun checks separately, and state the smallest action that would unblock them.
