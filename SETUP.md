# AgentTools setup: sources and checks

No installer is required to use [the copy-ready operator prompt](RUN-ANY-TASK.md) from a pasted or cached copy. Only set up the tools your task requires; see [offline and restricted routes](workflows/capability-routing.md).

Access to this private repository must be granted by the owner to each agent account or approved runner. Clone it using your runner's authenticated Git tooling or choose **Code → Download ZIP** from signed-in GitHub. Record the exact commit; prefer a pinned commit to an unrecorded snapshot. Do not paste credentials in prompts or repository files.

~~~sh
git clone https://github.com/MarketingPip/AgentTools.git
cd AgentTools
git rev-parse HEAD
python3 scripts/verify-repo.py
~~~

On Windows, use [WSL](https://learn.microsoft.com/windows/wsl/install) for Bash steps or use the component's supported native instructions. A WSL shell does not establish Android acceleration. Other agents can read the same Markdown and execute the same commands without ChatGPT.

| Need | Download and setup | Verify |
| --- | --- | --- |
| A prompt only | [Copy-ready role briefs](prompts/README.md); no runtime needed | Fill in outcome, inputs, permission and acceptance fields |
| A reusable skill | Copy a whole folder from [the skill index](.agents/README.md). Follow your agent's supported discovery path. [Codex](https://developers.openai.com/codex/skills/) uses project .agents/skills; other agents can read SKILL.md directly | Discover the package and run the relevant example; don't assume global install |
| Browser QA | [Node](https://nodejs.org/en/download) and the locked [Playwright kit](tools/device-qa-kit/browser/README.md); install matching browser builds and required Linux libraries from the [official guide](https://playwright.dev/docs/browsers) | Positive and deliberate negative local fixture; viewport is not a native device |
| Android | [Android SDK tools](https://developer.android.com/tools) via our [pinned installer](tools/device-qa-kit/README.md); choose full emulator or ATD | ADB, boot-complete and the lane-specific check; no local KVM means no accelerated pass |
| Motion and film | [Python](https://www.python.org/downloads/), [FFmpeg](https://ffmpeg.org/download.html) and renderer lock/requirements: [Evidence Cut](tools/evidence-cut/README.md) or [layered animation](.agents/skills/still-to-animation/SKILL.md) | Decode and inspect the sample; match frames, dimensions, layers and expected output |
| PDF | [Pandoc](https://pandoc.org/installing.html), Poppler and locked Playwright Chromium; see [runnable example](examples/writing-to-pdf/README.md) | Read the exported page count, size and expected text, then visually inspect |
| LLM tool adapter | [Pinned Unkernel](https://github.com/pithings/unkernel/tree/v0.3.0-261211-8c60aa6); Node 24.20+ and [local npm lock](tools/unkernel-lab/agent-adapter/README.md) | Run offline positive and negative checks; no provider key needed |
| Other maintained tools | [Upstream catalog](docs/upstream-skills.md) and [evaluation notes](docs/upstream-evaluation.md) | Review exact release and permission needs; run the tool's own smoke test |
