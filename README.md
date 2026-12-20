# AgentTools

[Run a task](RUN-ANY-TASK.md) · [Find a skill](.agents/skills/skill-discovery/SKILL.md) · [20 worked decisions](.agents/skills/decision-lab/assets/methods.md) · [Discovery evaluation](evals/discovery/README.md) · [Offline bundle](examples/outputs/discovery-kit.zip)

If the job needs a capability the current agent lacks, search by the missing operation. The offline index covers 1,169 public SKILL.md paths in 13 repositories. Inspect a match before use. Already have a proven route? Use it directly.

~~~sh
python3 -I -S .agents/skills/skill-discovery/scripts/find.py "ticket triage" --limit 3
~~~

See [how the result changed a support decision](examples/discovery.md). The bundle contains six packages, their examples and the public path index. Upstream packages and runtime dependencies are separate.

[Worked tasks](examples/operator.md) · [Agent and swarm prompts](prompts/agent-patterns.md) · [Paired evaluations](evals/operator/README.md)

A private toolbox for agents working on MarketingPip projects. It contains reusable procedures, local test tools, and evidence from known runs. Product code stays in its own repository.

## Start here
[Download and setup](SETUP.md) · [Copy-ready role prompts](prompts/README.md) · [Native skills](docs/native-skills.md) · [Evaluation](evals/README.md).
Give any agent the [copy-ready task prompt](RUN-ANY-TASK.md), even offline. Use the [task handbook](START-HERE.md) for domain routes or [capability playbook](workflows/capability-routing.md) when the environment is restricted.

1. Read [AGENTS.md](AGENTS.md) for the repository rules.
2. Pick a [discoverable skill](.agents/README.md) or consult the [reference catalog](skills/README.md).
3. Follow the linked workflow, run the acceptance checks, and record what actually passed with the [handoff template](templates/task-handoff.md).
4. Run `python3 scripts/verify-repo.py` before handing off a repository change.

| Looking for | Go here |
| --- | --- |
| Browser, Android, or Muse host preflight | [Device and browser QA kit](tools/device-qa-kit/README.md) |
| Resume after context loss; verify end-to-end completion | [Checkpoints and closeout](workflows/resume-and-close.md) |
| A task loop with retry and stop rules | [Task execution workflow](workflows/task-execution.md) |
| Tested studio, TDD and browser skills | [Project skill packages](.agents/README.md) |
| Delivery status across projects | [Delivery ledger](docs/delivery-ledger.md) |
| How to select, write, and test skills | [Skill lifecycle](workflows/skill-lifecycle.md) |
| Find skills beyond this repo (skills.sh, official libraries, fallback) | [Skill discovery](docs/find-skills.md) |
| Research or backup evidence | [Verification and evidence](workflows/verification.md) |
| Evidence video renderer and editable examples | [Evidence Cut](tools/evidence-cut/README.md) |
| Browser-WASM and hardware QA options | [Unkernel evaluation](docs/research/unkernel.md) |
| Project-specific reusable work | [Project index](docs/project-index.md) |

Host migration: [native capability adapters](docs/host-skill-adapters.md), `python3 scripts/inventory-capabilities.py --json`, and `python3 scripts/audit-agent-skills.py`.

Keep credentials, private runtime instructions, raw customer material, and vendor images out of Git.
