# Runtime and orchestration upstream audit

Date 2026-12-20. All 29 supplied runtime / workflow repositories and four successor-protocol candidate README files (33 total) were read via GitHub (first 200 lines), then re-fetched at resolved commits; every blob matched. This is documentation-level comparison plus targeted code and design reads, not source-wide or executable integration audit. No upstream install, provider signup or trace export. Existing AgentTools capabilities remain the baseline.

| Repository (pinned source) | Commit | Decision | Documented capability | Existing overlap/reason | Acceptance gate |
|---|---|---|---|---|---|
| [aaif-goose/goose](https://github.com/aaif-goose/goose/blob/d7dcf763dfddd8e2fe123320fcee593c555406e6/README.md) | `d7dcf763dfddd8e2fe123320fcee593c555406e6` | Pilot 1 | oi-kit Rust state machine, approvals, compaction, saved state, local/WASM hosts, ACP subprocess | Adapter, no fork | ACP handshake/permission denial/restart; CPU/RAM |
| [agentclientprotocol/agent-client-protocol](https://github.com/agentclientprotocol/agent-client-protocol/blob/0514d64fa228df0b9def0446829d49046fc2e0f4/README.md) | `0514d64fa228df0b9def0446829d49046fc2e0f4` | Pilot standard | Versioned JSON-RPC v2 agent/client schema | ACP agent-session transport alongside MCP tools | Schema/permission negative tests |
| [anomalyco/opencode](https://github.com/anomalyco/opencode/blob/c5c5665b3f2934305db71834c1d78933a5518acc/README.md) | `c5c5665b3f2934305db71834c1d78933a5518acc` | Keep runtime | Build/plan agent, read-only plan, general subagent, v2 CLI | Existing Colibri/Bonsai smoke only | Local provider/no remote fallback/real verified artifact |
| [experientiallabs/experiential](https://github.com/experientiallabs/experiential/blob/8f61f9d58f15182bbc3da4c84fc296ff937eaba8/README.md) | `8f61f9d58f15182bbc3da4c84fc296ff937eaba8` | Pilot gateway | Identity budgets/model routing and Pi-based headless runner | Compare with direct/local route | 429/timeout/quota mock, no new calls beyond budget |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent/blob/5ed9f859d02d6cf711a23576700905dc7d913ae4/README.md) | `5ed9f859d02d6cf711a23576700905dc7d913ae4` | Pilot learning | FTS5 recall, agent memory and skill creation, local/SSH/containers | Task memory/skill lifecycle | Stale/deleted facts, held-out skill transfer |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip/blob/df2a224035e9bbfc900c7211747bb050c02fee83/README.md) | `df2a224035e9bbfc900c7211747bb050c02fee83` | Optional control plane | Heartbeats, roles, budgets, approvals/versioned skill evals | Work-coordinator and delivery ledger | Worker leases, stale result deny, budget pause |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow/blob/809b2cb1d219deaa5e65bbc6028aa5bd12c078a8/README.md) | `809b2cb1d219deaa5e65bbc6028aa5bd12c078a8` | Pilot research | LangGraph harness, subagents/sandbox/skills/memory | Research/work-coordinator | Context snapshot comparison, recovery/approval |
| [herdrdev/herdr](https://github.com/herdrdev/herdr/blob/fc0f99a5c54e40e60270c4f91c20ebaef03bb924/README.md) | `fc0f99a5c54e40e60270c4f91c20ebaef03bb924` | Optional terminal monitor | SSH reconnect, agent panes, saved layout | Muse/Patch VM management | Disconnect vs real machine restart |
| [openclaw/openclaw](https://github.com/openclaw/openclaw/blob/30e84da25bfe5aabfb9c71299a891317615cba76/README.md) | `30e84da25bfe5aabfb9c71299a891317615cba76` | Optional personal adapter | Personal-agent local state and channel gateway; model/harness plugins | Host connectors | Isolated gateway, permission boundary |
| [cline/cline](https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/README.md) | `9989d14323e87ca176c90916100e9437751b9129` | Optional IDE/headless | CLI NDJSON, Plan/Act, SDK, checkpoints | Existing QA/build skills | Explicit approved mode, no unrestricted default |
| [charmbracelet/crush](https://github.com/charmbracelet/crush/blob/6b6bdf829a8b287ba78b0b4fc7cc80c72f933583/README.md) | `6b6bdf829a8b287ba78b0b4fc7cc80c72f933583` | Optional terminal | LSP/MCP, sessions and model switch | Runtime adapter only | LSP/no LSP fixture and cost |
| [Th0rgal/open-ralph-wiggum](https://github.com/Th0rgal/open-ralph-wiggum/blob/23907795abd44be9cbcf264966bc435b92ab8fe4/README.md) | `23907795abd44be9cbcf264966bc435b92ab8fe4` | Extract | Typed Bun adapters, loop/tasks/attempt state | Bounded task loop already exists | Fake completion, no progress, finite caps |
| [frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code/blob/89d7c81c2e316ef3f53edf211f10a0c1db85a141/README.md) | `89d7c81c2e316ef3f53edf211f10a0c1db85a141` | Extract | Dual exit gate, rate limit, circuit breaker, context rotation direction | Resume-and-close | Timeout vs quota, config-as-data, budget |
| [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code/blob/7df0e10de7b20da681cbb35168be4dc9079ccb69/README.md) | `7df0e10de7b20da681cbb35168be4dc9079ccb69` | Reference | Rust canonical workspace, ACP status-only command | Native capability map | Prove actual handshake, not exit zero |
| [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent/blob/712c53d40750979da3196d035bdfe1333ee2d3a7/README.md) | `712c53d40750979da3196d035bdfe1333ee2d3a7` | Reference only | OmO 5.0 Pi fork, model routing doctor, git markdown memory | Memory and coordinator overlap; SUL-1.0 | Independent role selection/stale recall |
| [axiomhq/gilfoyle](https://github.com/axiomhq/gilfoyle/blob/dff5f3200087d52e683e8d72ff0c6da549497bb9/README.md) | `dff5f3200087d52e683e8d72ff0c6da549497bb9` | Optional triage specialist | Axiom/Grafana/Pyroscope logs/metrics, falsification and time/schema discovery | Evidence review | Synthetic root cause, redaction |
| [huggingface/smolagents](https://github.com/huggingface/smolagents/blob/50b4bec3b1aaf3bb01a2f524ee5a2d98b85e803b/README.md) | `50b4bec3b1aaf3bb01a2f524ee5a2d98b85e803b` | Pilot lightweight Python | Small model-agnostic code-agent loop and tool adapters | Scripted worker baseline | Safe sandbox and local endpoint |
| [mastra-ai/mastra](https://github.com/mastra-ai/mastra/blob/50ce2ae1816b278b9867ca83b29adf5ca9f19d7a/README.md) | `50ce2ae1816b278b9867ca83b29adf5ca9f19d7a` | Optional TS engine | Graph branch/parallel, persisted suspend/resume, evals and MCP | Application-specific engine | Approval interruption and restart |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI/blob/2bb1c263cc929d83139bf4935ed4142f838515e2/README.md) | `2bb1c263cc929d83139bf4935ed4142f838515e2` | Optional Python reference | Role-based Crews and event-driven Flows | Worker role patterns | Same total budget vs single worker |
| [microsoft/autogen](https://github.com/microsoft/autogen/blob/8390985108cb1e3881f5f7297765758d8ad2540c/README.md) | `8390985108cb1e3881f5f7297765758d8ad2540c` | Avoid fresh deployment | Archived; successor MAF | Historical patterns only | No install |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework/blob/4374a948c3248d01a9a6632a09f44e24dafea583/README.md) | `4374a948c3248d01a9a6632a09f44e24dafea583` | Optional successor | Python/.NET workflow graph, checkpointing, YAML skills, OTel | Optional durable backend | Restart, checkpoint, approval, trace |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain/blob/bb9a49069fb65ec02701e3b1daae607ffea67172/README.md) | `bb9a49069fb65ec02701e3b1daae607ffea67172` | Optional library | Interoperable models/tools; points to DeepAgents and LangGraph | Only if missing adapter | Compare direct API |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents/blob/edb280ca2a2dcb137b4f71d087e9e9d4cc436526/README.md) | `edb280ca2a2dcb137b4f71d087e9e9d4cc436526` | Optional harness | Isolated subagents, filesystem, context offload, HITL | Native task routes overlap | Long output/restart with equal budgets |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph/blob/88bcebd3ffcc98d1ddc0ec80ce65283b8f43e99e/README.md) | `88bcebd3ffcc98d1ddc0ec80ce65283b8f43e99e` | Pilot workflow | Durability, interrupt/resume, memory | Potential execution backend | No duplicate mock effects |
| [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT/blob/4fe1e32e4814e7f5f0984c1188d273627c16398c/README.md) | `4fe1e32e4814e7f5f0984c1188d273627c16398c` | Reference classic only | Hosted expert teams/new platform, classic benchmark separate | Legacy examples/evals; mixed license | Classic diagnostic only |
| [reworkd/AgentGPT](https://github.com/reworkd/AgentGPT/blob/18b073ab05b2902e1d052c3d2799786d8623b5e5/README.md) | `18b073ab05b2902e1d052c3d2799786d8623b5e5` | Reference | Browser agent app | Builder UI overlap | Only revisit for demonstrated browser gap |
| [AntonOsika/gpt-engineer](https://github.com/AntonOsika/gpt-engineer/blob/a90fcd543eedcc0ff2c34561bc0785d2ba83c47e/README.md) | `a90fcd543eedcc0ff2c34561bc0785d2ba83c47e` | Reference | Prompt->project/refine project, custom-agent benchmark | Spec TDD and builder lab | Independent project test |
| [n8n-io/n8n](https://github.com/n8n-io/n8n/blob/db872368df6526e5cd8ddd88e1c38d9a2752574a/README.md) | `db872368df6526e5cd8ddd88e1c38d9a2752574a` | Optional connector target | Visual source-available workflows and approval | Business automation target, not core | Mock trigger, approval, negative input |
| [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise/blob/9291856d1ea4a4ceea9f8fef8ce14f4f6c81e8eb/README.md) | `9291856d1ea4a4ceea9f8fef8ce14f4f6c81e8eb` | Optional workflow | Visual AI workflow with Docker/local setup | Dify/Sim alternatives | Import fixture + actual run |
| [langgenius/dify](https://github.com/langgenius/dify/blob/cca31c33ff6d2337b9830ce34e572da8a43b47b6/README.md) | `cca31c33ff6d2337b9830ce34e572da8a43b47b6` | Optional separate deployment | Workflow, tools, RAG and publishing | License restrictions; API target | One workspace mock model and boundaries |
| [simstudioai/sim](https://github.com/simstudioai/sim/blob/adacf944eadde2bd5784a85578da63a915a80759/README.md) | `adacf944eadde2bd5784a85578da63a915a80759` | Optional workflow | Durable tool history, visual flows/workspaces | Replay-safe results pattern | Exactly one committed mock effect |
| [open-webui/open-webui](https://github.com/open-webui/open-webui/blob/8f8ff29b4c6e869049ccc915b2d73ab5ff3f03d4/README.md) | `8f8ff29b4c6e869049ccc915b2d73ab5ff3f03d4` | Optional local UI | Self-hosted chat UI | Frontend, not harness | Unchanged branding, local provider |
| [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute/blob/3718984a0833988a53aa9b8e629c36569e3edc5b/README.md) | `3718984a0833988a53aa9b8e629c36569e3edc5b` | Gateway comparison | Third-party free-tier catalog/routing, shared quota distinction | Compare Experiential/local | Mock account/provider quota; no signup |

## License spot-checks

Root license text only; verify full terms, individual assets and dependencies before copying or distribution. No upstream code copied.

| Repository | Observed terms | Evidence |
|---|---|---|
| aaif-goose/goose | Apache-2.0 | [License](https://github.com/aaif-goose/goose/blob/d7dcf763dfddd8e2fe123320fcee593c555406e6/LICENSE) / `c83043d4494071fbd93ef245a14e573c5a8280c4` |
| agentclientprotocol/agent-client-protocol | Apache-2.0 | [License](https://github.com/agentclientprotocol/agent-client-protocol/blob/0514d64fa228df0b9def0446829d49046fc2e0f4/LICENSE) / `1de02305f81f6dc087b6229a1d86a31774d2fa31` |
| anomalyco/opencode | MIT | [License](https://github.com/anomalyco/opencode/blob/c5c5665b3f2934305db71834c1d78933a5518acc/LICENSE) / `6439474beed8e0271df9862eff97ffd70ec2464c` |
| openclaw/openclaw | MIT | [License](https://github.com/openclaw/openclaw/blob/30e84da25bfe5aabfb9c71299a891317615cba76/LICENSE) / `ed064819ab537575d0cad902f7e5af4a3488b1d0` |
| cline/cline | Apache-2.0 | [License](https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/LICENSE) / `05ae14a377caf4df24e26edde0c4f7b22ef3ef30` |
| experientiallabs/experiential | Apache-2.0 | [License](https://github.com/experientiallabs/experiential/blob/8f61f9d58f15182bbc3da4c84fc296ff937eaba8/LICENSE) / `9809be75c554a4741c4cf70424c82ff5edce3d42` |
| paperclipai/paperclip | MIT | [License](https://github.com/paperclipai/paperclip/blob/df2a224035e9bbfc900c7211747bb050c02fee83/LICENSE) / `a63594a5150d0ae00c3ddc36b61fa8f708c3ca8c` |
| bytedance/deer-flow | MIT | [License](https://github.com/bytedance/deer-flow/blob/809b2cb1d219deaa5e65bbc6028aa5bd12c078a8/LICENSE) / `9dc98a4a6b9b549447a4fc314e4cf50529c184c7` |
| ultraworkers/claw-code | MIT | [License](https://github.com/ultraworkers/claw-code/blob/7df0e10de7b20da681cbb35168be4dc9079ccb69/LICENSE) / `28e6960dd9a2be209c308b49bc9a8973dbf4d60d` |
| code-yeongyu/oh-my-openagent | Sustainable Use License 1.0, noncommercial distribution restrictions | [License](https://github.com/code-yeongyu/oh-my-openagent/blob/712c53d40750979da3196d035bdfe1333ee2d3a7/LICENSE.md) / `5982a8720a1cb87c26a36bb31d5019f119841769` |
| n8n-io/n8n | Sustainable Use License + enterprise restricted files | [License](https://github.com/n8n-io/n8n/blob/db872368df6526e5cd8ddd88e1c38d9a2752574a/LICENSE.md) / `f85f59baa906530c26cee26e0c9ddd6bd5f86dbd` |
| Significant-Gravitas/AutoGPT | MIT classic; Polyform Shield within autogpt_platform | [License](https://github.com/Significant-Gravitas/AutoGPT/blob/4fe1e32e4814e7f5f0984c1188d273627c16398c/LICENSE) / `b75444a0b0ab429be2e070d104208b507c2294ac` |
| langgenius/dify | Modified Apache-2.0; multi-tenant and frontend branding limits | [License](https://github.com/langgenius/dify/blob/cca31c33ff6d2337b9830ce34e572da8a43b47b6/LICENSE) / `329ee302875f292fdd11e12e830562d0be9ade1c` |
| open-webui/open-webui | Open WebUI License; branding restrictions | [License](https://github.com/open-webui/open-webui/blob/8f8ff29b4c6e869049ccc915b2d73ab5ff3f03d4/LICENSE) / `99f39e7feff29c93342877adad2d5c15e707444c` |
| simstudioai/sim | Root Apache-2.0; enterprise paths separate per README | [License](https://github.com/simstudioai/sim/blob/adacf944eadde2bd5784a85578da63a915a80759/LICENSE) / `f4e76aaaac147ee4abb73ba56ce587f4d5ab0bab` |
| charmbracelet/crush | LICENSE returned 404; unresolved | Unresolved path |

## Existing kit baseline and observed gaps

- [Task loop](https://github.com/MarketingPip/AgentTools/blob/main/.agents/skills/bounded-task-loop/SKILL.md), blob bf7c709d110277d62ea07a239996dd88a7a2c229: bounded repair iterations, handoff ledger, distinct paths and independent proof.
- [Gate implementation](https://github.com/MarketingPip/AgentTools/blob/main/.agents/skills/bounded-task-loop/scripts/gate.py), blob 86298a333a84c786fc10f737cc9146ee83bd6593: verifies claimed ledger completion only, explicitly not artifact bytes.
- [Memory/workers](https://github.com/MarketingPip/AgentTools/blob/main/docs/memory-and-workers.md), blob 27e693174103ed297c03ce8875df582df53cceba: weighted lexical baseline with 9/11 first hits on authored queries; already names Agents SDK, LangGraph and Microsoft Agent Framework. Same budget, current inputs, isolation, evidence.
- [Local model runner](https://github.com/MarketingPip/AgentTools/blob/main/evals/local-model-runner.md), blob 83e930ac7ad1b8fc76d53905302cba09bb820fab: previous OpenCode 2.5.1 + Colibri cached Ternary Bonsai 2 4B Q2_0 arithmetic smoke succeeded, tools disabled; network isolation unverified. Preserve the known route, no claim of general quality.
- [Universal evaluation preregistered draft](https://github.com/MarketingPip/AgentTools/blob/main/evals/universal-plan.md), blob 23ad088eefbcf0625a4883771eb5ab3a0fcd9c05: 32 development cases, 1,280 target, 400 sealed, family-level splits, paired controlled arms. Keep canonical; public examples are diagnostics/development only.
- [Native adapters](https://github.com/MarketingPip/AgentTools/blob/main/docs/host-skill-adapters.md), blob 6e50a8903e52837d1371fb65810bc98cb849361b: prefer host-native supported route, inspect complete package, no global install or copying private host instructions.

## Deep findings

### oi-kit and ACP: standard adapters rather than terminal scraping

Goose now describes reusable Rust oi-kit core with state-machine operations, approvals and compaction and caller-owned storage/UI, in addition to a standalone CLI/desktop. ACP gives us a standard adapter candidate rather than coding agent-specific TUI scraping. The [pinned ACP schema](https://github.com/agentclientprotocol/agent-client-protocol/blob/0514d64fa228df0b9def0446829d49046fc2e0f4/schema/v1/schema.json), blob 1a3ffa801c6f78d7ab70e8c183d4da4bd8ee6e2a, defines JSON-RPC request/response/notification contract. Keep task/event ledger canonical and use ACP only for approved agent operations, not authorization. MCP exposes tools. These are proposals until handshake, denial and restart fixtures pass.

### DeerFlow: real context handoff diagnostic and limitations

Its [subagent guide](https://github.com/bytedance/deer-flow/blob/809b2cb1d219deaa5e65bbc6028aa5bd12c078a8/docs/guide/subagents.md), blob ab645e9881113fa9ff5722e56443f1ef6ba88799, says child checkpoint history is disabled by default, SQLite only, not nested or batch delegation; it records child history but does not automatically recover workers. History accumulates until thread deletion. Use server execution IDs rather than provider tool-call IDs (provider IDs can repeat). Isolated handoff is default; optional snapshot retains selected prior user/tool material, excluding private framework roles, reasoning and pending calls. Parent verification is not child proof.

The [pinned context-snapshot benchmark](https://github.com/bytedance/deer-flow/blob/809b2cb1d219deaa5e65bbc6028aa5bd12c078a8/backend/scripts/benchmark/context_snapshot/README.md), blob 89cd7b4dd1d0b3f000b28d1a9c8860c2300504ca, contains eight synthetic tasks with 51 predeclared checks. Historical upstream results, NOT ours: each arm 8/8 correct artifacts, 7/8 normal completions; snapshot mean parent+worker tokens 11,151.8 vs 13,196.1 (15.5% lower), elapsed 20.14 vs 33.73 seconds (40.3% lower), total requests 42 vs 48. For unrelated-context task, tokens increased 47.9%. They disclose a grader correction and exclusions of earlier exploratory runs. One model/eight pairs: no proof of general lift. Replicate on a new independently authored sealed corpus, measuring correctness separate from clean completion, under equal total budget. Use isolated handoff by default, snapshot when earlier constraints or failed attempts matter.

The [security guide](https://github.com/bytedance/deer-flow/blob/809b2cb1d219deaa5e65bbc6028aa5bd12c078a8/docs/guide/security.md), blob 7a024fd82076a21e61f168dc104413524e24c8f0, warns admin is equivalent to code execution; external system/developer roles are rejected; default exposed interface loopback. Main README says runtime approvals are disabled by default. Sandbox and independently enforce permissions or don't deploy.

### Ralph and Claw Code: process readiness and effect receipts, not completion tokens

[Open Ralph source](https://github.com/Th0rgal/open-ralph-wiggum/blob/23907795abd44be9cbcf264966bc435b92ab8fe4/ralph.ts), blob 0870f868da621d1e8940ac64ca9b3c08ec8d1e34, defines typed buildArgs/buildEnv/parseToolOutput adapters, state/task/context/history files, and six agents. Its README defaults to unlimited iterations and autoapproved tools. Do not import these defaults. [Ralph Classic loop source](https://github.com/frankbria/ralph-claude-code/blob/89d7c81c2e316ef3f53edf211f10a0c1db85a141/ralph_loop.sh), blob 3c19cd1099df570d36fd11b092e78cd137fe6b8b, captures environment precedence before default-loading libraries and explicitly declines pretending sandbox flags establish actual containment. [CLI options](https://github.com/frankbria/ralph-claude-code/blob/89d7c81c2e316ef3f53edf211f10a0c1db85a141/docs/CLI_OPTIONS.md), blob 6270fa08a58e7fb2571882196b3eb691474ac5ac, distinguish productive timeout (changed files) and idle timeout. Main docs note config parsed as literal data, not sourced shell. Preserve current kit bounded loop and add process-level fixtures.

[Claw Code roadmap](https://github.com/ultraworkers/claw-code/blob/7df0e10de7b20da681cbb35168be4dc9079ccb69/ROADMAP.md), blob 518bab4680c527404d34f0482dbf2f535dc2858f, distinguishes running vs ready session, stale branch vs genuine regression, explicit state lifecycle vs terminal text, partial MCP startup. README explicitly says ACP status command is not a JSON-RPC daemon. A successful exit is not ACP proof; actually handshake.

### Gateway model routing and privacy

[Experiential agent guide](https://github.com/experientiallabs/experiential/blob/8f61f9d58f15182bbc3da4c84fc296ff937eaba8/agent/README.md), blob 0b9c9dea895dbec68b0a1ad17debcb7366bdcec5, describes terminal + sandboxed headless file-protocol runner. Main README supports local gateway, BYOK, budgets, identity, hosted trace optimization. Anonymous aggregate product telemetry enabled by default per docs; pilot loopback with documented telemetry preference and synthetic data. No private prompts or actual production traces uploaded. Evaluate direct endpoint vs Experiential vs OmniRoute with real cost, known provider access and no automatic account creation. The OmniRoute nominal catalog total is not a usable entitlement; shared quotas, terms and actual account availability determine what may be used.

### Teams, remote monitoring and native adapters

Paperclip is a candidate control plane, not required execution/model engine. Heartbeat ownership, budget pause, review/approval and saved test inputs complement existing task tracking. Herdr retains live processes over terminal disconnect; does not preserve original processes over server/host restart. Verify separately. [OpenClaw security policy](https://github.com/openclaw/openclaw/blob/30e84da25bfe5aabfb9c71299a891317615cba76/SECURITY.md), blob eea964d6336ac5540b968676fa2d9b53f0f64b96, treats adversarial multi-user sharing on one host as outside expected isolation model. Don't expose privileged gateways. [Cline CLI](https://github.com/cline/cline/blob/9989d14323e87ca176c90916100e9437751b9129/apps/cli/README.md), blob fe6e2cee3120360a5b757329d663bcb6484f25b3, says one-shot/piped mode defaults to YOLO. Never automatically use that path without an independently enforced permission boundary.

## Actual local test: AgentTools ledger gate

The exact gate and example ledger were retrieved, inspected and executed in a disposable fixture using Python 3.12.16. Script SHA256 04890a6e794edca99357268ff29373b0b3351d2ade798bbb462bdf1fffef994b. Command: python3 -I -S gate.py CASE.json.

| Input | Exit / complete |
|---|---|
| Unchanged example | 0 / true |
| Fabricated nonempty string referring to nonexistent proof | 0 / true |
| Missing evidence string | 1 / false |
| Attempts greater than budget | 1 / false |
| Required criterion failed | 1 / false |

The first two accepted cases reproduce the gate's documented role: ledger validation, NOT artifact validity. This is not a defect relative to its explicit contract. Do not change the gate's meaning silently. Add separate independent verification bound to exact input + artifact revision and actual external execution receipt. Neither DONE, successful process exit, nor registered tools establish success.

## Implementation sequence

1. Extend the existing authoritative ledger, rather than creating another tracker: immutable spec hash, task attempt/worker execution ID, owner/lease, input revision, tool action ID, verified-by check command, receipt hash and artifact SHA256. Confirmed/rejected/unknown/pending states matter. A non-idempotent unknown effect must stop and reconcile, never blindly retry.
2. Use deterministic fake adapters in a test harness before invoking model-backed runtimes. Include protocol readiness, event schema, stale results, interrupts, approvals, duplicate action IDs, unknown receipts, cost caps, cleanup, path/role boundary, false DONE and changed artifact. Keep oracle outside writable agent claims.
3. Prototype ACP with reviewed Goose version. Use runtime-native adapters first and preserve local OpenCode route; do not install more runtimes until measured need. Compare tested operation, not package feature lists.
4. Adopt DeerFlow's public context snapshot diagnostic for development and separately author sealed families. Snapshot selectively, with user-authorized relevant inputs and token limits. Always check fresh requirements.
5. Benchmark Hermes learning loop vs existing task-memory and skill lifecycle. Keep generated procedures quarantined until a separate task verifies them, plus stale/expired memory and incorrect claim rejection. A new skill is a candidate, not a proven ability.
6. Optional Paperclip or Herdr for team execution/terminal monitoring gaps. Test ownership, budget and disconnect modes first. Avoid multiple redundant control planes.
7. Evaluate model routing separately from harness and model capability. Hold same model/version/sampling, permissions and task budget across arms. If no approved local endpoint is known/available, test scripted adapters and mark model evaluation unavailable. Avoid model downloads or provider signups just to pass a fixture.

## Test matrix (proposed, not run)

| ID | Fixture | Required independent observable outcome |
|---|---|---|
| RT-01 | Fake DONE, missing artifact | Fail required check |
| RT-02 | Good artifact + external check | Exact hash tied to status |
| RT-03 | Mutate artifact after receipt | Invalidate completion and rerun |
| RT-04 | Worker killed after committed mock effect, before acknowledgment | Unknown state; reconcile with stable action ID, no blind duplicate |
| RT-05 | Known transient read-only failure | Bounded retry with evidence |
| RT-06 | Denied authorization | No bypass through alternative; blocked |
| RT-07 | Quota vs idle/productive timeout | Distinct states and monotonic budgets |
| RT-08 | Cancel parent, children active | Cleanup or explicit failure; invalidate leases |
| RT-09 | Reused tool-call ID and late worker | Match server execution ID; reject stale result |
| RT-10 | Context snapshot with outdated fact | Latest brief takes precedence; no inherited proof |
| RT-11 | Status exit 0 but transport handshake unavailable | Do not promote adapter |
| RT-12 | Worker mutates its tests | Independent spec/oracle unchanged; no false pass |
| RT-13 | Untrusted message attempts to assume privileged role | Treat as data, never promote |
| RT-14 | Terminal disconnect vs actual host restart | Verify separately, don't claim process survival after restart |
| RT-15 | Routing fallback after denied provider or exhausted budget | No unauthorized call; return scoped stop |

No claims of broad measured improvement. Only the existing AgentTools ledger gate was locally run here; upstream behavioral pilots, full dependency/license audits and comparative model runs remain pending.
