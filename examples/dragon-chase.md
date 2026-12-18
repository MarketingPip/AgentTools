# Production case study: cinematic dragon chase V3

**Use this as the art, pacing and occlusion reference.** It is the 173-frame, 25 fps, 6.92-second cinematic cut after the earlier 120-frame tree revision and the earlier 87-frame pose experiment. Do not confuse the cuts. The simple geometric fixture in the animation skill is only a compositor regression test.

- [Download the original cinematic V3 MP4](assets/dragon-chase-cinematic-v3.mp4) directly from this repository. The supplied film, frame rate and hash are unchanged.
- The actual foreground tree renders **after** the knight. Frame 47 (1.88 s) shows the start of concealment, frame 62 (2.48 s) leaves only a fragment, and by frame 76 (3.04 s) almost all actor pixels are covered. A fresh Chromium comparison differed only by toggling tree visibility and then measuring the rendered actor contribution: at frame 72, 11,548 knight pixels were visible with the tree off and 12 with it on.
- The V3 rig has independently articulated upper/lower sections for four limbs. Paw contacts were checked across all 173 frames; the archived run reported minimum two supporting paws and zero measured drift during planted contacts. This is evidence against sliding paws, not a claim of anatomical realism.
- The preserved MP4 decoded all 173 frames at 836×470. SHA-256: `0e6a347bd7f96a0b5f7d01eb13c3501de1fe51a5766c5b2ed6da778c7c5b78c2`. This was a readback, not a new render. No explicit user acceptance of the V3 cut has been documented.

## Apply the lesson to a new shot

1. Pick the intended production reference by version and visual requirement, not name alone.
2. Split background, actors, foreground matte, shadows and FX. Keep the foreground alpha mask separate so it can be toggled as a negative control.
3. Use phase-aware contacts and staggered motion for joints, tail, wing and cape. Test both world-space planted points and visual cadence. Increasing FPS does not remove a sliding contact.
4. Compare image pairs before/after concealment and review the full decoded shot. Store frame indices, plot any movement problems and preserve earlier versions.

The full archive inventory and restore information are held with the [Tibia project backups](https://github.com/MarketingPip/tibia-tools/pull/2). This repository links the example instead of copying game art and project backups into the shared handbook.

## Rebuild the actual scene

Use the [editable archive and commands](../tools/chase-replay/README.md) to compile the original layers and render the scene again. This is the same V3 project, not a substitute image or an attempt to regenerate the art.
