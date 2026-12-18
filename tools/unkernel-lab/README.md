# Unkernel offline lab

From Linux with Node 24.20+ and Python 3, run `./smoke.sh`. The script fetches a pinned upstream npm package in a temporary directory, without lifecycle scripts, and boots only the bundled guest with no network, host mounts, persistence, USB, or vsock. It checks actual guest output and shutdown. Set `UNKERNEL_BIN` to an absolute path to a vetted local binary for an offline repeat; the reported package version will be unknown for that mode. No external sites or devices are contacted from the guest.

This is an isolated synthetic fixture, not a security guarantee for untrusted code or a demonstration of Android/iOS. See [which lanes to use](../../docs/research/unkernel.md).

To connect a model's structured tool call, start with the [runnable bounded SDK adapter](agent-adapter/README.md). No hosted-model key is needed for the local demonstration. For install sources and versions across the kit, see [SETUP](../../SETUP.md).
