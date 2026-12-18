# Unkernel: new lanes that are actually different

[Unkernel](https://github.com/pithings/unkernel) compiles a real Linux kernel to WebAssembly; its guest user-space programs run as AArch64 Linux binaries. It is not an Android emulator or iOS runtime. Its published sub-second result is for a minimal shell and not a claim about a lab desktop, Android, or an agent workflow. We separately verified that [Sidebyside](https://github.com/michidk/sidebyside) launched an Epiphany guest and rendered a public example page within that guest.

| Lane | Value | Start here |
| --- | --- | --- |
| Disposable agent fixture | Offer a signed-off shell for deterministic tests, archive inspection and reproductions without asking for system package changes. | Start offline with a read-only synthetic mount or no mount. Capture inputs/outputs and a peak memory/startup figure. Do not use it as the sole boundary for actively hostile code. |
| Browser QA sandbox | Compare a small number of real Linux browser engines or show a reproducible debugging session to a teammate. | Use Sidebyside as a visual lane, Playwright for automated CI. Measure package delivery and usable UI, not shell boot. |
| Browser-to-device lab | The upstream [USB docs](https://github.com/pithings/unkernel) describe libusb/ADB access in Chromium. Let a locally approved browser talk to an owned phone without running a virtual phone. | Verify WebUSB permission, ADB serial, real screenshot and input with one explicitly selected device. Our physical USB path was not tested. |
| Portable repro / runbook product | A browser-accessible demo can ship scripts and synthetic test fixtures with reproducible state, useful for pre-sales and onboarding. | Pin the environment and start with networking disabled. Do not persist secrets in snapshots, or route private traffic through public relays. |

Prefer the disposable CLI fixture pilot first; no hardware or paid infrastructure required. Compare it with an existing Linux container or shell before building additional abstractions. The project's host bridges, filesystem mounts, network relays and shared state are explicit capabilities; grant only the ones the task needs. Browser support depends on JSPI as documented upstream; verify on the actual host.

## Verified here

[The shipped CLI smoke script](../../tools/unkernel-lab/smoke.sh) booted the bundled AArch64 shell with the guest configured for 128 MiB and with network, vsock and host mounts disabled. It returned the exact fixture marker and powered down normally. The [receipt](../../tools/unkernel-lab/verified.json) records about 5.3 seconds end-to-end including deliberately inserted waits; it is not a benchmark of time-to-prompt, host RSS, or a full distro.
