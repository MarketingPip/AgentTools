# Lane 07 · Three.js bowling

> You are the gameplay implementer. Use this repo to make an original one-ball bowling game in Three.js. Prove a strike, a gutter ball, a partial hit and a reset. Show exactly which tests reached a browser.

The player starts centered, moves a slider with pointer or arrow keys and presses Roll. One ball scores once. Reset cancels a throw or starts a new rack. Arcade pin propagation uses two rear neighbours per pin. This is strike practice, without regulation frame scoring or rigid-body simulation.

## Local ES modules

The [module entry](module.html) pairs the same game with npm Three.js 0.187.0, checked on 2026-12-20. It uses a local import map. This release is a reproducible target. For a new project [check again](../../evals/freshness/README.md).

From this directory in a disposable checkout with Node 22+ and approved downloads, run the following. npm ci replaces this directory’s node_modules. With a populated npm cache use its --offline option. A browser can run without public network access after setup.

~~~sh
node ../../evals/freshness/check.mjs
npm ci --ignore-scripts --no-audit --no-fund
python3 -m http.server 8923 --bind 127.0.0.1
~~~

Visit http://127.0.0.1:8923/module.html and check the score and reset. The browser workflow exercises this entry separately from the original index. It verifies the loaded revision and WebGL draw calls. It also blocks the module to check recovery guidance.

## Original offline r160 workflow

1. [Game studio QA](../../.agents/skills/game-studio-qa/SKILL.md) defines the playable target. [Spec-driven TDD](../../.agents/skills/spec-driven-tdd/SKILL.md) separates scoring from rendering. See [the acceptance scenarios](play.feature).
2. In this directory run `node test.mjs`. This needs no network or Three.js. With only direct ball contact the center assertion failed with 2 instead of 10. After adding chain hits the unchanged test passed on Node 24.24.0, including mirrored aims and unique pin IDs.
3. Check for a cached [Three.js r160 browser build](https://github.com/mrdoob/three.js/blob/r160/build/three.min.js) first. If permitted and space allows, save the raw file here as `three.min.js` from that official source. This fixture pins the older UMD build for a single-file offline dependency. It emits a deprecation warning. The library is excluded from Git. Retain its [license](https://github.com/mrdoob/three.js/blob/r160/LICENSE) if redistributing.
4. Run `node smoke.mjs` before serving. It checks the file digest before loading. This passed with the actual r160 library retrieved via GitHub and supplied by absolute path as `node smoke.mjs /tmp/bowl-three.min.js`. The test exercised real meshes, pin rotation, scores of 10, 0 and 6, interrupted reset and missing-library guidance. It simulates controls, clock and draw calls.
5. For [browser journeys](../../.agents/skills/browser-user-journeys/SKILL.md), run `python3 -m http.server 8923 --bind 127.0.0.1` in this directory and open http://127.0.0.1:8923/ in a WebGL browser on the same host. No CDN calls are needed. If no bundle is available, run the rules test and report rendering blocked.

## Browser acceptance and handoff

In a fresh profile verify ten visible pins, then press Roll twice quickly. Check that ten pins fall, the strike stays at 10 and Roll remains disabled. Reset and use Tab to focus Aim, Home for far left, Tab and Enter to roll. Expect zero. At 390 × 844 reset and press Right five times on Aim, then Roll. Confirm six fallen, four upright and no horizontal scrolling. Reset mid-roll and wait two seconds to check that no stale score returns. Record frame times during the throw and flag intervals over 33 ms. In a disposable copy omit the library and require disabled controls plus setup guidance.

**Original r160 status** — Rules and scene integration passed. Browser rendering, actual input, layout and frame pace remain unverified. The local Chromium launcher lacked its backing binary and the separate browser could not reach the loopback server. The next check is B1–B4 on a host with a working WebGL browser. These simulated journeys provide no human user study data.
