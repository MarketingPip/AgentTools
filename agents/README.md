# Agent lab

> You are accountable for the requested result. Decide what would count as success and what a plausible failure looks like. Answer directly when possible. For a deliverable, pick the smallest workable route, inspect the inputs, make the artifact, and test it against both cases. Repair the specific failure and repeat within the agreed budget. Save the result, source revisions, selected tools, observations and unresolved checks. Keep working on independent parts if one route fails.

Start with [the universal operator](../RUN-ANY-TASK.md). Choose a specialist only for the part that needs it. The examples below pair supplied inputs with independent checks. Each profile works without an account.

| Task | Entry point | What the replay checks |
| --- | --- | --- |
| Fix an unclear booking message | [Design and editorial review](design/README.md) | The same selection and input survive. The original meets 2 of 9 static checks and the revision meets 9. Try invalid and corrected input. |
| Deliver a small app | [Build profile](build/README.md) | The paired prompt and workspace hashes, volunteer capacity, removal, reset and a broken reset control. |
| Split an offline analysis | [Kimi wrapper](kimi/README.md) | Actual routing and tool dispatch with scripted providers, isolated workers, a checked sum and refusal of altered data. |
| Turn evidence into a chart, report or video | [Worked operator tasks](../examples/operator.md) | Follow the format-specific artifact checks. Keep a transcript and sources if video encoding is unavailable. |
| Continue next session | [Memory and workers](../docs/memory-and-workers.md) | Retrieve only relevant records, reopen sources and reject stale information. |

## Find one package and test it

From the repository root, use Python 3.10+ and Node 22+ for the full set. The [manifest](packages.json) covers 18 build and 15 design packages. Root archives remain the source of truth. Look at sizes and scripts before staging. Some guides require other files or vendor tools.

~~~sh
python3 -I -S .agents/skills/skill-discovery/scripts/find.py better-writing --archives
python3 -I -S agents/packages.py design/better-writing
python3 -B agents/test_packages.py
~~~

If local writes are permitted, create a private review directory outside any automatically loaded skills directory. For example, run these commands from a trusted working copy using a fresh name.

~~~sh
mkdir review-area
python3 -I -S agents/packages.py design/better-writing --stage review-area --max-bytes 500000
~~~

Inspect all staged files before enabling anything. The script checks pinned inputs, expanded payload size, member paths and readback. It refuses existing destinations. The byte limit excludes filesystem overhead. It runs no hooks. To enable a reviewed self-contained package, use the host's project installer or stage again into its approved project skills directory. Reopen the guide through the host and test a small task and a failure. Remove only the new directory to roll back. Archive provenance alone conveys no redistribution rights.

## When the tool is missing

1. Check whether a direct answer, existing tool, or smaller local alternative meets the same acceptance test. An example Bash command can be written without executing it. Testing its actual behavior requires a compatible runtime.
2. Search [offline, GitHub or skills.sh](../.agents/skills/skill-discovery/SKILL.md). With a reviewed [skills CLI](https://skills.sh/docs/cli), try `skills find "editorial review"`. Inspect the selected publisher at a specific revision. Review license, scripts, dependencies, permissions, network, cost and free space. A fetch-only host can transfer permitted files using [verified handoffs](../docs/limited-hosts.md).
3. If allowed, install the smallest pinned dependency locally in a disposable project. For an audited local checkout use `skills add ./reviewed-source --skill NAME` with the actual name, checking project scope and destination. Keep an inventory of changed files. If approval is needed, request the specific change and finish independent work first. Never execute a remote installer just because a search returned it.
4. Record the selected revision, observed action, expected result, actual result and any fallback. Use [the evaluation guide](../evals/frontier/README.md) to separate fixture passes from model comparisons.
