---
name: capability-inventory
description: Inspect an agent host's available executables, local project skills, and supported integrations without leaking private configuration. Use before choosing tools, migrating to another runner, or handing a task to a new VM.
---

# Capability inventory

1. Read repository instructions and describe the concrete task. Never assume a plugin, skill or CLI is installed because its documentation exists.
2. Run `python3 scripts/inventory-capabilities.py --json` from the repo root. The script reports executable presence and discoverable project SKILL.md paths without reading secrets or network endpoints.
3. Check the host's **native** discovery interface separately (e.g. Codex skills/list, connected-app listings, or the runner's tool registry). Record capability, scope, verified status, constraints and source. Do not copy managed system-skill files, credentials or private prompts.
4. Map requested actions to the narrowest allowed executable/skill. An advertised capability is not permission to use it.
5. Run a safe fixture for critical tools. Capture command, exit code, artifact and host platform. Mark unavailable/untested independently.
6. Hand off the generated JSON plus the [receipt](../../../templates/task-handoff.md) after checking it contains no identifying paths or runtime secrets.

## Decision rules

Prefer built-in tools over installations, project-scoped skills over global installations, and source links over vendored copies. For external skills inspect maintainer, pinned revision, license, scripts, access and data flow; use [skill lifecycle](../../../workflows/skill-lifecycle.md). Never claim a listed tool has been executed. If the host can't run the inventory script, manually use the [inventory template](../../../templates/capability-inventory.md).
