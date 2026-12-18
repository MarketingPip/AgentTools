# Verified on the cloud runner · 2026-12-18 UTC

| Lane | Result |
| --- | --- |
| Chromium 161.0.8219.4 | Pass: 7 named check groups each at desktop and mobile widths. |
| Firefox 162.0.1 | Pass: same checks, after isolating its writable profile. |
| WebKit 27.2 | Pass: same checks after providing desktop runtime libraries. This is Linux WebKit, not Safari. |
| Sidebyside | A real Epiphany WebKit guest launched inside the cloud browser, accepted keyboard input, and visibly rendered the default public example page after manual navigation. Firefox and Chromium WASM guests were not tested. The repeatable matrix uses a local fixture instead. |
| iOS | Not run. The two Linux research projects were assessed, not installed. Use a private Apple-hosted runner or owned device. |
| Muse | Not connected or modified. Run the included read-only host preflight first. |

The browser suites ran on a locally served synthetic page with no external test traffic. The 42 named checks cover navigation, layout, keyboard submission, response, persistence, and page errors. Six screenshots and the machine-readable browser result accompany the source.

The older Android API 28 guest hit an early vendor mount failure in software emulation on this host. The default is API 34.

## Android 14 (API 34)

The emulator and image installed successfully, ran with TCG and SwiftShader without KVM, mounted Android system/vendor partitions, and started system services. On the second run, ADB identified the guest in state `device`. The 180.5-second retry still did not report `sys.boot_completed=1`; the first run did not pass within 360.7 seconds either. No Settings screenshot was produced. This is **installed, not acceptance-tested**. Use a KVM-capable Linux runner for the next acceptance check; do not treat the CPU-only cloud attempt as reliable.
