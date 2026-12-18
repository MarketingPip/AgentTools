# Portable device and browser QA kit

A Linux test kit for synthetic fixtures and applications you own or are authorized to test. This is not a browser identity/evasion tool. There are separate results for desktop browsers, a mobile-sized viewport, an Android guest, and actual iOS. One passing lane never masks a failed or unavailable lane.

## Start on a Linux host (including Muse, if it matches)

1. Unpack this ZIP into a writable directory. Run `./host-preflight.sh` on the target. It only reads local capabilities. Do not publish any ADB, Appium, or browser debug port.
2. Web lane: `cd browser; npm ci; PLAYWRIGHT_BROWSERS_PATH="$PWD/.browsers" npx playwright install chromium firefox webkit; ./run-local.sh`. On a supported distribution an administrator can provision the packages listed by Playwright; this kit does not change host packages. Use `browser/README.md` for overrides and result fields. Linux WebKit is an extra engine, not Safari or iOS. A Chromium mobile viewport is responsive-layout coverage, not Android Chrome.
3. Android lane on x86-64: from the kit root run `./install-android.sh` (curl, unzip and sha1sum required), then `./android-verify.sh` (Python 3). Keep the vendor downloads on the runner; do not redistribute them in this kit. The default pinned image is Android 14 / API 34, AOSP x86-64, with no Play Store. API 28 is available only as an explicit legacy option via QA_ANDROID_API=28 (it hit an early vendor mount failure here). This is not a daily-driver guest or proof of Play Services. Run on an isolated QA network with dummy data and no accounts. Leave at least 8 GiB disk space and about 3 GiB spare RAM. A KVM-capable runner is the preferred path. Without KVM this profile attempts QEMU TCG, which is slower and may not boot. A hardware GPU is not required for this test.
4. Check the output. The Android smoke runs against an exact serial and requires boot-complete, package manager, successful Settings launch and PNG creation. Inspect `evidence/android/android-smoke.json` plus its screenshot. A startup log or a connected ADB socket alone is not a pass. `android-verify.sh` attempts to shut down the guest after the test; `android.sh boot` starts it in the foreground when an intentional live session is needed. Verify it stopped before starting a second run with the same AVD.
5. Muse role: run the browser lane directly if its OS and libraries support the engines. Run Android there only if preflight and the actual boot test pass. Otherwise let Muse run the checks through a separate owner-approved runner on a private connection and collect only the report/screenshots. Do not use a public ADB or browser-debug listener. This ZIP makes no network or configuration changes to Muse.

## Optional test lanes

- [Sidebyside](https://michidk.github.io/sidebyside/) is the upstream static app; it doesn't require a desktop install. [Source and constraints](https://github.com/michidk/sidebyside): real Linux browsers in WASM guests, a cross-origin-isolated browser, substantial RAM and first-run downloads per guest, and public relays. Use it for exploratory visual checks on public synthetic fixtures only, never accounts or private endpoints. To verify a guest, start one pane, open an owned public fixture with a unique title or string, and capture the string within the guest canvas. A rendered toolbar, or an app-shell HTTP 200, does not prove a guest booted. The reference source inspected was commit `7a10909e824ea3a53c4525fe989615fd407cc80e`.
- [agent-sim](https://github.com/Developing-Gamer/agent-sim) is alpha and lists Ubuntu 24.04 x86-64, 8 vCPU, 16 GB RAM and 60 GB storage; an Apple Simulator runtime is required. [Apple’s Xcode and SDK agreement](https://www.apple.com/legal/sla/docs/xcode.pdf) limits use of Apple software to Apple-branded hosts absent an exception. This is not a default install on a general cloud VM.
- [vphone-linux](https://github.com/YahiaAngelo/vphone-linux) uses patched firmware, QEMU and a Vulkan graphics stack. Its README calls for 16 GB RAM and recommends about 100 GB disk, and does not establish suitability for this host. This is an iOS research option, not evidence of Apple device or Safari parity.
- For reliable iOS coverage, use an owned iPhone or private Apple host running [Xcode Simulator](https://developer.apple.com/documentation/xcode/running-your-app-in-simulator-or-on-a-device); run a separate real-Safari/device check and keep it labeled separately in reports. Apple's software and images are not included here.

## Why the profiles are pinned

[Android command-line reference](https://developer.android.com/studio/run/emulator-commandline) and [KVM guidance](https://developer.android.com/studio/run/emulator-acceleration). The installation script checks each official Google archive against the repository manifest's published SHA-1 before use. These are transport/integrity checks against the vendor metadata, not reproducible-build attestations. Never use an untrusted third-party runtime in place of a vendor download.

Run `./verify.sh` after provisioning both lanes to run them together and get a strict exit code and separate reports. It still collects Android evidence if browser testing fails. The ZIP includes selected evidence, not emulator images, browser binaries, keys, raw logs, or disk state.

### Faster runner profile

On a preflighted KVM worker, set `QA_ANDROID_REQUIRE_KVM=1` to fail fast rather than silently running the slow CPU fallback. Use `QA_ANDROID_GPU=auto` or `host` only on a verified graphics host; otherwise keep the default SwiftShader. `QA_ANDROID_QUICK_BOOT=create` permits a clean shutdown to save a Quick Boot state without loading an existing one. After independently confirming that a clean snapshot exists, `QA_ANDROID_QUICK_BOOT=reuse` attempts to load it without replacing it. Check the log for actual snapshot restoration; a cold fallback is not a warm result. The default is snapshot-free. Use synthetic data only. These KVM and snapshot settings were not benchmarked on the no-KVM cloud host. See the [runner strategy](../../docs/device-runner-strategy.md).

New smoke reports record seconds from emulator launch to ADB ready, full boot, and Settings ready, plus screenshot capture time. Historical evidence files are retained as produced.

### Phone-free, low-overhead Android lane

For app instrumentation that does not require hardware-rendered screenshots, Android's [Automated Test Device](https://developer.android.com/studio/test/managed-devices#use-atd) strips unrelated apps/services and disables hardware rendering. Start with the existing host or a KVM runner, and pin the test image:

```sh
QA_ANDROID_VARIANT=aosp_atd ./install-android.sh
QA_ANDROID_VARIANT=aosp_atd ./android-verify.sh
```

The API 34 ATD check requires actual ADB boot completion and a live PackageManager. It does not open Settings or claim app instrumentation has run. Use the full AVD for screenshots/rendering, and a separate virtual runner when local host policy or timing prevents useful execution. No physical phone is required for these two lanes.
