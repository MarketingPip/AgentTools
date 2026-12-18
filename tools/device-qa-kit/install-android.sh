#!/usr/bin/env bash
# Installs the reproducible Linux x86-64 smoke profile into a user-writable folder.
set -euo pipefail
kit=$(cd "$(dirname "$0")" && pwd)
[[ "$(uname -m)" == x86_64 ]] || { echo "This pinned profile needs Linux x86_64" >&2; exit 2; }
base=${QA_ANDROID_DOWNLOADS:-"$kit/../device-qa-private/downloads"}
sdk=${ANDROID_HOME:-"$kit/../device-qa-private/sdk"}
api=${QA_ANDROID_API:-34}
case "$api" in
  28) remote=x86_64-28_r04.zip; sha=d47a85c8f4e9fd57df97814ad8884eeb0f3a0ef0 ;;
  34) remote=x86_64-34_r04.zip; sha=5f6a249f9bc3b1b4c459b13ce2eb646c9680bed1 ;;
  *) echo 'Supported profiles: API 28 and 34' >&2; exit 2 ;;
esac
mkdir -p "$base" "$sdk/system-images/android-$api/default"
fetch() {
  local file=$1 hash=$2 url=$3;
  if ! printf '%s  %s\n' "$hash" "$base/$file" | sha1sum --status -c -; then
    curl --fail --location --silent --show-error --retry 2 --max-time 600 "$url" -o "$base/$file.part"
    printf '%s  %s\n' "$hash" "$base/$file.part" | sha1sum -c -
    mv "$base/$file.part" "$base/$file"
  else
    printf '%s  %s\n' "$hash" "$base/$file" | sha1sum -c -
  fi
}
fetch adb.zip e1579b288a7ae4e9bc28dedec6a154d78b3c04ed https://dl.google.com/android/repository/platform-tools_r37.0.3-linux.zip
fetch emulator.zip 5f7314368fc6c05c937f6991bb4106214dc389e7 https://dl.google.com/android/repository/emulator-linux_x64-16970787.zip
fetch "android-$api.zip" "$sha" "https://dl.google.com/android/repository/sys-img/android/$remote"
unzip -qn "$base/adb.zip" -d "$sdk"
unzip -qn "$base/emulator.zip" -d "$sdk"
unzip -qn "$base/android-$api.zip" -d "$sdk/system-images/android-$api/default"
"$sdk/platform-tools/adb" version
"$sdk/emulator/emulator" -version 2>&1 | sed -n '1,4p'
