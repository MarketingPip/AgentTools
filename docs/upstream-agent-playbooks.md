# Upstream playbooks to reuse before adding a prompt

Keep our prompts as small portable entry points. For a new task, prefer a known upstream skill or runner behavior that fits, is understood, and can be verified on this host. A reputable publisher or install count is not proof a skill works on our jobs.

| Source | What to reuse first | What not to assume |
| --- | --- | --- |
| [OpenAI official skills](https://github.com/openai/skills) and [skill-evaluation walkthrough](https://developers.openai.com/blog/eval-skills) | Select the smallest fitting skill; use deterministic artifact checks alongside any rubric. Use their recipe before building another trainer/eval platform. | A clean prompt response is not a verified artifact. Prefer the project’s existing runner. |
| [Anthropic official skills](https://github.com/anthropics/skills/tree/main/skills), [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) and [long-running harness paper](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | Use skill-creator's iterative skill authoring/eval pattern; start from a real acceptance checklist and one progress record; re-read them and recheck the environment each time execution resumes. | The published results cover their setup, not a guarantee for all models or installations. |
| [GitHub Awesome Copilot](https://github.com/github/awesome-copilot) and [Spec Kit](https://github.com/github/spec-kit) | Discover reusable skills, agents and instructions; reuse an existing project spec/task record. Check publisher and current upstream licensing before copying. | Not every catalog entry is GitHub-authored or evaluated; some files depend on Copilot-specific tools. |
| [Karpathy's autoresearch control program](https://github.com/karpathy/autoresearch/blob/master/program.md) | Keep the metric, compute budget and evaluator fixed while exploring changes. Log failures and revert failed candidate changes only. | It's a training experiment loop, not a trust boundary or an instruction to run forever on user tasks. |

Start with [skill discovery](find-skills.md), then [AgentTools evaluation](../evals/README.md) for the evidence that actually exists here. We linked upstream sources rather than copying whole catalogs.
