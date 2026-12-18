# Agents for agents: when to coordinate and when not to

One agent suffices for short or tightly coupled work. Use a coordinator and independent workers for genuinely separable tasks (different scenes, bounded research leads, isolated code changes, or a clean-room check). Use [Codex subagents](https://developers.openai.com/codex/subagents/) when available, or your platform's equivalent. Use an existing stateful workflow runtime such as [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) only when checkpoints, durable state or resumption justify it. Do not build a swarm for a one-off checklist.

- **Dispatch:** [work-coordinator](../.agents/skills/work-coordinator/SKILL.md) with [worker brief](../templates/worker-brief.md): exact goal, sources, write scope, allowed tools, budget, acceptance and handoff.
- **Keep state:** use a [bounded task loop](../.agents/skills/bounded-task-loop/SKILL.md). Fresh sessions inherit scope, budgets and unfinished checks. A worker never gets increased access just because a task stalled.
- **Integrate:** review artifacts and diffs, resolve conflicts once, rerun fresh acceptance checks and make one coherent delivery. A worker saying “done” is a claim, not a result. Use concise decision summaries and evidence rather than hidden thought traces.

Example: for a video release, let one worker identify safe sources, another build a reusable title card, and another review a clean render. The coordinator owns the final timeline and verifies every displayed claim.
