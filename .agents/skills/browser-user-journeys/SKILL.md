---
name: browser-user-journeys
description: Test an owned or authorized app as a realistic user in a browser. Use for onboarding, recovery, keyboard/accessibility flows, UX friction, and conversion of validated findings to repeatable test cases.
---

# Browser user journeys

1. Define personas by observable constraints: first visit, returning after a reload, keyboard only, small viewport, or recovering after an error. Write a goal and a Gherkin scenario. Don't make up production user results or assume a simulated user is a research participant.
2. Walk the flow in a fresh authorized browser profile, using visible UI and role-based selectors. Use synthetic data. Record unexpected text, focus, recovery paths and screenshots. Do not send messages, buy, publish or mutate customer data while simulating.
3. For exploration, prefer an existing agent browser; for repeatable checks, use Playwright or the app's standard test suite. Keep accessibility/exploratory evidence separate from actual assertions and device parity. Browser viewport coverage is not native mobile validation.
4. Convert a confirmed defect into a reproducible test with a clean fixture. Include a deliberate negative control to prove the relay does not pass a broken app. Report confirmed behavior and friction separately from design suggestions.

See the [sample personas](assets/personas.feature) and [AgentTools device fixture](https://github.com/MarketingPip/AgentTools/tree/main/tools/device-qa-kit/browser). Use the maintained [agent-browser](https://github.com/vercel-labs/agent-browser) or [Playwright MCP](https://github.com/microsoft/playwright-mcp) when approved and available. Use [Impeccable](https://github.com/pbakaus/impeccable) for design critique and keep its advice distinct from demonstrated UI behavior.

For repeatable video from a sanitized local fixture use [Browser Capture](../../../tools/browser-capture/README.md). For gameplay acceptance use [Game Studio QA](../game-studio-qa/SKILL.md).
