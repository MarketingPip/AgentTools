#!/usr/bin/env bash
# This synthetic pilot uses no guest network, host mount, persistence or USB.
set -euo pipefail
version=0.3.0-261211-8c60aa6
work=$(mktemp -d "${TMPDIR:-/tmp}/unkernel-lab.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
if [[ -z "${UNKERNEL_BIN:-}" ]]; then
  printf 'Installing pinned Unkernel %s in a temporary directory\n' "$version" >&2
  (cd "$work"; npm install --ignore-scripts --no-audit --no-fund --no-save "unkernel@$version" >&2)
  bin="$work/node_modules/.bin/unkernel"
else
  bin="$UNKERNEL_BIN"
fi
start=$(date +%s%N)
"$bin" --distro none --no-net --no-vsock --mem 128 --timeout 18 \
   --input '{2}uname -m\necho agenttools-guest\n{1}poweroff\n' >"$work/guest.log" 2>&1
end=$(date +%s%N)
python3 - "$work/guest.log" "$start" "$end" "$version" "$([[ -z "${UNKERNEL_BIN:-}" ]] && echo pinned-package || echo caller-provided-binary)" <<'PY'
import json,re,sys
path,start,end,version,source=sys.argv[1:]
data=open(path).read()
lines=[s.strip() for s in re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", data).splitlines()]
if "aarch64" not in lines or "agenttools-guest" not in lines or not any("reboot: Power down" in l for l in lines):
    raise SystemExit("Guest proof missing: expected exact architecture, marker, and clean shutdown.")
print(json.dumps({"status":"pass","package_version":version if source=="pinned-package" else None,
 "binary_source":source,"guest_arch":"aarch64","guest_marker":"agenttools-guest","shutdown":"clean",
 "guest_network":False,"host_mounts":False,"guest_vsock":False,"configured_guest_memory_mib":128,
 "wall_ms_including_scripted_waits":round((int(end)-int(start))/1e6)},indent=2))
PY
