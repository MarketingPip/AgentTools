#!/usr/bin/env bash
# A failure in one lane must not prevent collection from the other lane.
set -uo pipefail
kit=$(cd "$(dirname "$0")" && pwd)
out=${1:-"$kit/run-results"}
mkdir -p "$out"
out=$(cd "$out" && pwd)
"$kit/host-preflight.sh" > "$out/host-preflight.txt"
printf 'Browser lane\n'
(QA_OUT="$out/browser" "$kit/browser/run-local.sh") > "$out/browser-console.txt" 2>&1
b=$?
printf 'Android lane\n'
"$kit/android-verify.sh" "$out/android" > "$out/android-console.txt" 2>&1
a=$?
printf '{"browser_exit":%d,"android_exit":%d,"ios":"not_run","sidebyside_guest":"not_run"}\n' "$b" "$a" > "$out/summary.json"
cat "$out/summary.json"
(( b == 0 && a == 0 ))
