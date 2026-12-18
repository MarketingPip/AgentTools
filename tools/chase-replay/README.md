# Replay the original cinematic dragon chase V3

Start with the [original clip and scene notes](../../examples/dragon-chase.md). The [editable V3 source ZIP](../../examples/assets/cinematic-v3-editable.zip) contains the original stage, motion and FX code, torso and segmented limb images, knight poses, clean plate and foreground tree matte. It doesn't contain unrelated project or game archives.

## Build and verify

Use Node, Python 3, FFmpeg, and the [pinned device QA browser setup](../device-qa-kit/browser/README.md) (Playwright and matching Chromium). From the repository root, choose new extraction/output paths:
~~~sh
python3 -m zipfile -e examples/assets/cinematic-v3-editable.zip ./chase-work
(cd chase-work/chase-cinematic-v3 && node compile.mjs)
node tools/chase-replay/replay.mjs chase-work/chase-cinematic-v3/chase-cinematic-v3.html ./chase-review --mp4
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,r_frame_rate,nb_read_frames ./chase-review/replay.mp4
ffmpeg -v error -i ./chase-review/replay.mp4 -f null -
~~~

Without `--mp4` the runner produces ten reference frames and motion metrics. For a preinstalled Chromium executable use `AGENTTOOLS_CHROMIUM`; for a compatible existing Playwright resolution use `AGENTTOOLS_BROWSER_PACKAGE` pointing to a trusted package.json. Record your actual versions rather than assuming matching raster results.

Fresh verification on the original build runtime: the archive rebuilt byte-identical standalone HTML (SHA-256 `c199c2a6f9184b5ff24ae2df4293794a69f2b3c1d19199f3758829c4e2f0817a`). It rendered and decoded 173 frames at 25 fps, 836×470; samples 47 and 76 byte-matched the archived PNGs. Minimum two supporting paws, zero measured slip during planted contacts, no page errors or HTTP requests. This verifies replay and the earlier tree/rig setup, not a new style review. In this exact runtime the fresh MP4 also byte-matched the original (SHA-256 `0e6a347bd7f96a0b5f7d01eb13c3501de1fe51a5766c5b2ed6da778c7c5b78c2`); don't assume encoded bytes will match on another browser or FFmpeg build. [Motion receipt](qa-metrics.json). Source ZIP SHA-256: `a57cf7df0fe3795028d478647fa18bddd62e1d2d2858645277d84895404b5108`.

## Edit the original without losing it

1. Make a new copy of the extracted project. Keep `chase-depth-v2/frames/clean.png` plus independent `foreground-tree-v2.png`; the latter is drawn over actors. Swap approved poses only after matching the cutout anchor and native scale. Keep the original art and generated alternates.
2. Edit `chase-cinematic-v3/rig/rig.json` (pivots/segments), `rig-motion.mjs` (steps, hold timing and gait), `scene-fx.js` (breath/atmosphere), or `stage.html` (camera, compositing and sequence). The compiler packages layers and scripts as a standalone Canvas HTML.
3. Check before/during/after the knight enters the tree matte (frames 47, 62 and 76 in V3). Test a tree-hidden copy when judging concealment so the actor actually goes behind the matte. Recheck gait without camera movement if a paw appears to drift.
4. Save a new render and receipt. Return the visual result to [Production Studio](../../.agents/skills/production-studio/SKILL.md), or see [Still-to-Animation](../../.agents/skills/still-to-animation/SKILL.md) for a new scene from different source art.
