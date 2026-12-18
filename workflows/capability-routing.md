# Capability playbook

Use only when the request needs an action, a file or live verification. A direct answer doesn't need an environment audit.

1. **Name the exact gate.** “Run in Bash” differs from “show Bash syntax”; a script differs from playable video; source attribution differs from current live research.
2. **Check the proposed environment.** Determine OS/architecture and available interfaces; if output is needed, test a temporary write in the approved workspace, check available space **and** project quota, and leave room for installation/cache, unpacking, intermediates, and final output. Verify runtime with a version and a tiny representative test. Check network only against a destination the task allows; a missing fetch tool is not proof the whole machine is offline. Don't send secrets or repo content in probes. Don't dump environment variables.
3. **Choose the cheapest equivalent route.** Existing native app or connector → supported local adapter or already cached assets → approved portable/hosted alternative → deliver remaining work with an explicit blocker. A browser's viewport isn't a mobile OS; a Python tool isn't shell access unless subprocess is permitted and the executable exists; a WASM VM isn't proof of a particular shell or application. An approved remote route is not a way around a network or policy denial.
4. **Separate capability, authority and quota.** “Can fetch” doesn't mean “may fetch”; host free space doesn't prove sandbox quota; working on the host doesn't prove a guest or remote agent can access it. If network is absent, prefer vendored or user-supplied inputs, not hidden CDN calls. If storage is scarce, favor streaming and small intermediates; reduce deliverable quality only with agreement when it changes the requested outcome.
5. **Close the loop.** Run the smallest representative acceptance test, preserve results, fix a specific issue, then rerun. If blocked, deliver what can be finished and name the exact requirement, observed evidence, and one concrete way forward. Don't ask for admin access if a verified user-level route suffices.

## Bash route on Windows, Linux or chat-only

- For a requested **run**, check existing executables only on the current host: in PowerShell, `Get-Command bash,wsl -ErrorAction SilentlyContinue`; in an available Unix shell, `command -v bash`. Windows may expose a launcher even when its distribution is absent; `wsl --list --quiet` can check installed distributions without installing one. A discovered path is not a passing run.
- Prefer a direct approved Bash process with separate arguments, not interpolated shell input. Verify a known fixture with `bash --version` and `bash -c "printf '%s\n' hello"`; report exit status and stdout. These literals are fixtures, not a way to pass arbitrary user values into a shell string.
- If an approved browser or Node runtime is available, consider a compatible **preexisting** guest containing Bash. [Unkernel upstream](https://github.com/pithings/unkernel) documents runtime checks. The [AgentTools Unkernel lab](../tools/unkernel-lab/README.md) has a Linux shell smoke test; it does **not** establish Bash availability on Windows or in your guest. Check guest architecture, required APIs, storage/RAM, download permission, and executable identity; run the same fixture. No verified Bash tool here? Give the command and expected result, say it wasn't run, and ask only for an approved runner if actual proof is still required.

## Receipt for nontrivial work

| Need | Candidate | Evidence | Authority and budget | Decision |
| --- | --- | --- | --- | --- |
| One exact capability | Native, offline or alternate | Verified / unavailable / denied / unknown, with concrete reason | Files, network, time, quota, or approval | Use, replace, or explain |

Use the [completion loop](task-execution.md) after choosing a route. A failed or unavailable run is a result, not a verified deliverable.
