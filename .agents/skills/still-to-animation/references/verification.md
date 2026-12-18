# Local fixture receipt

- Standalone generated fixture rendered 25 PNGs and an H.264 clip at 320×224, 12 fps, 2.083 seconds. FFmpeg decoded the complete preview with no errors.
- Five assertions passed: exact endpoints, registered movement, pose swap, foreground occlusion and rejection of a duplicate keyframe.
- The [machine-readable frame receipt](fixture-frame-hashes.json) records the decoded RGBA hash for every frame.
- The checks validate the compositor and inputs, not whether a new video reproduces the earlier art style.
