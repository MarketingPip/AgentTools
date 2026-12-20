# Native capability adapters — portable, not copied

A shared skills repo should **describe how to discover host-native capabilities**, not vendor confidential or managed host instructions. Some capabilities are licensed, versioned, access-controlled, or only meaningful in the original runtime. No host configuration, credentials, or hidden system instructions belong here.

| Capability | Native route to prefer | Portable AgentTools complement |
| --- | --- | --- |
| GitHub repository actions | Connected GitHub app / authenticated gh CLI | [work coordinator](../.agents/skills/work-coordinator/SKILL.md), branch reviews, handoff evidence |
| Browser use / screenshot capture | Host browser or Playwright if installed | [browser user journeys](../.agents/skills/browser-user-journeys/SKILL.md), [device QA](../.agents/skills/coding-agent-device-qa/SKILL.md) |
| Docs, PDF, sheets, slides | Host-specific native artifact skill and export path | [writing workbench](../.agents/skills/writing-workbench/SKILL.md), [artifact release](../evals/artifact-release/README.md) |
| Image creation/editing | Host-native image tool, when offered | [still-to-animation](../.agents/skills/still-to-animation/SKILL.md), layered source/evidence workflow |
| Source research | Host search tools and authorized connected sources | [research workflow](../.agents/skills/source-research-workflow/SKILL.md) |
| Agent continuation / long task loops | Runner-native persistence when available | [bounded task loop](../.agents/skills/bounded-task-loop/SKILL.md) |
| Skill creation / installation | Runner-native skill-creator and skill discovery | [skill portability audit](../.agents/skills/skill-portability-audit/SKILL.md) |

## Import checklist

1. Capture the upstream URL, pinned commit/version, license, maintainer, and applicable platform.
2. Audit the complete skill package before execution; inspect scripts and dependency manifests manually.
3. Prefer project-local installation. Never automatically execute a vendor package or promote it to global scope.
4. Verify discovery in the intended runner, then test one safe positive and one failing fixture.
5. Preserve only nonsecret, non-identifying evidence. Name untested capabilities as untested.

Generate a local capability snapshot with `python3 scripts/inventory-capabilities.py --json`; review `templates/capability-inventory.md`. Host-native discovery must be captured separately because an offline script cannot inspect authorized app sessions.

## Supported discovery, not body export

One executor-side metadata probe discovered `imagegen`, `openai-docs`, `skill-creator` and `skill-installer`; none was invoked in that inventory. The [older native receipt](native-skills.md) used another discovery context and is not a contradiction or a current inventory. Link [public Codex skills documentation](https://developers.openai.com/codex/skills/), [Agent Skills](https://agentskills.io/specification) and [public OpenAI skill packages](https://github.com/openai/skills) where they apply. Review provenance and licenses before copying anything. Independently author equivalents for private host functions, then test them through the intended host's supported interfaces. See the [connector and capability plan](connector-research.md).
