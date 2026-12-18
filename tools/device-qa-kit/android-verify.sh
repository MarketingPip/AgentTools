#!/usr/bin/env bash
set -euo pipefail
kit=$(cd "$(dirname "$0")" && pwd)
out=${1:-"$kit/evidence/android"}
mkdir -p "$out"
export QA_BOOT_MONOTONIC=$(python3 -c "import time; print(time.monotonic())")
"$kit/android.sh" boot > "$out/emulator.log" 2>&1 &
emulator_pid=$!
cleanup() {
  if kill -0 "$emulator_pid" 2>/dev/null; then
    timeout 10 "$kit/android.sh" stop >/dev/null 2>&1 || kill "$emulator_pid" 2>/dev/null || true
  fi
  wait "$emulator_pid" 2>/dev/null || true
}
trap cleanup EXIT
sleep 2
if ! kill -0 "$emulator_pid" 2>/dev/null; then
  tail -20 "$out/emulator.log" >&2
  printf '{"status":"failed","error":"Emulator exited during startup; see emulator.log"}\n' > "$out/android-smoke.json"
  exit 1
fi
"$kit/android.sh" smoke "$out"
