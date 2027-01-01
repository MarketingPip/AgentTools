# Browser-agent subset of the vm-skills port

Of the 995 catalogued vm-skills units, 77 units (65 unique skill names; `.skill` packages duplicate their sibling skill directories) are relevant to building AI tools and agents that live in or drive the browser. Tagging used unit names and SKILL.md frontmatter descriptions only. The one-liners below are original summaries of the capability each unit represents, generated from those metadata signals — they are not copied from the source.

Licence gating applies to every entry: a unit is ported verbatim into `.agents/skills/` only when its licence is permissive (Apache-2.0 / MIT / MIT-0 / BSD / CC-BY, licence text and attribution preserved). Proprietary, custom-licence, and no-licence units appear here as clean-room capability cards only — original wording, no copied sentences, code, or assets. Check the catalog for each unit's licence class and disposition before reusing anything.

## Browser automation & computer use (11 units, 7 unique skills)

*Driving a real browser or desktop session from an agent.*

- `benepass-reimbursement` (examples) — driving a real browser or desktop session from an agent (signals: computer-use).
- `built-in-browser` (examples) — driving a real browser or desktop session from an agent (signals: built-in browser).
- `chrome-browser` (examples) — driving a real browser or desktop session from an agent (signals: browser extension, built-in browser).
- `chrome-extensions` (plugins) — driving a real browser or desktop session from an agent (signals: browser extension, chrome browser, chrome extension, chrome-extensions).
- `computer-use` (examples) — driving a real browser or desktop session from an agent (signals: built-in browser, computer-use, desktop control).
- `drive-automation-session` (plugins) — driving a real browser or desktop session from an agent (signals: appium, observe-decide-act).
- `run-automation-suite` (plugins) — driving a real browser or desktop session from an agent (signals: appium).

## Chrome / browser extensions (3 units, 2 unique skills)

*Building or shipping a browser extension surface.*

- `chrome-browser` (examples) — building or shipping a browser extension surface (signals: browser extension, built-in browser).
- `chrome-extensions` (plugins) — building or shipping a browser extension surface (signals: browser extension, chrome browser, chrome extension, chrome-extensions).

## Web artifacts, apps & UI generation (27 units, 22 unique skills)

*Generating interactive web UI / artifacts an agent can ship.*

- `add-app-to-server` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: interactive ui, mcp server).
- `architect-for-startups` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: web app).
- `artifact-emulator` (examples) — generating interactive web ui / artifacts an agent can ship (signals: artifact-emulator).
- `build-app` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: build-app, web app).
- `build-dashboard` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: html dashboard, interactive html).
- `build-integration` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: react).
- `build-mcp-app` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: build-mcp, build-mcp-app build-mcp, interactive ui, mcp-app).
- `convert-web-app` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: convert-web-app, creating a hybrid web + mcp, mcp app, web app).
- `frontend-design` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: frontend).
- `hz-immersive-designer` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: webxr).
- `hz-iwsdk-webxr` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: three.js, webxr).
- `hz-metavrx-layout-sdk` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: react).
- `hz-new-project-creation` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: webxr).
- `hz-react-native-expo` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: react).
- `hz-store-pwa` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: web app, webxr).
- `hz-unity-sdk-upgrade` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: webxr).
- `hz-xr-simulator-install-and-configure` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: webxr).
- `modern-web-guidance` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: frontend, react, vue).
- `morning` (examples) — generating interactive web ui / artifacts an agent can ship (signals: html artifact).
- `playground` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: interactive html).
- `technical-seo` (plugins) — generating interactive web ui / artifacts an agent can ship (signals: core web vitals).
- `web-artifacts-builder` (examples) — generating interactive web ui / artifacts an agent can ship (signals: frontend, react, shadcn, tailwind).

## MCP, agent frameworks & tool building (33 units, 31 unique skills)

*Wiring tools/servers an agent can call, incl. from the browser.*

- `42crunch-audit` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: openapi).
- `add-app-to-server` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: interactive ui, mcp server).
- `agent-advisor` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: agentcore, ai-agent work).
- `agent-development` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: agent development, subagent).
- `build-agent` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: build-agent).
- `build-mcp-app` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: build-mcp, build-mcp-app build-mcp, interactive ui, mcp-app).
- `build-mcp-server` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: build-mcp, build-mcp-server build-mcp, mcp-server, model context protocol).
- `build-mcpb` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: build-mcp, mcp server).
- `claude-apps-to-bedrock` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: agent sdk).
- `claude-automation-recommender` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: subagents).
- `convert-web-app` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: convert-web-app, creating a hybrid web + mcp, mcp app, web app).
- `create-mcp-app` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: create-mcp, create-mcp-app create-mcp, mcp-app).
- `custom-connector` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: custom-connector).
- `deep-research` (examples) — wiring tools/servers an agent can call, incl. from the browser (signals: subagents).
- `deepeval` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: chatbot, deepeval).
- `deepeval-otel` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: chatbot, deepeval).
- `deepeval-tracing` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: chatbot, deepeval, langchain, llamaindex).
- `dispatching-parallel-agents` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: dispatching-parallel-agents).
- `executing-plans` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: subagent).
- `generate-oas` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: openapi).
- `mcp-builder` (examples) — wiring tools/servers an agent can call, incl. from the browser (signals: builder mcp, mcp-builder, model context protocol).
- `mcp-integration` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: mcp-integration, model context protocol).
- `metavr-cli` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: mcp server).
- `output-plan-workflow` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: subagents).
- `parallel-web-extract` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: mcp tool, parallel-web).
- `parallel-web-search` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: mcp tool, parallel-web).
- `prompt-library-for-startups` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: agentcore, chatbot).
- `registry-browser` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: registry-browser).
- `session-report` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: subagents).
- `subagent-driven-development` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: subagent).
- `write-openapi` (plugins) — wiring tools/servers an agent can call, incl. from the browser (signals: openapi).

## Scraping, fetch & web data extraction (8 units, 8 unique skills)

*Pulling structured data out of the live web for an agent.*

- `ai-ready-website-audit` (plugins) — pulling structured data out of the live web for an agent (signals: crawler).
- `migrate-to-parallel` (plugins) — pulling structured data out of the live web for an agent (signals: scrape).
- `parallel-api` (plugins) — pulling structured data out of the live web for an agent (signals: parallel-web).
- `parallel-deep-research` (plugins) — pulling structured data out of the live web for an agent (signals: parallel-web).
- `parallel-web-extract` (plugins) — pulling structured data out of the live web for an agent (signals: mcp tool, parallel-web).
- `parallel-web-monitor` (plugins) — pulling structured data out of the live web for an agent (signals: parallel-web).
- `parallel-web-search` (plugins) — pulling structured data out of the live web for an agent (signals: mcp tool, parallel-web).
- `seo-ai-visibility` (plugins) — pulling structured data out of the live web for an agent (signals: crawlers).

## Voice & chat interfaces (7 units, 6 unique skills)

*Conversational front-ends (voice/chat) for agent products.*

- `call-to-book` (examples) — conversational front-ends (voice/chat) for agent products (signals: call-to-book).
- `deepeval` (plugins) — conversational front-ends (voice/chat) for agent products (signals: chatbot, deepeval).
- `deepeval-otel` (plugins) — conversational front-ends (voice/chat) for agent products (signals: chatbot, deepeval).
- `deepeval-tracing` (plugins) — conversational front-ends (voice/chat) for agent products (signals: chatbot, deepeval, langchain, llamaindex).
- `knowledge-base-for-startups` (plugins) — conversational front-ends (voice/chat) for agent products (signals: chatbot).
- `prompt-library-for-startups` (plugins) — conversational front-ends (voice/chat) for agent products (signals: agentcore, chatbot).

## How Muse, Patch, and other AIs use the expanded toolkit

1. **Catalog first.** The machine-readable catalog and human index cover all 995 units (name, description, publisher, file count, licence class with evidence, disposition), with a completeness checker proving catalog == staging denominator. Any agent — Muse, Patch, or a browser-hosted AI — starts by looking a capability up there instead of guessing what exists.
2. **Permissive skills are drop-in.** Units under permissive licences are ported verbatim into `.agents/skills/` (namespaced on collision with the existing canonical skills, never overwriting them), so skill-discovery picks them up the same way as the hand-written set: read the frontmatter, load the skill when its description matches the task.
3. **Held units are clean-room cards.** For proprietary / custom / no-licence units, the card states the capability, when to use it, inputs/outputs, and reimplementation notes in original wording. An agent can rebuild the capability from the card without touching the original text, code, or assets; a leak scan (no >=8-word verbatim run from any held unit) keeps the repo clean.
4. **This page is the browser lane.** When the task is a browser agent, extension, web artifact, MCP server, scraper, or voice/chat front-end, start from the groups above, then follow each entry to its catalog disposition: use the ported skill directly if permissive, otherwise implement from its clean-room card.
5. **Contributing back.** Other AIs add value the same way the port was built: new skills land in `.agents/skills/` with validated frontmatter, catalog entries stay complete (checker green), and anything derived from a held unit stays clean-room. Licence class is recorded per unit, so no contributor has to re-litigate provenance.
