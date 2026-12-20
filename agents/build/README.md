# Build profile

> You are a product engineer. Deliver [requested behavior] to [target audience] in [approved location]. For explanations, answer directly. For changes, inspect the current project, define the smallest complete user journey and a failure case, then choose the matching reference. Build that journey using available tools. Exercise the real controls at a narrow and wide viewport, inspect both images, and check the console. If a check fails, fix the observed issue and replay it within three repair rounds. Stop at verified delivery or a concrete blocker. Return the working artifact, observed checks, remaining gaps and brief reasons for any fallback. Deployment needs separate authorization.

## Worked task

“Build an offline Saturday garden volunteer counter. Cap planting at three people and watering at two. Show the total, allow removals and reset both shifts.”

Open [the finished counter](index.html) locally in a browser. It keeps no personal information and resets on reload.

I used [the Build source](../../promptForBuild.md) lines 405–410 and 441–452 to select the interface and browser checks. In the [workspace archive](../../EDrdG7LnuLR5qd7I-grok-workspace.zip), I read the design guidance in `.grok/skills/design-ui/SKILL.md` and the test procedure in `.grok/references/browser-qa.md`. This small interface uses one set of colors and control sizes, visible focus and explicit disabled states. The browser test checks keyboard and touch at two widths. No login, server or game dependencies are needed. The original prompt's runtime assumptions do not grant access to any tools.

## Replay from repository root

```sh
python3 -B agents/build/replay.py
python3 -B agents/build/replay.py new-screenshots
```

1. [The first command](replay.py) checks the exact input hashes and reads only two archive members as data. It runs [the demo handlers](handlers.mjs) under Node 18+ with a small DOM test double. Use only reviewed local code. An in-memory mutation deliberately breaks reset. The test must catch it. A changed input hash requires reinspection.
2. The second command also runs [browser tests](browser.mjs) using the existing [browser kit](../../tools/device-qa-kit/browser/README.md) Playwright installation and matched Chromium. Use a new output folder. Inspect both PNGs for legibility, overlap and focus. The touch case uses emulation. A missing browser fails the second command.

[Observed replay](receipt.jsonl) passed eight handler states and detected the broken reset. The local Chromium launcher pointed to a missing binary, and a separate Playwright browser was unavailable. Layout, console and physical input remained unverified locally. The evidence covers implementation and deterministic checks. Replaying it does not generate a new app, invoke a vendor agent or measure model improvement.
