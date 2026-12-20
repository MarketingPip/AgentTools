# Kimi Agent Swarm offline replay

> You are the operator. Use the supplied Kimi swarm to verify a pinned CSV, assign one worker per row, and report the total only after checking it. Stop before delegation if the source fails verification. Record which skill and tool ran and which acceptance check passed.

Run from the AgentTools root with Python 3.9+ and Node 18+. No packages, model server, credentials, downloads or network requests are needed. The launcher checks the archive digest, stages the original source in a fresh temporary directory, gives Node a limited environment, and sets a 20-second subprocess timeout. This is for reviewed code and synthetic data only. A temporary directory provides no security sandbox.

```sh
python3 agents/kimi/run.py demo
python3 agents/kimi/run.py test
```

The [adapter](adapter.mjs) runs the archived Agent, Swarm, ToolRegistry and BaseTool with deterministic provider doubles. The router explicitly selects a reader because the task requires verified bytes. The reader calls [fetch-workbench](../../.agents/skills/fetch-workbench/SKILL.md) once in replay mode. It consumes the tool result on the next turn. JSON encoding preserves the final newline through Agent's text trimming. Separate agents map two rows, the host sums them and a reviewer checks the known answer. The corrupt case changes one digit without changing length.

**Observed on Node 24.24.0** — All four integration tests passed. The [JSONL replay](trace.jsonl) shows a verified total of 10 from 21 bytes and a blocked tampered input with zero worker calls. The trace contains selected events and a declared route reason. A completion event alone cannot mark the job verified. Providers and routing are scripted. These results measure orchestration and failure handling, with no evidence of model improvement or live provider compatibility.

## Original baseline and workarounds

Run `python3 agents/kimi/run.py original` separately to reproduce the untouched archive tests. This command intentionally propagates the suite's nonzero exit. Observed 23 passes and two failures on the same Node version.

| Observation | Integration response |
| --- | --- |
| The map-reduce test starts multiple runs on one busy Agent. Source inspection also shows the batch index restarting at zero. | Use fresh agents with separate memory, two at a time by default. Check global order across five inputs. |
| The graceful-error test provider repeatedly requests the failing tool alongside a claim that it handled the error. Agent gives tool calls priority and exhausts its budget. | Read the actual tool result on turn two. Require successful byte verification independently. Never infer success from trailing text. |
| Both convenience factories throw ReferenceError because re-exports create no local class bindings. | Instantiate imported classes directly. The regression control checks both original failures. |

The wrapper leaves those upstream defects intact. Re-review changed code and regression controls before replacing the pin. For a different task replace both fixture-specific parsers and the known-answer check. For live providers separately enforce deadlines, authorization and tool budgets and test the provider's message format.

**Attribution** — [User-supplied Kimi Agent Swarm archive](../../kimi-agent-swarm.zip), package `kimi-agent-swarm` 1.0.0, MIT per its package metadata and README. No separate license file or named author appears in its package manifest. The original archive remains unchanged. The verified SHA-256 is `ce3af236f12e31906fd55ee35e9baa4ffecf3d0ff7e1e88f100e967518041259`.
