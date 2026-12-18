#!/usr/bin/env bash
set -eu
printf 'arch='; uname -m
printf 'os='; ( . /etc/os-release; printf '%s\n' "${PRETTY_NAME:-Linux}" )
printf 'cpu='; getconf _NPROCESSORS_ONLN
grep -E '^(MemTotal|MemAvailable):' /proc/meminfo
for d in /dev/kvm /dev/dri /dev/net/tun; do
  if [[ -e "$d" ]]; then
    printf '%s present, read=%s write=%s\n' "$d" "$(test -r "$d" && echo yes || echo no)" "$(test -w "$d" && echo yes || echo no)"
  else printf '%s absent\n' "$d"; fi
done
for c in node npm python3 adb emulator chromium firefox; do
 if command -v "$c" >/dev/null; then printf '%s available\n' "$c"; else printf '%s not on PATH\n' "$c"; fi
done
df -Pk .
printf 'No devices connected, network probes made, or system settings changed by this preflight.\n'
