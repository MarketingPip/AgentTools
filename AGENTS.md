# Repository conventions

- State the intended result, what is in scope, and the acceptance check before editing. Read the relevant documentation and preserve unrelated work.
- Use small, reversible changes. Do not silently change security settings, skip required gates, publish, or make purchases. Confirm scope before acting on a new external destination or sensitive data.
- Use an approved project checkout, test fixture, or privately assigned environment. Prefer synthetic inputs and the narrowest permissions needed. Keep secrets, raw private logs, hosted platform instructions, and customer data out of commits.
- Prove results through the entry point the user will use. Keep commands, versions, and artifact locations with evidence. Label unavailable, skipped, failed, and verified checks explicitly.
- End reports with shipped artifacts, checks that actually ran, and remaining blockers. Do not treat installed dependencies, opened tickets, or pending uploads as completed work.

## Session start

Check whether success depends on a changing fact or API. Skip lookup for stable tasks. Respect explicit versions and existing locks unless an upgrade is in scope. For new unpinned Three.js work, before coding [check npm](https://registry.npmjs.org/three/latest) and [read the official guide](https://threejs.org/docs/llms.txt). Pin core and addons together, report the actual version and test the result. Offline, label cached evidence and leave current status unverified. See [worked checks](evals/freshness/README.md).

## Research evidence

- For a dossier, use the [native research skill](.agents/skills/source-research-workflow/SKILL.md). Record the records examined, claim-specific locators, event versus publication dates and independent provenance before reporting.
- Never count a mirror as another witness, treat an invitation as attendance, or close a disputed claim just because an agent produced a report. Preserve the query log and unresolved checks in the existing task record. Run the [dossier eval](evals/research-dossier/README.md) when changing the skill's grading assumptions.

## Routing and ownership
- Start with [the task operator prompt](RUN-ANY-TASK.md). Skip tools for direct answers; for execution [check capabilities, quota and authority](workflows/capability-routing.md) before selecting a route.
- For cross-domain work, start from [START-HERE.md](START-HERE.md). Pick the destination and the check before assigning any work.
- Open [the discoverable skills](.agents/README.md) or the [reference catalog](skills/README.md). Read the selected SKILL.md and only the references needed for the task. Repository skills are operating guides, not authorization to run external actions.
- Check existing tools and benchmark the actual bottleneck before proposing a rewrite. Use the [task loop](workflows/task-execution.md) for nontrivial work. Give parallel workers independent paths and one coordinator.
- For multistep or interruptible work, [checkpoint, resume, and close](workflows/resume-and-close.md) in the existing project tracker. Keep it current on every working turn with the [continuation prompt](prompts/continue-task.md). Never rely on chat alone for pending commitments.
- Keep project-specific code with its owner listed in the [project index](docs/project-index.md). Compare changes against the branch you actually reviewed, avoid force-pushes, and never treat a previous green run as a new verification.
- Before reporting, run `python3 scripts/verify-repo.py` plus the workflow-specific tests and fill a [handoff receipt](templates/task-handoff.md).

## Repository map

- Start with [README.md](README.md) for the overview and [START-HERE.md](START-HERE.md) to route work by outcome.
- Reusable skills live in `.agents/skills/<name>/`; [.agents/README.md](.agents/README.md) is their canonical index. `skills/` is reference material, not a second installation root.
- Procedures and project-independent guidance live in `workflows/`, `guides/`, and `docs/`. Check [docs/project-index.md](docs/project-index.md) before placing project-specific material here.
- Standalone project tools live under `tools/`; skill-specific scripts and fixtures stay with their package. Evaluations and their evidence live under `evals/`.
- Agent instruction-file support varies by host. [GitHub Copilot's repository-instructions docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) describe `AGENTS.md` files and nearest-file precedence, as well as Copilot-specific repository and path-scoped files. Verify the target agent's docs before relying on a filename.
- Treat folder names as navigation hints, not proof that a tool works. The [AGENTS.md format](https://agents.md) offers a predictable place for agent guidance; neither it nor host-specific loading rules prove that a particular tree improves task performance. Prefer the existing entry point and acceptance check; don't move or duplicate files just to make the tree look conventional.
