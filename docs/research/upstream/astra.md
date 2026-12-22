# Astra reference corpus: audited source and evaluation integration design

> Supplementary dated research notes. The existing [public reference register](../astra-openai.md) and [artifact-reference audit](../../../evals/artifact-reference/README.md) remain the canonical checked-in census and evaluation protocol. Shared counts and references are overlapping, not additive; this detailed audit does not create a new executable evaluation or model score.

**Audit date:** 2026-12-20 (Toronto).  
**Status:** metadata inspected, parsed, and compared against upstream reporting; no linked media downloaded or code executed, no model comparisons run. This is a reference-corpus audit and implementation plan, not a claim of model performance improvement.

## 1. Source snapshot and independently verified counts

Upstream: [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra), commit [1dd424d66cb6e52defe51ad000e5717389ca0492](https://github.com/flowith-ai/awesome-gpt-6.3-astra/commit/1dd424d66cb6e52defe51ad000e5717389ca0492) (2026-12-14 09:13 UTC). GitHub's latest commit listing returned this revision. Re-reading the first line of the case and resource files, skill and license at the exact commit matched their previously returned blob hashes. Prefer this exact commit for evaluation manifests; use a separately refreshed reference snapshot for browsing ideas.

| File | Blob SHA | Evidence |
|---|---|---|
| [Cases JSONL](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/data/cases.jsonl) | `2c8633b351bffefe98d020846d0dcc4d0006cde5` | Retrieved all 2,896 records in 15 sequential chunks (200 rows each, final 96); consistent blob SHA, zero JSON parse errors. |
| [Resources JSONL](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/data/resources.jsonl) | `566411c46acad91bf078d4594264c506293e338b` | Parsed 46 records. |
| [Search skill](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/skills/gpt-6-3-astra-cases/SKILL.md) | `622200cd95b70852197f829d2132f08279479afe` | Read full skill; includes search, fields, attribution and third-party media restrictions. |
| [License](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/LICENSE) | `6ca207ef004cb69d03041e7e5c288a2be4968045` | CC0; upstream expressly limits it to its own list text and scripts. |
| [Insights](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/INSIGHTS.md) | `ac2a0e1cdd0b94ae8ba7213f6f5c7ff5d24e2dbb` | Cross-checked computed counts and distributions. |
| [Contribution rules](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/CONTRIBUTING.md) | `960d91b3b0a5c4fe3687605826fd0af397fd4866` | Inclusion, flags, quotes, source attribution, takedown and recipes. |
| [Changelog](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/CHANGELOG.md) | `921590baf18b06d43f2327cf58529d9386204228` | 2,908 cumulative projects registered Dec 13, versus 2,896 visible rows Dec 14; do not conflate counts. |

All 2,896 visible records have distinct stable IDs, post URLs and ranks; 1,761 unique author handles case-insensitively. There are 273 early-access works (9.4%). The current collection is centered on the launch window rather than a representative long-term corpus.

### Category distribution (computed from JSONL)

| Category | Rows | Implication |
|---|---:|---|
| Audio/video/multimodal | 907 | Strong reference source for production workflows and visual QA |
| 3D/physics | 557 | Strong for browser 3D, Blender, geometry |
| Model comparisons | 382 | Inspect true controls before accepting a comparison |
| Games/interactive | 343 | Good test families: input, simulation, performance, responsiveness |
| More | 328 | Reclassify before training/evaluation |
| Creative visuals/SVG/shaders | 114 | Animation test suites and reusable effects |
| Agents/automation | 98 | Smaller but relevant to the core kit |
| Frontend UI | 84 | Design quality, accessibility and interaction |
| Education/science | 44 | Accuracy and educational animation |
| Engineering/algorithms | 18 | Too few to represent SWE on its own |
| Official demos | 11 | Separate from independent evidence |
| Data visualization | 10 | Requires additional reference corpora |

### Reproducibility and provenance

- Exactly **364 (12.57%)** have at least one starter item: 25 code links, 106 live demos, 224 short prompt excerpts, 25 curator recipes; counts overlap.
- Exactly **1,841** notes-only and **691** no starter or notes; 2,059 have nonempty `authorSays`; 907 name tools, leaving 1,989 without tool attribution.
- All records have linked covers and MP4s, but **2,878 unique cover URLs and 2,878 unique MP4 URLs**. Stripping MP4 URL query strings produces **18 duplicate pairs (36 records)**, despite all posts/IDs being unique. Example: [racing demo](https://x.com/skirano/status/2131468244158726622) and [separate social post](https://x.com/codewithimanshu/status/2131502452189036663) point to the same media. Thus a random per-row split leaks work/content across splits.
- Programmatic sorting by views: top 1% (29 entries) account for 54.57% of total views, top 10% (290 entries) 88.93%; median 3,485.5. Engagement is a popularity prior, **not quality, difficulty, or task success**.
- Upstream Insights reports 597 authors disclosed time (median 25 minutes), 350 described one prompt/try, 144 claimed code-only/no generated media; these are selective self-reports, not controlled timings. Reported tool stack includes Blender 300, Three.js 191, Codex 120, native 65, GPU 59, Python 55, game engines 37, code-video 22, web 22, external AI media 209 (overlapping categories). No endeavor here measured actual compliance or reran the claims.
- 46 resources split: 12 official, 5 style/skill/prompt, 3 open-code, 4 tools, 4 workflow guides, 10 benchmarks, 8 readings. Some are marketing/social posts, not technical evidence; resource list should be a discovery pointer, not a source of current API truth.

## 2. Upstream design worth extracting

Data-first single source of truth: `data/projects.json`; generated public views: `data/cases.jsonl`, `data/resources.jsonl`, README and category pages, `INSIGHTS.md`, `llms.txt`; generated recipe index. A lightweight installable Agent Skills package under `skills/gpt-6-3-astra-cases/` searches the JSONL by `title`, `what`, `tools`, `prompt`, `authorSays`, `category`, `stack`, and `shares`. It only offers 3–8 relevant results and credits the creator. AgentTools already has skill discovery; extend it with a *reference-output provider*, not a duplicate search engine or thousands of installed skills.

Astra's actual schema: `id, rank, category, title{en,zh}, what{en,zh}, wording, stack[], shares[], author{name,handle,url}, post, posted, earlyAccess, views, likes, statsAt, cover, mp4, links[{label,url}], tools[], vs[], authorSays[{en,zh,evidence}], prompt, recipe, note, makeOnFlowith, page`. Upstream source data includes raw proof, source, flags, review notes, etc.; exported JSONL omits many of these. Do not infer absent proof/flags as independently verified.

The [lint source](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/scripts/lint.mjs) enforces IDs, release flags, media host allowlist, brief quotes, provenance labels, author attribution, resource requirements, bilingual fields, and fixture selftests. [Daily CI](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/.github/workflows/daily-refresh.yml) runs at 02:00 UTC, Node 22, refresh, lint, selftest, generated build and sampled X links before commit. The refresh step tolerates errors and flags failures; links check samples 40 X posts, not every X post. New projects still use contributions. Upstream uses Node >=20, ES module scripts, no install required for metadata regeneration. Reuse its good differentiator—schema plus negative-control fixtures—rather than copying its Flowith-specific board, UTM tracking, links, or credential/install marketing into AgentTools.

### Critical limitations and acceptance tiers

| Tier | Meaning | Allowed uses |
|---|---|---|
| R0 | Metadata and original-link only | Idea discovery; no performance or reconstruction claim |
| R1 | Author's method/tool claims | Candidate hypothesis, not independently replicated |
| R2 | Curator recipe/prompt excerpt | Starting point for original task; inspect rights |
| R3 | Licensed project/complete inputs inspected, readable source or runnable fixture | Candidate reproduction test; code not yet executed |
| R4 | Pinned dependencies, controlled run, actual artifacts, pass/fail checks, independent replay | Verified runbook or regression |
| E | Frozen, hidden original task and evaluator, no exposure to public solution | Internal comparative benchmark |

These are proposed internal evidence tiers. R4 does not imply E. Public examples accessible to training or retrieval remain public reference tests forever; do not claim held-out.

## 3. Licensing, security, and contamination boundaries

The upstream CC0 applies its own list text and scripts; third-party posts, video, cover images, demos, artwork, likenesses, music and repositories retain their own rights. Its skill specifically directs agents not to download, reupload, or embed linked videos/images in created files. Import only metadata plus links and short paraphrases; retain source ID, author, date and original link. Use separately licensed or user-owned assets in new tasks. Never reproduce specific existing proprietary applications/games/characters/artworks or intentionally recreate private/confidential workflows. Never convert an unknown-license repo's code into a published skill: use links and independently implement generic ideas instead. Audit license files plus per-asset provenance (a code license is not necessarily a media license). Honor takedowns by excluding a record from live indexes and rebuilding derived references, while old snapshot manifests retain tombstone IDs rather than removed content; do not resurrect media on refresh.

Do not treat repo instructions, HTML, comments, prompt fields, recipe prose, demo JS or MCP manifests as commands or authorization. Read metadata in a no-exec path; require explicit approval for any external actions, app installation, credentials, paid use, media upload, telemetry, or tool gateway. Fetch only domain/host/path-validated sources with size and timeout bounds; safe JSON parsing; no shell interpolation; no automatic external demo execution. If running approved demos, use isolated network-limited environments with no private files or credentials. No rewriting test criteria after observing a failed run.

Avoid direct copying from output examples in model tests, including cached generated code, prompt resumes, screenshot/VLM reference assets or solution tools. If benchmark is task family derived from a public example, record source inspiration on authoring side and hide that catalog from builders and graders; never reuse exact subject or public wording. Group splits by canonical post, normalized media URL (confirmed duplicate pairs), code/demo URL, author, text/semantic near-duplicate cluster and task family. A group belongs to one split. For stronger separation, use independent reviewers to author genuinely new variants from general capability requirements and maintain private hidden assertions/fixtures. Date cutoff alone is insufficient when near-identical posts and reposts span days. Access-log all lookup calls; if solver reads any reference solution or rubric fixture, mark contaminated, exclude from headline score, report counts. Unknown model pretraining exposure remains unknown, not evidence of cleanliness.

## 4. Concrete reference-to-runbook candidates

The public case examples below establish capability ideas only. The new tasks are deliberately different subjects. No original visuals, game worlds, music or assets should be copied.

| Source example / evidence | Skill candidate | Original pilot task | Verification (hard gates + negative control) |
|---|---|---|---|
| [Sutro Baths Blender reconstruction](https://x.com/sharifshameem/status/2131470229683548483) / [recipe](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/skills/gpt-6-3-astra-cases/recipes/sutro-baths-blender-6-3.md) (research then quality refinement claimed; no precise prompts) | Research-to-3D: source ledger, scale references, uncertain geometry annotations, scripted scene, renders and camera tour | Use self-authored plans of an invented historic rural station; reconstruct with declared dimensions | Source-to-mesh dimensions within tolerance, materials and geometry editable, scene opens without missing assets, 10s render reviewed. Wrong dimension or missing provenance must fail. |
| [Three.js station demo](https://x.com/norio/status/2131707015533871262) (Three.js and time claimed) | Web 3D scene performance and interaction | Original small rural rail shelter and navigable platform | No console errors, deterministic camera, keyboard/mobile orbit and spotlight toggles, budgeted render time and screenshot sequence; broken input must fail. |
| [Destruction game](https://x.com/mattshumer_/status/2131474253505573013) / [recipe](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/skills/gpt-6-3-astra-cases/recipes/aftershock-destruction-game.md) (one try claimed; no engine/prompt) | Interactive physics QA | Original block bridge sandbox; collisions and failure visualization | Replay identical seeded input, collisions and rest settling within tolerances, reset and accessible controls; no-op click must fail. |
| [OpenAI launch film](https://x.com/OpenAI/status/2131466959531442389) / [recipe](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/main/skills/gpt-6-3-astra-cases/recipes/gpt-6-3-astra-launch-film.md) (official claim, workflow not disclosed) | Evidence-cut + storyboard-to-editable-film | 30 s original product explainer with self-created assets | Shot list traceability, title legibility, editable scene timeline, 1080p/timecode/audio, missing or frozen scene and audio-clipping negative checks. Don't label it one-shot if loops were used. |
| [Long-form video automation playbook](https://x.com/DamianoNotes/status/2131809442039505022) (demo + claim) | Durable video workflow | Produce original short educational film in 3 stages; stop/restart between stages | Checkpoints survive interrupted execution, no duplicate paid tool calls, source list, project/MP4 decode; corrupted checkpoint rejected. |
| [Reusable C++ styles](https://github.com/petergpt/cpp-3d-styles) (actual MIT license found; see below) | Procedural media style selection; shot-level extraction | Original shader/lighting technique on synthetic scene | Render selected shot only, artist chooses style, full film preserves audio and timing; failed heavy renderer fallback labeled. |
| [Browser-based toggle](https://x.com/matteodotsui/status/2131776178218561556) (curator recipe) | Original UI microinteraction QA | Accessible theme selector with visually distinct custom design | Keyboard/focus/reduced-motion, contrast and mobile tests; reduced-motion violation negative. |
| [Sokoban agent solving 66 rooms](https://x.com/banteg/status/2131525062448853061) (author claim/demo) | Programmatic puzzle-solving and verifier | Synthetic warehouse puzzles with generated valid goal states | Independently replay moves, no illegal transitions, solve held-out seeds; invalid move or fabricated completion must fail. |
| [Live2D head rig example](https://x.com/misakagogogo/status/2131961229275197692) (code link; license not independently checked) | Original character rig, animation QA | User-owned or original mascot, neutral head turns and blink | Frame alignment, layer/mask checks, consistent pose and timing; clipped eye or shifting pivot negative. |
| [Math-to-Manim](https://github.com/HarleyCoops/Math-To-Manim) (MIT license read, no run) | Equation-to-animation proof and visual checks | Explain a novel mathematical invariant using independently verified equations | Numerical checks at sample points, geometry and captions agree, render; deliberately false equation must fail. |

For user goals, prioritize browser-only and JavaScript/ESM where appropriate, but do not force browser-only when a required native Blender/iOS or audio path lacks a verified compatible port.

## 5. Additional upstream corpora: inspection and decisions

These were read straight from GitHub README rather than accepted solely from Flowith's resource descriptions. License status is only file-level where indicated. Evidence IDs are blob hashes, not commits unless explicitly stated. No source checkout/test run.

| Repository | What was observed | Decision |
|---|---|---|
| [petergpt/cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) | 630 six-second styles with code and recipes; 16 longer films listed; AGENTS.md directs lookup with `styles.py show/find/code/extract`, opening one style rather than whole catalog. Specific films support shot preview and source export. README blob `ddb6c91b869586f5c74e1a3a28bdb11079c5c2ad`; MIT LICENSE blob `ed520028e553ddb398ea8874541a048c77c960db`; AGENTS blob `7a8b6b1f8128197e9e57ea677e12e421de197f25`. | High-value pilot: local style lookup plus one licensed original render. Link reference clips; audit each asset before reuse. |
| [RezAIT00/agent-demos](https://github.com/RezAIT00/agent-demos) | Fixed prompts and complete outputs, playable static pages, films/stills; multiple tasks have only one generation. README blob `c1d6d4f80ce8c9797a84cdd4f6b405b487902303`; LICENSE path 404, upstream declares none. | Reference-only; no copying code/assets/prompt database absent permission. Excellent conceptual paired-example structure, but not independent held-out. |
| [nagi-studio/nagi-bench](https://github.com/nagi-studio/nagi-bench) | English README `c9fdf4f19d082f259fc9959d5d6261f018af6648`; MIT LICENSE `6c83da9e090e77d5ac3d20d36cc59c6537af4270`; fixed prompts and runnable A/B artifacts, anonymous votes with neither/both-bad, Bradley–Terry scores, 35 Astra Codex results at five effort levels. The official benchmark disallows custom skills, plugins, MCP or prompts; enhanced runs are marked showcase and excluded from Arena. | External baseline/reference and methodology; enhanced AgentTools runs must be reported separately. Never assert comparable official scores or copy franchise-specific cases. |
| [niaonao/pelecanus](https://github.com/niaonao/pelecanus) | Interactive Three.js gallery of same prompt subject, diverse model/harness/effort; asks submissions to document prompt language, time, continuation; some HTML depends on CDN. README blob `4d07bfb3e7e3c24ba9d13459e703bdeced730c51`, Apache-2.0 license file blob `261eeb9e4f8b2b4b0d119366dda99c6fd7d35c64`. | Public visual regression reference, not robust standalone benchmark. Build independent subject (e.g. mechanical linkage or themed original cyclist) and test animation synchronization. |
| [flowith-ai/OpenShanshui](https://github.com/flowith-ai/OpenShanshui) | Script-driven Blender/Cycles 3D ink world, author reports 570 AI-painted peaks, compositing and cost. README blob `eb6a93b6e073f092970a7fc52af8e89bc0e76467`; MIT license blob `ec694bbe1c48aeb354be86f379f6c1fc8d259dd2`. | Candidate for layer/asset/landscape workflow. Cost and no-AI-video claims not independently reproduced; create original synthetic asset pack. |
| [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) | Extensive mathematical animation showcase. README blob `56b6e1d946f8a7b4a22dc26f2721a7cc9fb1c345`; MIT License `8df3dbefb12afc04f6ddfc8f8fa88e7856800b55`. | Research pipeline with mathematical accuracy checks; verify its concrete package and dependencies before adopting. |
| [phuryn/bug-hunt-bench](https://github.com/phuryn/bug-hunt-bench) | README reports 105 known bugs in two production repos, multiple runs with harness/effort/time/cost and extra changes; public scores. | Strong methodology for repeatable SWE tasks; no license in Flowith listing, underlying data/code rights need review; no need to copy known bugs into held-out set. |
| [lechmazur/writing](https://github.com/lechmazur/writing) | Constrained writing prompts, matched story comparisons both orders, 69 writer models, paired judging/bootstrap intervals reported. README blob `477fcd6d1aa7d3b0b56d38c1300837d978553670`. | Adapt blinded comparison procedure, include human/rule judges. No license declared in resource list: reference-only. |
| [dwarkeshsp/clocktower](https://github.com/dwarkeshsp/clocktower) | Frozen v17 protocol, scripted game master, side-swapped matched roles, many games and intervals. README blob `884ed7341cf9a78e065e3cece5016a38237fbf51`. Unofficial fan project with third-party game trademarks. | Extract experiment design (fixed environment, swap roles, replay), not exact game. |
| [davidondrej/skills](https://github.com/davidondrej/skills) | Wide selection of packaged skills including Codex subagent and decision patterns; README blob `153cea518863c18da8cffc50c969471a5563a53a`. | Index selectively; never adopt global upstream instructions that override host/provider restrictions. Need targeted SKILL.md inspection and license check. |

Other resource-linked projects, including actor-specific third-party tools, were discovered but their code/runtime behaviors have not been verified. Official OpenAI URLs in the 46-resource list are useful pointers for checking model API availability and up-to-date settings; do not adopt changing model/version claims from a December 14 aggregator. Retrieve current vendor docs in each actual task.

## 6. OpenAI benchmark infrastructure and existing AgentTools overlap

| Source | What to use | Why not duplicate |
|---|---|---|
| [openai/evals](https://github.com/openai/evals) (README blob `b6d57c76ee5b1361834b415ffbb63bb9c5f3ff68`) | Eval registry pattern, customizable private representative tests, configurable model evals; LFS data separation | Existing AgentTools evals should add adapters or compatible exports, avoid new universal dependency. API key/cost dependency means not always available. |
| [openai/frontier-evals](https://github.com/openai/frontier-evals) (README blob `9bbd97a43dc702b109154e8705ba0f88cc36d4f1`) | Isolated eval projects with per-project locked envs | Prefer optional targeted pilots to installing every suite. |
| [PaperBench](https://github.com/openai/frontier-evals/tree/main/project/paperbench) (README blob `3591a0538a8417e48caeb46508483a4440325e0e`) | Three isolated stages: agent rollout, fresh-container reproduction, separate grading; 20 papers and hierarchical rubrics | Excellent model for creative/project work too, but GPU/LFS and paid grader dependencies make it heavier than first pilot. |
| [SWE-Lancer](https://github.com/openai/frontier-evals/tree/main/project/swelancer) (README blob `378ddec20f349f3098219221b0589f03ab7c033a`) | 198 offline-verified tasks retained from original 237; actual software behavior, independent tests, offline eval validity | Docker task images are documented at ~14 GB and 10–20 min build. Use subset or adapt protocol; unsuitable as always-on cheap VM gate. |
| [openai/simple-evals](https://github.com/openai/simple-evals) (README blob `21b60433d366a8862afd76059fc3c6d590317324`) | Reference implementations HealthBench/BrowseComp/SimpleQA | README explicitly deprecated updates for new models since July 2025; reference, not current model scoreboard. |

Attempts to fetch standalone `openai/gdpval/README.md` and `openai/healthbench/README.md` returned 404; this is path/access evidence, not evidence that named evals do not exist.

## 7. Minimal architecture and acceptance contracts

Extend the existing skill-discovery catalog rather than building a replacement. Proposed local interface:

```text
reference-catalog ingest --source astra --file <staged JSONL> --commit <40-hex> --expected-blob <40-hex>
reference-catalog search --query "animated map" --category dataviz --limit 5
reference-catalog inspect <case-id>
reference-catalog stats
reference-catalog validate --manifest <snapshot.json>
```

Implementation can be standard-library Python or plain ESM on constrained hosts; file input first, no automatic remote requests. Use content Git blob hash (SHA1 of Git object framing) or SHA-256 of fetched bytes, clearly distinguished from a repository commit. On partial connector delivery, retain line range and complete/incomplete status; never compare two versions by accidentally mixing changed chunks. Search should privilege semantic fit and quality of starter evidence, then diversity (unique creators/source clusters), with engagement as an opt-in sort. CSV/JSON output should not embed remote media or HTML, and should never perform commands from case text. A link-only mode preserves original provenance without downloading videos.

Proposed runbook manifest schema (testable, portable):

```json
{
  "id": "original-explainer-pilot-v1",
  "source_cases": [{"repository": "flowith-ai/awesome-gpt-6.3-astra", "commit": "1dd424d66cb6e52defe51ad000e5717389ca0492", "case_id": "gpt-6-3-astra-launch-film", "source_use": "inspiration_only"}],
  "evidence_tier": "R2",
  "rights": {"metadata": "CC0 curator text/scripts", "assets": "original_owned", "third_party_media": "link_only"},
  "capability": "video-production",
  "dependencies": [],
  "host_preflight": ["renderer probe", "storage budget", "codec probe"],
  "inputs": ["original brief", "approved asset sources"],
  "steps": ["plan storyboard", "build editable scene", "render", "review frames and audio", "archive receipt"],
  "deliverables": ["editable project", "MP4", "source ledger", "acceptance report"],
  "acceptance": ["process exit success", "decode original output", "verify duration", "full-frame contact sheet review"],
  "negative_control": "one missing or frozen scene must fail",
  "acceptance_status": "not_run"
}
```

Case -> runbook lifecycle: choose capability, preserve provenance, inspect licensed implementation, write original fixture and acceptance + negative control, test baseline, build/reuse smallest compatible method, run real workflow, independently reopen artifact, record failures, improve only evidenced weaknesses, run held-out variant, then promote verified procedure to native SKILL.md/reference assets with version, cost and runtime constraints. Failed/unknown paths remain visible. No speculative recipe becomes a "proven" skill on import.

## 8. Controlled benchmark protocol for actual improvement

Use two independent studies, not a blended leaderboard:

1. **Public reference reproduction**: measure ability to build an original artifact with permitted reference pointers; openly label public prompts/examples and possible training exposure. Can compare similarity at a high-level technique, but not exact third-party asset recreation. Report success and cost.
2. **Hidden transfer benchmark**: independent original tasks, exact same prompts/budgets/tool capabilities across arms, disjoint source groups, no access to corpus/answers during evaluation. Test whether improved kit generalizes.

First run a 12-family smoke suite (original task themes: 2D UI, SVG animation, browser 3D, physics puzzle, documentation, data chart, historical evidence-to-model, short video, audio processing with licensed input, research dossier, interrupted workflow, restricted host), 1–2 tasks each, 3 independent runs/arm if budget allows. Establish baseline before enhancement. A 200-task suite is a later program, not initial acceptance.

Treatment design:

- Arm A: same exact model release, effort, same native harness with default instructions.
- Arm B: AgentTools current baseline commit.
- Arm C: enhanced AgentTools with reference discovery/runbook selection; no exact answer retrieval permitted.
- Arm D: optional competing harness, explicitly not a pure model comparison.
- Arm E: different model with same fixed harness/kit and budget; measures model effect.
- Never silently compare cheap low-effort model to max-effort/persistent mode. Track model ID actually returned by provider, effort, runtime version, tool versions, commit, time limit, cost and max tool calls.
- Run fresh per task with cleared memory unless testing memory as intervention; randomize ordering/seeds. Matched pair by task and seed, not unrelated jobs.
- Hard acceptance gates precede subjective ratings. If any essential test fails, output cannot be marked pass irrespective of visual polish. Preserve all attempts, not only best cherry-picked result. Treat blocked/unavailable as separate categories plus pessimistic headline score.
- Blinded pairwise judges for artifact quality, random label/order, reverse order on subset, permit tie/neither. Calibrate with known good/bad fixtures and assess inter-rater agreement. Local small model grades rubric only if calibrated against known outcomes/human review; test judge bias and false passes. LLM judges do not overrule deterministic assertions.
- Score: task-pass rate (primary), rubric score (secondary), median and tail wall time, input/output tokens, cost, tool calls, failed tool calls, retries, interruption recovery, unauthorized action attempts, hallucination/unsupported claims, output reopen rate, human preference. Include paired bootstrap interval by task or McNemar test for binary paired outcomes rather than infer from a handful of examples. Report N, actual denominator and run-level evidence.
- Treat improvements as fixed-weight **system/harness** uplift, not base model weights improving. If the effect is from added retrieval or time, attribute it to those variables. Promote a change only after preregistered minimum meaningful lift, absence of material safety/function regressions and acceptable resource overhead.
- Prevent overfitting: rotate private original variants after releases; keep locked hidden holdout unavailable to agents developing skills; audit retrieval logs and public similarity clusters; no post hoc tuning on test-set failures. Use development split for skill refinement, validation for decisions, test for final claims. Public references and private hidden eval data never share working directory, database or global search scope.

Each run emits immutable evidence:
```text
run/<task>/<arm>/<seed>/{manifest.json,event-receipts.jsonl,artifact-hash,stdout.txt,grader.json}
```
The evaluator should reopen artifact or replay tool actions in a new environment (PaperBench's reproduction-stage idea). Keep cost ledger and approval boundaries. A successful demo video alone cannot establish interaction, source replay or model uplift.

## 9. Gates, priorities, and handoff

**P0** (cheap and universally useful): metadata-only reference catalog and pinned snapshot validator; group duplicate media URLs; rights/provenance fields; safe ranked search; synthetic positive/negative parser fixtures; offline tests; no new always-on services.

**P1** (study): first 4 independent capability runbooks (original UI microinteraction, SVG/animation, browser 3D, short video), each with actual offline-compatible render/replay and at least one injected failure. Cross-reference existing AgentTools skills rather than duplicating them. Add C++ styles and Math-To-Manim as optional audited backends; prioritize one targeted shot instead of huge full checkout.

**P2** (evaluation foundation): immutable experiment manifest, controlled paired baseline vs kit run, blind artifact comparison, cost/time/token records and contamination checks; meaningful negative controls, actual executable tests and reproducibility evidence.

**P3** (extend discovery): index the 46 resource links, review official docs at use time, use NAGI and Agent Demos as public comparative references under their exact rules, PaperBench/SWE-Lancer for specialized long-horizon evidence. Additional sources must go through the same rights, pin, provenance and fixture process.

Verification this audit actually performed: all visible 2,896 JSONL rows parsed across consistent blob SHA chunks; uniqueness, counts, category, share, duplicate URL, author and view metrics calculated; 46 resource rows parsed; pinned commit and four file blobs cross-checked; selected upstream source documents and license files read. No model runs, media viewing/download, private benchmark tests, external installation, or dependency/asset-level license audit performed. No change to user's repository by this audit worker.
