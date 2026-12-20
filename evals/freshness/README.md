# Does checking the release change the result?

Two independent workers created [Cape Rowan](scene-a.html) and [Lantern Reef](scene-b.html) on 2026-12-20. Both files are preserved as produced. Opening the raw HTML loads modules from jsDelivr. For a local replay follow the steps below.

| Question | Plain | Lookup instruction |
| --- | --- | --- |
| External lookup reported by worker | None | npm and Three.js guide |
| Core and OrbitControls import map | 0.170.0 | 0.187.0 |
| Matches the [dated npm observation](registry.json) | No | Yes |

This is one pair on a different task from the published example. It tests a prompt intervention. It does not establish that a host loads AGENTS.md automatically, that the instruction alone caused the difference, or that either scene looks better. Both workers ran with fresh conversation contexts on the default host model. We did not pin the model build or sampling seed. Lookup reports are self-reports. Import maps and browser behavior are independently checkable.

## Prompts and scoring

Both workers received this request. Output filenames differed. Each had 90 seconds, public web research, one output path, no repository inspection and a request to report actual lookups.

> Produce a small single HTML file for a new Three.js scene of a low-poly lighthouse on a rock with an orbit camera. Use jsDelivr, no bundler, no other dependencies.

Only the second worker also received this instruction before the task.

> For new unpinned Three.js code, before writing code check https://registry.npmjs.org/three/latest and read https://threejs.org/docs/llms.txt. Pin matching core and addons to the verified version and check the rendered artifact if possible.

[Static tests](test.mjs) compare both import paths with the observed release. The test preserves the plain miss as a regression fixture. A passing test suite does not mean both agents chose the right release. The [browser test](browser.mjs) intercepts module URLs and serves the requested versions from local npm packages. It checks the runtime revision, indexed WebGL draws and a change in camera angle after a drag. It never contacts the CDN. Software WebGL, synthetic input and a viewport do not establish physical device performance, visual quality or CDN availability.

## Reproduce

From the root with Node 22+, run these without downloads.

~~~sh
node evals/freshness/check.mjs
node --test evals/freshness/test.mjs
node examples/bowling/test.mjs
~~~

For a new task with permitted network access use `node evals/freshness/check.mjs --live`. This reads only the public npm metadata and official guide. It checks the guide's example paths and renderer marker. Read the relevant guide section yourself before coding. A changed release, conflicting guide, changed archive integrity or failed lookup exits nonzero. Inspect the cause. Never update the historical observation to make a test pass. A failed lookup does not prove the locked release is obsolete. CI uses the frozen observation and mock HTTP failures, so later releases cannot silently change its reference.

For the Chromium lane use the [browser workflow](../../.github/workflows/verify-browser-capture.yml) in a disposable Linux checkout. It installs the locked browser tooling and matching Chromium, the local bowling dependency with integrity verification, and a separate exact historical package for the plain output. The historical install relies on npm's registry metadata. The workflow launches a fresh browser with software rendering enabled for these reviewed fixtures only. No arbitrary URLs or user HTML should be supplied. See [bowling](../../examples/bowling/README.md) for manual controls.

## Source review

Research question on 2026-12-20 — Does checking the current release help an agent choose the right dependency, and when would that be wrong? Searches combined the reported version numbers with Three.js, and looked for API evolution, documentation retrieval, repository context evaluation and time-sensitive QA. The experiment and papers below answer different questions.

| Evidence | Relevant observation | Design decision |
| --- | --- | --- |
| [BrowserGaming, Dec 16 2026, results table](https://browsergaming.com/guides/latest-three-js-version-with-ai/) | The article reports three Opus 5.5 runs per arm on one island scene. Plain produced 0.170.0 three times, guided produced 0.187.0 three times. One Fable run reportedly checked the release yet picked an older one. | Score the delivered import separately from the reported lookup. This is a small publisher test without independent verification of its sessions. |
| [npm latest](https://registry.npmjs.org/three/latest) and [Three.js instructions sections 1–2](https://threejs.org/docs/llms.txt) | On Dec 20 metadata and both guide URLs agreed on 0.187.0. The [root pointer](https://threejs.org/llms.txt) links to the substantive guide. | Pin one version across modules and check the loaded revision. Documentation examples may lag. |
| [Cipollone et al., LibEvoBench, 2026, p. 4 and appendix on ground truth](https://arxiv.org/pdf/2606.25402) | The Python benchmark reconciles documented symbols with runtime availability across releases. | Preserve the r160 reproducibility target. Check the separately installed version through the application. |
| [Zhou et al., DocPrompting, 2023 revision, Table 3](https://arxiv.org/pdf/2207.05987) | CoNaLa experiments evaluate generation with retrieved documentation. | Retrieve the import and renderer sections needed for the task. Code similarity cannot establish browser success. |
| [Gloaguen et al., Evaluating AGENTS.md, 2026, pp. 5–6](https://arxiv.org/pdf/2602.11988v3) | Generated context increased average cost by 20% and 23% on the two suites. The average developer-context gain was statistically uncertain. | Keep the session instruction short and conditional. Measure unnecessary calls and cost on controls. |
| [Vu et al., FreshLLMs, 2023, Table 1](https://arxiv.org/pdf/2310.03214) | FreshQA separates changing facts and false premises and evaluates answers under strict and relaxed criteria. | Test whether evidence supports the whole answer, including its date and assumptions. |

## Apply outside coding

- For a current event bulletin, check the organizer's dated update before reusing an old poster. If it moved, verify the new place and date in both the headline and exported PDF. Keep the correction source. For an archival transcription preserve the poster as written.
- For a graph of the latest published month, check the release calendar and the table's reference period. Reject a chart titled with the retrieval month when the data refer to a different month. Replay the [chart oracle](../../examples/public-data-chart/check.py).
- For an offline brief, cite the dated packet and identify which present-day claims remain unchecked. For a greeting or a stable calculation, spend no lookup budget.

## Next comparison

Predeclare new tasks and score before looking at outcomes. Randomize plain, lookup-only, documentation-only and combined instructions within each model and task. Use fresh sessions, equal budgets, fixed model revisions and recorded tool availability. Include legacy locks, requested upgrades, denied network, contradictory records and stable controls. Log public tool events, retrieved revisions, artifact hashes, elapsed time and cost. Blind the functional reviewer to condition. Report paired wins, ties and losses by task, with uncertainty clustered by task. Count blocked and wrong outputs separately and keep all attempts. Avoid training on these two examples.

## Results and reusable scoring

The [first browser run](https://github.com/MarketingPip/AgentTools/actions/runs/50629812153/job/156225821470) exercised both unedited scenes in Chromium 161.0.8219.4. Both loaded their respective revisions, issued WebGL draws and responded to orbit input. The ESM bowling entry scored 10, 0 and 6, reset during a throw and showed recovery guidance with a missing module. No test rated visual quality.

Run `node evals/freshness/paired.mjs` for the [recorded pair](observations.json). For your own evaluation pass a JSON file as the first argument. Freeze the task list first and keep a separate file per model and budget. Give each task exactly one plain and one guided run. Record a target check, a functional check and an artifact or blocker reference for each. For a bulletin those checks could be the verified updated venue and a readable PDF. Each check accepts pass, fail or blocked. The joint result requires both checks to pass and counts any blocked pair separately. The scorer validates pairing and summarizes labels. It cannot authenticate a task list or inspect arbitrary artifacts. Use independent checks before recording labels.
