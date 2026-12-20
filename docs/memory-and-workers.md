# When to remember or delegate

For a greeting, use neither. For a long job, keep the [handoff](../templates/task-handoff.md) authoritative. Use [local memory](../.agents/skills/task-memory/SKILL.md) when repeated source lookups cost time. Try a correction and deletion before relying on it.

## A concrete handoff

A workshop brief changes paper from A4 to Letter. The writer can revise the copy while a second worker checks the revised print requirement against the new source. The owner invalidates the old PDF, exports again and checks page dimensions and page breaks. A retrieved A4 record loses to the current brief. If only one worker is available, perform the two checks sequentially.

Run `python3 -B .agents/skills/task-memory/scripts/benchmark.py` at the root. On 11 authored queries, newest-first, word overlap and weighted overlap placed the target first 1, 8 and 9 times respectively. The printable-document paraphrase still missed. These fixtures informed development.

## Decide whether to add a vector store

- For growing exact-text collections, check whether the local SQLite build supports [FTS5](https://sqlite.org/fts5.html). For persistent paraphrase misses, compare a local embedding index and a hybrid search against the lexical baseline.
- For an approved hosted service such as [Pinecone](https://docs.pinecone.io/guides/index-data/implement-multitenancy), map the authenticated tenant to a namespace on the server. Enforce project access before retrieval. Keep opaque IDs, revision and expiry, minimize transferred text, and pin the embedding model and dimensions. Check the current source before use. Reject deleted or superseded IDs even during index lag. Propagate corrections, deletions and retention limits to every store. No hosted service is configured here.
- Freeze a fresh query set including synonyms, no-answer, expired, cross-project and corrected facts. Use the same corpus revision and model for each arm. Count correct first hits, false answers, downstream task passes, bytes, latency and spend. Block rollout on any isolation failure. Keep the simpler route if the downstream gain is inconclusive.

## Choose a worker mechanism

Use the [parallel example](../agents/kimi/README.md) to rehearse local routing. For real workers prefer the host's supported delegation mechanism. Evaluate [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [LangGraph parallel workflows](https://docs.langchain.com/oss/python/langgraph/workflows-agents) or [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) if a runtime is missing. These are upstream options, outside this benchmark.

Give each worker one input revision, permission scope, output path, cost and time cap, and one acceptance check. Start independent reads together. Use one owner for final writes. Cancel redundant work, reject stale outputs and compare conflicting claims against sources. Never inherit provider access from a public endpoint. Measure accepted outputs per minute and total cost against a single worker with the same total budget.
