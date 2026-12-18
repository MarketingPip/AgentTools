# Native skills versus portable packages

This VM exposes these preinstalled Codex entry points: create-statusline, imagegen, openai-docs, review-agent, skill-creator, and skill-installer. They are host-provided capabilities; the built-in entry points are not part of AgentTools and should not be overwritten. Use the [Codex product documentation](https://developers.openai.com/codex/skills/) and [public skill catalog](https://github.com/openai/skills) to find public distributions. Some hosted operations need their original tool or an independently configured substitute.

| Native capability | Portable equivalent |
| --- | --- |
| Image generation and editing | Supported image API or licensed local image generator, plus our studio source/pose workflow |
| Documentation and discovery | Official product APIs and reference docs |
| Skill authoring/install | [Agent Skills spec and reference validator](https://agentskills.io/specification), plus your agent's supported project installer |
| Code review | Existing project diff review, tests and a documented reviewer; no copy of hosted agent configuration needed |
| Browser and files | Playwright or an approved browser interface, plus normal local worktree and artifact permissions |

AgentTools' custom skill folders are discoverable when Codex opens the repository. This was tested using the native app-server skills listing, not inferred from GitHub. A different VM or working directory needs its own authorized checkout/install. Only user-owned portable artifacts and public interfaces belong in this repo, not internal runtime configuration or credentials.

**Native discovery receipt:** Codex 0.172.0-alpha.2 app-server skills/list detected all ten AgentTools packages with the project checkout as its working directory after this update. This check did not invoke a model or install a global package.
