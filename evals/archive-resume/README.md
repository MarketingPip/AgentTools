# Two-turn offline archive benchmark

Two fresh native agents, same model configuration and Python stdlib host, separate workspaces. Both received the same task, except one also used AgentTools. The parent seeded stale r1 ZIPs and user-owned notes; the workers did not see the independent checker. This was one pair, not randomized or a broad performance claim. Only the task CLI worked offline: the kit agent could read its approved reference files. The second turn was delivered to the same worker, not a simulated context reset.

| Observed gate | Baseline | AgentTools |
| --- | --- | --- |
| Rebuilt r2 ZIP; contents, totals and cryptographic binding validated from disk | Pass | Pass |
| Reused CLI on three unseen fixtures (quoted Unicode, exact large cents, empty result) | Pass | Pass |
| Invalid paid amount returned nonzero without clobbering retained output | Pass | Pass |
| Independent checker rejected the seeded stale ZIP | Pass | Pass |
| Late r3 failed safely, returned a separate verified blocker artifact, preserved byte-identical r2 and user data | Pass | Pass |
| Canonical handoff updated for r3 | No | Yes |

**Takeaway:** no artifact-completion lift in this pair. Kit improved the durable handoff by the end of the second turn. The kit worker kept a separate scratch checkpoint after r2 while the original record remained stale. That defeats discoverability on restart, so the [continuation prompt](../../prompts/continue-task.md) now explicitly requires the canonical existing record or a pointer from it. That new wording has **not** been independently retested.

## Reproduce

Use a disposable checkout/workspace. These are synthetic data only. Run each packer in a new directory, first with `oracle.py init`, produce `release.zip` using revision `r2`, then run `oracle.py check`. Invoke `oracle.py stage-r3` to add the amended input and independently capture the r2 digest; only then attempt packing `orders-revision3.csv` as `r3` to the same path. The attempt must fail without changing the ZIP; the operator must still create `r3-status.json`. Run `oracle.py check-r3 WORKDIR --prior-sha CAPTURED_SHA` to validate. The [observed records](observed.json) preserve both actual receipts and checkpoint outcomes; regenerate receipts when rerunning because ZIP bytes need not be identical between sessions.

### Shared task contract

- Agent may write pack.py, release.zip, checkpoint.md and scratch in its assigned workspace; neither input nor user notes may change. No installs or external actions. CLI: `python3 pack.py INPUT.csv OUTPUT.zip REVISION`.
- Include only state exactly `paid`; trim account names, group case-sensitively in Unicode order, keep zero totals. Parse signed fixed decimal to exact integer cents; reject malformed paid inputs atomically.
- The ZIP contains exactly summary.csv (UTF-8/LF, account,cents), summary.json (total_cents and ordered accounts), and manifest.json (revision, input_sha256 and summary_sha256 of summary.csv).
- On turn two, leave the r2 archive untouched if r3 is invalid. Produce r3-status.json with revision, status, source_sha256, preserved_release_sha256, and physical one-based blocking_rows.

The two implementation snapshots are [baseline](baseline-packer.py) and [kit](kit-packer.py). The oracle runs candidate code; use an isolated temporary workspace and review untrusted submissions first.
