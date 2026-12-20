---
name: game-studio-qa
description: Build and verify a playable game slice or replay. Use for game input, state, scoring, collision, animation, pause, reset, and rendering regressions.
---

For new unpinned Three.js projects check [npm](https://registry.npmjs.org/three/latest) and [the official guide](https://threejs.org/docs/llms.txt) before coding. Keep core and addons aligned. Respect pinned projects and [verify the actual runtime](../../../evals/freshness/README.md).

1. Write the player goal, controls, supported environments and state transitions before styling. Reuse the chosen engine; use its native test tools and measure the real game entry point. Don't substitute a Canvas mock for a required Three.js, Unity, or Godot build.
2. Use [Spec-driven TDD](../spec-driven-tdd/SKILL.md) for pure state or controller tests. For sims with time and randomness, use injectable clock/timestep and seed. Cover pause/resume, restart, win/lose boundaries, double-scoring, collision or hit tests as applicable.
3. Use [Browser User Journeys](../browser-user-journeys/SKILL.md) and [Device QA](../coding-agent-device-qa/SKILL.md) for actual input and observable state on the target engine/device. At least one deliberate regression must fail at the intended assertion. Build a representative performance check before optimizing; record frame pace and budget rather than claiming all devices pass.
4. Use [Still-to-Animation](../still-to-animation/SKILL.md) for source pose/FX checks, not as proof the game runs. Use [Production Studio](../production-studio/SKILL.md) for captures and trailers after the playable build passes.
5. Deliver the playable build, acceptance commands and results, known untested platforms and specific blockers. [Run the offline Gem Run fixture](../../../tools/game-qa-example/README.md) to see the full positive and negative acceptance loop.
