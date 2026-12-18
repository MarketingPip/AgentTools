# Delivery ledger

Snapshot: 2026-12-18. This is the cross-project index, not a replacement for each repository's PR and tests. An incoming follow-up adds to the relevant row unless the owner explicitly replaces it. Do not close a row until the acceptance evidence was run on the delivered revision. See [resume and close](../workflows/resume-and-close.md).

| Deliverable | Status | Where to verify or what remains |
| --- | --- | --- |
| AgentTools project-native skills | On main | All 12 actual `SKILL.md` files fetched with matching metadata at [ea908ff](https://github.com/MarketingPip/AgentTools/commit/ea908ff648c47e7e7a14d22dd92853c0075eb220). See [VM skill inventory](native-skills.md) and [.agents catalog](../.agents/README.md). |
| San Lázaro evidence template | On main | [Editable project and renderer](../tools/evidence-cut/README.md). |
| Browser-capture evidence fix | Open PR | [AgentTools #1](https://github.com/MarketingPip/AgentTools/pull/1) contains Chromium and FFmpeg receipts and two failing negative controls. Not yet on main. |
| Broader resource-to-workflow inventory | Open | Start with [recovered user resources](resource-coverage.md); continue by domain; mark each as reference, packaged, executable or verified. Coding, health and finance are separate acceptance tracks. High-stakes workflows require primary sources, provenance, safety boundaries and reviewed test cases. Do not equate a successful install with coverage. |
| First health and finance evidence workflows | Tested locally; open PR | [AgentTools #3](https://github.com/MarketingPip/AgentTools/pull/3): 11 synthetic recall CLI tests and 10 USD/CAD tests passed, plus an official historical FX spot check and 14 enabled repo skills in native discovery. Not live recall data, individualized guidance or broad model uplift. |
| Agent skill routing evaluation | Baseline on main; further comparison pending | [Eval index](../evals/README.md). The new held-out comparison is not the existing routing or targeted browser regression result. |
| Tibia scene and screenshot tools | On main | [Tibia Tools #1](https://github.com/MarketingPip/tibia-tools/pull/1) merged. |
| Tibia sprite and animation archives | Open PR | [Tibia Tools #2](https://github.com/MarketingPip/tibia-tools/pull/2). Recheck the failing casebook gate before considering a merge. |
| Tibia screenshot-to-OTBM, repeatable maps and residual evidence | Open PR | [Tibia Tools #3](https://github.com/MarketingPip/tibia-tools/pull/3). Authored map fixtures have known-answer evidence. The three TibiaPlay screenshots are not verified native OTBMs. |
| OT World Studio real 8.60 map and review | Merged in #9 | [OT World Studio #1](https://github.com/MarketingPip/ot-world-studio/pull/1). The ground-only screenshot and OTBM cover this fixture, not stacked or multi-floor maps. |
| OT World Studio desktop workspace | Merged in #9 | [OT World Studio #3](https://github.com/MarketingPip/ot-world-studio/pull/3) has four Chromium scenarios, native picker, independent tabs, 144 verified ground tiles and screenshots. Personas are exploratory. |
| OT World Studio competitive brush work | Merged in #9 | [Audit and acceptance #2](https://github.com/MarketingPip/ot-world-studio/pull/2), [XML compiler #4](https://github.com/MarketingPip/ot-world-studio/pull/4), [terrain #5](https://github.com/MarketingPip/ot-world-studio/pull/5). Only one verified grass-on-sand transition, not broad competitor runtime parity. |
| OT World Studio in-editor AI agent | Merged in #9 | [OT World Studio #6](https://github.com/MarketingPip/ot-world-studio/pull/6) proves one actual Bonsai ground proposal, rejection, tab isolation, explicit approval and undo. No arbitrary model edits. |
| OT World Studio collected delivery and full-map edit | Merged in #9 | [OT World Studio #7](https://github.com/MarketingPip/ot-world-studio/pull/7) collects the Codex handoff, actual screenshots and fixtures. Browser reopen proves one targeted edit preserving all other bytes; larger brush transactions remain open. |
| OT World Studio serial follow-up | In progress | Full-extent native viewport and Fit map, 8.60 multi-sprite stack rendering, and byte-preserving native stack edits. Keep protected originals read-only until each path is proven. |

[Verified consolidated editor release](https://github.com/MarketingPip/ot-world-studio/pull/9) is on main; intermediate PRs #1–#8 are closed. [Current editor review and proof](https://github.com/MarketingPip/ot-world-studio/blob/aade758a342c19bede45fb94b22ca4e87940ac3a/docs/visual/README.md).

Keep installed third-party packages, project skills, host-provided capabilities and private runtime files separate. If a VM-scoped installation can no longer be located, record its pinned origin and status rather than reporting it as still installed or copying private host state.
