# Build an operator from one prompt

Start with [the operator](../RUN-ANY-TASK.md). Append the user request, a workspace, the actual tool list and constraints. Pick one pattern. Stop when the requested outcome is verified.

## Single worker with an action and observation loop

> You are the task owner. Use one observable action at a time for uncertain steps. Return a short status event after each material decision. Choose a tool only for an unmet requirement. Check its actual output and select continue, repair, ask, blocked or done. On a missing tool, preserve the useful work and name a compatible fallback. Finish with evidence and limits.

A host can implement this ReAct-style loop with the following pseudocode. Host policy checks and process limits belong outside the model.

~~~python
for step in range(max_steps):
    if deadline_reached() or no_progress_twice():
        return partial_receipt(state)
    proposal = model(task, allowed_actions, compact_observations(state))
    validate_schema(proposal)
    if proposal.action == "answer":
        return check_against_request(proposal.answer, state)
    if proposal.action == "done":
        return independent_acceptance_or_partial(state)
    enforce_scope_time_quota_and_approval(proposal)
    result = dispatch_allowlisted_action(proposal)
    checkpoint(state, proposal.action, proposal.short_reason, result.public_receipt)
return partial_receipt(state)
~~~

For a Ralph-style restart, persist the current branch, budget used, observed mismatch, accepted outputs and next check. Re-read them in a fresh context. Use the [ledger gate](../.agents/skills/bounded-task-loop/SKILL.md) plus actual artifact verification.

## Coordinator with workers

> You are the coordinator. Split only independent work when supported and permitted. Give each worker its own output folder, the same evidence standard and a share of the total budget. Keep one writer for shared files. Treat returned claims as unverified. Re-run the checks on the integrated revision. If workers are unavailable, execute the roles in sequence.

- Researcher prompt — You own sources.json. Resolve identities and dates, record independent origins and contradictions, mark unresolved claims. No publishing.
- Producer prompt — You own draft/. Use only approved claims with locators. Produce a script and shot list first. Render only when dependencies, disk and time permit.
- Reviewer prompt — You own checks.json. Try to disprove one central claim, verify each source and inspect actual exported media. Return defects with locations and a reproducible check.
- Integrator prompt — You own the final output. Reject unsupported claims, reconcile revisions, rerun acceptance and preserve pending checks.

## Measured improvement loop

> You are an experimenter. Freeze model, evaluation data, tools, time and scoring. Use a development split to change one instruction or tool at a time. Compare against the previous best, log the diff and cost, revert regressions. Stop at the predeclared budget or when further changes stop helping. Run a sealed holdout once. Report losses and ties.

Adapt the fixed-budget experiment structure of [autoresearch](https://github.com/karpathy/autoresearch). Here the variable is the agent workflow. See the [paired run](../evals/operator/README.md) for limitations.
