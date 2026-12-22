# Upstream ecosystem audit — batch 1

Date: 2026-12-20. Evidence level: upstream README inspected via GitHub; SHA below is the README blob, not a pinned repository commit. No upstream code executed, licenses independently verified, or integrations accepted. Existing capability comparisons are based on AgentTools main entry documents and native skill index.

| Upstream | README blob SHA | Disposition | Observed documentation | Existing overlap | Acceptance gate |
|---|---|---|---|---|---|
| [ivarvong/lantern](https://github.com/ivarvong/lantern) | `808e8440cdf023256f3278f68ce7b4524385c827` | pilot | SVG scenes, text traces, motion checks | Evidence Cut / still-to-animation | Render a scene and detect injected flicker |
| [experientiallabs/experiential](https://github.com/experientiallabs/experiential) | `9a4b7cdce86f17ec9c1121930ae96b5206ecfeed` | pilot | Gateway, model access and budgets | Capability routing | Compare cost and task success with existing route |
| [arjaythedev/twelve-dollar-server-challenge](https://github.com/arjaythedev/twelve-dollar-server-challenge) | `101a072f70b005da2d860068bd3c665a18eaff68` | extract | 1 vCPU 2GB fixed SQLite benchmark, 42 checks | Universal evaluation | Run correctness before load test |
| [boristane/agent-skills](https://github.com/boristane/agent-skills) | `85770ee3e21ffea820ef2ee52ed47864e4b4e6d7` | extract | Wide-event logging skill | Evidence and observability | Check correlated events and secret redaction |
| [caldoai/skills](https://github.com/caldoai/skills) | `91ab1e707bee65562257a1ab80538180f12a8a0c` | pilot | Untangle codebase and prune tests | Spec-driven TDD | Mutation tests must not regress |
| [Th0rgal/open-ralph-wiggum](https://github.com/Th0rgal/open-ralph-wiggum) | `d85fe5c5d7dff4ca74e39f18ca323b9b48b7e672` | compare | Multi-agent CLI loop; successor work in orb, turbo-lean, lean-native | Bounded task loop | Interrupt and resume; reject false completion |
| [obra/superpowers](https://github.com/obra/superpowers) | `881663f720be7160e1502c790eab011796d3f278` | compare | Composable skills and runtime-specific installation | Skill portability and TDD | Fresh-session activation and negative control |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `31c3b57eaa05bc2944e0351dce9326e62451579d` | compare | Persistent memory, FTS5 and skill creation | Task memory | Held-out task transfer and stale-memory rejection |
| [antfu/skills-npm](https://github.com/antfu/skills-npm) | `9e4e5df83a5909fc9654d50e0aad94f81bcae93c` | superseded | README explicitly deprecates package in favor of skills sync | Skill discovery | Inspect successor CLI before adoption |
| [storytold/filmcraft](https://github.com/storytold/filmcraft) | `b0e2a6a46797d32d15684f735d084096669d8302` | pilot | Rust NLE targeting native and WASM | Production studio | Offline editable project and verified render |

## Durable checkpoint

- Verified: read operator, execution, resume, discovery and native skill index; inspected ten upstream READMEs.
- In progress: full user-supplied URL inventory, deduplication and repository-by-repository assessment.
- Pending: source trees, exact commit pins, license and dependency audit, existing upstream catalog reconciliation, executable pilots and regression gates.
- Next: inspect remaining user-supplied repositories, beginning with Storytold suite, browser/device tools and official skill publishers. Add successor projects from README evidence. Record inaccessible repositories explicitly.
- Stop gate: every input has a disposition and evidence level; every proposed integration has a passing representative fixture and negative control before adoption. No merge until repository verification and review.

## Integration and later evidence

This is the dated first-batch research checkpoint, preserved as historical evidence rather than current delivery status. The later [160-repository metadata registry](upstream/registry.json) and its shards record the larger scoped audit; [runtime](upstream/runtimes.md), [skills and device QA](upstream/skills-device-qa.md), [memory and inference](upstream/memory-inference.md), [creative studio](upstream/studio.md), and [additional candidates](upstream/additional-candidates.md) contain the detailed notes. [Astra](upstream/astra.md) and [OpenAI](upstream/openai.md) supplement, but do not replace, the existing [canonical public reference register](astra-openai.md) and [executable metadata audit](../../evals/artifact-reference/README.md). Counts overlap across these reports and are not additive. No upstream install, runtime adoption, media redistribution, or new model benchmark is established by integrating these documents.
