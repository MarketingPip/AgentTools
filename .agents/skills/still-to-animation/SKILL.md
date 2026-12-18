---
name: still-to-animation
description: Animate an approved still, image-generated poses, or a sprite sheet into an editable layered clip. Use for image-to-animation, 2.5D motion, character pose cycling, or a deterministic replay from existing art.
---

# Still to animation
The bundled compositor uses Python 3 and Pillow; FFmpeg is only needed for MP4. Native image generation is optional.

1. Preserve the untouched source, identify what moves, and ask whether exact opening/ending pixels are a delivery requirement. Separate style generation from replay: preserve every accepted and rejected pose as a version, and save the actual reference rather than depending on regeneration.
2. Choose the simplest technique that meets the shot. For subtle motion, move masked regions and separate FX over the still. For a moving character, cut out or generate reviewed poses and paint a clean background behind what moves. Keep foreground occluders over actors. For real articulated joint or camera work, use an existing rigging editor rather than faking it with a whole-frame zoom. See [the historical chase workflow](references/chase.md) and the [cinematic V3 production case](../../../examples/dragon-chase.md) and its [editable replay runbook](../../../tools/chase-replay/README.md).
3. Start with the [editable manifest](assets/motion-template.json). Use existing Canvas or Remotion when timeline interaction matters; the bundled Pillow compositor is a small offline replay option for transparent PNG poses and anchored layers. Edit the manifest, then run `python scripts/compose.py project.json output-dir`. `--mp4` adds a standard H.264 preview using FFmpeg. Do not claim the lossy MP4 preserves the exact pixels of its source.
4. Compare opening, mid-motion and last frames at native scale. Test that pose inserts, FX, and occlusion do what the shot demands. Where exact endpoints matter, compare the uncompressed canvas/PNG, not a scaled screenshot. Use `python scripts/self_test.py` as a positive and negative harness check, not an aesthetic score.
5. Deliver the rendered preview, editable manifest, assets, reference/provenance and receipt. Separate render proof from style or animation-quality approval.

To rehearse without customer assets, create a runnable illustration: `python scripts/example_project.py /tmp/motion-example`, then `python scripts/compose.py /tmp/motion-example/project.json /tmp/motion-frames --mp4`. Choose freshly named output directories. This fixture tests the pipeline, not the visual style of the earlier dragon.
See [the fixture receipt](references/verification.md) for what was actually checked.

For a finished multi-shot edit, hand the verified layers and render to [Production Studio](../production-studio/SKILL.md). For interactive in-game motion and input, use [Game Studio QA](../game-studio-qa/SKILL.md) instead of evaluating a preview alone.
