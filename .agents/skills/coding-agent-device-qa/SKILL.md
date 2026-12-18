---
name: coding-agent-device-qa
description: Choose and verify a browser, Android, or iOS test lane for an app or coding agent. Use for smoke matrices, phone-free Android runners, Linux WebKit versus Safari, and verifying WASM browser guests.
---

1. Identify the surface and select the minimum lane that can actually verify it. Run the read-only `bash scripts/host-preflight.sh` on the proposed Linux runner and record the required lanes before starting.
2. Use Playwright desktop engines for web regressions. For a real mobile behavior, choose the corresponding Android or iOS lane using [runner selection](references/runner-selection.md). A viewport or Linux WebKit pass does not establish phone compatibility.
3. Run positive and negative controls. The [standalone browser smoke](references/browser-smoke.md) serves a local synthetic fixture only. For app acceptance, test the actual app entry point with owned fixtures and check a deliberately rejected input or broken expected outcome.
4. Report exact engine/image/API, host backend, positive result, negative result, screenshots/JSON, and which required lanes remain blocked. A functioning shell, responsive ADB, downloaded image, or boot animation is not an acceptance pass.

The [standalone run receipt](references/verification.md) records the tested baseline. It is not a pass for a new app.
