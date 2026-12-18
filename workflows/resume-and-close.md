# Resume and close work without relying on chat memory

Use **one durable task record**. Reuse the team's existing ticket, checked-in spec/task list, or project record. If none exists, start from the [checkpoint template](../templates/task-checkpoint.md) in a permitted workspace or handoff. A chat-only agent returns the filled checkpoint as copyable text and labels it unsaved. No new database, global install, or duplicate tracker is required.

## Start, checkpoint, resume

1. Give every requested deliverable an ID, acceptance check and destination. Include deferred promises and dependencies; preserve the user's latest constraints, especially “don't start until X.” Use separate tasks when work has different permissions or release gates.
2. Use the existing conventions:
   - **Git:** commits track approved artifacts, not private memory. Record repo, branch, exact commit and clean/dirty state. If you cannot commit, identify the exact draft/patch location and state what isn't durable or synced. Match `git status --short` and `git rev-parse HEAD` against the checkpoint on resume. Don't stash, reset, overwrite, or push someone else's work to restore your last state.
   - **[GitHub Spec Kit](https://github.com/github/spec-kit):** if already in use, put acceptance criteria and task state in its existing spec, plan and tasks rather than inventing a competing checklist. Link checks and artifacts from the issue/PR.
   - **[Beads](https://github.com/steveyegge/beads):** if the project already uses it, reuse its issue/dependency records. Don't start a second tracker just for this kit. Offline or no Git? Use a local checkpoint and hash/version when possible; label it not synced.
3. During every work turn, choose an unblocked item, mark it in progress, act, run its check, then update the same item before moving on or yielding. Never start the next turn from a stale chat summary if the checkpoint can be read. Use the [self-continuation prompt](../prompts/continue-task.md) in your existing runner. Update the record after a verified milestone or changed blocker, before delegation or pausing, and before a long operation that could be interrupted. Store only the facts needed to continue: exact artifact/version, what changed, acceptance evidence and remaining step. Keep secrets, survivor/customer data, raw prompts and unrelated files out of shared records.
4. On a fresh context, read the task record and current source of truth; compare revisions, paths, capabilities and user constraints. A prior PASS applies only to the version and environment it covered. Verify only what changed or remains open. No blind retries, unwarranted permissions, or quiet reversal of a prior hold.
5. If some work must resume later, record the trigger and owner. Create an authorized wake/notification only if the system supports it, verify that it exists, and save its reference. A checklist entry alone does not run in the background.

## Finish checklist

- [ ] Every requested deliverable and promise has an outcome: verified, failed, blocked, deliberately deferred, or superseded with a reason.
- [ ] Acceptance checks ran on the **actual** deliverable; failure and unrun checks are visible. Use the project's existing test runner or CI as the gate where possible. A model's checklist can track evidence but cannot overrule a failed or missing gate. For software: test the user's entry point. For writing/video: reopen or decode the exported file. For research: verify the source and the conclusion it supports. For an external action: obtain the service receipt.
- [ ] Review changed files, preserve unrelated work, and verify the destination contains the intended revision if delivery/push was authorized. A local commit is not a remote push; a push is not a deployment. A draft isn't the final output.
- [ ] Send the artifact/location first, exact proof next, then any remaining dependency. Update the task record. Don't close a task whose acceptance gate remains unrun.

For ordinary execution, see the [bounded loop](task-execution.md). For a concise user handoff, use the [receipt](../templates/task-handoff.md).
