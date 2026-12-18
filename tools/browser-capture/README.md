# Offline browser capture

This sample records a real Chromium page loading a synthetic local fixture, smoothly scrolling to a record, clicking a button, and revealing the expected marker. It does **not** represent archival footage or a reconstructed real website. The source HTML is editable; change the timing, selectors, and expected text in `shots.json`.

From `tools/browser-capture` inside AgentTools, first install the existing pinned Playwright dependencies in `tools/device-qa-kit/browser` with `npm ci` and provision matching Chromium and FFmpeg using its Playwright CLI (`npx playwright install chromium`). You also need host `ffprobe` (comes with FFmpeg). Reuse an existing matching browser cache with `PLAYWRIGHT_BROWSERS_PATH`. No packages or browsers are downloaded by the capture script.

`click.evidenceRegion` is required (for example, `#evidence`). It must match exactly one attached, hidden element just before the click. After the click, that region and the exact `click.expectedText` inside it must become visible. Text elsewhere on the page does not count; failed verification writes no receipt. Update existing shot specs to include this selector.

```sh
node capture.mjs shots.json ./capture-results
```

To run the example from another location, point `BROWSER_QA_ROOT` to the directory containing the same device QA `package.json` and installed Node dependencies. Defaults use the relative repo layout. The fixture must be an existing regular `.html` file whose resolved path stays inside this example folder. Missing files, directories, and links that resolve outside the folder fail before recording or creating output. All external browser requests are blocked and any attempted external request fails the run. Use an unused output directory to avoid clobbering previous evidence. Output: a genuine Playwright-recorded WebM with no audio, opening and evidence PNGs, and a JSON verification receipt. The Playwright-generated intermediate WebM can be removed after checking the named deliverable.

## Regression test

```sh
node --test capture.test.mjs
```

This runs the capture entry point against real Chromium, checks the successful WebM with FFmpeg, and verifies that a visible marker outside a card with a disabled click handler cannot produce a receipt. It also checks that invalid fixture paths produce no output directory.

## Look at the real capture

[Recorded walkthrough](evidence/local-browser-walkthrough.webm) · [Opening PNG](evidence/01-opening.png) · [Revealed evidence PNG](evidence/02-evidence.png) · [Verification receipt](evidence/capture-receipt.json). Chromium 161.0.8219.4, VP9 1280×720, 5.72 s; FFmpeg decoded it without errors. A modified shot spec with an incorrect expected marker failed at the visibility assertion and produced no verification receipt. This is a recording of a **synthetic** page, not real-world documentary evidence.

The template is locked to its local fixture, not live websites. For an approved real page, use an authorized browser or [OBS window capture](https://obsproject.com/kb/quick-start-guide). Before recording, clear account details, notifications and adjacent tabs; copy links and page timestamps to the source ledger; review and redact the export. Keep raw capture separate from the [Production Studio timeline](../../.agents/skills/production-studio/SKILL.md) and link claims to the [research skill ledger](../../.agents/skills/source-research-workflow/SKILL.md).
