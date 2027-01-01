# vm-skills catalog — human index

Every unit from the vm-skills-and-plugins staging set, catalogued for the
AgentTools port. Machine-readable version: [`catalog.json`](catalog.json).
Descriptions for permissive units are short frontmatter summaries (truncated); HOLD units (proprietary / no-licence) carry original clean-room labels instead, with frontmatter withheld. No skill body text is reproduced here. See `cards-index.md`.

- Units: **995** (plugins 903, examples 76, public 16)
- Units with SKILL.md: **949**
- Plugin publishers: **120** identified by id prefix in staging path (+ 1 plugin unit with no publisher prefix)
- `.skill` archives (twins of directory units): **46**
- Licence data: merged licence data for 995 units from licence-classification.json.

## public (16 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `public/docx` | 62 | yes | `public/docx.skill` | permissive | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of… |
| `public/docx.skill` | 1 | no | `public/docx` | permissive | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of… |
| `public/file-reading` | 2 | yes | `public/file-reading.skill` | proprietary/custom | Clean-room card: File Reading — file handling workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `public/file-reading.skill` | 1 | no | `public/file-reading` | proprietary/custom | Clean-room card: File Reading — file handling workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `public/frontend-design` | 2 | yes | `public/frontend-design.skill` | permissive | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making c… |
| `public/frontend-design.skill` | 1 | no | `public/frontend-design` | permissive | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making c… |
| `public/pdf` | 12 | yes | `public/pdf.skill` | permissive | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple… |
| `public/pdf-reading` | 3 | yes | `public/pdf-reading.skill` | proprietary/custom | Clean-room card: Pdf Reading — document work workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `public/pdf-reading.skill` | 1 | no | `public/pdf-reading` | proprietary/custom | Clean-room card: Pdf Reading — document work workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `public/pdf.skill` | 1 | no | `public/pdf` | permissive | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple… |
| `public/pptx` | 59 | yes | `public/pptx.skill` | permissive | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presenta… |
| `public/pptx.skill` | 1 | no | `public/pptx` | permissive | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presenta… |
| `public/product-self-knowledge` | 1 | yes | `public/product-self-knowledge.skill` | no-licence-found | Clean-room card: Product Self Knowledge — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `public/product-self-knowledge.skill` | 1 | no | `public/product-self-knowledge` | no-licence-found | Clean-room card: Product Self Knowledge — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `public/xlsx` | 55 | yes | `public/xlsx.skill` | permissive | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .x… |
| `public/xlsx.skill` | 1 | no | `public/xlsx` | permissive | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .x… |

## examples (76 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `examples/algorithmic-art` | 4 | yes | `examples/algorithmic-art.skill` | permissive | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generat… |
| `examples/algorithmic-art.skill` | 1 | no | `examples/algorithmic-art` | permissive | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generat… |
| `examples/android-widget-builder` | 115 | yes | `examples/android-widget-builder.skill` | proprietary/custom | Clean-room card: Android Widget Builder — mobile apps workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/android-widget-builder.skill` | 1 | no | `examples/android-widget-builder` | proprietary/custom | Clean-room card: Android Widget Builder — mobile apps workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/artifact-emulator` | 16 | yes | `examples/artifact-emulator.skill` | proprietary/custom | Clean-room card: Artifact Emulator — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/artifact-emulator.skill` | 1 | no | `examples/artifact-emulator` | proprietary/custom | Clean-room card: Artifact Emulator — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/benepass-reimbursement` | 2 | yes | `examples/benepass-reimbursement.skill` | permissive | Submit expense reimbursements through Benepass (app.getbenepass.com). For users whose employer uses Benepass as their benefits platform. Handles login, benefit… |
| `examples/benepass-reimbursement.skill` | 1 | no | `examples/benepass-reimbursement` | permissive | Submit expense reimbursements through Benepass (app.getbenepass.com). For users whose employer uses Benepass as their benefits platform. Handles login, benefit… |
| `examples/brand-guidelines` | 2 | yes | `examples/brand-guidelines.skill` | permissive | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colo… |
| `examples/brand-guidelines.skill` | 1 | no | `examples/brand-guidelines` | permissive | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colo… |
| `examples/built-in-browser` | 2 | yes | `examples/built-in-browser.skill` | proprietary/custom | Clean-room card: Built In Browser — agent and browser tooling workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/built-in-browser.skill` | 1 | no | `examples/built-in-browser` | proprietary/custom | Clean-room card: Built In Browser — agent and browser tooling workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/call-to-book` | 2 | yes | `examples/call-to-book.skill` | permissive | Make a phone call to book an appointment or reservation. Checks calendar first, gets explicit consent before dialing, discloses AI identity on the call, and ad… |
| `examples/call-to-book.skill` | 1 | no | `examples/call-to-book` | permissive | Make a phone call to book an appointment or reservation. Checks calendar first, gets explicit consent before dialing, discloses AI identity on the call, and ad… |
| `examples/cancel-unsubscribe` | 2 | yes | `examples/cancel-unsubscribe.skill` | permissive | Cancel a subscription or unsubscribe from a service. Works from a description, a pasted charge line, a URL, or a photo/screenshot. Can also audit a full statem… |
| `examples/cancel-unsubscribe.skill` | 1 | no | `examples/cancel-unsubscribe` | permissive | Cancel a subscription or unsubscribe from a service. Works from a description, a pasted charge line, a URL, or a photo/screenshot. Can also audit a full statem… |
| `examples/canvas-design` | 83 | yes | `examples/canvas-design.skill` | permissive | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art,… |
| `examples/canvas-design.skill` | 1 | no | `examples/canvas-design` | permissive | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art,… |
| `examples/chrome-browser` | 2 | yes | `examples/chrome-browser.skill` | proprietary/custom | Clean-room card: Chrome Browser — agent and browser tooling workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/chrome-browser.skill` | 1 | no | `examples/chrome-browser` | proprietary/custom | Clean-room card: Chrome Browser — agent and browser tooling workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/claude-science-migration` | 1 | yes | `examples/claude-science-migration.skill` | no-licence-found | Clean-room card: Claude Science Migration — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `examples/claude-science-migration.skill` | 1 | no | `examples/claude-science-migration` | no-licence-found | Clean-room card: Claude Science Migration — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `examples/computer-use` | 2 | yes | `examples/computer-use.skill` | proprietary/custom | Clean-room card: Computer Use — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/computer-use.skill` | 1 | no | `examples/computer-use` | proprietary/custom | Clean-room card: Computer Use — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/deep-research` | 3 | yes | `examples/deep-research.skill` | no-licence-found | Clean-room card: Deep Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `examples/deep-research.skill` | 1 | no | `examples/deep-research` | no-licence-found | Clean-room card: Deep Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `examples/doc-coauthoring` | 1 | yes | `examples/doc-coauthoring.skill` | no-licence-found | Clean-room card: Doc Coauthoring — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `examples/doc-coauthoring.skill` | 1 | no | `examples/doc-coauthoring` | no-licence-found | Clean-room card: Doc Coauthoring — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `examples/docs` | 1 | yes | `examples/docs.skill` | no-licence-found | Clean-room card: Docs — document work workflow (HOLD, no licence found; see cards-index.md). |
| `examples/docs.skill` | 1 | no | `examples/docs` | no-licence-found | Clean-room card: Docs — document work workflow (HOLD, no licence found; see cards-index.md). |
| `examples/event-planning` | 2 | yes | `examples/event-planning.skill` | permissive | Help plan an event — from a birthday dinner to a wedding. Scales to the size of the occasion. Handles venue research, guest lists, timelines, vendors, and budg… |
| `examples/event-planning.skill` | 1 | no | `examples/event-planning` | permissive | Help plan an event — from a birthday dinner to a wedding. Scales to the size of the occasion. Handles venue research, guest lists, timelines, vendors, and budg… |
| `examples/file-expenses` | 2 | yes | `examples/file-expenses.skill` | permissive | Help submit an expense or reimbursement on any platform. Detects the right tool (Benepass, Brex, Concur, Expensify, etc.), finds receipts, checks for duplicate… |
| `examples/file-expenses.skill` | 1 | no | `examples/file-expenses` | permissive | Help submit an expense or reimbursement on any platform. Detects the right tool (Benepass, Brex, Concur, Expensify, etc.), finds receipts, checks for duplicate… |
| `examples/file-form` | 2 | yes | `examples/file-form.skill` | permissive | Handle small bureaucratic tasks — jury duty responses, parking tickets, passport renewals, DMV forms, permit applications, and other government or administrati… |
| `examples/file-form.skill` | 1 | no | `examples/file-form` | permissive | Handle small bureaucratic tasks — jury duty responses, parking tickets, passport renewals, DMV forms, permit applications, and other government or administrati… |
| `examples/financial-calculator` | 2 | yes | `examples/financial-calculator.skill` | permissive | Run financial calculations and scenario comparisons — tax estimates, loan comparisons, retirement projections, rent vs. buy, investment scenarios, and more. Pu… |
| `examples/financial-calculator.skill` | 1 | no | `examples/financial-calculator` | permissive | Run financial calculations and scenario comparisons — tax estimates, loan comparisons, retirement projections, rent vs. buy, investment scenarios, and more. Pu… |
| `examples/google-workspace` | 9 | yes | `examples/google-workspace.skill` | no-licence-found | Clean-room card: Google Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `examples/google-workspace.skill` | 1 | no | `examples/google-workspace` | no-licence-found | Clean-room card: Google Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `examples/grocery-shopping` | 2 | yes | `examples/grocery-shopping.skill` | permissive | Help order groceries for delivery. Concierge-style flow — store selection, occasion-based list building, budget tracking, and cart assembly. |
| `examples/grocery-shopping.skill` | 1 | no | `examples/grocery-shopping` | permissive | Help order groceries for delivery. Concierge-style flow — store selection, occasion-based list building, budget tracking, and cart assembly. |
| `examples/hire-help` | 2 | yes | `examples/hire-help.skill` | permissive | Help find and book a service provider for a task — cleaning, handyman, moving, assembly, yard work, errands, etc. Searches TaskRabbit, Handy, Thumbtack, and si… |
| `examples/hire-help.skill` | 1 | no | `examples/hire-help` | permissive | Help find and book a service provider for a task — cleaning, handyman, moving, assembly, yard work, errands, etc. Searches TaskRabbit, Handy, Thumbtack, and si… |
| `examples/import-memory` | 1 | yes | `examples/import-memory.skill` | no-licence-found | Clean-room card: Import Memory — file handling workflow (HOLD, no licence found; see cards-index.md). |
| `examples/import-memory.skill` | 1 | no | `examples/import-memory` | no-licence-found | Clean-room card: Import Memory — file handling workflow (HOLD, no licence found; see cards-index.md). |
| `examples/internal-comms` | 6 | yes | `examples/internal-comms.skill` | permissive | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever… |
| `examples/internal-comms.skill` | 1 | no | `examples/internal-comms` | permissive | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever… |
| `examples/iphone-widget-builder` | 124 | yes | `examples/iphone-widget-builder.skill` | proprietary/custom | Clean-room card: Iphone Widget Builder — mobile apps workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/iphone-widget-builder.skill` | 1 | no | `examples/iphone-widget-builder` | proprietary/custom | Clean-room card: Iphone Widget Builder — mobile apps workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/learn` | 2 | yes | `examples/learn.skill` | permissive | Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment. T… |
| `examples/learn.skill` | 1 | no | `examples/learn` | permissive | Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment. T… |
| `examples/mcp-builder` | 11 | yes | `examples/mcp-builder.skill` | permissive | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when… |
| `examples/mcp-builder.skill` | 1 | no | `examples/mcp-builder` | permissive | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when… |
| `examples/meal-delivery` | 2 | yes | `examples/meal-delivery.skill` | permissive | Help order food timed to arrive at a specific time. Works backward from target arrival, suggests restaurants, builds cart, and monitors delivery. |
| `examples/meal-delivery.skill` | 1 | no | `examples/meal-delivery` | permissive | Help order food timed to arrive at a specific time. Works backward from target arrival, suggests restaurants, builds cart, and monitors delivery. |
| `examples/morning` | 3 | yes | `examples/morning.skill` | no-licence-found | Clean-room card: Morning — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `examples/morning.skill` | 1 | no | `examples/morning` | no-licence-found | Clean-room card: Morning — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `examples/paint` | 7 | yes | `examples/paint.skill` | permissive | Paint an original image in a watercolor style by writing code, not by calling an image model. Use when the user asks you to draw, paint, sketch, or make a pict… |
| `examples/paint.skill` | 1 | no | `examples/paint` | permissive | Paint an original image in a watercolor style by writing code, not by calling an image model. Use when the user asks you to draw, paint, sketch, or make a pict… |
| `examples/prescription-refill` | 2 | yes | `examples/prescription-refill.skill` | permissive | Refill a prescription at a pharmacy. Works from a medication name, an Rx number, a photo of the bottle, or just "I'm running low." Confirms exactly what's bein… |
| `examples/prescription-refill.skill` | 1 | no | `examples/prescription-refill` | permissive | Refill a prescription at a pharmacy. Works from a medication name, an Rx number, a photo of the bottle, or just "I'm running low." Confirms exactly what's bein… |
| `examples/return-refund` | 2 | yes | `examples/return-refund.skill` | permissive | Help return an item or request a refund from any retailer. Identifies the item, finds the return policy, navigates the process, and handles shipping labels or… |
| `examples/return-refund.skill` | 1 | no | `examples/return-refund` | permissive | Help return an item or request a refund from any retailer. Identifies the item, finds the return policy, navigates the process, and handles shipping labels or… |
| `examples/setup-writing-style` | 2 | yes | `examples/setup-writing-style.skill` | no-licence-found | Clean-room card: Setup Writing Style — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `examples/setup-writing-style.skill` | 1 | no | `examples/setup-writing-style` | no-licence-found | Clean-room card: Setup Writing Style — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `examples/skill-creator` | 18 | yes | `examples/skill-creator.skill` | permissive | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an… |
| `examples/skill-creator.skill` | 1 | no | `examples/skill-creator` | permissive | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an… |
| `examples/slack-gif-creator` | 7 | yes | `examples/slack-gif-creator.skill` | permissive | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request… |
| `examples/slack-gif-creator.skill` | 1 | no | `examples/slack-gif-creator` | permissive | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request… |
| `examples/theme-factory` | 13 | yes | `examples/theme-factory.skill` | permissive | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/f… |
| `examples/theme-factory.skill` | 1 | no | `examples/theme-factory` | permissive | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/f… |
| `examples/video-making` | 2 | yes | `examples/video-making.skill` | proprietary/custom | Clean-room card: Video Making — video and motion workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/video-making.skill` | 1 | no | `examples/video-making` | proprietary/custom | Clean-room card: Video Making — video and motion workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `examples/web-artifacts-builder` | 5 | yes | `examples/web-artifacts-builder.skill` | permissive | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use fo… |
| `examples/web-artifacts-builder.skill` | 1 | no | `examples/web-artifacts-builder` | permissive | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use fo… |

## plugins (903 units, 120 publishers)

### Publisher `1b508a22-cf97-4870-a877-ad78f3867d13` (50 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-build-workflow` | 1 | yes | — | no-licence-found | Clean-room card: Output Build Workflow — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-credentials-edit` | 1 | yes | — | no-licence-found | Clean-room card: Output Credentials Edit — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-credentials-env-vars` | 1 | yes | — | no-licence-found | Clean-room card: Output Credentials Env Vars — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-credentials-init` | 1 | yes | — | no-licence-found | Clean-room card: Output Credentials Init — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-debug-workflow` | 1 | yes | — | no-licence-found | Clean-room card: Output Debug Workflow — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-agent-class` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Agent Class — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-code-style` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Code Style — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-create-skeleton` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Create Skeleton — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-credentials` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Credentials — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-eval-testing` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Eval Testing — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-evaluator-function` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Evaluator Function — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-folder-structure` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Folder Structure — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-http-client-create` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Http Client Create — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-llm-streaming` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Llm Streaming — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-model-selection` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Model Selection — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-prompt-file` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Prompt File — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-scenario-file` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Scenario File — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-skill-file` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Skill File — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-step-function` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Step Function — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-types-file` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Types File — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-upgrade-prompt-models` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Upgrade Prompt Models — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-workflow-cost` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Workflow Cost — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-dev-workflow-function` | 1 | yes | — | no-licence-found | Clean-room card: Output Dev Workflow Function — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-error-direct-io` | 1 | yes | — | no-licence-found | Clean-room card: Output Error Direct Io — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-error-http-client` | 1 | yes | — | no-licence-found | Clean-room card: Output Error Http Client — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-error-missing-schemas` | 1 | yes | — | no-licence-found | Clean-room card: Output Error Missing Schemas — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-error-nondeterminism` | 1 | yes | — | no-licence-found | Clean-room card: Output Error Nondeterminism — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-error-try-catch` | 1 | yes | — | no-licence-found | Clean-room card: Output Error Try Catch — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-error-zod-import` | 1 | yes | — | no-licence-found | Clean-room card: Output Error Zod Import — file handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-eval-audit` | 1 | yes | — | no-licence-found | Clean-room card: Output Eval Audit — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-eval-dataset-design` | 1 | yes | — | no-licence-found | Clean-room card: Output Eval Dataset Design — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-eval-error-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Output Eval Error Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-eval-judge-prompt` | 1 | yes | — | no-licence-found | Clean-room card: Output Eval Judge Prompt — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-eval-validate-judge` | 1 | yes | — | no-licence-found | Clean-room card: Output Eval Validate Judge — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-meta-post-flight` | 1 | yes | — | no-licence-found | Clean-room card: Output Meta Post Flight — planning and logistics workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-meta-pre-flight` | 1 | yes | — | no-licence-found | Clean-room card: Output Meta Pre Flight — planning and logistics workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-meta-project-context` | 1 | yes | — | no-licence-found | Clean-room card: Output Meta Project Context — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-migrate` | 1 | yes | — | no-licence-found | Clean-room card: Output Migrate — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-plan-workflow` | 1 | yes | — | no-licence-found | Clean-room card: Output Plan Workflow — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-services-check` | 1 | yes | — | no-licence-found | Clean-room card: Output Services Check — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-list` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow List — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-reset` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Reset — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-result` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Result — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-run` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Run — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-runs-list` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Runs List — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-start` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Start — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-status` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Status — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-stop` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Stop — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-trace` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Trace — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1b508a22-cf97-4870-a877-ad78f3867d13:output-workflow-trace-file` | 1 | yes | — | no-licence-found | Clean-room card: Output Workflow Trace File — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `dab4db2f-d14c-4d0a-80d8-66f3f8b59717` (44 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:ad-manager` | 6 | yes | — | no-licence-found | Clean-room card: Ad Manager — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:ap-processor` | 6 | yes | — | no-licence-found | Clean-room card: Ap Processor — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:brand-style` | 1 | yes | — | no-licence-found | Clean-room card: Brand Style — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:build-agent` | 4 | yes | — | no-licence-found | Clean-room card: Build Agent — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:build-connector` | 5 | yes | — | no-licence-found | Clean-room card: Build Connector — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:business-pulse` | 6 | yes | — | no-licence-found | Clean-room card: Business Pulse — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:call-list` | 1 | yes | — | no-licence-found | Clean-room card: Call List — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:canva-creator` | 5 | yes | — | no-licence-found | Clean-room card: Canva Creator — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:cash-flow-snapshot` | 4 | yes | — | no-licence-found | Clean-room card: Cash Flow Snapshot — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:close-month` | 1 | yes | — | no-licence-found | Clean-room card: Close Month — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:content-strategy` | 4 | yes | — | no-licence-found | Clean-room card: Content Strategy — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:contract-review` | 6 | yes | — | no-licence-found | Clean-room card: Contract Review — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:crm-autopilot` | 10 | yes | — | no-licence-found | Clean-room card: Crm Autopilot — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:grant-rfp-writer` | 6 | yes | — | no-licence-found | Clean-room card: Grant Rfp Writer — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:grow-pipeline` | 1 | yes | — | no-licence-found | Clean-room card: Grow Pipeline — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:growth-pulse` | 5 | yes | — | no-licence-found | Clean-room card: Growth Pulse — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:hiring-screener` | 6 | yes | — | no-licence-found | Clean-room card: Hiring Screener — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:inbox-manager` | 6 | yes | — | no-licence-found | Clean-room card: Inbox Manager — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:inventory-planner` | 6 | yes | — | no-licence-found | Clean-room card: Inventory Planner — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:invoice-chase` | 6 | yes | — | no-licence-found | Clean-room card: Invoice Chase — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:job-post-builder` | 9 | yes | — | no-licence-found | Clean-room card: Job Post Builder — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:lead-finder` | 6 | yes | — | no-licence-found | Clean-room card: Lead Finder — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:lead-triage` | 4 | yes | — | no-licence-found | Clean-room card: Lead Triage — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:marketing-monday` | 1 | yes | — | no-licence-found | Clean-room card: Marketing Monday — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:monday-brief` | 1 | yes | — | no-licence-found | Clean-room card: Monday Brief — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:month-end-prep` | 9 | yes | — | no-licence-found | Clean-room card: Month End Prep — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:outreach-composer` | 5 | yes | — | no-licence-found | Clean-room card: Outreach Composer — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:pay-the-bills` | 1 | yes | — | no-licence-found | Clean-room card: Pay The Bills — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:payroll-prep` | 6 | yes | — | no-licence-found | Clean-room card: Payroll Prep — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:plan-payroll` | 1 | yes | — | no-licence-found | Clean-room card: Plan Payroll — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:proposal-builder` | 6 | yes | — | no-licence-found | Clean-room card: Proposal Builder — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:reactivate` | 1 | yes | — | no-licence-found | Clean-room card: Reactivate — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:report-builder` | 6 | yes | — | no-licence-found | Clean-room card: Report Builder — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:report-pack` | 1 | yes | — | no-licence-found | Clean-room card: Report Pack — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:restock` | 1 | yes | — | no-licence-found | Clean-room card: Restock — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:review-reputation` | 6 | yes | — | no-licence-found | Clean-room card: Review Reputation — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:seo-ai-visibility` | 6 | yes | — | no-licence-found | Clean-room card: Seo Ai Visibility — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:smb-onboard` | 5 | yes | — | no-licence-found | Clean-room card: Smb Onboard — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:smb-router` | 2 | yes | — | no-licence-found | Clean-room card: Smb Router — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:social-content-engine` | 7 | yes | — | no-licence-found | Clean-room card: Social Content Engine — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:speed-to-lead` | 5 | yes | — | no-licence-found | Clean-room card: Speed To Lead — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:tax-prep` | 1 | yes | — | no-licence-found | Clean-room card: Tax Prep — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:tax-season-organizer` | 7 | yes | — | no-licence-found | Clean-room card: Tax Season Organizer — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dab4db2f-d14c-4d0a-80d8-66f3f8b59717:ticket-deflector` | 4 | yes | — | no-licence-found | Clean-room card: Ticket Deflector — sales and support workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `000c6780-fb60-4cfc-8009-e37a7d8578b9` (36 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:account-context` | 1 | yes | — | no-licence-found | Clean-room card: Account Context — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:account-plan` | 1 | yes | — | no-licence-found | Clean-room card: Account Plan — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:account-research` | 1 | yes | — | no-licence-found | Clean-room card: Account Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:account-tiering` | 1 | yes | — | no-licence-found | Clean-room card: Account Tiering — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:call-prep` | 1 | yes | — | no-licence-found | Clean-room card: Call Prep — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:call-summary` | 1 | yes | — | no-licence-found | Clean-room card: Call Summary — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:close-plan` | 1 | yes | — | no-licence-found | Clean-room card: Close Plan — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:competitive-intelligence` | 1 | yes | — | no-licence-found | Clean-room card: Competitive Intelligence — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:create-an-asset` | 1 | yes | — | no-licence-found | Clean-room card: Create An Asset — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:crm-hygiene-check` | 1 | yes | — | no-licence-found | Clean-room card: Crm Hygiene Check — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:customer-health` | 1 | yes | — | no-licence-found | Clean-room card: Customer Health — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:customer-voice` | 1 | yes | — | no-licence-found | Clean-room card: Customer Voice — audio work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:daily-briefing` | 1 | yes | — | no-licence-found | Clean-room card: Daily Briefing — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:deal-advance-gap` | 1 | yes | — | no-licence-found | Clean-room card: Deal Advance Gap — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:deal-review` | 1 | yes | — | no-licence-found | Clean-room card: Deal Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:deal-signals` | 1 | yes | — | no-licence-found | Clean-room card: Deal Signals — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:deal-slip-scenario` | 1 | yes | — | no-licence-found | Clean-room card: Deal Slip Scenario — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:draft-outreach` | 1 | yes | — | no-licence-found | Clean-room card: Draft Outreach — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:end-of-day` | 1 | yes | — | no-licence-found | Clean-room card: End Of Day — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:expansion-whitespace` | 1 | yes | — | no-licence-found | Clean-room card: Expansion Whitespace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:forecast` | 1 | yes | — | no-licence-found | Clean-room card: Forecast — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:handle-objection` | 1 | yes | — | no-licence-found | Clean-room card: Handle Objection — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:inbox-sweep` | 1 | yes | — | no-licence-found | Clean-room card: Inbox Sweep — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:lead-triage` | 1 | yes | — | no-licence-found | Clean-room card: Lead Triage — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:log-activity` | 1 | yes | — | no-licence-found | Clean-room card: Log Activity — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:pipeline-review` | 1 | yes | — | no-licence-found | Clean-room card: Pipeline Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:renewal-radar` | 1 | yes | — | no-licence-found | Clean-room card: Renewal Radar — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:rep-context` | 1 | yes | — | no-licence-found | Clean-room card: Rep Context — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:route-lead` | 1 | yes | — | no-licence-found | Clean-room card: Route Lead — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:schedule-meeting` | 1 | yes | — | no-licence-found | Clean-room card: Schedule Meeting — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:setup` | 1 | yes | — | no-licence-found | Clean-room card: Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:stakeholder-map` | 1 | yes | — | no-licence-found | Clean-room card: Stakeholder Map — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:team-pipeline` | 1 | yes | — | no-licence-found | Clean-room card: Team Pipeline — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:update-opportunity` | 1 | yes | — | no-licence-found | Clean-room card: Update Opportunity — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:weekly-wrap` | 1 | yes | — | no-licence-found | Clean-room card: Weekly Wrap — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/000c6780-fb60-4cfc-8009-e37a7d8578b9:win-loss-review` | 1 | yes | — | no-licence-found | Clean-room card: Win Loss Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `838ea114-81ae-4ed6-8120-27b5655e78b6` (36 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-android-2d-porting` | 5 | yes | — | permissive | Guides porting existing Android 2D apps to Meta VR and Horizon OS — input adaptation, panel layout, and design requirements. Use when adapting a mobile Android… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-api-upgrade` | 4 | yes | — | permissive | Upgrades Meta VR apps to newer Horizon OS SDK versions — migration guides, deprecated API replacements, changelog. Use when updating SDK versions or fixing dep… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-immersive-designer` | 5 | yes | — | permissive | Guides design of comfortable, intuitive VR/MR experiences for Meta VR and Horizon OS — comfort guidelines, interaction patterns, spatial layout, accessibility.… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-iwsdk-webxr` | 7 | yes | — | permissive | Builds WebXR experiences for Meta VR and Horizon OS using the Immersive Web SDK (IWSDK) — ECS architecture, Three.js integration, spatial UI. Use when creating… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-metavrx-layout-sdk` | 14 | yes | — | permissive | Build multi-window Meta Horizon OS experiences with the MetaVrx Layout SDK in Jetpack Compose or React Native. Covers framework selection, setup, anchoring, se… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-metavrx-ui-set` | 6 | yes | — | permissive | Builds app UI for Meta VR and Horizon OS with the MetaVrx UI Set, a Jetpack Compose component library and design system. Covers UiSetTheme, buttons, cards, con… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-new-project-creation` | 7 | yes | — | permissive | Scaffolds new Meta VR and Horizon OS projects after the build path is selected — Standard Android, Meta Spatial SDK, Unity, Unreal, or WebXR. Use when creating… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-perfetto-debug` | 6 | yes | — | permissive | Analyzes Meta VR and Horizon OS VR performance using Perfetto traces — frame timing, CPU/GPU bottlenecks, render pass analysis. Use when profiling frame drops,… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-platform-sdk` | 19 | yes | — | permissive | Guides integration of the Horizon Platform SDK for Meta VR and Horizon OS Android/Kotlin apps — achievements, IAP, users, leaderboards, presence, notifications… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-psdk-integration` | 24 | yes | — | permissive | Guides interactive Horizon Platform SDK (PSDK) integration for Meta VR and Horizon OS Android/Kotlin apps — analyzes the codebase, recommends public platform f… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-quest-verify-first` | 1 | yes | — | permissive | MANDATORY pre-flight check before answering any question or writing any code related to Meta Quest VR headsets (Quest 2, Quest 3, Quest 3S, Quest Pro) or apps… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-react-native-expo` | 4 | yes | — | permissive | Build and iterate on React Native apps for Meta VR / Horizon OS with Expo. Covers the fast dev loop — install Expo Go from the Meta Horizon Store, run a Metro… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-simpleperf-debug` | 4 | yes | — | permissive | Profiles Meta VR and Horizon OS application CPU performance using simpleperf — workload classification, CPU hotspot recording, kernel overhead measurement. Use… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-spatial-sdk` | 5 | yes | — | permissive | Builds spatial Android apps for Meta VR and Horizon OS with Meta Spatial SDK — ECS architecture, 2D panels, 3D objects, hybrid experiences. Use when creating K… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-store-pwa` | 7 | yes | — | permissive | Guides shipping a web app to the Meta VR and Horizon OS Store as a PWA/TWA — both 2D windowed panels and immersive WebXR/VR. Covers building the web app (IWSDK… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-store-submit` | 3 | yes | — | permissive | Guides end-to-end Meta VR and Horizon OS app submission to the Meta Horizon Store — build validation, store-readiness checks, asset preparation, upload, and su… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-code-review` | 5 | yes | — | permissive | Reviews Unity code targeting Meta VR and Horizon OS for performance issues, rendering best practices, and common VR pitfalls. Use during code review or when di… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-device-readiness` | 3 | yes | — | permissive | Audits a Unity project for Meta VR Glasses readiness across input and field of view — finds controller-dependent interactions such as OVRInput usage, recommend… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-face-tracking` | 3 | yes | — | permissive | Drive ARKit-blendshape-rigged head/face models in Unity with the wearer's facial expressions on Meta VR via Meta Movement SDK (face tracking + A2E). Use when a… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-fbx-import` | 4 | yes | — | permissive | Ensures complete FBX URLs or absolute paths are used when importing external 3D models into Unity projects targeting Meta VR and Horizon OS. Use when adding FB… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-core-sdk` | 14 | yes | — | permissive | Meta XR Core SDK (com.meta.xr.sdk.core) for Unity XR development. Use when setting up VR/MR projects, configuring OVRManager, adding OVRCameraRig, enabling pas… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-interaction-sdk` | 8 | yes | — | permissive | Meta XR Interaction SDK (com.meta.xr.sdk.interaction.ovr) in Unity. Use when adding ANY interaction to a Meta VR or Horizon OS scene - grab (hand, distance, ra… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-mixed-reality-utility-kit` | 4 | yes | — | permissive | Meta XR Mixed Reality Utility Kit (MRUK) (com.meta.xr.mrutilitykit) for Unity XR development. Use when working with Scene API data (rooms, walls, floors, furni… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-movement-sdk-retargeting` | 2 | yes | — | permissive | Set up and tweak Meta Movement SDK (MSDK) retargeting for a character model. Use this whenever the user wants to retarget a humanoid FBX/prefab for Meta VR bod… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-meta-quest-ui` | 2 | yes | — | permissive | Configures Unity UI for Meta VR and Horizon OS VR development — world-space canvases, TextMesh Pro setup, comfortable sizing, viewing distances, and interactio… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-passthrough-camera-access` | 3 | yes | — | permissive | Meta Quest Passthrough Camera Access (PCA) for Unity — access the forward-facing RGB cameras on Quest 3 / Quest 3S to feed Computer Vision and Machine Learning… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-placement` | 1 | yes | — | permissive | Ensures accurate object placement in Unity projects targeting Meta VR and Horizon OS by using Renderer and Collider bounds when objects are added, moved, or po… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-platform-sdk` | 20 | yes | — | permissive | Guides integration of the Horizon Platform SDK for Meta VR and Horizon OS Unity/C# apps — achievements, IAP, users, leaderboards, challenges, presence, notific… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-project-analyzer` | 1 | yes | — | permissive | Analyzes, documents, and maintains a living `.agent-docs/` knowledge base for Unity projects targeting Meta VR and Horizon OS. Use when the user asks to scan p… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-sdk-upgrade` | 3 | yes | — | permissive | Upgrades Unity projects between Meta XR SDK versions for Meta VR and Horizon OS. Use when moving from Oculus Integration or older com.meta.xr packages, resolvi… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-unity-tmp-resources` | 2 | yes | — | permissive | Imports and configures TextMesh Pro Essential Resources for Unity projects targeting Meta VR and Horizon OS. Use when setting up TMP UI, fixing missing TMP mat… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-vr-debug` | 4 | yes | — | permissive | Debugs Meta VR and Horizon OS VR, MR, and Android applications using the metavr CLI — view logs, capture screenshots, and diagnose common issues. Use when trou… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-xr-simulator-control` | 2 | yes | — | permissive | Routes Meta VR and Horizon OS simulator work to the right `metavr` command group, and drives a running Meta XR Simulator via `metavr xrsim` — runtime, device,… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:hz-xr-simulator-install-and-configure` | 4 | yes | — | permissive | Installs and configures the Meta XR Simulator for testing Meta VR and Horizon OS apps without a physical device. Use when installing the simulator or integrati… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:metavr-cli` | 7 | yes | — | permissive | Provides the complete metavr (Meta VR CLI) reference for Meta VR and Horizon OS development — installation, device setup, command discovery, MCP server mode, d… |
| `plugins/838ea114-81ae-4ed6-8120-27b5655e78b6:portal` | 12 | yes | — | permissive | Build and sideload Android apps for Meta Portal devices (Portal, Portal+, Portal Mini, Portal Go, Portal TV) using metavr. Use when targeting Portal hardware —… |

### Publisher `1149fcbf-8eb6-42cd-b038-aa11da232567` (24 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-account-opening-pack` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Account Opening Pack — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-approval-matrix` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Approval Matrix — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-bank-eyes-check` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Bank Eyes Check — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-bank-request-reply` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Bank Request Reply — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-bill-vs-contract` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Bill Vs Contract — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-bills-due` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Bills Due — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-cash-forecast` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Cash Forecast — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-contract-review` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Contract Review — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-counterparty-precheck` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Counterparty Precheck — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-deal-terms-contract` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Deal Terms Contract — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-debtors` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Debtors — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-firm-ai-policy` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Firm Ai Policy — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-frozen-account-first-day` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Frozen Account First Day — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-investor-update` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Investor Update — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-missing-docs-letter` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Missing Docs Letter — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-monday-checks` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Monday Checks — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-month-close` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Month Close — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-payout-reconciliation` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Payout Reconciliation — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-sort-uncategorized` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Sort Uncategorized — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-spend-policy` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Spend Policy — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-statement-exceptions` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Statement Exceptions — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-statement-import` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Statement Import — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-take-over-month` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Take Over Month — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1149fcbf-8eb6-42cd-b038-aa11da232567:orla-recipe-year-end-contractors` | 2 | yes | — | no-licence-found | Clean-room card: Orla Recipe Year End Contractors — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `5e6ebeb9-e826-493d-83e8-3f5aa8ec048c` (21 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:agent-advisor` | 101 | yes | — | no-licence-found | Clean-room card: Agent Advisor — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:architect-for-startups` | 39 | yes | — | no-licence-found | Clean-room card: Architect For Startups — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:azure-to-aws` | 139 | yes | — | no-licence-found | Clean-room card: Azure To Aws — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:bedrock-migration-assessment` | 76 | yes | — | no-licence-found | Clean-room card: Bedrock Migration Assessment — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:bedrock-model-access-for-startups` | 24 | yes | — | no-licence-found | Clean-room card: Bedrock Model Access For Startups — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:claude-apps-to-bedrock` | 14 | yes | — | no-licence-found | Clean-room card: Claude Apps To Bedrock — mobile apps workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:contextual-offers-for-startups` | 1 | yes | — | no-licence-found | Clean-room card: Contextual Offers For Startups — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:cost-regression-check` | 5 | yes | — | permissive | This skill should be used when a company that pays its AWS bill from a fixed monthly ceiling, often funded by credits, asks what a pull request or other infras… |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:gcp-to-aws` | 144 | yes | — | no-licence-found | Clean-room card: Gcp To Aws — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:heroku-to-aws` | 110 | yes | — | no-licence-found | Clean-room card: Heroku To Aws — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:knowledge-base-for-startups` | 401 | yes | — | no-licence-found | Clean-room card: Knowledge Base For Startups — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:llm-to-bedrock` | 67 | yes | — | no-licence-found | Clean-room card: Llm To Bedrock — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:monetize-for-startups` | 2 | yes | — | no-licence-found | Clean-room card: Monetize For Startups — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:operate-on-aws` | 18 | yes | — | no-licence-found | Clean-room card: Operate On Aws — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:prefill-aws-activate-credits-application` | 1 | yes | — | no-licence-found | Clean-room card: Prefill Aws Activate Credits Application — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:prompt-library-for-startups` | 47 | yes | — | no-licence-found | Clean-room card: Prompt Library For Startups — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:render-to-aws` | 239 | yes | — | no-licence-found | Clean-room card: Render To Aws — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:self-hosted-llm-batch-inference` | 4 | yes | — | permissive | This skill should be used when a startup without a dedicated ML platform team needs recurring, latency-tolerant offline inference for a self-hosted 1B to 8B ge… |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:start-building-for-startups` | 4 | yes | — | no-licence-found | Clean-room card: Start Building For Startups — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:tf-best-practices` | 53 | yes | — | no-licence-found | Clean-room card: Tf Best Practices — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5e6ebeb9-e826-493d-83e8-3f5aa8ec048c:usage-data` | 1 | yes | — | no-licence-found | Clean-room card: Usage Data — data analysis workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `983b666a-f1db-43c2-aa4e-4767c44b8911` (20 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:expansion-kickoff` | 1 | yes | — | no-licence-found | Clean-room card: Expansion Kickoff — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:expansion-update` | 1 | yes | — | no-licence-found | Clean-room card: Expansion Update — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:handbook-updates` | 1 | yes | — | no-licence-found | Clean-room card: Handbook Updates — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:hiring-review` | 1 | yes | — | no-licence-found | Clean-room card: Hiring Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:internal-investigation` | 1 | yes | — | no-licence-found | Clean-room card: Internal Investigation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:international-expansion` | 1 | yes | — | no-licence-found | Clean-room card: International Expansion — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:investigation-add` | 1 | yes | — | no-licence-found | Clean-room card: Investigation Add — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:investigation-memo` | 1 | yes | — | no-licence-found | Clean-room card: Investigation Memo — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:investigation-open` | 1 | yes | — | no-licence-found | Clean-room card: Investigation Open — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:investigation-query` | 1 | yes | — | no-licence-found | Clean-room card: Investigation Query — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:investigation-summary` | 1 | yes | — | no-licence-found | Clean-room card: Investigation Summary — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:leave-tracker` | 1 | yes | — | no-licence-found | Clean-room card: Leave Tracker — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:log-leave` | 1 | yes | — | no-licence-found | Clean-room card: Log Leave — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:policy-drafting` | 1 | yes | — | no-licence-found | Clean-room card: Policy Drafting — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:termination-review` | 1 | yes | — | no-licence-found | Clean-room card: Termination Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:wage-hour-qa` | 1 | yes | — | no-licence-found | Clean-room card: Wage Hour Qa — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/983b666a-f1db-43c2-aa4e-4767c44b8911:worker-classification` | 1 | yes | — | no-licence-found | Clean-room card: Worker Classification — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `56b96475-577b-4ecf-9a58-6dc5903b39e5` (19 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ad-budget-pacing` | 1 | yes | — | permissive | Projects where ad spend lands by month end against an agreed budget, from month-to-date daily spend exports of Google Ads, Microsoft, Meta or LinkedIn, and pro… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ad-copy-writer` | 1 | yes | — | permissive | Reviews and writes ad copy that fits each platform's limits, built from what already wins in the account and what people actually search, for Google and Micros… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ad-waste-finder` | 1 | yes | — | permissive | Finds where ad money is wasted and ranks it in dollars, from Google Ads or Microsoft Advertising search terms exports and Meta or LinkedIn ads exports. Use for… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ads-drop-diagnosis` | 1 | yes | — | permissive | Explains why ad results dropped or cost per result rose, from day-by-day or two-period exports of Google Ads, Microsoft, Meta or LinkedIn. Use for "why did res… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:ads-results-recap` | 1 | yes | — | permissive | Writes a clear weekly, monthly or any-period results recap across Google Ads, Microsoft, Meta, LinkedIn and GA4 exports, for the owner, a boss or a client. Use… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:agency-weekly-check` | 1 | yes | — | permissive | Triages every client account in one pass for an agency or anyone running many ad accounts, from a weekly manager account export, the client targets sheet and a… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:conversion-tracking-check` | 1 | yes | — | permissive | Checks whether conversions are counted right across Google Ads, GA4, Meta, LinkedIn and Microsoft from settings and report exports, or a page the user names, f… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:cookie-consent-loss` | 1 | yes | — | permissive | Checks whether a fall in Google Ads or GA4 conversions after a cookie banner change is lost measurement, not lost sales, from daily Google Ads, GA4, shop order… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:geo-campaign-consolidation` | 1 | yes | — | permissive | Plans the merge of many small location campaigns (one per city, county, state or region) into a few regional campaigns, one pilot region at a time, from Google… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:google-ads-audit` | 1 | yes | — | permissive | Runs a Google Ads or Microsoft Advertising health check from exports or screenshots, covering conversion goals, bidding against data volume, networks, location… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:google-ads-campaign-build` | 1 | yes | — | permissive | Plans a complete Google Ads Search campaign from a short brief, or from search terms and keywords that already convert, with settings, ad groups, exact and phr… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:lead-gen-conversion-goals` | 1 | yes | — | permissive | Sets which Google Ads conversion actions are primary and which secondary for a business where a call or follow-up closes the sale, from the conversion actions… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:meta-ads-audit` | 1 | yes | — | permissive | Audits Facebook and Instagram ad accounts from Ads Manager exports, covering whether each ad set can learn on its optimisation event, attribution settings, bud… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:multi-location-ads` | 1 | yes | — | permissive | Reads ad results per branch, town or service area for one business with many locations, from Google Ads campaign, user location and asset exports. Use for "whi… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:offline-conversion-import` | 1 | yes | — | permissive | Turns a CRM or spreadsheet export of closed sales into a Google Ads offline conversion upload file by GCLID, checks every row first and reports how many are re… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:phone-call-conversions` | 1 | yes | — | permissive | Decides which Google Ads call conversions should count for a business that sells by phone, from the call details and conversion actions exports, and sets the m… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:search-terms-cleanup` | 1 | yes | — | permissive | Sorts a Google Ads or Microsoft Advertising search terms report into block, watch and promote-to-keyword lists, with match types and an overblocking check. Use… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:sister-sites-overlap` | 1 | yes | — | permissive | Finds and stops paid search overlap between sites or brands with the same owner, from each account's Google Ads search terms and auction insights exports. Use… |
| `plugins/56b96475-577b-4ecf-9a58-6dc5903b39e5:tag-manager-audit` | 1 | yes | — | permissive | Audits a Google Tag Manager container export (JSON) for duplicate or missing base tags, conversion tags on the wrong trigger, missing values, consent settings,… |

### Publisher `8df03f6c-254f-4cb7-af4e-a3b8835a5343` (19 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:ai-ready-website-audit` | 1 | yes | — | no-licence-found | Clean-room card: Ai Ready Website Audit — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:answer-first-rewrite` | 1 | yes | — | no-licence-found | Clean-room card: Answer First Rewrite — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:article-brief-refresh` | 1 | yes | — | no-licence-found | Clean-room card: Article Brief Refresh — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:backlink-audit-opportunities` | 1 | yes | — | no-licence-found | Clean-room card: Backlink Audit Opportunities — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:canonical-redirect-audit` | 1 | yes | — | no-licence-found | Clean-room card: Canonical Redirect Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:citation-evidence-audit` | 1 | yes | — | no-licence-found | Clean-room card: Citation Evidence Audit — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:core-web-vitals-review` | 1 | yes | — | no-licence-found | Clean-room card: Core Web Vitals Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:crawl-index-audit` | 1 | yes | — | no-licence-found | Clean-room card: Crawl Index Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:embedded-cta-banners` | 1 | yes | — | no-licence-found | Clean-room card: Embedded Cta Banners — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:internal-link-planner` | 1 | yes | — | no-licence-found | Clean-room card: Internal Link Planner — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:international-seo-audit` | 1 | yes | — | no-licence-found | Clean-room card: International Seo Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:javascript-seo-audit` | 1 | yes | — | no-licence-found | Clean-room card: Javascript Seo Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:keyword-content-map` | 1 | yes | — | no-licence-found | Clean-room card: Keyword Content Map — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:organic-revenue-measurement` | 1 | yes | — | no-licence-found | Clean-room card: Organic Revenue Measurement — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:search-email-campaigns` | 1 | yes | — | no-licence-found | Clean-room card: Search Email Campaigns — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:search-intent-lead-capture` | 1 | yes | — | no-licence-found | Clean-room card: Search Intent Lead Capture — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:seo-editorial-calendar` | 1 | yes | — | no-licence-found | Clean-room card: Seo Editorial Calendar — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:structured-data-audit` | 1 | yes | — | no-licence-found | Clean-room card: Structured Data Audit — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8df03f6c-254f-4cb7-af4e-a3b8835a5343:welcome-email-automation` | 1 | yes | — | no-licence-found | Clean-room card: Welcome Email Automation — email handling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `c9ef9ade-009b-4d5f-b71b-21f70743e6fb` (19 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:brief-section-drafter` | 1 | yes | — | no-licence-found | Clean-room card: Brief Section Drafter — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:chronology` | 1 | yes | — | no-licence-found | Clean-room card: Chronology — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:claim-chart` | 2 | yes | — | no-licence-found | Clean-room card: Claim Chart — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:demand-draft` | 1 | yes | — | no-licence-found | Clean-room card: Demand Draft — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:demand-intake` | 1 | yes | — | no-licence-found | Clean-room card: Demand Intake — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:demand-received` | 1 | yes | — | no-licence-found | Clean-room card: Demand Received — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:deposition-prep` | 1 | yes | — | no-licence-found | Clean-room card: Deposition Prep — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:legal-hold` | 1 | yes | — | no-licence-found | Clean-room card: Legal Hold — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:matter-briefing` | 1 | yes | — | no-licence-found | Clean-room card: Matter Briefing — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:matter-close` | 1 | yes | — | no-licence-found | Clean-room card: Matter Close — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:matter-intake` | 1 | yes | — | no-licence-found | Clean-room card: Matter Intake — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:matter-update` | 1 | yes | — | no-licence-found | Clean-room card: Matter Update — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:oc-status` | 1 | yes | — | no-licence-found | Clean-room card: Oc Status — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:portfolio-status` | 1 | yes | — | no-licence-found | Clean-room card: Portfolio Status — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:privilege-log-review` | 1 | yes | — | no-licence-found | Clean-room card: Privilege Log Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c9ef9ade-009b-4d5f-b71b-21f70743e6fb:subpoena-triage` | 1 | yes | — | no-licence-found | Clean-room card: Subpoena Triage — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `ef5e98d8-2102-4074-a2e8-29d5a278b983` (19 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:dataset-evaluation` | 4 | yes | — | no-licence-found | Clean-room card: Dataset Evaluation — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:dataset-transformation` | 6 | yes | — | no-licence-found | Clean-room card: Dataset Transformation — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:directory-management` | 1 | yes | — | no-licence-found | Clean-room card: Directory Management — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:finetuning` | 14 | yes | — | no-licence-found | Clean-room card: Finetuning — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:finetuning-technique` | 3 | yes | — | no-licence-found | Clean-room card: Finetuning Technique — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-cluster-debugger` | 8 | yes | — | no-licence-found | Clean-room card: Hyperpod Cluster Debugger — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-issue-report` | 4 | yes | — | no-licence-found | Clean-room card: Hyperpod Issue Report — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-nccl` | 6 | yes | — | no-licence-found | Clean-room card: Hyperpod Nccl — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-node-debugger` | 7 | yes | — | no-licence-found | Clean-room card: Hyperpod Node Debugger — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-performance-debugger` | 3 | yes | — | no-licence-found | Clean-room card: Hyperpod Performance Debugger — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-slurm-debugger` | 3 | yes | — | no-licence-found | Clean-room card: Hyperpod Slurm Debugger — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-ssm` | 5 | yes | — | no-licence-found | Clean-room card: Hyperpod Ssm — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:hyperpod-version-checker` | 2 | yes | — | no-licence-found | Clean-room card: Hyperpod Version Checker — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:model-deployment` | 11 | yes | — | no-licence-found | Clean-room card: Model Deployment — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:model-evaluation` | 15 | yes | — | no-licence-found | Clean-room card: Model Evaluation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:model-selection` | 12 | yes | — | no-licence-found | Clean-room card: Model Selection — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:planning` | 5 | yes | — | no-licence-found | Clean-room card: Planning — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:sdk-getting-started` | 3 | yes | — | no-licence-found | Clean-room card: Sdk Getting Started — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ef5e98d8-2102-4074-a2e8-29d5a278b983:use-case-specification` | 1 | yes | — | no-licence-found | Clean-room card: Use Case Specification — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `45112ff2-6233-4954-b8ec-c448ef2d1e59` (17 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:breakdown-diagnosis` | 3 | yes | — | no-licence-found | Clean-room card: Breakdown Diagnosis — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:breakdown-to-next-report` | 1 | yes | — | no-licence-found | Clean-room card: Breakdown To Next Report — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:custom-connector` | 4 | yes | — | no-licence-found | Clean-room card: Custom Connector — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:customer-inquiry-intake` | 4 | yes | — | no-licence-found | Clean-room card: Customer Inquiry Intake — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:daily-production-report` | 4 | yes | — | no-licence-found | Clean-room card: Daily Production Report — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:data-consolidate` | 3 | yes | — | no-licence-found | Clean-room card: Data Consolidate — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:design-space-explore` | 5 | yes | — | no-licence-found | Clean-room card: Design Space Explore — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:inspection-to-capa` | 1 | yes | — | no-licence-found | Clean-room card: Inspection To Capa — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:morning-plant-pulse` | 6 | yes | — | no-licence-found | Clean-room card: Morning Plant Pulse — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:ncr-writeup` | 4 | yes | — | no-licence-found | Clean-room card: Ncr Writeup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:onboarding` | 7 | yes | — | no-licence-found | Clean-room card: Onboarding — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:quote-build` | 5 | yes | — | no-licence-found | Clean-room card: Quote Build — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:rfq-to-quote` | 2 | yes | — | no-licence-found | Clean-room card: Rfq To Quote — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:root-cause-capa` | 5 | yes | — | no-licence-found | Clean-room card: Root Cause Capa — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:supplier-escape-to-alternate-source` | 1 | yes | — | no-licence-found | Clean-room card: Supplier Escape To Alternate Source — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:supplier-quote-request` | 6 | yes | — | no-licence-found | Clean-room card: Supplier Quote Request — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/45112ff2-6233-4954-b8ec-c448ef2d1e59:trade-study-report` | 4 | yes | — | no-licence-found | Clean-room card: Trade Study Report — document work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `searchfit-seo` (17 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/searchfit-seo:ai-visibility` | 1 | yes | — | no-licence-found | Clean-room card: Ai Visibility — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:broken-links` | 1 | yes | — | no-licence-found | Clean-room card: Broken Links — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:content-brief` | 1 | yes | — | no-licence-found | Clean-room card: Content Brief — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:content-strategy` | 1 | yes | — | no-licence-found | Clean-room card: Content Strategy — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:content-translation` | 1 | yes | — | no-licence-found | Clean-room card: Content Translation — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:create-content` | 1 | yes | — | no-licence-found | Clean-room card: Create Content — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:create-topic` | 1 | yes | — | no-licence-found | Clean-room card: Create Topic — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:generate-schema` | 1 | yes | — | no-licence-found | Clean-room card: Generate Schema — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:internal-linking` | 1 | yes | — | no-licence-found | Clean-room card: Internal Linking — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:keyword-cluster` | 1 | yes | — | no-licence-found | Clean-room card: Keyword Cluster — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:keyword-clustering` | 1 | yes | — | no-licence-found | Clean-room card: Keyword Clustering — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:on-page-seo` | 1 | yes | — | no-licence-found | Clean-room card: On Page Seo — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:schema-markup` | 1 | yes | — | no-licence-found | Clean-room card: Schema Markup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:seo-audit` | 1 | yes | — | no-licence-found | Clean-room card: Seo Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:seo-check` | 1 | yes | — | no-licence-found | Clean-room card: Seo Check — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:technical-seo` | 1 | yes | — | no-licence-found | Clean-room card: Technical Seo — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/searchfit-seo:translate-content` | 1 | yes | — | no-licence-found | Clean-room card: Translate Content — marketing workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `0ceb30b7-87bc-4bcc-b1c5-738a19c65e56` (16 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:build-guide` | 1 | yes | — | no-licence-found | Clean-room card: Build Guide — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:client-comms-log` | 1 | yes | — | no-licence-found | Clean-room card: Client Comms Log — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:client-intake` | 2 | yes | — | no-licence-found | Clean-room card: Client Intake — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:client-letter` | 1 | yes | — | no-licence-found | Clean-room card: Client Letter — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:deadlines` | 1 | yes | — | no-licence-found | Clean-room card: Deadlines — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:draft` | 1 | yes | — | no-licence-found | Clean-room card: Draft — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:form-generation` | 1 | yes | — | no-licence-found | Clean-room card: Form Generation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:memo` | 1 | yes | — | no-licence-found | Clean-room card: Memo — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:plain-language-letters` | 1 | yes | — | no-licence-found | Clean-room card: Plain Language Letters — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:ramp` | 1 | yes | — | no-licence-found | Clean-room card: Ramp — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:research-start` | 1 | yes | — | no-licence-found | Clean-room card: Research Start — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:semester-handoff` | 1 | yes | — | no-licence-found | Clean-room card: Semester Handoff — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:status` | 1 | yes | — | no-licence-found | Clean-room card: Status — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0ceb30b7-87bc-4bcc-b1c5-738a19c65e56:supervisor-review-queue` | 2 | yes | — | no-licence-found | Clean-room card: Supervisor Review Queue — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `235c8bba-f6ff-47c5-98ad-780f84e0b254` (16 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:ai-readiness` | 1 | yes | — | no-licence-found | Clean-room card: Ai Readiness — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:dd-checklist` | 1 | yes | — | no-licence-found | Clean-room card: Dd Checklist — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:dd-meeting-prep` | 1 | yes | — | no-licence-found | Clean-room card: Dd Meeting Prep — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:dd-prep` | 1 | yes | — | no-licence-found | Clean-room card: Dd Prep — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:deal-screening` | 1 | yes | — | no-licence-found | Clean-room card: Deal Screening — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:deal-sourcing` | 1 | yes | — | no-licence-found | Clean-room card: Deal Sourcing — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:ic-memo` | 1 | yes | — | no-licence-found | Clean-room card: Ic Memo — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:portfolio` | 1 | yes | — | no-licence-found | Clean-room card: Portfolio — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:portfolio-monitoring` | 1 | yes | — | no-licence-found | Clean-room card: Portfolio Monitoring — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:returns` | 1 | yes | — | no-licence-found | Clean-room card: Returns — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:returns-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Returns Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:screen-deal` | 1 | yes | — | no-licence-found | Clean-room card: Screen Deal — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:source` | 1 | yes | — | no-licence-found | Clean-room card: Source — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:unit-economics` | 1 | yes | — | no-licence-found | Clean-room card: Unit Economics — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:value-creation` | 1 | yes | — | no-licence-found | Clean-room card: Value Creation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/235c8bba-f6ff-47c5-98ad-780f84e0b254:value-creation-plan` | 1 | yes | — | no-licence-found | Clean-room card: Value Creation Plan — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `898625cc-d5d2-448a-882d-f164f784c262` (16 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:migrate-to-parallel` | 10 | yes | — | no-licence-found | Clean-room card: Migrate To Parallel — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-api` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Api — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-cli-setup` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Cli Setup — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-data-enrichment` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Data Enrichment — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-decide` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Decide — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-deep-research` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Deep Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-findall` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Findall — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-memory` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Memory — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-monitor` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Monitor — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-search-evaluation` | 2 | yes | — | no-licence-found | Clean-room card: Parallel Search Evaluation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-search-setup` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Search Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-web-extract` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Web Extract — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-web-monitor` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Web Monitor — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:parallel-web-search` | 1 | yes | — | no-licence-found | Clean-room card: Parallel Web Search — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:result` | 1 | yes | — | no-licence-found | Clean-room card: Result — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/898625cc-d5d2-448a-882d-f164f784c262:status` | 1 | yes | — | no-licence-found | Clean-room card: Status — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `6ba53849-2ee0-4cf0-957e-31c122ea1dd1` (15 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:brainstorming` | 8 | yes | — | no-licence-found | Clean-room card: Brainstorming — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:diagnosing-superpowers` | 20 | yes | — | no-licence-found | Clean-room card: Diagnosing Superpowers — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:dispatching-parallel-agents` | 1 | yes | — | no-licence-found | Clean-room card: Dispatching Parallel Agents — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:executing-plans` | 3 | yes | — | no-licence-found | Clean-room card: Executing Plans — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:finishing-a-development-branch` | 1 | yes | — | no-licence-found | Clean-room card: Finishing A Development Branch — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:receiving-code-review` | 1 | yes | — | no-licence-found | Clean-room card: Receiving Code Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:requesting-code-review` | 2 | yes | — | no-licence-found | Clean-room card: Requesting Code Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:subagent-driven-development` | 16 | yes | — | no-licence-found | Clean-room card: Subagent Driven Development — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:systematic-debugging` | 6 | yes | — | no-licence-found | Clean-room card: Systematic Debugging — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:test-driven-development` | 2 | yes | — | no-licence-found | Clean-room card: Test Driven Development — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:using-git-worktrees` | 1 | yes | — | no-licence-found | Clean-room card: Using Git Worktrees — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:using-superpowers` | 8 | yes | — | no-licence-found | Clean-room card: Using Superpowers — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:verification-before-completion` | 1 | yes | — | no-licence-found | Clean-room card: Verification Before Completion — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:writing-plans` | 1 | yes | — | no-licence-found | Clean-room card: Writing Plans — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6ba53849-2ee0-4cf0-957e-31c122ea1dd1:writing-skills` | 10 | yes | — | no-licence-found | Clean-room card: Writing Skills — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `89c6524b-5725-4c2c-9753-9e1f4a81f9fb` (15 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:catalyst-calendar` | 1 | yes | — | no-licence-found | Clean-room card: Catalyst Calendar — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:catalysts` | 1 | yes | — | no-licence-found | Clean-room card: Catalysts — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:earnings` | 1 | yes | — | no-licence-found | Clean-room card: Earnings — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:earnings-analysis` | 4 | yes | — | no-licence-found | Clean-room card: Earnings Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:earnings-preview` | 1 | yes | — | no-licence-found | Clean-room card: Earnings Preview — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:idea-generation` | 1 | yes | — | no-licence-found | Clean-room card: Idea Generation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:initiate` | 1 | yes | — | no-licence-found | Clean-room card: Initiate — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:initiating-coverage` | 9 | yes | — | no-licence-found | Clean-room card: Initiating Coverage — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:model-update` | 1 | yes | — | no-licence-found | Clean-room card: Model Update — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:morning-note` | 1 | yes | — | no-licence-found | Clean-room card: Morning Note — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:screen` | 1 | yes | — | no-licence-found | Clean-room card: Screen — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:sector` | 1 | yes | — | no-licence-found | Clean-room card: Sector — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:sector-overview` | 1 | yes | — | no-licence-found | Clean-room card: Sector Overview — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:thesis` | 1 | yes | — | no-licence-found | Clean-room card: Thesis — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/89c6524b-5725-4c2c-9753-9e1f4a81f9fb:thesis-tracker` | 1 | yes | — | no-licence-found | Clean-room card: Thesis Tracker — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `188e06a8-cb77-48a2-ab33-371a9a5f460c` (13 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:bar-prep-questions` | 1 | yes | — | no-licence-found | Clean-room card: Bar Prep Questions — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:case-brief` | 1 | yes | — | no-licence-found | Clean-room card: Case Brief — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:cold-call-prep` | 1 | yes | — | no-licence-found | Clean-room card: Cold Call Prep — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:exam-forecast` | 1 | yes | — | no-licence-found | Clean-room card: Exam Forecast — learning support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:flashcards` | 1 | yes | — | no-licence-found | Clean-room card: Flashcards — learning support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:irac-practice` | 1 | yes | — | no-licence-found | Clean-room card: Irac Practice — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:legal-writing` | 1 | yes | — | no-licence-found | Clean-room card: Legal Writing — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:outline-builder` | 1 | yes | — | no-licence-found | Clean-room card: Outline Builder — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:session` | 1 | yes | — | no-licence-found | Clean-room card: Session — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:socratic-drill` | 1 | yes | — | no-licence-found | Clean-room card: Socratic Drill — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/188e06a8-cb77-48a2-ab33-371a9a5f460c:study-plan` | 1 | yes | — | no-licence-found | Clean-room card: Study Plan — learning support workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `66bb92cd-170f-496d-9665-e42a2b39ad2c` (13 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:ai-tool-handoff` | 1 | yes | — | no-licence-found | Clean-room card: Ai Tool Handoff — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:board-minutes` | 1 | yes | — | no-licence-found | Clean-room card: Board Minutes — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:closing-checklist` | 1 | yes | — | no-licence-found | Clean-room card: Closing Checklist — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:deal-team-summary` | 1 | yes | — | no-licence-found | Clean-room card: Deal Team Summary — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:diligence-issue-extraction` | 1 | yes | — | no-licence-found | Clean-room card: Diligence Issue Extraction — file handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:entity-compliance` | 1 | yes | — | no-licence-found | Clean-room card: Entity Compliance — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:integration-management` | 1 | yes | — | no-licence-found | Clean-room card: Integration Management — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:material-contract-schedule` | 1 | yes | — | no-licence-found | Clean-room card: Material Contract Schedule — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:tabular-review` | 4 | yes | — | no-licence-found | Clean-room card: Tabular Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/66bb92cd-170f-496d-9665-e42a2b39ad2c:written-consent` | 1 | yes | — | no-licence-found | Clean-room card: Written Consent — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a0936bf8-7c87-454a-996d-19a4c6d693dd` (12 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:cease-desist` | 1 | yes | — | no-licence-found | Clean-room card: Cease Desist — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:clearance` | 1 | yes | — | no-licence-found | Clean-room card: Clearance — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:fto-triage` | 1 | yes | — | no-licence-found | Clean-room card: Fto Triage — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:infringement-triage` | 1 | yes | — | no-licence-found | Clean-room card: Infringement Triage — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:invention-intake` | 1 | yes | — | no-licence-found | Clean-room card: Invention Intake — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:ip-clause-review` | 1 | yes | — | no-licence-found | Clean-room card: Ip Clause Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:oss-review` | 1 | yes | — | no-licence-found | Clean-room card: Oss Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:portfolio` | 1 | yes | — | no-licence-found | Clean-room card: Portfolio — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a0936bf8-7c87-454a-996d-19a4c6d693dd:takedown` | 1 | yes | — | no-licence-found | Clean-room card: Takedown — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9` (12 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:amendment-history` | 1 | yes | — | no-licence-found | Clean-room card: Amendment History — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:escalation-flagger` | 1 | yes | — | no-licence-found | Clean-room card: Escalation Flagger — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:nda-review` | 1 | yes | — | no-licence-found | Clean-room card: Nda Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:renewal-tracker` | 2 | yes | — | no-licence-found | Clean-room card: Renewal Tracker — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:review` | 1 | yes | — | no-licence-found | Clean-room card: Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:review-proposals` | 1 | yes | — | no-licence-found | Clean-room card: Review Proposals — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:saas-msa-review` | 1 | yes | — | no-licence-found | Clean-room card: Saas Msa Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:stakeholder-summary` | 1 | yes | — | no-licence-found | Clean-room card: Stakeholder Summary — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c70dfbfc-e353-4036-9ba2-c7c6e3dc25b9:vendor-agreement-review` | 1 | yes | — | no-licence-found | Clean-room card: Vendor Agreement Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `1962e6be-f7d3-4632-9589-167a33a6ac85` (11 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:3-statement-model` | 4 | yes | — | no-licence-found | Clean-room card: 3 Statement Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:audit-xls` | 1 | yes | — | no-licence-found | Clean-room card: Audit Xls — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:comps-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Comps Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:dcf-model` | 4 | yes | — | no-licence-found | Clean-room card: Dcf Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:deck-refresh` | 1 | yes | — | no-licence-found | Clean-room card: Deck Refresh — slide decks workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:ib-check-deck` | 4 | yes | — | no-licence-found | Clean-room card: Ib Check Deck — slide decks workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:lbo-model` | 1 | yes | — | no-licence-found | Clean-room card: Lbo Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:pitch-deck` | 5 | yes | — | no-licence-found | Clean-room card: Pitch Deck — slide decks workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:pptx-author` | 1 | yes | — | no-licence-found | Clean-room card: Pptx Author — slide decks workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:sector-overview` | 1 | yes | — | no-licence-found | Clean-room card: Sector Overview — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1962e6be-f7d3-4632-9589-167a33a6ac85:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `551b6b9a-65cb-4d08-bb62-e0cd21216d6d` (11 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:buyer-list` | 1 | yes | — | no-licence-found | Clean-room card: Buyer List — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:cim` | 1 | yes | — | no-licence-found | Clean-room card: Cim — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:cim-builder` | 1 | yes | — | no-licence-found | Clean-room card: Cim Builder — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:datapack-builder` | 1 | yes | — | no-licence-found | Clean-room card: Datapack Builder — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:deal-tracker` | 1 | yes | — | no-licence-found | Clean-room card: Deal Tracker — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:fsi-strip-profile` | 1 | yes | — | no-licence-found | Clean-room card: Fsi Strip Profile — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:merger-model` | 1 | yes | — | no-licence-found | Clean-room card: Merger Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:one-pager` | 1 | yes | — | no-licence-found | Clean-room card: One Pager — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:pitch-deck` | 5 | yes | — | no-licence-found | Clean-room card: Pitch Deck — slide decks workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:process-letter` | 1 | yes | — | no-licence-found | Clean-room card: Process Letter — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/551b6b9a-65cb-4d08-bb62-e0cd21216d6d:teaser` | 1 | yes | — | no-licence-found | Clean-room card: Teaser — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `0252bf1b-9f6a-4605-a5ea-e16a49554a96` (10 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-agent` | 1 | yes | — | no-licence-found | Clean-room card: Mlflow Agent — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-agent-improvement` | 3 | yes | — | no-licence-found | Clean-room card: Mlflow Agent Improvement — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-docs` | 1 | yes | — | no-licence-found | Clean-room card: Mlflow Docs — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-evaluation` | 12 | yes | — | no-licence-found | Clean-room card: Mlflow Evaluation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-onboarding` | 1 | yes | — | no-licence-found | Clean-room card: Mlflow Onboarding — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-sagemaker` | 3 | yes | — | no-licence-found | Clean-room card: Mlflow Sagemaker — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-trace-analysis` | 8 | yes | — | no-licence-found | Clean-room card: Mlflow Trace Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-trace-instrumentation` | 9 | yes | — | no-licence-found | Clean-room card: Mlflow Trace Instrumentation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-trace-metrics` | 3 | yes | — | no-licence-found | Clean-room card: Mlflow Trace Metrics — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/0252bf1b-9f6a-4605-a5ea-e16a49554a96:mlflow-trace-retrieval` | 1 | yes | — | no-licence-found | Clean-room card: Mlflow Trace Retrieval — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `02ca42ea-6047-428e-af98-95403921775f` (10 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/02ca42ea-6047-428e-af98-95403921775f:align` | 1 | yes | — | no-licence-found | Clean-room card: Align — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:debug` | 1 | yes | — | no-licence-found | Clean-room card: Debug — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:explain` | 1 | yes | — | no-licence-found | Clean-room card: Explain — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:handoff` | 1 | yes | — | no-licence-found | Clean-room card: Handoff — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:impact` | 1 | yes | — | no-licence-found | Clean-room card: Impact — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:implement` | 1 | yes | — | no-licence-found | Clean-room card: Implement — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:next-actionable` | 1 | yes | — | no-licence-found | Clean-room card: Next Actionable — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:plan-author` | 1 | yes | — | no-licence-found | Clean-room card: Plan Author — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:plan-repo` | 2 | yes | — | no-licence-found | Clean-room card: Plan Repo — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/02ca42ea-6047-428e-af98-95403921775f:verify` | 1 | yes | — | no-licence-found | Clean-room card: Verify — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `2529b2d1-9426-48a5-a8ad-2ebc77af2815` (10 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:analyze` | 1 | yes | — | no-licence-found | Clean-room card: Analyze — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:build-dashboard` | 1 | yes | — | no-licence-found | Clean-room card: Build Dashboard — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:create-viz` | 1 | yes | — | no-licence-found | Clean-room card: Create Viz — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:data-context-extractor` | 6 | yes | — | no-licence-found | Clean-room card: Data Context Extractor — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:data-visualization` | 1 | yes | — | no-licence-found | Clean-room card: Data Visualization — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:explore-data` | 1 | yes | — | no-licence-found | Clean-room card: Explore Data — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:sql-queries` | 1 | yes | — | no-licence-found | Clean-room card: Sql Queries — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:statistical-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Statistical Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:validate-data` | 1 | yes | — | no-licence-found | Clean-room card: Validate Data — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2529b2d1-9426-48a5-a8ad-2ebc77af2815:write-query` | 1 | yes | — | no-licence-found | Clean-room card: Write Query — writing and language workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `2da0c8d9-1e96-4394-b0f4-3249613186f8` (10 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:architecture` | 1 | yes | — | no-licence-found | Clean-room card: Architecture — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:code-review` | 1 | yes | — | no-licence-found | Clean-room card: Code Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:debug` | 1 | yes | — | no-licence-found | Clean-room card: Debug — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:deploy-checklist` | 1 | yes | — | no-licence-found | Clean-room card: Deploy Checklist — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:documentation` | 1 | yes | — | no-licence-found | Clean-room card: Documentation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:incident-response` | 1 | yes | — | no-licence-found | Clean-room card: Incident Response — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:standup` | 1 | yes | — | no-licence-found | Clean-room card: Standup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:system-design` | 1 | yes | — | no-licence-found | Clean-room card: System Design — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:tech-debt` | 1 | yes | — | no-licence-found | Clean-room card: Tech Debt — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2da0c8d9-1e96-4394-b0f4-3249613186f8:testing-strategy` | 1 | yes | — | no-licence-found | Clean-room card: Testing Strategy — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `6551f142-5c9b-40ff-8bf4-e29a484f5888` (10 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:auto-updater` | 1 | yes | — | no-licence-found | Clean-room card: Auto Updater — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:disable` | 1 | yes | — | no-licence-found | Clean-room card: Disable — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:registry-browser` | 2 | yes | — | no-licence-found | Clean-room card: Registry Browser — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:related-skills-surfacer` | 1 | yes | — | no-licence-found | Clean-room card: Related Skills Surfacer — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:skill-installer` | 3 | yes | — | no-licence-found | Clean-room card: Skill Installer — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:skill-manager` | 1 | yes | — | no-licence-found | Clean-room card: Skill Manager — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:skills-qa` | 1 | yes | — | no-licence-found | Clean-room card: Skills Qa — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6551f142-5c9b-40ff-8bf4-e29a484f5888:uninstall` | 1 | yes | — | no-licence-found | Clean-room card: Uninstall — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `74bd8a7e-b0ab-4af0-8320-872d84daa233` (10 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:ai-inventory` | 1 | yes | — | no-licence-found | Clean-room card: Ai Inventory — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:aia-generation` | 1 | yes | — | no-licence-found | Clean-room card: Aia Generation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:policy-monitor` | 1 | yes | — | no-licence-found | Clean-room card: Policy Monitor — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:policy-starter` | 1 | yes | — | no-licence-found | Clean-room card: Policy Starter — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:reg-gap-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Reg Gap Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:use-case-triage` | 1 | yes | — | no-licence-found | Clean-room card: Use Case Triage — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/74bd8a7e-b0ab-4af0-8320-872d84daa233:vendor-ai-review` | 1 | yes | — | no-licence-found | Clean-room card: Vendor Ai Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `096b896e-0dea-46a9-af31-2febe31f82ac` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:capacity-plan` | 1 | yes | — | no-licence-found | Clean-room card: Capacity Plan — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:change-request` | 1 | yes | — | no-licence-found | Clean-room card: Change Request — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:compliance-tracking` | 1 | yes | — | no-licence-found | Clean-room card: Compliance Tracking — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:process-doc` | 1 | yes | — | no-licence-found | Clean-room card: Process Doc — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:process-optimization` | 1 | yes | — | no-licence-found | Clean-room card: Process Optimization — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:risk-assessment` | 1 | yes | — | no-licence-found | Clean-room card: Risk Assessment — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:runbook` | 1 | yes | — | no-licence-found | Clean-room card: Runbook — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:status-report` | 1 | yes | — | no-licence-found | Clean-room card: Status Report — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/096b896e-0dea-46a9-af31-2febe31f82ac:vendor-review` | 1 | yes | — | no-licence-found | Clean-room card: Vendor Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `113d9de1-9423-4897-bc97-40c269f80b02` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:brief` | 1 | yes | — | no-licence-found | Clean-room card: Brief — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:compliance-check` | 1 | yes | — | no-licence-found | Clean-room card: Compliance Check — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:legal-response` | 1 | yes | — | no-licence-found | Clean-room card: Legal Response — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:legal-risk-assessment` | 1 | yes | — | no-licence-found | Clean-room card: Legal Risk Assessment — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:meeting-briefing` | 1 | yes | — | no-licence-found | Clean-room card: Meeting Briefing — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:review-contract` | 1 | yes | — | no-licence-found | Clean-room card: Review Contract — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:signature-request` | 1 | yes | — | no-licence-found | Clean-room card: Signature Request — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:triage-nda` | 1 | yes | — | no-licence-found | Clean-room card: Triage Nda — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/113d9de1-9423-4897-bc97-40c269f80b02:vendor-check` | 1 | yes | — | no-licence-found | Clean-room card: Vendor Check — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `43a45b16-b826-4a54-8c7e-b307c83f50bd` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:brainstorm` | 1 | yes | — | no-licence-found | Clean-room card: Brainstorm — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:competitive-brief` | 1 | yes | — | no-licence-found | Clean-room card: Competitive Brief — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:metrics-review` | 1 | yes | — | no-licence-found | Clean-room card: Metrics Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:product-brainstorming` | 1 | yes | — | no-licence-found | Clean-room card: Product Brainstorming — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:roadmap-update` | 1 | yes | — | no-licence-found | Clean-room card: Roadmap Update — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:sprint-planning` | 1 | yes | — | no-licence-found | Clean-room card: Sprint Planning — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:stakeholder-update` | 1 | yes | — | no-licence-found | Clean-room card: Stakeholder Update — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:synthesize-research` | 1 | yes | — | no-licence-found | Clean-room card: Synthesize Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/43a45b16-b826-4a54-8c7e-b307c83f50bd:write-spec` | 1 | yes | — | no-licence-found | Clean-room card: Write Spec — writing and language workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `4d394073-b7d5-46a0-ae1d-95cbd9db12c2` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:dpa-review` | 1 | yes | — | no-licence-found | Clean-room card: Dpa Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:dsar-response` | 1 | yes | — | no-licence-found | Clean-room card: Dsar Response — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:pia-generation` | 1 | yes | — | no-licence-found | Clean-room card: Pia Generation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:policy-monitor` | 1 | yes | — | no-licence-found | Clean-room card: Policy Monitor — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:reg-gap-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Reg Gap Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4d394073-b7d5-46a0-ae1d-95cbd9db12c2:use-case-triage` | 1 | yes | — | no-licence-found | Clean-room card: Use Case Triage — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:comments` | 1 | yes | — | no-licence-found | Clean-room card: Comments — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:gap-surfacer` | 3 | yes | — | no-licence-found | Clean-room card: Gap Surfacer — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:gaps` | 1 | yes | — | no-licence-found | Clean-room card: Gaps — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:policy-diff` | 1 | yes | — | no-licence-found | Clean-room card: Policy Diff — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:policy-redraft` | 1 | yes | — | no-licence-found | Clean-room card: Policy Redraft — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8f3bdf9c-a683-40c3-8a4b-29a3d0cfda80:reg-feed-watcher` | 2 | yes | — | no-licence-found | Clean-room card: Reg Feed Watcher — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a993a9a6-82b4-4690-9149-e462305d65cb` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:branded-vs-nonbranded-split` | 2 | yes | — | no-licence-found | Clean-room card: Branded Vs Nonbranded Split — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:geo-and-device-seo-split` | 2 | yes | — | no-licence-found | Clean-room card: Geo And Device Seo Split — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:keyword-cannibalization-audit` | 1 | yes | — | no-licence-found | Clean-room card: Keyword Cannibalization Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:migration-outage-and-decay` | 1 | yes | — | no-licence-found | Clean-room card: Migration Outage And Decay — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:page-copy-and-h1-alignment` | 1 | yes | — | no-licence-found | Clean-room card: Page Copy And H1 Alignment — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:page-type-url-segmentation` | 1 | yes | — | no-licence-found | Clean-room card: Page Type Url Segmentation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:rich-results-and-search-appearance` | 2 | yes | — | no-licence-found | Clean-room card: Rich Results And Search Appearance — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:settled-window-and-deltas` | 1 | yes | — | no-licence-found | Clean-room card: Settled Window And Deltas — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a993a9a6-82b4-4690-9149-e462305d65cb:striking-distance-and-ctr-bleed` | 1 | yes | — | no-licence-found | Clean-room card: Striking Distance And Ctr Bleed — search visibility workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `d9212de7-e5de-42f9-bb26-fe81a40f555f` (9 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:account-email-audit` | 1 | yes | — | no-licence-found | Clean-room card: Account Email Audit — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:age-and-region-testing` | 1 | yes | — | no-licence-found | Clean-room card: Age And Region Testing — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:auth-regression-pack` | 1 | yes | — | no-licence-found | Clean-room card: Auth Regression Pack — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:email-delivery-troubleshooting` | 1 | yes | — | no-licence-found | Clean-room card: Email Delivery Troubleshooting — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:marketing-email-testing` | 1 | yes | — | no-licence-found | Clean-room card: Marketing Email Testing — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:mobile-sign-up-testing` | 1 | yes | — | no-licence-found | Clean-room card: Mobile Sign Up Testing — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:proxymail-qa` | 1 | yes | — | no-licence-found | Clean-room card: Proxymail Qa — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:sign-up-form-setup` | 1 | yes | — | no-licence-found | Clean-room card: Sign Up Form Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/d9212de7-e5de-42f9-bb26-fe81a40f555f:signup-form-email-validation` | 1 | yes | — | no-licence-found | Clean-room card: Signup Form Email Validation — email handling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `1eee7fbd-34e3-478c-ab3f-9c87e61b1e41` (8 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:alts-brief` | 1 | yes | — | no-licence-found | Clean-room card: Alts Brief — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:compliance` | 2 | yes | — | no-licence-found | Clean-room card: Compliance — legal and compliance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:estate-and-tax-brief` | 1 | yes | — | no-licence-found | Clean-room card: Estate And Tax Brief — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:onboarding` | 3 | yes | — | no-licence-found | Clean-room card: Onboarding — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:portfolio-rebalance-review` | 3 | yes | — | no-licence-found | Clean-room card: Portfolio Rebalance Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:post-meeting` | 1 | yes | — | no-licence-found | Clean-room card: Post Meeting — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:pre-meeting` | 2 | yes | — | no-licence-found | Clean-room card: Pre Meeting — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/1eee7fbd-34e3-478c-ab3f-9c87e61b1e41:prospect-intake` | 4 | yes | — | no-licence-found | Clean-room card: Prospect Intake — sales and support workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `2bc16b57-cbe3-4972-8484-3d50bb505e17` (8 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:design-exit-intent-popup` | 1 | yes | — | no-licence-found | Clean-room card: Design Exit Intent Popup — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:design-gamified-popup` | 1 | yes | — | no-licence-found | Clean-room card: Design Gamified Popup — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:design-popup` | 2 | yes | — | no-licence-found | Clean-room card: Design Popup — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:design-promo-popup` | 1 | yes | — | no-licence-found | Clean-room card: Design Promo Popup — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:design-signup-popup` | 1 | yes | — | no-licence-found | Clean-room card: Design Signup Popup — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:prepare-poptin-popup` | 1 | yes | — | no-licence-found | Clean-room card: Prepare Poptin Popup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:qa-popup` | 1 | yes | — | no-licence-found | Clean-room card: Qa Popup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/2bc16b57-cbe3-4972-8484-3d50bb505e17:write-popup-copy` | 1 | yes | — | no-licence-found | Clean-room card: Write Popup Copy — marketing workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `498442fb-b6dc-44fc-a383-40e149533e93` (8 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-check-status` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Check Status — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-cli-setup` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Cli Setup — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-protein-design` | 12 | yes | — | no-licence-found | Clean-room card: Boltz Protein Design — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-protein-screen` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Protein Screen — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-small-molecule-adme` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Small Molecule Adme — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-small-molecule-design` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Small Molecule Design — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-small-molecule-screen` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Small Molecule Screen — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/498442fb-b6dc-44fc-a383-40e149533e93:boltz-structure-and-binding` | 4 | yes | — | no-licence-found | Clean-room card: Boltz Structure And Binding — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `72eeaff8-c485-497c-a74d-f1d213168605` (8 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:audit-support` | 1 | yes | — | no-licence-found | Clean-room card: Audit Support — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:close-management` | 1 | yes | — | no-licence-found | Clean-room card: Close Management — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:financial-statements` | 1 | yes | — | no-licence-found | Clean-room card: Financial Statements — finance operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:journal-entry` | 1 | yes | — | no-licence-found | Clean-room card: Journal Entry — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:journal-entry-prep` | 1 | yes | — | no-licence-found | Clean-room card: Journal Entry Prep — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:reconciliation` | 1 | yes | — | no-licence-found | Clean-room card: Reconciliation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:sox-testing` | 1 | yes | — | no-licence-found | Clean-room card: Sox Testing — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/72eeaff8-c485-497c-a74d-f1d213168605:variance-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Variance Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `88ac0c0d-7278-4d4b-8f03-55180b9dbc05` (8 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:brand-review` | 1 | yes | — | no-licence-found | Clean-room card: Brand Review — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:campaign-plan` | 1 | yes | — | no-licence-found | Clean-room card: Campaign Plan — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:competitive-brief` | 1 | yes | — | no-licence-found | Clean-room card: Competitive Brief — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:content-creation` | 1 | yes | — | no-licence-found | Clean-room card: Content Creation — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:draft-content` | 1 | yes | — | no-licence-found | Clean-room card: Draft Content — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:email-sequence` | 1 | yes | — | no-licence-found | Clean-room card: Email Sequence — email handling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:performance-report` | 1 | yes | — | no-licence-found | Clean-room card: Performance Report — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/88ac0c0d-7278-4d4b-8f03-55180b9dbc05:seo-audit` | 1 | yes | — | no-licence-found | Clean-room card: Seo Audit — search visibility workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `cdcf6ad2-2e67-408e-9c44-82185e035c63` (8 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:agent-development` | 7 | yes | — | no-licence-found | Clean-room card: Agent Development — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:command-development` | 11 | yes | — | no-licence-found | Clean-room card: Command Development — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:create-plugin` | 1 | yes | — | no-licence-found | Clean-room card: Create Plugin — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:hook-development` | 11 | yes | — | no-licence-found | Clean-room card: Hook Development — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:mcp-integration` | 7 | yes | — | no-licence-found | Clean-room card: Mcp Integration — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:plugin-settings` | 8 | yes | — | no-licence-found | Clean-room card: Plugin Settings — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:plugin-structure` | 7 | yes | — | no-licence-found | Clean-room card: Plugin Structure — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/cdcf6ad2-2e67-408e-9c44-82185e035c63:skill-development` | 2 | yes | — | no-licence-found | Clean-room card: Skill Development — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `492da8e4-6c5e-465b-8666-05d338a7d8c8` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:audience-distribution-panel` | 2 | yes | — | no-licence-found | Clean-room card: Audience Distribution Panel — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:ecommerce-cro-panel` | 2 | yes | — | no-licence-found | Clean-room card: Ecommerce Cro Panel — commerce and ordering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:marketing-parliament` | 2 | yes | — | no-licence-found | Clean-room card: Marketing Parliament — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:offer-copy-panel` | 2 | yes | — | no-licence-found | Clean-room card: Offer Copy Panel — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:proposal-sales-panel` | 2 | yes | — | no-licence-found | Clean-room card: Proposal Sales Panel — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:saas-growth-panel` | 2 | yes | — | no-licence-found | Clean-room card: Saas Growth Panel — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/492da8e4-6c5e-465b-8666-05d338a7d8c8:support-channel-panel` | 2 | yes | — | no-licence-found | Clean-room card: Support Channel Panel — sales and support workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `5a178149-86bb-471e-b087-b9292fa3c553` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:build-integration` | 4 | yes | — | no-licence-found | Clean-room card: Build Integration — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:configure-site` | 163 | yes | — | no-licence-found | Clean-room card: Configure Site — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:cr-create` | 2 | yes | — | no-licence-found | Clean-room card: Cr Create — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:cr-review` | 1 | yes | — | no-licence-found | Clean-room card: Cr Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:document-code-change` | 6 | yes | — | no-licence-found | Clean-room card: Document Code Change — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:write-docs` | 7 | yes | — | no-licence-found | Clean-room card: Write Docs — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5a178149-86bb-471e-b087-b9292fa3c553:write-openapi` | 3 | yes | — | no-licence-found | Clean-room card: Write Openapi — writing and language workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `6978446c-8216-4dd0-b3a1-b1b8e828affe` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:create-test-run` | 1 | yes | — | permissive | Create a Kobiton test run from a test case or suite, then offer to monitor it. When the user gives only partial details (or just a test case id), fill the rest… |
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:doctor` | 1 | yes | — | no-licence-found | Clean-room card: Doctor — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:drive-automation-session` | 9 | yes | — | permissive | Drive an already-reserved Kobiton device from a natural-language intent. Opens an automation Appium session directly against the Kobiton WebDriver hub, runs an… |
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:monitor-test-run` | 3 | yes | — | permissive | Watch a running Kobiton test run and narrate it to the user: read the org's live-remediation flag up front, poll the run until every execution is terminal, sur… |
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:run-automation-suite` | 10 | yes | — | permissive | Run local Appium test scripts against Kobiton devices. Guides through app upload, device selection, capability parsing, and local execution. Use when the user… |
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:run-interactive-session` | 4 | yes | — | permissive | Perform interactive testing on Kobiton devices using natural language. Translates user intents into CLI commands - WebDriver actions (find elements, type, clic… |
| `plugins/6978446c-8216-4dd0-b3a1-b1b8e828affe:setup` | 1 | yes | — | no-licence-found | Clean-room card: Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `9b2ee417-317b-44b9-b4e9-dc15fd9b597f` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-account-audit` | 1 | yes | — | permissive | Audits a Meta (Facebook and Instagram) ad account end to end: whether each ad set can exit learning on its optimisation event, attribution settings, campaign s… |
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-audience-overlap` | 1 | yes | — | permissive | Finds Meta ad sets that aim at the same people: compares each active ad set's locations, ages, custom and lookalike audiences, exclusions and interests, flags… |
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-budget-bid-review` | 1 | yes | — | permissive | Reviews Meta budgets and bid strategies: month-end pacing against the monthly budget, campaign or ad set budgets, budget spread against results, bid strategy a… |
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-campaign-build` | 1 | yes | — | permissive | Plans a complete Meta (Facebook and Instagram) campaign from a short brief: objective, optimisation event, budget and bid strategy, ad sets with audiences and… |
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-creative-fatigue` | 1 | yes | — | permissive | Finds Facebook and Instagram ads that are wearing out: compares each ad's first and second half on CPM, link click rate, frequency and cost per result, adds Me… |
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-lead-ads` | 1 | yes | — | permissive | Reviews and builds Meta lead ads (instant forms): cost per lead by ad and form, form type and questions against lead quality, how leads reach the CRM and how f… |
| `plugins/9b2ee417-317b-44b9-b4e9-dc15fd9b597f:meta-pixel-capi-check` | 1 | yes | — | permissive | Checks a Meta pixel and Conversions API setup: whether each key event is received, browser against server counts, deduplication keys, event match quality and M… |

### Publisher `a3c5e503-e627-4c00-b6d9-048d54ef6eb2` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:cold-start-interview` | 1 | yes | — | no-licence-found | Clean-room card: Cold Start Interview — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:customize` | 1 | yes | — | no-licence-found | Clean-room card: Customize — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:feature-risk-assessment` | 1 | yes | — | no-licence-found | Clean-room card: Feature Risk Assessment — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:is-this-a-problem` | 1 | yes | — | no-licence-found | Clean-room card: Is This A Problem — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:launch-review` | 2 | yes | — | no-licence-found | Clean-room card: Launch Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:marketing-claims-review` | 1 | yes | — | no-licence-found | Clean-room card: Marketing Claims Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a3c5e503-e627-4c00-b6d9-048d54ef6eb2:matter-workspace` | 1 | yes | — | no-licence-found | Clean-room card: Matter Workspace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `afe29730-8d0c-470c-801a-a52a510c0510` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:accessibility-review` | 1 | yes | — | no-licence-found | Clean-room card: Accessibility Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:design-critique` | 1 | yes | — | no-licence-found | Clean-room card: Design Critique — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:design-handoff` | 1 | yes | — | no-licence-found | Clean-room card: Design Handoff — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:design-system` | 1 | yes | — | no-licence-found | Clean-room card: Design System — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:research-synthesis` | 1 | yes | — | no-licence-found | Clean-room card: Research Synthesis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:user-research` | 1 | yes | — | no-licence-found | Clean-room card: User Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/afe29730-8d0c-470c-801a-a52a510c0510:ux-copy` | 1 | yes | — | no-licence-found | Clean-room card: Ux Copy — visual design workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `ebd0ade1-165d-4dc6-95dc-624381cc99ec` (7 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:api-gateway` | 19 | yes | — | no-licence-found | Clean-room card: Api Gateway — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:aws-lambda` | 10 | yes | — | no-licence-found | Clean-room card: Aws Lambda — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:aws-lambda-durable-functions` | 12 | yes | — | no-licence-found | Clean-room card: Aws Lambda Durable Functions — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:aws-lambda-managed-instances` | 8 | yes | — | no-licence-found | Clean-room card: Aws Lambda Managed Instances — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:aws-lambda-microvms` | 7 | yes | — | no-licence-found | Clean-room card: Aws Lambda Microvms — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:aws-serverless-deployment` | 6 | yes | — | no-licence-found | Clean-room card: Aws Serverless Deployment — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/ebd0ade1-165d-4dc6-95dc-624381cc99ec:aws-step-functions` | 16 | yes | — | no-licence-found | Clean-room card: Aws Step Functions — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `155398f9-638a-4d42-b946-cddce0fd5449` (6 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/155398f9-638a-4d42-b946-cddce0fd5449:3-statement-model` | 4 | yes | — | no-licence-found | Clean-room card: 3 Statement Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/155398f9-638a-4d42-b946-cddce0fd5449:audit-xls` | 1 | yes | — | no-licence-found | Clean-room card: Audit Xls — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/155398f9-638a-4d42-b946-cddce0fd5449:comps-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Comps Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/155398f9-638a-4d42-b946-cddce0fd5449:dcf-model` | 4 | yes | — | no-licence-found | Clean-room card: Dcf Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/155398f9-638a-4d42-b946-cddce0fd5449:lbo-model` | 1 | yes | — | no-licence-found | Clean-room card: Lbo Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/155398f9-638a-4d42-b946-cddce0fd5449:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `4f39e9c7-9bb2-480e-982a-eb42697a160c` (6 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:instrument-data-to-allotrope` | 11 | yes | — | permissive | Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV. Use this skill when scientis… |
| `plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:nextflow-development` | 22 | yes | — | permissive | Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when analyzing RNA-seq, WGS/WES, or ATAC-seq data—either local FASTQs or… |
| `plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:scientific-problem-selection` | 11 | yes | — | permissive | This skill should be used when scientists need help with research problem selection, project ideation, troubleshooting stuck projects, or strategic scientific… |
| `plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:scvi-tools` | 22 | yes | — | permissive | Deep learning for single-cell analysis using scvi-tools. This skill should be used when users need (1) data integration and batch correction with scVI/scANVI,… |
| `plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:single-cell-rna-qc` | 6 | yes | — | permissive | Performs quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best practices with MAD-based filtering and comprehensive visualization… |
| `plugins/4f39e9c7-9bb2-480e-982a-eb42697a160c:start` | 1 | yes | — | no-licence-found | Clean-room card: Start — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `53a6edd8-ecab-4c72-9b13-7a4547041c7a` (6 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/53a6edd8-ecab-4c72-9b13-7a4547041c7a:accrual-schedule` | 1 | yes | — | no-licence-found | Clean-room card: Accrual Schedule — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/53a6edd8-ecab-4c72-9b13-7a4547041c7a:break-trace` | 1 | yes | — | no-licence-found | Clean-room card: Break Trace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/53a6edd8-ecab-4c72-9b13-7a4547041c7a:gl-recon` | 1 | yes | — | no-licence-found | Clean-room card: Gl Recon — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/53a6edd8-ecab-4c72-9b13-7a4547041c7a:nav-tieout` | 1 | yes | — | no-licence-found | Clean-room card: Nav Tieout — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/53a6edd8-ecab-4c72-9b13-7a4547041c7a:roll-forward` | 1 | yes | — | no-licence-found | Clean-room card: Roll Forward — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/53a6edd8-ecab-4c72-9b13-7a4547041c7a:variance-commentary` | 1 | yes | — | no-licence-found | Clean-room card: Variance Commentary — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `9e50db20-d21d-4d28-ad42-7bbaf5e212eb` (6 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/9e50db20-d21d-4d28-ad42-7bbaf5e212eb:app-release-prep` | 2 | yes | — | proprietary/custom | Clean-room card: App Release Prep — mobile apps workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `plugins/9e50db20-d21d-4d28-ad42-7bbaf5e212eb:appscreens` | 12 | yes | — | proprietary/custom | Clean-room card: Appscreens — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `plugins/9e50db20-d21d-4d28-ad42-7bbaf5e212eb:screenshot-ab-test` | 2 | yes | — | proprietary/custom | Clean-room card: Screenshot Ab Test — software engineering workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `plugins/9e50db20-d21d-4d28-ad42-7bbaf5e212eb:screenshot-audit` | 2 | yes | — | proprietary/custom | Clean-room card: Screenshot Audit — software engineering workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `plugins/9e50db20-d21d-4d28-ad42-7bbaf5e212eb:screenshot-inspiration` | 2 | yes | — | proprietary/custom | Clean-room card: Screenshot Inspiration — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |
| `plugins/9e50db20-d21d-4d28-ad42-7bbaf5e212eb:screenshot-reference-match` | 2 | yes | — | proprietary/custom | Clean-room card: Screenshot Reference Match — general task assistance workflow (HOLD, proprietary/custom licence; see cards-index.md). |

### Publisher `a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd` (6 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd:attack-surface-analysis` | 5 | yes | — | no-licence-found | Clean-room card: Attack Surface Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd:ci-review` | 1 | yes | — | no-licence-found | Clean-room card: Ci Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd:claude-security` | 10 | yes | — | no-licence-found | Clean-room card: Claude Security — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd:hosted` | 1 | yes | — | no-licence-found | Clean-room card: Hosted — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd:install-cli` | 1 | yes | — | no-licence-found | Clean-room card: Install Cli — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a800bba9-a6dd-4c1b-8aec-3ee7a1e798bd:threat-model` | 1 | yes | — | no-licence-found | Clean-room card: Threat Model — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `c26434eb-beec-4402-a35c-4764baa18a13` (6 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/c26434eb-beec-4402-a35c-4764baa18a13:audit-xls` | 1 | yes | — | no-licence-found | Clean-room card: Audit Xls — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c26434eb-beec-4402-a35c-4764baa18a13:earnings-analysis` | 4 | yes | — | no-licence-found | Clean-room card: Earnings Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c26434eb-beec-4402-a35c-4764baa18a13:earnings-preview` | 1 | yes | — | no-licence-found | Clean-room card: Earnings Preview — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c26434eb-beec-4402-a35c-4764baa18a13:model-update` | 1 | yes | — | no-licence-found | Clean-room card: Model Update — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c26434eb-beec-4402-a35c-4764baa18a13:morning-note` | 1 | yes | — | no-licence-found | Clean-room card: Morning Note — writing and language workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c26434eb-beec-4402-a35c-4764baa18a13:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `03520ac0-27fa-4fc6-a07d-3b4c645e4c0d` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/03520ac0-27fa-4fc6-a07d-3b4c645e4c0d:digest` | 1 | yes | — | no-licence-found | Clean-room card: Digest — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/03520ac0-27fa-4fc6-a07d-3b4c645e4c0d:knowledge-synthesis` | 1 | yes | — | no-licence-found | Clean-room card: Knowledge Synthesis — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/03520ac0-27fa-4fc6-a07d-3b4c645e4c0d:search` | 1 | yes | — | no-licence-found | Clean-room card: Search — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/03520ac0-27fa-4fc6-a07d-3b4c645e4c0d:search-strategy` | 1 | yes | — | no-licence-found | Clean-room card: Search Strategy — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/03520ac0-27fa-4fc6-a07d-3b4c645e4c0d:source-management` | 1 | yes | — | no-licence-found | Clean-room card: Source Management — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `301d540d-a7f6-44b1-9ae9-d07a255fbe7c` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/301d540d-a7f6-44b1-9ae9-d07a255fbe7c:brand-voice-enforcement` | 3 | yes | — | no-licence-found | Clean-room card: Brand Voice Enforcement — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/301d540d-a7f6-44b1-9ae9-d07a255fbe7c:discover-brand` | 3 | yes | — | no-licence-found | Clean-room card: Discover Brand — visual design workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/301d540d-a7f6-44b1-9ae9-d07a255fbe7c:enforce-voice` | 1 | yes | — | no-licence-found | Clean-room card: Enforce Voice — audio work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/301d540d-a7f6-44b1-9ae9-d07a255fbe7c:generate-guidelines` | 1 | yes | — | no-licence-found | Clean-room card: Generate Guidelines — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/301d540d-a7f6-44b1-9ae9-d07a255fbe7c:guideline-generation` | 3 | yes | — | no-licence-found | Clean-room card: Guideline Generation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `4cd117e2-0a08-46af-9fc7-2da86474c15b` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4cd117e2-0a08-46af-9fc7-2da86474c15b:42crunch-api-security-testing` | 1 | yes | — | no-licence-found | Clean-room card: 42crunch Api Security Testing — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4cd117e2-0a08-46af-9fc7-2da86474c15b:42crunch-audit` | 1 | yes | — | no-licence-found | Clean-room card: 42crunch Audit — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4cd117e2-0a08-46af-9fc7-2da86474c15b:42crunch-scan` | 1 | yes | — | no-licence-found | Clean-room card: 42crunch Scan — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4cd117e2-0a08-46af-9fc7-2da86474c15b:42crunch-setup` | 1 | yes | — | no-licence-found | Clean-room card: 42crunch Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4cd117e2-0a08-46af-9fc7-2da86474c15b:generate-oas` | 1 | yes | — | no-licence-found | Clean-room card: Generate Oas — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `621d678f-571e-40ab-a4d2-88f23dac41c2` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/621d678f-571e-40ab-a4d2-88f23dac41c2:competitive-analysis` | 3 | yes | — | no-licence-found | Clean-room card: Competitive Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/621d678f-571e-40ab-a4d2-88f23dac41c2:comps-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Comps Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/621d678f-571e-40ab-a4d2-88f23dac41c2:idea-generation` | 1 | yes | — | no-licence-found | Clean-room card: Idea Generation — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/621d678f-571e-40ab-a4d2-88f23dac41c2:pptx-author` | 1 | yes | — | no-licence-found | Clean-room card: Pptx Author — slide decks workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/621d678f-571e-40ab-a4d2-88f23dac41c2:sector-overview` | 1 | yes | — | no-licence-found | Clean-room card: Sector Overview — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `6459f953-4d1a-44e8-b5af-ae0562830e94` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/6459f953-4d1a-44e8-b5af-ae0562830e94:configure` | 1 | yes | — | no-licence-found | Clean-room card: Configure — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6459f953-4d1a-44e8-b5af-ae0562830e94:help` | 1 | yes | — | no-licence-found | Clean-room card: Help — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6459f953-4d1a-44e8-b5af-ae0562830e94:hookify` | 1 | yes | — | no-licence-found | Clean-room card: Hookify — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6459f953-4d1a-44e8-b5af-ae0562830e94:list` | 1 | yes | — | no-licence-found | Clean-room card: List — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6459f953-4d1a-44e8-b5af-ae0562830e94:writing-hookify-rules` | 1 | yes | — | no-licence-found | Clean-room card: Writing Hookify Rules — writing and language workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `9a625217-1cef-45c0-a74f-df58855882dd` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/9a625217-1cef-45c0-a74f-df58855882dd:accrual-schedule` | 1 | yes | — | no-licence-found | Clean-room card: Accrual Schedule — scheduling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/9a625217-1cef-45c0-a74f-df58855882dd:audit-xls` | 1 | yes | — | no-licence-found | Clean-room card: Audit Xls — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/9a625217-1cef-45c0-a74f-df58855882dd:roll-forward` | 1 | yes | — | no-licence-found | Clean-room card: Roll Forward — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/9a625217-1cef-45c0-a74f-df58855882dd:variance-commentary` | 1 | yes | — | no-licence-found | Clean-room card: Variance Commentary — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/9a625217-1cef-45c0-a74f-df58855882dd:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a0130fe5-eb77-4ac7-a11d-810d6913d3df` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:business-plan` | 8 | yes | — | permissive | Build or extend a business plan, a budget, a forecast or a three-statement model (P&L, balance sheet, cash flow) in Layerz; add assumptions, formulas, drivers,… |
| `plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:monthly-close` | 4 | yes | — | permissive | Monthly close and FP&A reporting in Layerz: import actuals from a ledger export, FEC, trial balance, bank or accounting export; map accounts to the model lines… |
| `plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:review-and-fix` | 4 | yes | — | permissive | Review and fix a Layerz model: a check fails, the balance sheet does not balance, "the numbers are wrong", a model is not computable, verify that a refactor ch… |
| `plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:scenarios-and-cash` | 3 | yes | — | permissive | Scenarios and cash flow in Layerz, for a budget, a forecast or a business plan: a base, upside and downside case, a fundraise or a delayed hire, runway, a cash… |
| `plugins/a0130fe5-eb77-4ac7-a11d-810d6913d3df:start` | 5 | yes | — | permissive | First steps with Layerz, for a first budget, forecast, business plan or cash flow plan: the first conversation, a workspace with no model yet, "what can Layerz… |

### Publisher `aab3308b-3931-463e-937c-1a804f3853e0` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/aab3308b-3931-463e-937c-1a804f3853e0:annotate` | 1 | yes | — | no-licence-found | Clean-room card: Annotate — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/aab3308b-3931-463e-937c-1a804f3853e0:fill-form` | 1 | yes | — | no-licence-found | Clean-room card: Fill Form — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/aab3308b-3931-463e-937c-1a804f3853e0:open` | 1 | yes | — | no-licence-found | Clean-room card: Open — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/aab3308b-3931-463e-937c-1a804f3853e0:sign` | 1 | yes | — | no-licence-found | Clean-room card: Sign — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/aab3308b-3931-463e-937c-1a804f3853e0:view-pdf` | 1 | yes | — | no-licence-found | Clean-room card: View Pdf — document work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `c620fdf0-c238-4d52-aad4-ccd00412b015` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/c620fdf0-c238-4d52-aad4-ccd00412b015:autofix` | 2 | yes | — | no-licence-found | Clean-room card: Autofix — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c620fdf0-c238-4d52-aad4-ccd00412b015:code-review` | 5 | yes | — | no-licence-found | Clean-room card: Code Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c620fdf0-c238-4d52-aad4-ccd00412b015:coderabbit-config` | 1 | yes | — | no-licence-found | Clean-room card: Coderabbit Config — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c620fdf0-c238-4d52-aad4-ccd00412b015:coderabbit-setup` | 1 | yes | — | no-licence-found | Clean-room card: Coderabbit Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c620fdf0-c238-4d52-aad4-ccd00412b015:setup` | 1 | yes | — | no-licence-found | Clean-room card: Setup — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `db4cea73-cc30-4023-a716-7d0e31dd14d0` (5 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/db4cea73-cc30-4023-a716-7d0e31dd14d0:customer-escalation` | 1 | yes | — | no-licence-found | Clean-room card: Customer Escalation — sales and support workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/db4cea73-cc30-4023-a716-7d0e31dd14d0:customer-research` | 1 | yes | — | no-licence-found | Clean-room card: Customer Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/db4cea73-cc30-4023-a716-7d0e31dd14d0:draft-response` | 1 | yes | — | no-licence-found | Clean-room card: Draft Response — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/db4cea73-cc30-4023-a716-7d0e31dd14d0:kb-article` | 1 | yes | — | no-licence-found | Clean-room card: Kb Article — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/db4cea73-cc30-4023-a716-7d0e31dd14d0:ticket-triage` | 1 | yes | — | no-licence-found | Clean-room card: Ticket Triage — sales and support workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `28339e4b-bbbb-457e-98b0-d2ec7d56704f` (4 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:memory-management` | 1 | yes | — | no-licence-found | Clean-room card: Memory Management — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:start` | 1 | yes | — | no-licence-found | Clean-room card: Start — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:task-management` | 1 | yes | — | no-licence-found | Clean-room card: Task Management — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/28339e4b-bbbb-457e-98b0-d2ec7d56704f:update` | 1 | yes | — | no-licence-found | Clean-room card: Update — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `302fb7cc-f654-4b59-a038-bd4daba1375e` (4 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/302fb7cc-f654-4b59-a038-bd4daba1375e:add-app-to-server` | 1 | yes | — | no-licence-found | Clean-room card: Add App To Server — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/302fb7cc-f654-4b59-a038-bd4daba1375e:convert-web-app` | 1 | yes | — | no-licence-found | Clean-room card: Convert Web App — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/302fb7cc-f654-4b59-a038-bd4daba1375e:create-mcp-app` | 1 | yes | — | no-licence-found | Clean-room card: Create Mcp App — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/302fb7cc-f654-4b59-a038-bd4daba1375e:migrate-oai-app` | 1 | yes | — | no-licence-found | Clean-room card: Migrate Oai App — mobile apps workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `5c602b44-d200-431c-9e89-9a80c80b4cc7` (4 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/5c602b44-d200-431c-9e89-9a80c80b4cc7:letmewatch` | 3 | yes | — | no-licence-found | Clean-room card: Letmewatch — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5c602b44-d200-431c-9e89-9a80c80b4cc7:video` | 1 | yes | — | no-licence-found | Clean-room card: Video — video and motion workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5c602b44-d200-431c-9e89-9a80c80b4cc7:video-dir` | 1 | yes | — | no-licence-found | Clean-room card: Video Dir — video and motion workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/5c602b44-d200-431c-9e89-9a80c80b4cc7:video-last` | 1 | yes | — | no-licence-found | Clean-room card: Video Last — video and motion workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a1b791e4-589d-4438-bdff-2c9269993715` (4 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a1b791e4-589d-4438-bdff-2c9269993715:client-report` | 1 | yes | — | no-licence-found | Clean-room card: Client Report — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a1b791e4-589d-4438-bdff-2c9269993715:client-review` | 1 | yes | — | no-licence-found | Clean-room card: Client Review — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a1b791e4-589d-4438-bdff-2c9269993715:investment-proposal` | 1 | yes | — | no-licence-found | Clean-room card: Investment Proposal — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/a1b791e4-589d-4438-bdff-2c9269993715:pptx-author` | 1 | yes | — | no-licence-found | Clean-room card: Pptx Author — slide decks workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `bd85d2f2-b963-40e8-9a62-bbc368285164` (4 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/bd85d2f2-b963-40e8-9a62-bbc368285164:ic-memo` | 1 | yes | — | no-licence-found | Clean-room card: Ic Memo — document work workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/bd85d2f2-b963-40e8-9a62-bbc368285164:portfolio-monitoring` | 1 | yes | — | no-licence-found | Clean-room card: Portfolio Monitoring — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/bd85d2f2-b963-40e8-9a62-bbc368285164:returns-analysis` | 1 | yes | — | no-licence-found | Clean-room card: Returns Analysis — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/bd85d2f2-b963-40e8-9a62-bbc368285164:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `dcc8cba0-6447-45eb-b50e-512c280af3e8` (4 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/dcc8cba0-6447-45eb-b50e-512c280af3e8:audit-xls` | 1 | yes | — | no-licence-found | Clean-room card: Audit Xls — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dcc8cba0-6447-45eb-b50e-512c280af3e8:break-trace` | 1 | yes | — | no-licence-found | Clean-room card: Break Trace — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dcc8cba0-6447-45eb-b50e-512c280af3e8:gl-recon` | 1 | yes | — | no-licence-found | Clean-room card: Gl Recon — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/dcc8cba0-6447-45eb-b50e-512c280af3e8:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `05fda2ef-b4cc-4e9a-a2d6-7e7beb2b3c93` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/05fda2ef-b4cc-4e9a-a2d6-7e7beb2b3c93:audit-xls` | 1 | yes | — | no-licence-found | Clean-room card: Audit Xls — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/05fda2ef-b4cc-4e9a-a2d6-7e7beb2b3c93:nav-tieout` | 1 | yes | — | no-licence-found | Clean-room card: Nav Tieout — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/05fda2ef-b4cc-4e9a-a2d6-7e7beb2b3c93:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `2d2b4f4c-7ddd-483a-8403-507540f53439` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/2d2b4f4c-7ddd-483a-8403-507540f53439:bugs` | 1 | yes | — | permissive | Show what Qlane found on a pull request or a recent test run — defects, failing and blocked cases, the steps to reproduce them and their evidence — then locate… |
| `plugins/2d2b4f4c-7ddd-483a-8403-507540f53439:setup-env` | 1 | yes | — | permissive | Set up Qlane testing for this repository — find or create its Qlane project, create or fix a test target, have the developer enter its variables and test crede… |
| `plugins/2d2b4f4c-7ddd-483a-8403-507540f53439:test-local-changes` | 1 | yes | — | permissive | Test uncommitted local changes before opening a pull request. Asks Qlane to plan what should be tested for the current diff, then exercises those cases against… |

### Publisher `3ac4e534-1dc6-4139-8c06-b4ef43e6e706` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/3ac4e534-1dc6-4139-8c06-b4ef43e6e706:deepcalc-onboarding` | 1 | yes | — | no-licence-found | Clean-room card: Deepcalc Onboarding — people operations workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/3ac4e534-1dc6-4139-8c06-b4ef43e6e706:deepcalc-public-data` | 1 | yes | — | no-licence-found | Clean-room card: Deepcalc Public Data — data analysis workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/3ac4e534-1dc6-4139-8c06-b4ef43e6e706:deepcalc-workbooks` | 1 | yes | — | no-licence-found | Clean-room card: Deepcalc Workbooks — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `4da1622a-201b-43b2-bc96-62dc2c93cb29` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4da1622a-201b-43b2-bc96-62dc2c93cb29:add-and-validate-guardian-developer-semgrep-rule` | 1 | yes | — | no-licence-found | Clean-room card: Add And Validate Guardian Developer Semgrep Rule — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4da1622a-201b-43b2-bc96-62dc2c93cb29:install-mfw` | 3 | yes | — | no-licence-found | Clean-room card: Install Mfw — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/4da1622a-201b-43b2-bc96-62dc2c93cb29:remove-guardian-developer-semgrep-rule` | 1 | yes | — | no-licence-found | Clean-room card: Remove Guardian Developer Semgrep Rule — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `561a127f-765f-419a-83f5-3b8c24b17fac` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/561a127f-765f-419a-83f5-3b8c24b17fac:kyc-doc-parse` | 1 | yes | — | no-licence-found | Clean-room card: Kyc Doc Parse — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/561a127f-765f-419a-83f5-3b8c24b17fac:kyc-rules` | 1 | yes | — | no-licence-found | Clean-room card: Kyc Rules — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/561a127f-765f-419a-83f5-3b8c24b17fac:xlsx-author` | 1 | yes | — | no-licence-found | Clean-room card: Xlsx Author — spreadsheet work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `56a5d30d-5522-43e9-8593-ce0cbcfaade6` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/56a5d30d-5522-43e9-8593-ce0cbcfaade6:deepeval` | 16 | yes | — | permissive | DeepEval evaluation workflow for AI agents and LLM applications. TRIGGER when the user wants to evaluate or improve an AI agent, tool-using workflow, multi-tur… |
| `plugins/56a5d30d-5522-43e9-8593-ce0cbcfaade6:deepeval-otel` | 7 | yes | — | permissive | Export raw OpenTelemetry traces from an AI application to Confident AI's Observatory. TRIGGER when the user wants to send OpenTelemetry or OTLP traces/spans fr… |
| `plugins/56a5d30d-5522-43e9-8593-ce0cbcfaade6:deepeval-tracing` | 4 | yes | — | permissive | Instrument an AI application with DeepEval's native tracing so its behavior is visible in Confident AI. TRIGGER when the user wants to add DeepEval tracing or… |

### Publisher `6564f1a6-e988-4721-981b-622db1e0e077` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/6564f1a6-e988-4721-981b-622db1e0e077:superclock-alarms` | 1 | yes | — | no-licence-found | Clean-room card: Superclock Alarms — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6564f1a6-e988-4721-981b-622db1e0e077:superclock-limits` | 1 | yes | — | no-licence-found | Clean-room card: Superclock Limits — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/6564f1a6-e988-4721-981b-622db1e0e077:superclock-onboarding` | 1 | yes | — | no-licence-found | Clean-room card: Superclock Onboarding — people operations workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `7bd17c38-540f-487d-9e9c-28c4f347c9d4` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/7bd17c38-540f-487d-9e9c-28c4f347c9d4:ask-klue` | 1 | yes | — | no-licence-found | Clean-room card: Ask Klue — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/7bd17c38-540f-487d-9e9c-28c4f347c9d4:citation-instructions` | 1 | yes | — | no-licence-found | Clean-room card: Citation Instructions — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/7bd17c38-540f-487d-9e9c-28c4f347c9d4:research` | 1 | yes | — | no-licence-found | Clean-room card: Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `7ede45e8-e105-4985-bc52-b89ffc29c775` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/7ede45e8-e105-4985-bc52-b89ffc29c775:meshy-3d-generation` | 5 | yes | — | permissive | Create or edit digital 3D assets with Meshy: models, textures, rigging, animation, and reference images. For physical printing, use meshy-3d-printing. |
| `plugins/7ede45e8-e105-4985-bc52-b89ffc29c775:meshy-3d-printing` | 5 | yes | — | permissive | Generate or prepare models for physical 3D printing, including white or multicolor prints, Creative Lab products, sizing, and slicer handoff. |
| `plugins/7ede45e8-e105-4985-bc52-b89ffc29c775:meshy-openclaw` | 6 | yes | — | permissive | Create 3D models, textures, reference images, rigging and animation with Meshy, and prepare models for physical 3D printing: white or multicolor prints, Creati… |

### Publisher `bc45c58f-ef63-49f1-aa83-664a25d65faf` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/bc45c58f-ef63-49f1-aa83-664a25d65faf:liquid-theme-a11y` | 3 | yes | — | no-licence-found | Clean-room card: Liquid Theme A11y — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/bc45c58f-ef63-49f1-aa83-664a25d65faf:liquid-theme-standards` | 3 | yes | — | no-licence-found | Clean-room card: Liquid Theme Standards — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/bc45c58f-ef63-49f1-aa83-664a25d65faf:shopify-liquid-themes` | 11 | yes | — | no-licence-found | Clean-room card: Shopify Liquid Themes — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `c06bc0ae-2457-436c-8b47-a33fa1b835f2` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/c06bc0ae-2457-436c-8b47-a33fa1b835f2:build-mcp-app` | 7 | yes | — | no-licence-found | Clean-room card: Build Mcp App — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c06bc0ae-2457-436c-8b47-a33fa1b835f2:build-mcp-server` | 9 | yes | — | no-licence-found | Clean-room card: Build Mcp Server — software engineering workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/c06bc0ae-2457-436c-8b47-a33fa1b835f2:build-mcpb` | 3 | yes | — | no-licence-found | Clean-room card: Build Mcpb — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `e8121097-5d71-4e55-910c-1d12eb09e1f8` (3 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/e8121097-5d71-4e55-910c-1d12eb09e1f8:ai-search-check` | 1 | yes | — | no-licence-found | Clean-room card: Ai Search Check — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/e8121097-5d71-4e55-910c-1d12eb09e1f8:seo-content-and-indexing` | 1 | yes | — | no-licence-found | Clean-room card: Seo Content And Indexing — search visibility workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/e8121097-5d71-4e55-910c-1d12eb09e1f8:seo-fix-pages` | 1 | yes | — | no-licence-found | Clean-room card: Seo Fix Pages — search visibility workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `00a58709-91a9-4c44-98eb-e7fc61fa1d04` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/00a58709-91a9-4c44-98eb-e7fc61fa1d04:ad-library` | 1 | yes | — | no-licence-found | Clean-room card: Ad Library — marketing workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/00a58709-91a9-4c44-98eb-e7fc61fa1d04:getting-started` | 1 | yes | — | no-licence-found | Clean-room card: Getting Started — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `599e8f8b-1c11-4d84-abaa-43250c98b0f7` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/599e8f8b-1c11-4d84-abaa-43250c98b0f7:bloodwork-own-results` | 1 | yes | — | no-licence-found | Clean-room card: Bloodwork Own Results — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/599e8f8b-1c11-4d84-abaa-43250c98b0f7:bloodwork-reference` | 1 | yes | — | no-licence-found | Clean-room card: Bloodwork Reference — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `75528a99-a849-41a2-9153-6eb9bf210e16` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/75528a99-a849-41a2-9153-6eb9bf210e16:kyc-doc-parse` | 1 | yes | — | no-licence-found | Clean-room card: Kyc Doc Parse — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/75528a99-a849-41a2-9153-6eb9bf210e16:kyc-rules` | 1 | yes | — | no-licence-found | Clean-room card: Kyc Rules — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `854c66aa-945d-44f1-80f4-931e3488971c` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/854c66aa-945d-44f1-80f4-931e3488971c:attorney-assist` | 1 | yes | — | no-licence-found | Clean-room card: Attorney Assist — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/854c66aa-945d-44f1-80f4-931e3488971c:review-contract` | 1 | yes | — | no-licence-found | Clean-room card: Review Contract — document work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `8bc81ed2-6da5-4ace-a605-037ef9a43c4c` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/8bc81ed2-6da5-4ace-a605-037ef9a43c4c:claude-md-improver` | 4 | yes | — | no-licence-found | Clean-room card: Claude Md Improver — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/8bc81ed2-6da5-4ace-a605-037ef9a43c4c:revise-claude-md` | 1 | yes | — | no-licence-found | Clean-room card: Revise Claude Md — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `9bfc8a64-b6aa-47b4-a6cf-5ee3ab1f29a0` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/9bfc8a64-b6aa-47b4-a6cf-5ee3ab1f29a0:access` | 1 | yes | — | no-licence-found | Clean-room card: Access — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/9bfc8a64-b6aa-47b4-a6cf-5ee3ab1f29a0:configure` | 1 | yes | — | no-licence-found | Clean-room card: Configure — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `b0826522-cbc5-499c-bc3b-2bab62370518` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/b0826522-cbc5-499c-bc3b-2bab62370518:getting-started` | 1 | yes | — | no-licence-found | Clean-room card: Getting Started — general task assistance workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/b0826522-cbc5-499c-bc3b-2bab62370518:seo` | 1 | yes | — | no-licence-found | Clean-room card: Seo — search visibility workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `f9112c00-6844-45bb-80ed-3e4b4ed0dac7` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/f9112c00-6844-45bb-80ed-3e4b4ed0dac7:bigquery-ai-ml` | 24 | yes | — | no-licence-found | Clean-room card: Bigquery Ai Ml — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/f9112c00-6844-45bb-80ed-3e4b4ed0dac7:bigquery-analytic-hints` | 1 | yes | — | no-licence-found | Clean-room card: Bigquery Analytic Hints — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `modern-web-guidance` (2 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/modern-web-guidance:chrome-extensions` | 24 | yes | — | no-licence-found | Clean-room card: Chrome Extensions — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |
| `plugins/modern-web-guidance:modern-web-guidance` | 188 | yes | — | no-licence-found | Clean-room card: Modern Web Guidance — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher (no publisher prefix) (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/git-versioned-workspace` | 6 | yes | — | no-licence-found | Clean-room card: Git Versioned Workspace — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `013662be-2a03-43a3-b591-828f0f163ba2` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/013662be-2a03-43a3-b591-828f0f163ba2:ui5-typescript-conversion` | 2 | yes | — | no-licence-found | Clean-room card: Ui5 Typescript Conversion — marketing workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `05dc3cc8-bafc-4bf1-876e-bd6cba5bb49b` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/05dc3cc8-bafc-4bf1-876e-bd6cba5bb49b:borders` | 1 | yes | — | no-licence-found | Clean-room card: Borders — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `2980abe6-1ea2-4042-bec7-94f076b85b20` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/2980abe6-1ea2-4042-bec7-94f076b85b20:apptweak-api-guidance` | 1 | yes | — | no-licence-found | Clean-room card: Apptweak Api Guidance — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `2ca4e30e-2482-4c94-8644-6c26adf27391` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/2ca4e30e-2482-4c94-8644-6c26adf27391:frontend-design` | 2 | yes | — | permissive | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making c… |

### Publisher `38669e81-a50f-497e-babb-7d65800f49c1` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/38669e81-a50f-497e-babb-7d65800f49c1:veriacta` | 1 | yes | — | no-licence-found | Clean-room card: Veriacta — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `3a798fbc-bf6b-46e1-87f1-326295dd8a33` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/3a798fbc-bf6b-46e1-87f1-326295dd8a33:github-seo` | 11 | yes | — | permissive | Makes an open-source GitHub repo discoverable and safe to publish. Audits the repo name, description, topics and README for search, writes a search-ready READM… |

### Publisher `3cf8853e-fa90-4d7e-bf6f-0463d53ee143` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/3cf8853e-fa90-4d7e-bf6f-0463d53ee143:math-olympiad` | 11 | yes | — | no-licence-found | Clean-room card: Math Olympiad — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `4959ad5f-2f14-43ea-8d85-c71f5b39a6f4` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4959ad5f-2f14-43ea-8d85-c71f5b39a6f4:basicmoney` | 1 | yes | — | no-licence-found | Clean-room card: Basicmoney — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `4af84cf1-fa7f-46f0-afd6-5de390facaf2` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4af84cf1-fa7f-46f0-afd6-5de390facaf2:skill-creator` | 18 | yes | — | permissive | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an… |

### Publisher `4e5749bc-d0bf-4dd3-950d-9d33e76636c8` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/4e5749bc-d0bf-4dd3-950d-9d33e76636c8:onlyfonts-fonts` | 1 | yes | — | no-licence-found | Clean-room card: Onlyfonts Fonts — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `52b1e4ce-b256-4d85-8db2-9d4c9c594fd0` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/52b1e4ce-b256-4d85-8db2-9d4c9c594fd0:pdf-evidence` | 1 | yes | — | no-licence-found | Clean-room card: Pdf Evidence — document work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `550f87b3-f24f-4569-8e9f-083ae31ac835` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/550f87b3-f24f-4569-8e9f-083ae31ac835:ihateposting` | 1 | yes | — | no-licence-found | Clean-room card: Ihateposting — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `57d26b2e-bd61-4198-b9a2-efb53d941fb1` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/57d26b2e-bd61-4198-b9a2-efb53d941fb1:aws-transform` | 52 | yes | — | no-licence-found | Clean-room card: Aws Transform — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `6a541d65-90df-4440-8da1-c4be0cdb0219` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/6a541d65-90df-4440-8da1-c4be0cdb0219:project-artifact` | 3 | yes | — | no-licence-found | Clean-room card: Project Artifact — planning and coordination workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `7035295f-9e9e-4482-aad8-ca2a3049dc76` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/7035295f-9e9e-4482-aad8-ca2a3049dc76:amazon-location-service` | 12 | yes | — | permissive | Integrates Amazon Location Service APIs for AWS applications. Use this skill when users want to add maps (interactive MapLibre or static images); geocode addre… |

### Publisher `8f9e4403-081d-449d-ab92-186d7e5c8cdb` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/8f9e4403-081d-449d-ab92-186d7e5c8cdb:apptweak-guidance` | 1 | yes | — | no-licence-found | Clean-room card: Apptweak Guidance — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `91800a68-531e-4dac-a364-bbb11c876488` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/91800a68-531e-4dac-a364-bbb11c876488:allocate-po-costs` | 1 | yes | — | no-licence-found | Clean-room card: Allocate Po Costs — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `9ad46f96-ab0f-4aa8-bb57-ecdcc0ade5b8` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/9ad46f96-ab0f-4aa8-bb57-ecdcc0ade5b8:claude-opus-4-5-migration` | 3 | yes | — | no-licence-found | Clean-room card: Claude Opus 4 5 Migration — software engineering workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a382e72d-390f-41fe-bb53-eeb7050ed284` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a382e72d-390f-41fe-bb53-eeb7050ed284:claude-automation-recommender` | 6 | yes | — | no-licence-found | Clean-room card: Claude Automation Recommender — agent and browser tooling workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a79fba08-d6cd-4967-bfce-9421d199a1b2` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a79fba08-d6cd-4967-bfce-9421d199a1b2:discover` | 2 | yes | — | no-licence-found | Clean-room card: Discover — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `a8f3d475-b270-4ba3-b6a2-95cf837ab23f` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/a8f3d475-b270-4ba3-b6a2-95cf837ab23f:cocounsel-legaldeep-research` | 1 | yes | — | no-licence-found | Clean-room card: Cocounsel Legal Deep Research — data analysis workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `ac64c744-8e5b-45b8-9ffe-e14903d15a03` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/ac64c744-8e5b-45b8-9ffe-e14903d15a03:session-report` | 3 | yes | — | no-licence-found | Clean-room card: Session Report — document work workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `b42eec68-c150-4932-9bfc-b06e97a8241d` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/b42eec68-c150-4932-9bfc-b06e97a8241d:motion-video` | 1 | yes | — | no-licence-found | Clean-room card: Motion Video — video and motion workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `b633ebbb-95fd-4aa4-bafb-d483a7e3d570` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/b633ebbb-95fd-4aa4-bafb-d483a7e3d570:playground` | 7 | yes | — | no-licence-found | Clean-room card: Playground — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `c803ccd8-8305-4f8f-b74c-bdc2f06bb7ec` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/c803ccd8-8305-4f8f-b74c-bdc2f06bb7ec:supersurf` | 1 | yes | — | no-licence-found | Clean-room card: Supersurf — general task assistance workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `f87a69d6-5131-4fda-a6e7-ebf803a1ac6a` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/f87a69d6-5131-4fda-a6e7-ebf803a1ac6a:build-app` | 1 | yes | — | no-licence-found | Clean-room card: Build App — mobile apps workflow (HOLD, no licence found; see cards-index.md). |

### Publisher `grafana-assistant` (1 units)

| Unit | Files | SKILL.md | Twin | Licence | Description |
|---|---:|---|---|---|---|
| `plugins/grafana-assistant:grafana-assistant-cli` | 1 | yes | — | no-licence-found | Clean-room card: Grafana Assistant Cli — software engineering workflow (HOLD, no licence found; see cards-index.md). |
