---
name: device-qa
description: Use for owned browser and device QA, mobile layouts, Android acceptance checks, or runner readiness.
---

1. Read the [kit README](../../tools/device-qa-kit/README.md) and choose a lane from the [runner guide](../../docs/device-runner-strategy.md).
2. Run the host preflight first. Do not expose debugging ports or treat a fresh install as a test pass.
3. Run the browser matrix with a synthetic fixture. Use a real device or verified emulator for native behavior. Record engine versions, viewport or device, and failures separately.
4. On Android, require boot-completion, package manager, UI launch and a screen capture. On iOS, use an authorized Apple runner and label native Safari separately from Linux WebKit.
5. Return actual results and a command the next agent can rerun.
