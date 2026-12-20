# AgentTools

A portable kit for coding and non-coding agents: pick a workable route, verify the result, and leave a handoff someone else can use. The starter prompt needs no install, API key, or particular agent.

## Start in 60 seconds

1. Open [Run any task](RUN-ANY-TASK.md) and paste it into your agent with the task, allowed actions, and what counts as done. With no browsing, paste from a local copy.
2. If the task needs a skill, choose one from the [package index](.agents/README.md). Use the host's discovery mechanism or read the complete package from the checkout.
3. Run the smallest acceptance check that can fail. Put the observed result and anything unverified in the [handoff template](templates/task-handoff.md).

[Setup and verification](SETUP.md) · [Packaging contract](docs/skill-packaging.md) · [Worked tasks](examples/operator.md) · [Offline bundle](examples/outputs/discovery-kit.zip)

## What the tests show

| Check | Measured result |
| --- | --- |
| [Skill discovery](evals/discovery/README.md) | Top-five hits rose from **8/80 to 51/80** on held-out skill paths. Publishers overlap between splits; this measures retrieval, not task success. |
| [Paired operator smoke test](evals/operator/README.md) | Both arms got **24/24** routing and **24/24** arithmetic; both generated a passing chart. **No accuracy lift** in this test. |
| [Archive recovery](evals/archive-resume/README.md) | Both arms preserved the previous release through a corrupt update; only the kit arm refreshed the canonical handoff in that run. |

To try offline search from the checkout:

~~~sh
python3 -I -S .agents/skills/skill-discovery/scripts/find.py "ticket triage" --limit 3
~~~

The index covers 1,169 public skill paths across 13 repositories. Inspect a match before using it. The [six-package bundle](examples/outputs/discovery-kit.zip) contains the index and examples, not the upstream packages it points to. See [evaluation limits](evals/README.md) before comparing runs.

[Public data → verified chart](examples/public-data-chart/README.md) · [Connector and capability playbook](docs/connector-research.md) · [Universal evaluation plan](evals/universal-plan.md)

## Explore the kit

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

[MIT license for owned material](LICENSE) · [Third-party notices and release scope](THIRD-PARTY-NOTICES.md)
