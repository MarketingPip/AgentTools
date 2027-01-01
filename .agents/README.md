# Agent-discoverable skills

Open this repository in Codex and invoke a focused skill by name (for example, `$still-to-animation`). This is the canonical package index. Other agents can use their supported discovery mechanism or read the package directly from a full checkout. Check the [packaging contract](../docs/skill-packaging.md) before copying folders out. The older [catalog](../skills/README.md) is reference material, not an installation source.

| Skill | Job |
| --- | --- |
| [connector-routing](skills/connector-routing/SKILL.md) | Choose a verified, permitted connector, documented public read or equivalent fixture. |
| [task-memory](skills/task-memory/SKILL.md) | Recall, correct and expire sourced project facts offline. |
| [native-capability-map](skills/native-capability-map/SKILL.md) | Check the active host and select a portable fallback. |
| [fetch-workbench](skills/fetch-workbench/SKILL.md) | Verify pinned inputs across an approved fetch and storage boundary. |
| [bounded-reviewer](skills/bounded-reviewer/SKILL.md) | Calibrate one approved model review with a local answer check. |
| [evidence-review](skills/evidence-review/SKILL.md) | Test claims against receipts and decide whether to revise, retry or stop. |
| [skill-discovery](skills/skill-discovery/SKILL.md) | Search local packages, pinned public paths, skills.sh and GitHub. |
| [decision-lab](skills/decision-lab/SKILL.md) | Challenge explanations and compare feasible choices under uncertainty. |
| [game-studio-qa](skills/game-studio-qa/SKILL.md) | Build and verify a playable slice, with actual input and negative controls. |
| [artifact-reference-research](skills/artifact-reference-research/SKILL.md) | Find public reference artifacts and turn them into original, testable workflows. |
| [production-studio](skills/production-studio/SKILL.md) | Plan, assemble, verify and archive a production with editable sources. |
| [still-to-animation](skills/still-to-animation/SKILL.md) | Turn approved images or sprite poses into layered animation. |
| [coding-agent-device-qa](skills/coding-agent-device-qa/SKILL.md) | Choose the right native browser or virtual device, then prove it works. |
| [spec-driven-tdd](skills/spec-driven-tdd/SKILL.md) | Turn the behavior into a Gherkin scenario and prove red → green → refactor. |
| [browser-user-journeys](skills/browser-user-journeys/SKILL.md) | Explore realistic keyboard, first-use, mobile and recovery paths. |
| [bounded-task-loop](skills/bounded-task-loop/SKILL.md) | Use a finite Ralph-style loop with visible state and a completion gate. |
| [work-coordinator](skills/work-coordinator/SKILL.md) | Assign and integrate independent work across any job. |
| [writing-workbench](skills/writing-workbench/SKILL.md) | Produce reviewed, usable writing for a real audience. |
| [extract-to-chart](skills/extract-to-chart/SKILL.md) | Extract authorized public or saved structured data and produce a verified chart. |
| [source-research-workflow](skills/source-research-workflow/SKILL.md) | Produce an auditable fact check or source ledger. |
| [health-recall-evidence](skills/health-recall-evidence/SKILL.md) | Verify Canadian product recall notices by exact public identifiers. |
| [finance-data-evidence](skills/finance-data-evidence/SKILL.md) | Verify and normalize observed Bank of Canada USD/CAD data. |
| [reasoning-checks](skills/reasoning-checks/SKILL.md) | Decide whether to use tools; verify consequential decisions and assumptions. |
| [capability-inventory](skills/capability-inventory/SKILL.md) | Discover host capabilities and distinguish presence from verified execution. |
| [skill-portability-audit](skills/skill-portability-audit/SKILL.md) | Audit portable skill metadata, references and runtime evidence. |
| [agent-operator](skills/agent-operator/SKILL.md) | Decide when to answer directly, act, verify, retry or hand off. |
| [web-table-chart](skills/web-table-chart/SKILL.md) | Python · Extract saved HTML into CSV and SVG offline. |
| [table-to-office](skills/table-to-office/SKILL.md) | Office · Generate editable XLSX and PPTX charts. |
| [document-export](skills/document-export/SKILL.md) | Writing · Export a checked PDF or printable HTML. |
| [dossier-video](skills/dossier-video/SKILL.md) | Video · Turn documented claims into narrated footage. |

| [paul-rand-design](skills/paul-rand-design/SKILL.md) | Apply Paul Rand principles and the 7-criteria rubric to identities and design critiques. |
| [rand-svg-logo-pipeline](skills/rand-svg-logo-pipeline/SKILL.md) | Engineer SVG logos against deterministic gates (one-color, fax, blur, micro-scale, economy, WCAG) and scalar M. |
| [design-laws-and-failure-modes](skills/design-laws-and-failure-modes/SKILL.md) | Audit UX with classic design heuristics and operational failure laws. |
| [karpathy-ralph-casino-ux](skills/karpathy-ralph-casino-ux/SKILL.md) | Tune behavioral game-UX mechanics with keep-or-revert loops under Ontario AGCO guardrails. |

The project follows the [Agent Skills format](https://agentskills.io/specification) and [Codex project skill layout](https://developers.openai.com/codex/skills/). For a maintained external skill, start with [the upstream catalog](../docs/upstream-skills.md).

## Validation

The prior 12-package baseline is documented in [the VM receipt](../docs/native-skills.md). The new health and finance packages have independent domain tests in [the evaluation index](../evals/README.md). The earlier reference-validator and malformed fixture results covered an older package set. Discovery proves registration, not useful behavior; run the skill’s executable examples separately.

<!-- vm-skills-port:start -->
## Ported vm-skills (120)

Verbatim ports of permissively licensed units from the vm-skills collection (Apache-2.0/MIT/MIT-0; licence text and attribution in each package's `LICENSE`, provenance in [THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md)). Catalog of all 995 source units: [docs/vm-skills/](../docs/vm-skills/).

| Skill | Job |
| --- | --- |
| [2ca4e30e-frontend-design](skills/2ca4e30e-frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making... |
| [4af84cf1-skill-creator](skills/4af84cf1-skill-creator/SKILL.md) | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize a... |
| [ad-budget-pacing](skills/ad-budget-pacing/SKILL.md) | Projects where ad spend lands by month end against an agreed budget, from month-to-date daily spend exports of Google Ads, Microsoft, Meta or LinkedIn, and p... |
| [ad-copy-writer](skills/ad-copy-writer/SKILL.md) | Reviews and writes ad copy that fits each platform's limits, built from what already wins in the account and what people actually search, for Google and Micr... |
| [ad-waste-finder](skills/ad-waste-finder/SKILL.md) | Finds where ad money is wasted and ranks it in dollars, from Google Ads or Microsoft Advertising search terms exports and Meta or LinkedIn ads exports. Use f... |
| [ads-drop-diagnosis](skills/ads-drop-diagnosis/SKILL.md) | Explains why ad results dropped or cost per result rose, from day-by-day or two-period exports of Google Ads, Microsoft, Meta or LinkedIn. Use for "why did r... |
| [ads-results-recap](skills/ads-results-recap/SKILL.md) | Writes a clear weekly, monthly or any-period results recap across Google Ads, Microsoft, Meta, LinkedIn and GA4 exports, for the owner, a boss or a client. U... |
| [agency-weekly-check](skills/agency-weekly-check/SKILL.md) | Triages every client account in one pass for an agency or anyone running many ad accounts, from a weekly manager account export, the client targets sheet and... |
| [algorithmic-art](skills/algorithmic-art/SKILL.md) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, gener... |
| [amazon-location-service](skills/amazon-location-service/SKILL.md) | Integrates Amazon Location Service APIs for AWS applications. Use this skill when users want to add maps (interactive MapLibre or static images); geocode add... |
| [benepass-reimbursement](skills/benepass-reimbursement/SKILL.md) | Submit expense reimbursements through Benepass (app.getbenepass.com). For users whose employer uses Benepass as their benefits platform. Handles login, benef... |
| [brand-guidelines](skills/brand-guidelines/SKILL.md) | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand co... |
| [bugs](skills/bugs/SKILL.md) | Show what Qlane found on a pull request or a recent test run — defects, failing and blocked cases, the steps to reproduce them and their evidence — then loca... |
| [business-plan](skills/business-plan/SKILL.md) | Build or extend a business plan, a budget, a forecast or a three-statement model (P&L, balance sheet, cash flow) in Layerz; add assumptions, formulas, driver... |
| [call-to-book](skills/call-to-book/SKILL.md) | Make a phone call to book an appointment or reservation. Checks calendar first, gets explicit consent before dialing, discloses AI identity on the call, and... |
| [cancel-unsubscribe](skills/cancel-unsubscribe/SKILL.md) | Cancel a subscription or unsubscribe from a service. Works from a description, a pasted charge line, a URL, or a photo/screenshot. Can also audit a full stat... |
| [canvas-design](skills/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art... |
| [conversion-tracking-check](skills/conversion-tracking-check/SKILL.md) | Checks whether conversions are counted right across Google Ads, GA4, Meta, LinkedIn and Microsoft from settings and report exports, or a page the user names,... |
| [cookie-consent-loss](skills/cookie-consent-loss/SKILL.md) | Checks whether a fall in Google Ads or GA4 conversions after a cookie banner change is lost measurement, not lost sales, from daily Google Ads, GA4, shop ord... |
| [cost-regression-check](skills/cost-regression-check/SKILL.md) | This skill should be used when a company that pays its AWS bill from a fixed monthly ceiling, often funded by credits, asks what a pull request or other infr... |
| [create-test-run](skills/create-test-run/SKILL.md) | Create a Kobiton test run from a test case or suite, then offer to monitor it. When the user gives only partial details (or just a test case id), fill the re... |
| [deepeval](skills/deepeval/SKILL.md) | DeepEval evaluation workflow for AI agents and LLM applications. TRIGGER when the user wants to evaluate or improve an AI agent, tool-using workflow, multi-t... |
| [deepeval-otel](skills/deepeval-otel/SKILL.md) | Export raw OpenTelemetry traces from an AI application to Confident AI's Observatory. TRIGGER when the user wants to send OpenTelemetry or OTLP traces/spans... |
| [deepeval-tracing](skills/deepeval-tracing/SKILL.md) | Instrument an AI application with DeepEval's native tracing so its behavior is visible in Confident AI. TRIGGER when the user wants to add DeepEval tracing o... |
| [docx](skills/docx/SKILL.md) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention o... |
| [drive-automation-session](skills/drive-automation-session/SKILL.md) | Drive an already-reserved Kobiton device from a natural-language intent. Opens an automation Appium session directly against the Kobiton WebDriver hub, runs... |
| [event-planning](skills/event-planning/SKILL.md) | Help plan an event — from a birthday dinner to a wedding. Scales to the size of the occasion. Handles venue research, guest lists, timelines, vendors, and bu... |
| [examples-skill-creator](skills/examples-skill-creator/SKILL.md) | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize a... |
| [file-expenses](skills/file-expenses/SKILL.md) | Help submit an expense or reimbursement on any platform. Detects the right tool (Benepass, Brex, Concur, Expensify, etc.), finds receipts, checks for duplica... |
| [file-form](skills/file-form/SKILL.md) | Handle small bureaucratic tasks — jury duty responses, parking tickets, passport renewals, DMV forms, permit applications, and other government or administra... |
| [financial-calculator](skills/financial-calculator/SKILL.md) | Run financial calculations and scenario comparisons — tax estimates, loan comparisons, retirement projections, rent vs. buy, investment scenarios, and more.... |
| [geo-campaign-consolidation](skills/geo-campaign-consolidation/SKILL.md) | Plans the merge of many small location campaigns (one per city, county, state or region) into a few regional campaigns, one pilot region at a time, from Goog... |
| [github-seo](skills/github-seo/SKILL.md) | Makes an open-source GitHub repo discoverable and safe to publish. Audits the repo name, description, topics and README for search, writes a search-ready REA... |
| [google-ads-audit](skills/google-ads-audit/SKILL.md) | Runs a Google Ads or Microsoft Advertising health check from exports or screenshots, covering conversion goals, bidding against data volume, networks, locati... |
| [google-ads-campaign-build](skills/google-ads-campaign-build/SKILL.md) | Plans a complete Google Ads Search campaign from a short brief, or from search terms and keywords that already convert, with settings, ad groups, exact and p... |
| [grocery-shopping](skills/grocery-shopping/SKILL.md) | Help order groceries for delivery. Concierge-style flow — store selection, occasion-based list building, budget tracking, and cart assembly. |
| [hire-help](skills/hire-help/SKILL.md) | Help find and book a service provider for a task — cleaning, handyman, moving, assembly, yard work, errands, etc. Searches TaskRabbit, Handy, Thumbtack, and... |
| [hz-android-2d-porting](skills/hz-android-2d-porting/SKILL.md) | Guides porting existing Android 2D apps to Meta VR and Horizon OS — input adaptation, panel layout, and design requirements. Use when adapting a mobile Andro... |
| [hz-api-upgrade](skills/hz-api-upgrade/SKILL.md) | Upgrades Meta VR apps to newer Horizon OS SDK versions — migration guides, deprecated API replacements, changelog. Use when updating SDK versions or fixing d... |
| [hz-immersive-designer](skills/hz-immersive-designer/SKILL.md) | Guides design of comfortable, intuitive VR/MR experiences for Meta VR and Horizon OS — comfort guidelines, interaction patterns, spatial layout, accessibilit... |
| [hz-iwsdk-webxr](skills/hz-iwsdk-webxr/SKILL.md) | Builds WebXR experiences for Meta VR and Horizon OS using the Immersive Web SDK (IWSDK) — ECS architecture, Three.js integration, spatial UI. Use when creati... |
| [hz-metavrx-layout-sdk](skills/hz-metavrx-layout-sdk/SKILL.md) | Build multi-window Meta Horizon OS experiences with the MetaVrx Layout SDK in Jetpack Compose or React Native. Covers framework selection, setup, anchoring,... |
| [hz-metavrx-ui-set](skills/hz-metavrx-ui-set/SKILL.md) | Builds app UI for Meta VR and Horizon OS with the MetaVrx UI Set, a Jetpack Compose component library and design system. Covers UiSetTheme, buttons, cards, c... |
| [hz-new-project-creation](skills/hz-new-project-creation/SKILL.md) | Scaffolds new Meta VR and Horizon OS projects after the build path is selected — Standard Android, Meta Spatial SDK, Unity, Unreal, or WebXR. Use when creati... |
| [hz-perfetto-debug](skills/hz-perfetto-debug/SKILL.md) | Analyzes Meta VR and Horizon OS VR performance using Perfetto traces — frame timing, CPU/GPU bottlenecks, render pass analysis. Use when profiling frame drop... |
| [hz-platform-sdk](skills/hz-platform-sdk/SKILL.md) | Guides integration of the Horizon Platform SDK for Meta VR and Horizon OS Android/Kotlin apps — achievements, IAP, users, leaderboards, presence, notificatio... |
| [hz-psdk-integration](skills/hz-psdk-integration/SKILL.md) | Guides interactive Horizon Platform SDK (PSDK) integration for Meta VR and Horizon OS Android/Kotlin apps — analyzes the codebase, recommends public platform... |
| [hz-quest-verify-first](skills/hz-quest-verify-first/SKILL.md) | MANDATORY pre-flight check before answering any question or writing any code related to Meta Quest VR headsets (Quest 2, Quest 3, Quest 3S, Quest Pro) or app... |
| [hz-react-native-expo](skills/hz-react-native-expo/SKILL.md) | Build and iterate on React Native apps for Meta VR / Horizon OS with Expo. Covers the fast dev loop — install Expo Go from the Meta Horizon Store, run a Metr... |
| [hz-simpleperf-debug](skills/hz-simpleperf-debug/SKILL.md) | Profiles Meta VR and Horizon OS application CPU performance using simpleperf — workload classification, CPU hotspot recording, kernel overhead measurement. U... |
| [hz-spatial-sdk](skills/hz-spatial-sdk/SKILL.md) | Builds spatial Android apps for Meta VR and Horizon OS with Meta Spatial SDK — ECS architecture, 2D panels, 3D objects, hybrid experiences. Use when creating... |
| [hz-store-pwa](skills/hz-store-pwa/SKILL.md) | Guides shipping a web app to the Meta VR and Horizon OS Store as a PWA/TWA — both 2D windowed panels and immersive WebXR/VR. Covers building the web app (IWS... |
| [hz-store-submit](skills/hz-store-submit/SKILL.md) | Guides end-to-end Meta VR and Horizon OS app submission to the Meta Horizon Store — build validation, store-readiness checks, asset preparation, upload, and... |
| [hz-unity-code-review](skills/hz-unity-code-review/SKILL.md) | Reviews Unity code targeting Meta VR and Horizon OS for performance issues, rendering best practices, and common VR pitfalls. Use during code review or when... |
| [hz-unity-device-readiness](skills/hz-unity-device-readiness/SKILL.md) | Audits a Unity project for Meta VR Glasses readiness across input and field of view — finds controller-dependent interactions such as OVRInput usage, recomme... |
| [hz-unity-face-tracking](skills/hz-unity-face-tracking/SKILL.md) | Drive ARKit-blendshape-rigged head/face models in Unity with the wearer's facial expressions on Meta VR via Meta Movement SDK (face tracking + A2E). Use when... |
| [hz-unity-fbx-import](skills/hz-unity-fbx-import/SKILL.md) | Ensures complete FBX URLs or absolute paths are used when importing external 3D models into Unity projects targeting Meta VR and Horizon OS. Use when adding... |
| [hz-unity-meta-core-sdk](skills/hz-unity-meta-core-sdk/SKILL.md) | Meta XR Core SDK (com.meta.xr.sdk.core) for Unity XR development. Use when setting up VR/MR projects, configuring OVRManager, adding OVRCameraRig, enabling p... |
| [hz-unity-meta-interaction-sdk](skills/hz-unity-meta-interaction-sdk/SKILL.md) | Meta XR Interaction SDK (com.meta.xr.sdk.interaction.ovr) in Unity. Use when adding ANY interaction to a Meta VR or Horizon OS scene - grab (hand, distance,... |
| [hz-unity-meta-mixed-reality-utility-kit](skills/hz-unity-meta-mixed-reality-utility-kit/SKILL.md) | Meta XR Mixed Reality Utility Kit (MRUK) (com.meta.xr.mrutilitykit) for Unity XR development. Use when working with Scene API data (rooms, walls, floors, fur... |
| [hz-unity-meta-movement-sdk-retargeting](skills/hz-unity-meta-movement-sdk-retargeting/SKILL.md) | Set up and tweak Meta Movement SDK (MSDK) retargeting for a character model. Use this whenever the user wants to retarget a humanoid FBX/prefab for Meta VR b... |
| [hz-unity-meta-quest-ui](skills/hz-unity-meta-quest-ui/SKILL.md) | Configures Unity UI for Meta VR and Horizon OS VR development — world-space canvases, TextMesh Pro setup, comfortable sizing, viewing distances, and interact... |
| [hz-unity-passthrough-camera-access](skills/hz-unity-passthrough-camera-access/SKILL.md) | Meta Quest Passthrough Camera Access (PCA) for Unity — access the forward-facing RGB cameras on Quest 3 / Quest 3S to feed Computer Vision and Machine Learni... |
| [hz-unity-placement](skills/hz-unity-placement/SKILL.md) | Ensures accurate object placement in Unity projects targeting Meta VR and Horizon OS by using Renderer and Collider bounds when objects are added, moved, or... |
| [hz-unity-platform-sdk](skills/hz-unity-platform-sdk/SKILL.md) | Guides integration of the Horizon Platform SDK for Meta VR and Horizon OS Unity/C# apps — achievements, IAP, users, leaderboards, challenges, presence, notif... |
| [hz-unity-project-analyzer](skills/hz-unity-project-analyzer/SKILL.md) | Analyzes, documents, and maintains a living `.agent-docs/` knowledge base for Unity projects targeting Meta VR and Horizon OS. Use when the user asks to scan... |
| [hz-unity-sdk-upgrade](skills/hz-unity-sdk-upgrade/SKILL.md) | Upgrades Unity projects between Meta XR SDK versions for Meta VR and Horizon OS. Use when moving from Oculus Integration or older com.meta.xr packages, resol... |
| [hz-unity-tmp-resources](skills/hz-unity-tmp-resources/SKILL.md) | Imports and configures TextMesh Pro Essential Resources for Unity projects targeting Meta VR and Horizon OS. Use when setting up TMP UI, fixing missing TMP m... |
| [hz-vr-debug](skills/hz-vr-debug/SKILL.md) | Debugs Meta VR and Horizon OS VR, MR, and Android applications using the metavr CLI — view logs, capture screenshots, and diagnose common issues. Use when tr... |
| [hz-xr-simulator-control](skills/hz-xr-simulator-control/SKILL.md) | Routes Meta VR and Horizon OS simulator work to the right `metavr` command group, and drives a running Meta XR Simulator via `metavr xrsim` — runtime, device... |
| [hz-xr-simulator-install-and-configure](skills/hz-xr-simulator-install-and-configure/SKILL.md) | Installs and configures the Meta XR Simulator for testing Meta VR and Horizon OS apps without a physical device. Use when installing the simulator or integra... |
| [instrument-data-to-allotrope](skills/instrument-data-to-allotrope/SKILL.md) | Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV. Use this skill when scient... |
| [internal-comms](skills/internal-comms/SKILL.md) | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenev... |
| [lead-gen-conversion-goals](skills/lead-gen-conversion-goals/SKILL.md) | Sets which Google Ads conversion actions are primary and which secondary for a business where a call or follow-up closes the sale, from the conversion action... |
| [learn](skills/learn/SKILL.md) | Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment.... |
| [mcp-builder](skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use whe... |
| [meal-delivery](skills/meal-delivery/SKILL.md) | Help order food timed to arrive at a specific time. Works backward from target arrival, suggests restaurants, builds cart, and monitors delivery. |
| [meshy-3d-generation](skills/meshy-3d-generation/SKILL.md) | Create or edit digital 3D assets with Meshy: models, textures, rigging, animation, and reference images. For physical printing, use meshy-3d-printing. |
| [meshy-3d-printing](skills/meshy-3d-printing/SKILL.md) | Generate or prepare models for physical 3D printing, including white or multicolor prints, Creative Lab products, sizing, and slicer handoff. |
| [meshy-openclaw](skills/meshy-openclaw/SKILL.md) | Create 3D models, textures, reference images, rigging and animation with Meshy, and prepare models for physical 3D printing: white or multicolor prints, Crea... |
| [meta-account-audit](skills/meta-account-audit/SKILL.md) | Audits a Meta (Facebook and Instagram) ad account end to end: whether each ad set can exit learning on its optimisation event, attribution settings, campaign... |
| [meta-ads-audit](skills/meta-ads-audit/SKILL.md) | Audits Facebook and Instagram ad accounts from Ads Manager exports, covering whether each ad set can learn on its optimisation event, attribution settings, b... |
| [meta-audience-overlap](skills/meta-audience-overlap/SKILL.md) | Finds Meta ad sets that aim at the same people: compares each active ad set's locations, ages, custom and lookalike audiences, exclusions and interests, flag... |
| [meta-budget-bid-review](skills/meta-budget-bid-review/SKILL.md) | Reviews Meta budgets and bid strategies: month-end pacing against the monthly budget, campaign or ad set budgets, budget spread against results, bid strategy... |
| [meta-campaign-build](skills/meta-campaign-build/SKILL.md) | Plans a complete Meta (Facebook and Instagram) campaign from a short brief: objective, optimisation event, budget and bid strategy, ad sets with audiences an... |
| [meta-creative-fatigue](skills/meta-creative-fatigue/SKILL.md) | Finds Facebook and Instagram ads that are wearing out: compares each ad's first and second half on CPM, link click rate, frequency and cost per result, adds... |
| [meta-lead-ads](skills/meta-lead-ads/SKILL.md) | Reviews and builds Meta lead ads (instant forms): cost per lead by ad and form, form type and questions against lead quality, how leads reach the CRM and how... |
| [meta-pixel-capi-check](skills/meta-pixel-capi-check/SKILL.md) | Checks a Meta pixel and Conversions API setup: whether each key event is received, browser against server counts, deduplication keys, event match quality and... |
| [metavr-cli](skills/metavr-cli/SKILL.md) | Provides the complete metavr (Meta VR CLI) reference for Meta VR and Horizon OS development — installation, device setup, command discovery, MCP server mode,... |
| [monitor-test-run](skills/monitor-test-run/SKILL.md) | Watch a running Kobiton test run and narrate it to the user: read the org''s live-remediation flag up front, poll the run until every execution is terminal,... |
| [monthly-close](skills/monthly-close/SKILL.md) | Monthly close and FP&A reporting in Layerz: import actuals from a ledger export, FEC, trial balance, bank or accounting export; map accounts to the model lin... |
| [multi-location-ads](skills/multi-location-ads/SKILL.md) | Reads ad results per branch, town or service area for one business with many locations, from Google Ads campaign, user location and asset exports. Use for "w... |
| [nextflow-development](skills/nextflow-development/SKILL.md) | Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when analyzing RNA-seq, WGS/WES, or ATAC-seq data—either local FASTQs o... |
| [offline-conversion-import](skills/offline-conversion-import/SKILL.md) | Turns a CRM or spreadsheet export of closed sales into a Google Ads offline conversion upload file by GCLID, checks every row first and reports how many are... |
| [paint](skills/paint/SKILL.md) | Paint an original image in a watercolor style by writing code, not by calling an image model. Use when the user asks you to draw, paint, sketch, or make a pi... |
| [pdf](skills/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multipl... |
| [phone-call-conversions](skills/phone-call-conversions/SKILL.md) | Decides which Google Ads call conversions should count for a business that sells by phone, from the call details and conversion actions exports, and sets the... |
| [portal](skills/portal/SKILL.md) | Build and sideload Android apps for Meta Portal devices (Portal, Portal+, Portal Mini, Portal Go, Portal TV) using metavr. Use when targeting Portal hardware... |
| [pptx](skills/pptx/SKILL.md) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presen... |
| [prescription-refill](skills/prescription-refill/SKILL.md) | Refill a prescription at a pharmacy. Works from a medication name, an Rx number, a photo of the bottle, or just "I'm running low." Confirms exactly what's be... |
| [public-frontend-design](skills/public-frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making... |
| [return-refund](skills/return-refund/SKILL.md) | Help return an item or request a refund from any retailer. Identifies the item, finds the return policy, navigates the process, and handles shipping labels o... |
| [review-and-fix](skills/review-and-fix/SKILL.md) | Review and fix a Layerz model: a check fails, the balance sheet does not balance, \"the numbers are wrong\", a model is not computable, verify that a refacto... |
| [run-automation-suite](skills/run-automation-suite/SKILL.md) | Run local Appium test scripts against Kobiton devices. Guides through app upload, device selection, capability parsing, and local execution. Use when the use... |
| [run-interactive-session](skills/run-interactive-session/SKILL.md) | Perform interactive testing on Kobiton devices using natural language. Translates user intents into CLI commands - WebDriver actions (find elements, type, cl... |
| [scenarios-and-cash](skills/scenarios-and-cash/SKILL.md) | Scenarios and cash flow in Layerz, for a budget, a forecast or a business plan: a base, upside and downside case, a fundraise or a delayed hire, runway, a ca... |
| [scientific-problem-selection](skills/scientific-problem-selection/SKILL.md) | This skill should be used when scientists need help with research problem selection, project ideation, troubleshooting stuck projects, or strategic scientifi... |
| [scvi-tools](skills/scvi-tools/SKILL.md) | Deep learning for single-cell analysis using scvi-tools. This skill should be used when users need (1) data integration and batch correction with scVI/scANVI... |
| [search-terms-cleanup](skills/search-terms-cleanup/SKILL.md) | Sorts a Google Ads or Microsoft Advertising search terms report into block, watch and promote-to-keyword lists, with match types and an overblocking check. U... |
| [self-hosted-llm-batch-inference](skills/self-hosted-llm-batch-inference/SKILL.md) | This skill should be used when a startup without a dedicated ML platform team needs recurring, latency-tolerant offline inference for a self-hosted 1B to 8B... |
| [setup-env](skills/setup-env/SKILL.md) | Set up Qlane testing for this repository — find or create its Qlane project, create or fix a test target, have the developer enter its variables and test cre... |
| [single-cell-rna-qc](skills/single-cell-rna-qc/SKILL.md) | Performs quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best practices with MAD-based filtering and comprehensive visualizati... |
| [sister-sites-overlap](skills/sister-sites-overlap/SKILL.md) | Finds and stops paid search overlap between sites or brands with the same owner, from each account's Google Ads search terms and auction insights exports. Us... |
| [slack-gif-creator](skills/slack-gif-creator/SKILL.md) | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users reques... |
| [start](skills/start/SKILL.md) | First steps with Layerz, for a first budget, forecast, business plan or cash flow plan: the first conversation, a workspace with no model yet, \"what can Lay... |
| [tag-manager-audit](skills/tag-manager-audit/SKILL.md) | Audits a Google Tag Manager container export (JSON) for duplicate or missing base tags, conversion tags on the wrong trigger, missing values, consent setting... |
| [test-local-changes](skills/test-local-changes/SKILL.md) | Test uncommitted local changes before opening a pull request. Asks Qlane to plan what should be tested for the current diff, then exercises those cases again... |
| [theme-factory](skills/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors... |
| [web-artifacts-builder](skills/web-artifacts-builder/SKILL.md) | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use... |
| [xlsx](skills/xlsx/SKILL.md) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing... |
<!-- vm-skills-port:end -->
