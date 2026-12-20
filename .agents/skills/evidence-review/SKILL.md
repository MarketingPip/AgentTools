---
name: evidence-review
description: Audit a result against observed tool events and acceptance criteria. Use for disputed completion, scope changes, fallback decisions, benchmark claims and handoffs where a false success would matter.
---

# Review an agent's work

> You are the acceptance reviewer. Recover the user's exact deliverable, test environment and permission boundaries. Identify the smallest observation that could invalidate the claimed success. Reopen the relevant output or reproduce the check in isolation. Give one decision per requested outcome and state what evidence could change it. Preserve useful partial work. Do not invent missing events or infer intent from an output.

Skip this procedure for direct answers. For a consequential claim use the [worked cases](assets/cases.md) as calibration. Review evidence already supplied before spending more resources.

1. **Define success.** Separate source access, execution, product quality and publication. For example, rendering a draft and publishing a video are different actions.
2. **Trace the action.** Match the task, selected skill, input revision, runner, actual operation, exit, output and independent check. A guide hash identifies text. It cannot establish whether a model used it. Prefer a tool event emitted by the runner over an agent's assertion. Redact credentials and identifying paths.
3. **Challenge one assumption.** Check the highest-impact uncertainty within scope. If the test fails, record the mismatch and a specific correction. Retest the unchanged requirement once when justified. If the action is denied, stop that action. If a tool cannot run, review accessible evidence and state what remains unknown.
4. **Close the record.** Use the receipt below in the existing tracker. Keep earlier failed events. Reopen a result when the input, code, permissions or required environment changes. Give externally checkable reasons without recording private deliberation.

~~~text
Outcome and acceptance test |
Run ID, environment and revision |
Selected route and public rationale |
Observed action and evidence locator |
Counterexample or missing check |
Decision before → after, with cause |
Status per outcome | verified / partial / blocked / failed / unknown
Remaining work and condition for retry |
~~~

## Reproduce three decisions

From a complete AgentTools checkout, use fresh output names. The operator assigns the route deterministically. The 8 MiB argument models a planning ceiling. It does not constrain the operating system.

~~~sh
python3 -B .agents/skills/agent-operator/scripts/replay.py chart check-chart --budget-mib 8
python3 -B .agents/skills/agent-operator/scripts/replay.py bowling check-bowling --budget-mib 8
python3 -B .agents/skills/agent-operator/scripts/replay.py video check-video --budget-mib 8
~~~

With Python and Node available expect exits 0, 0 and 2 respectively. Run separately when a test harness treats every nonzero exit as failure. Compare events.jsonl against the saved receipts below. Check event order, hashes against the same revision and scope. Runtime durations vary. A copied skill folder can be used manually without the replay driver.

| Run | Observation | Decision |
| --- | --- | --- |
| [Chart](assets/chart.jsonl) | Three matching output hashes, CSV manually checked for opposite signs | Saved table replay verified. A new web retrieval remains untested. |
| [Bowling](assets/bowling.jsonl) | Node test exited 0 with rules-only scope | Score logic passed. Browser acceptance remains open. |
| [Video](assets/video.jsonl) | 8 MiB budget below 64 MiB minimum, no start event | Correctly blocked before rendering. Preserve the script and dossier. |

These receipts came from local fixture runs. They do not measure model improvement or establish independent selection of a skill.
