# AgentTools

A portable kit for coding and non-coding agents: pick a workable route, verify the result, and leave a handoff someone else can use. The starter prompt needs no install, API key, or particular agent.
Give an agent a task, the [operator prompt](RUN-ANY-TASK.md) and the tools it can actually use. Start with a direct answer when that solves the request.

| I want to… | Try this |
| --- | --- |
| Run a builder, design review or swarm | [Agent lab and 33 archive packages](agents/README.md) · [Memory and workers](docs/memory-and-workers.md) |
| Check a changing API before building | [Paired agent experiment and research](evals/freshness/README.md) · [Three.js bowling](examples/bowling/README.md) |
| Work with a disconnected VM and a host fetch tool | [Transfer a verified input](docs/limited-hosts.md) |
| Bring skills to a smaller runner | [Eleven-package offline ZIP](examples/outputs/operator-kit.zip) and [native capability map](.agents/skills/native-capability-map/SKILL.md) |
| Check why a decision changed | [Fifteen evidence reviews](.agents/skills/evidence-review/assets/cases.md) |
| Compare policies or models | [Evaluation results, misses and limits](evals/frontier/README.md) |
| Review a model's output with a bounded job | [Simulate a reviewer that gets the answer wrong](.agents/skills/bounded-reviewer/SKILL.md) |

[Run a task](RUN-ANY-TASK.md) · [Find a skill](.agents/skills/skill-discovery/SKILL.md) · [20 worked decisions](.agents/skills/decision-lab/assets/methods.md) · [Discovery evaluation](evals/discovery/README.md) · [Offline bundle](examples/outputs/discovery-kit.zip)

## Start in 60 seconds

1. Open [Run any task](RUN-ANY-TASK.md) and paste it into your agent with the task, allowed actions, and what counts as done. With no browsing, paste from a local copy.
2. If the task needs a skill, choose one from the [package index](.agents/README.md). Use the host's discovery mechanism or read the complete package from the checkout.
3. Run the smallest acceptance check that can fail. Put the observed result and anything unverified in the [handoff template](templates/task-handoff.md).

[Setup and verification](SETUP.md) · [Packaging contract](docs/skill-packaging.md) · [Portability inventory](docs/skill-portability.md) · [Worked tasks](examples/operator.md) · [Offline bundle](examples/outputs/discovery-kit.zip)

## What the tests show

| Check | Measured result |
| --- | --- |
| [Skill discovery](evals/discovery/README.md) | Top-five hits rose from **8/80 to 51/80** on held-out skill paths. Publishers overlap between splits; this measures retrieval, not task success. |
| [Native Codex project discovery](docs/native-discovery/native-discovery.md) | **30/30 canonical skills** enabled, zero legacy repo entries and zero errors, on an exact public package fixture. Metadata discovery only, not full-checkout execution, installation, or model lift. |
| [Local intent suggestion baseline](evals/discovery/intent-small8/README.md) | **8/15** TEST primary-eligible requests had an applicable primary skill first; **9/15** within five. Baseline only, independently graded applicability, not task completion or model lift. |
| [Paired operator smoke test](evals/operator/README.md) | Both arms got **24/24** routing and **24/24** arithmetic; both generated a passing chart. **No accuracy lift** in this test. |
| [Archive recovery](evals/archive-resume/README.md) | Both arms preserved the previous release through a corrupt update; only the kit arm refreshed the canonical handoff in that run. |
| [SmolLM2 native DEV smoke](evals/native-dev-smoke/README.md) | **4/4 native protocol fixtures** passed; the action-selection fixture failed semantically. No paired baseline, held-out accuracy or model lift measured. |
| [SmolLM2 paired public DEV](evals/paired_public_dev/README.md) | **Opaque labels 0/4; semantic labels 0/4.** Both arms failed every task; paired delta zero, exact McNemar p=1. No model lift measured. |

To try offline search from the checkout:

~~~sh
python3 -I -S .agents/skills/skill-discovery/scripts/find.py "ticket triage" --limit 3
~~~

The index covers 1,169 public skill paths across 13 repositories. Inspect a match before using it. The [six-package bundle](examples/outputs/discovery-kit.zip) contains the index and examples, not the upstream packages it points to. See [evaluation limits](evals/README.md) before comparing runs.
See [how the result changed a support decision](examples/discovery.md).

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

[MIT license for owned material](LICENSE) · [Third-party notices and release scope](THIRD-PARTY-NOTICES.md) · [Historical release-review inventory (HOLD)](docs/release-review/README.md)
