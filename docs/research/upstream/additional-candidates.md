# Additional and long-tail upstream candidates

Evidence level: pinned README review, not runtime tests. Exact pins and preliminary root-license evidence for user-supplied repositories are in [registry.json](registry.json) and its category shards. [Topic discovery](topic-discovery.json) records bounded search results and additional inspected candidates. A README or a search ranking is not permission to install or copy.

## Additional user-supplied repositories

| Repository | Fit and overlap | Next gate |
|---|---|---|
| [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | Source of application examples; do not install the collection as a framework. Existing agent lab already has archive examples. | Pin one licensed example, run on synthetic data, create independently specified transfer case. |
| [ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub) | Educational examples for RAG and agents; useful task inspiration. | Reproduce one tutorial against current APIs; independently check artifact. |
| [CopilotKit](https://github.com/CopilotKit/CopilotKit) | Agent-facing UI/shared state; optional for an application that needs it, not task-operator infrastructure. | Model-independent UI fixture with user approval, streaming state, error and retry. |
| [$12 Server Challenge](https://github.com/arjaythedev/twelve-dollar-server-challenge) | Fixed SQLite schema, 42 correctness checks, 1 vCPU / 2 GB target and scored latency/error gates; extract comparable benchmarking method without implying agent hosting throughput. | Use same fixture and resource cap; require correctness before performance; no benchmark-specific hardcoding. |
| [open-search](https://github.com/jacksonkasi1/open-search) | AI search-answer engine with external service dependencies; existing source-research already tracks provenance. | Compare claim/locator accuracy, dates, missing-source abstention and privacy on identical synthetic/public inputs. |
| [codebase-to-course](https://github.com/zarazhangrui/codebase-to-course) | Generates interactive HTML courses; complements writing workbench. | Original small repository with known modules; verify technical claims, quizzes and offline rendering. |
| [Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | Educational source, not a default mega-prompt. | Test one strategy at a time with same model and scoring. |
| [Agents Course](https://github.com/huggingface/agents-course) | Learning material and exercises; reference for agent lab. | Reproduce one exercise, verify tools and final output, then author transfer exercise. |
| [prompts.chat](https://github.com/f/prompts.chat) | Prompt inspiration catalogue; avoid blindly copying or loading thousands. | Select appropriate licensed prompt, remove unrelated instructions and test usefulness. |
| [system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools) | Do not ingest unverified private or leaked system instructions. Prefer vendor-approved documentation and public, licensed examples. | No import; research only documented behavior via benign experiments. |
| [Semaphore](https://github.com/semaphoreio/semaphore) | CI/CD alternative; current GitHub Actions and repository verification already provide release gates. | Use only for a demonstrated unmet requirement; rerun identical verification on a disposable repo. |
| [Tura v0.1.33](https://github.com/Tura-AI/tura/tree/v0.1.33) | Local coding harness advertises efficiency gains; benchmark against a fixed model and current agent kit, not marketing aggregates. Requested release ref recorded. | Compare identical isolated fixtures and budget, independent scoring, report wins/losses. |
| [yt-dlp/ejs](https://github.com/yt-dlp/ejs) | JS runtime support component for yt-dlp, not a video editor. Only for authorized media use. | Verify supported version/engine and permitted owned clip; preserve source rights and provenance. |
| [Deep Live Cam](https://github.com/hacksider/Deep-Live-Cam) | Face compositing has substantial misuse and consent concerns; not general studio dependency. | Defer; only consider explicit consent and original synthetic media with safeguards. |

## Newly discovered topic candidates

| Candidate | What to do |
|---|---|
| [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator/blob/8362686dd6f268744a2ba0f969ecc4833aa70614/README.md) | **Priority pilot.** Static quality/harness/security checks plus with/without-skill experiments. Tier 1 runs without model credentials (full scanner coverage depends on tools); Tier 3 needs prepared data and configured model/runtime. Compare keyless validation with existing skill-portability checks; inspect scanner/dependencies before installation. Do not create an external account or send private skills by default. |
| [Understand Anything](https://github.com/KnowifyLab/Understand-Anything/blob/964fd1f5ff5f825c3200d4c3826258c5fe23df89/README.md) | Project graph and navigation candidate. Compare with local file search using known-answer cross-file tasks; keep private repos local. |
| [Graphify](https://github.com/Graphify-Labs/graphify/blob/2229fd5871a460d383406b889fe3ba1f7108a418/README.md) | Shared codebase-context graph competitor. Test recall, freshness after a file change, cost and local execution. |
| [Giskard OSS](https://github.com/Giskard-AI/giskard-oss/blob/b643cfb6d8ce8093d4313ac3d6d9c08d804694d4/README.md) | Multi-turn testing/eval scanner; use synthetic approved cases rather than production probing. v3 is current; v2 not actively maintained. |
| [TruLens](https://github.com/truera/trulens/blob/498941a5d542fc281c9ea95eefb7cfbb157d3c12/README.md) | OpenTelemetry-based tracing and judge integration; compare with OpenLIT and existing evidence receipts. |
| [Langflow](https://github.com/langflow-ai/langflow/blob/28adacade959d86f06041b86154a5cdefc86b3f1/README.md) | Maintained visual workflow candidate now that Flowise is archived; compare on approved deterministic automation fixture, not full platform replacement. |
| [Tesseract.js](https://github.com/naptha/tesseract.js/blob/a1ca80d9e31c34512d0ded75ff8821ddcf3f2f91/README.md) | Browser and Node OCR, useful for archival images and receipts; measure character/word errors, bounding boxes and memory against current OCR. No need to transfer private images. |
| [raylib](https://github.com/raysan5/raylib/blob/0a770487ac6e84dd9c15f1fef7965b283c5e37e2/README.md) | Original game prototyping and native graphics candidate; test deterministic gameplay, input and asset ownership. |
| [Muse Animated Short Film](https://github.com/sonlovinbot-team/Muse-animated-short-film/blob/72561de52eb8e9ee240f5f79d0485e8d584912a8/README.md) | Muse production workflow reference. Compare editable scene, source ledger, caption and duration verification on original story; no automatic model spend. |
| [WeChat DevTools MCP](https://github.com/WaterTian/wechat-devtools-mcp/blob/e995d1f7d6da8e4dfb748ff638bb80eace4d51e5/README.md) | Optional device-specific developer automation using owned test Mini Program; no live account actions without permission. |
| [Coze Loop](https://github.com/coze-dev/coze-loop/blob/36b9796878604bc87e0fadd047dc27e89dfe8c26/README.md) | Agent lifecycle platform candidate; avoid duplicating Inspect and observability unless fixed tasks show better result. |

The topic sweep is not exhaustive: 20 results per ten queries, with 11 additional README snapshots verified at exact commits. Other search results are discovery leads, not audited or recommended installations. The OpenAI organization and Storytold suite receive separate reports.
