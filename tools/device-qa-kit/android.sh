#!/usr/bin/env bash
# Linux x86-64. Run foreground to keep process lifetime explicit.
set -euo pipefail
kit=$(cd "$(dirname "$0")" && pwd)
export ANDROID_HOME=${ANDROID_HOME:-"$kit/../device-qa-private/sdk"}
export ANDROID_SDK_ROOT="$ANDROID_HOME"
export ANDROID_USER_HOME=${ANDROID_USER_HOME:-"$kit/../device-qa-private/state"}
export ANDROID_EMULATOR_HOME="$ANDROID_USER_HOME"
mkdir -p "$ANDROID_USER_HOME/home"
export HOME="$ANDROID_USER_HOME/home"
export ANDROID_ADB_SERVER_PORT=${ANDROID_ADB_SERVER_PORT:-5037}
export ANDROID_AVD_HOME="$ANDROID_USER_HOME/avd"
api=${QA_ANDROID_API:-34}
case "$api" in 28|34) ;; *) echo "Supported profiles: API 28 and 34" >&2; exit 2;; esac
variant=${QA_ANDROID_VARIANT:-default}
case "$variant" in default) ;; aosp_atd) [[ "$api" == 34 ]] || { echo 'ATD profile requires API 34' >&2; exit 2; };; *) echo 'Unsupported Android image variant' >&2; exit 2;; esac
name="QA_API$api"
[[ "$variant" == default ]] || name="${name}_${variant}"
port=${QA_ANDROID_PORT:-5560}
if [[ ! "$port" =~ ^[0-9]{4,5}$ ]] || (( port < 5554 || port > 5682 || port % 2 )); then
  echo 'Choose an even emulator port between 5554 and 5682' >&2; exit 2
fi
serial="emulator-$port"
adb="$ANDROID_HOME/platform-tools/adb"
emu="$ANDROID_HOME/emulator/emulator"
img="$ANDROID_HOME/system-images/android-$api/$variant/x86_64"
case "${1:-}" in
  boot)
    python3 - "$port" <<'PYCHECK'
import socket, sys
start = int(sys.argv[1])
for port in (start, start + 1):
    with socket.socket() as sock:
        sock.settimeout(.4)
        if sock.connect_ex(("127.0.0.1", port)) == 0:
            raise SystemExit(f"Loopback port {port} is in use. Choose another QA_ANDROID_PORT.")
PYCHECK
    for f in "$adb" "$emu" "$img/system.img"; do [[ -r "$f" ]] || { echo "Missing SDK input: $f" >&2; exit 2; }; done
    mkdir -p "$ANDROID_AVD_HOME/$name.avd"
    dir="$ANDROID_AVD_HOME/$name.avd"
    # The emulator writes a qcow2 sidecar next to its seed; keep it outside the SDK.
    seed="$dir/encryption-seed.img"
    encryption=()
    if [[ -r "$img/encryptionkey.img" ]]; then
      if [[ ! -f "$seed" ]]; then cp -- "$img/encryptionkey.img" "$seed"; fi
      encryption=(-encryption-key "$seed")
    fi
    cat > "$ANDROID_AVD_HOME/$name.ini" <<E
avd.ini.encoding=UTF-8
path=$dir
path.rel=avd/$name.avd
target=android-$api
E
    cat > "$dir/config.ini" <<E
AvdId=$name
PlayStore.enabled=false
abi.type=x86_64
hw.cpu.arch=x86_64
hw.cpu.ncore=4
hw.ramSize=2048
disk.dataPartition.size=2048M
hw.lcd.width=720
hw.lcd.height=1280
hw.lcd.density=280
hw.gpu.enabled=yes
hw.gpu.mode=swiftshader
hw.keyboard=yes
hw.mainKeys=no
hw.sdCard=no
hw.audioInput=no
hw.audioOutput=no
image.sysdir.1=system-images/android-$api/$variant/x86_64/
tag.id=$variant
tag.display=Default
E
    "$adb" start-server >/dev/null
    if [[ -r /dev/kvm && -w /dev/kvm ]] && "$emu" -accel-check >/dev/null 2>&1; then
      accel=on
    else
      if [[ "${QA_ANDROID_REQUIRE_KVM:-0}" == 1 ]]; then
        echo 'KVM is required for this run but is not available to this process' >&2; exit 2
      fi
      accel=off
      export ANDROID_I_WANT_MY_TCG=yes
    fi
    gpu_default=swiftshader
    [[ "$variant" != aosp_atd ]] || gpu_default=off
    gpu=${QA_ANDROID_GPU:-$gpu_default}
    case "$gpu" in swiftshader|auto|host|off) ;; *) echo 'GPU mode must be swiftshader, auto, host, or off' >&2; exit 2;; esac
    case "${QA_ANDROID_QUICK_BOOT:-off}" in
      off) snapshot=(-no-snapshot);;
      create) snapshot=(-no-snapshot-load);;
      reuse) snapshot=(-no-snapshot-save);;
      *) echo 'Quick Boot mode must be off, create, or reuse' >&2; exit 2;;
    esac
    if [[ "$accel" == off && "${QA_ANDROID_QUICK_BOOT:-off}" != off ]]; then
      echo 'The Quick Boot test profile requires KVM' >&2; exit 2
    fi
    echo "Booting $serial, VM acceleration=$accel, GPU=$gpu, Quick Boot=${QA_ANDROID_QUICK_BOOT:-off}"
    exec "$emu" -avd "$name" -port "$port" -no-window -no-audio -no-boot-anim -show-kernel "${snapshot[@]}" -no-metrics "${encryption[@]}" -gpu "$gpu" -accel "$accel"
    ;;
  smoke) exec python3 "$kit/android_smoke.py" "$adb" "$serial" "${2:-$kit/evidence/android}" ;;
  stop) exec "$adb" -s "$serial" emu kill ;;
  *) printf 'Usage: %s boot|smoke [output_dir]|stop\n' "$0"; exit 2 ;;
esac
