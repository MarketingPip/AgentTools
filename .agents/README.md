# Agent-discoverable skills

Open this repository in Codex and invoke a focused skill by name (for example, `$still-to-animation`). This is the canonical package index. Other agents can use their supported discovery mechanism or read the package directly from a full checkout. Check the [packaging contract](../docs/skill-packaging.md) before copying folders out. The older [catalog](../skills/README.md) is reference material, not an installation source.

| Skill | Job |
| --- | --- |
| [connector-routing](skills/connector-routing/SKILL.md) | Choose a verified, permitted connector, documented public read or equivalent fixture. |
| [task-memory](skills/task-memory/SKILL.md) | Recall, correct and expire sourced project facts offline. |
| [native-capability-map](skills/native-capability-map/SKILL.md) | Check the active host and select a portable fallback. |
| [fetch-workbench](skills/fetch-workbench/SKILL.md) | Verify pinned inputs across an approved fetch and storage boundary. |
| [bounded-reviewer](skills/bounded-reviewer/SKILL.md) | Calibrate one approved model review with a local answer check. |
| [evidence-review](skills/evidence-review/SKILL.md) | Test claims against receipts and decide whether to revise, retry or stop. |
| [skill-discovery](skills/skill-discovery/SKILL.md) | Search local packages, pinned public paths, skills.sh and GitHub. |
| [decision-lab](skills/decision-lab/SKILL.md) | Challenge explanations and compare feasible choices under uncertainty. |
| [game-studio-qa](skills/game-studio-qa/SKILL.md) | Build and verify a playable slice, with actual input and negative controls. |
| [artifact-reference-research](skills/artifact-reference-research/SKILL.md) | Find public reference artifacts and turn them into original, testable workflows. |
| [production-studio](skills/production-studio/SKILL.md) | Plan, assemble, verify and archive a production with editable sources. |
| [still-to-animation](skills/still-to-animation/SKILL.md) | Turn approved images or sprite poses into layered animation. |
| [coding-agent-device-qa](skills/coding-agent-device-qa/SKILL.md) | Choose the right native browser or virtual device, then prove it works. |
| [spec-driven-tdd](skills/spec-driven-tdd/SKILL.md) | Turn the behavior into a Gherkin scenario and prove red → green → refactor. |
| [browser-user-journeys](skills/browser-user-journeys/SKILL.md) | Explore realistic keyboard, first-use, mobile and recovery paths. |
| [bounded-task-loop](skills/bounded-task-loop/SKILL.md) | Use a finite Ralph-style loop with visible state and a completion gate. |
| [work-coordinator](skills/work-coordinator/SKILL.md) | Assign and integrate independent work across any job. |
| [writing-workbench](skills/writing-workbench/SKILL.md) | Produce reviewed, usable writing for a real audience. |
| [extract-to-chart](skills/extract-to-chart/SKILL.md) | Extract authorized public or saved structured data and produce a verified chart. |
| [source-research-workflow](skills/source-research-workflow/SKILL.md) | Produce an auditable fact check or source ledger. |
| [health-recall-evidence](skills/health-recall-evidence/SKILL.md) | Verify Canadian product recall notices by exact public identifiers. |
| [finance-data-evidence](skills/finance-data-evidence/SKILL.md) | Verify and normalize observed Bank of Canada USD/CAD data. |
| [reasoning-checks](skills/reasoning-checks/SKILL.md) | Decide whether to use tools; verify consequential decisions and assumptions. |
| [capability-inventory](skills/capability-inventory/SKILL.md) | Discover host capabilities and distinguish presence from verified execution. |
| [skill-portability-audit](skills/skill-portability-audit/SKILL.md) | Audit portable skill metadata, references and runtime evidence. |
| [agent-operator](skills/agent-operator/SKILL.md) | Decide when to answer directly, act, verify, retry or hand off. |
| [web-table-chart](skills/web-table-chart/SKILL.md) | Python · Extract saved HTML into CSV and SVG offline. |
| [table-to-office](skills/table-to-office/SKILL.md) | Office · Generate editable XLSX and PPTX charts. |
| [document-export](skills/document-export/SKILL.md) | Writing · Export a checked PDF or printable HTML. |
| [dossier-video](skills/dossier-video/SKILL.md) | Video · Turn documented claims into narrated footage. |

The project follows the [Agent Skills format](https://agentskills.io/specification) and [Codex project skill layout](https://developers.openai.com/codex/skills/). For a maintained external skill, start with [the upstream catalog](../docs/upstream-skills.md).

## Validation

The prior 12-package baseline is documented in [the VM receipt](../docs/native-skills.md). The new health and finance packages have independent domain tests in [the evaluation index](../evals/README.md). The earlier reference-validator and malformed fixture results covered an older package set. Discovery proves registration, not useful behavior; run the skill’s executable examples separately.
