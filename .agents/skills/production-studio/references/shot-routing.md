# Choose the tool for the shot

| Shot purpose | Use | Real example and proof |
| --- | --- | --- |
| Make a still come alive, keeping its art recognizable | [Still-to-Animation](../../still-to-animation/SKILL.md), work in layers; preserve the plate and original image | [Cinematic chase replay](../../../../tools/chase-replay/README.md): poses, articulated segmented legs, foreground matte, FX, source and decoded MP4 |
| Show what the browser actually did | [Browser capture template](../../../../tools/browser-capture/README.md): Playwright for repeatable page actions, [OBS](https://obsproject.com/kb/quick-start-guide) for a natural operator walkthrough | Open the page, inspect loaded state, scroll, click, check the revealed element and save the real capture. No actual screen capture? Label the recreation. |
| Demonstrate how a game plays | [Game Studio QA](../../game-studio-qa/SKILL.md) then capture a verified run | [Gem Run](../../../../tools/game-qa-example/README.md) checks input, pause, scoring and reset before recording |
| Zoom map or animate editorial labels | Reuse a licensed globe/map layer and maintained editor (e.g. [Remotion skills](https://github.com/remotion-dev/skills)); use Blender where camera/geometry demands it | [Evidence Cut](../../../../tools/evidence-cut/README.md) contains a globe-to-city opening and reusable timing. It is not street footage. |
| Show a source as evidence | [Research workflow](../../source-research-workflow/SKILL.md) first; crop and annotate in the editor | San Lázaro: original crop with exact PDF page/box versus retypeset browser-like card. Keep source and edit separate. |

**Handoff order:** Source IDs and approved stills → chosen runbook and editable shot specs → representative test shot → changed-frame/occlusion or interaction check → independent decode and visual review → final files and archive. Record whether each shot is captured, sourced, generated, or reconstructed. Use the [production manifest](production-manifest.md) to keep tool and source choices per shot, not as a global default.
