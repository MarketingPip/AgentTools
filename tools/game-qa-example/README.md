# Gem Run: offline game QA fixture

Open [index.html](index.html) to play. Browser tests cover keyboard and button input, a blocked move during pause, winning and exact single scoring, post-win input, and reset. The test removes the pause guard in a separate page and requires the expected behavior assertion to fail. Dependency or browser errors don't count as detection.

From repo root, after installing the [device QA browser dependencies](../device-qa-kit/browser/README.md) and matching binaries:
~~~sh
node tools/game-qa-example/run.mjs chromium firefox webkit
~~~

Select only the engines available on your host. Set `BROWSER_KIT` only if reusing a compatible Playwright installation from a different checkout. This is a tiny HTML game acceptance test, not proof of Three.js/Godot, GPU rendering, or native mobile compatibility. For a real game [use the Game Studio QA skill](../../.agents/skills/game-studio-qa/SKILL.md).

Verified offline in Chromium 161.0.8219.4, Firefox 162.0.1 and WebKit 27.2 with cached Playwright 1.66.1. Each rejected the intentional pause regression. Firefox needed an isolated writable home/config/cache/runtime/profile in this host's sandbox, using the same isolation pattern as the [device QA setup](../device-qa-kit/browser/README.md). A launch error is an environment blocker, not a failed gameplay assertion. [Receipt](evidence.json).
