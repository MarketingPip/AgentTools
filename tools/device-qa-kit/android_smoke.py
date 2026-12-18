"""Verify Android is really booted, using an exact serial and bounded waits."""
import json, os, pathlib, subprocess, sys, time

adb, serial, where = sys.argv[1:]
out = pathlib.Path(where)
out.mkdir(parents=True, exist_ok=True)
data = {"serial": serial, "status": "failed"}
loopback = "127.0.0.1:" + str(int(serial.split("-")[1]) + 1) if serial.startswith("emulator-") else None
start = time.monotonic()
launched = float(os.environ.get("QA_BOOT_MONOTONIC", start))
data["timings_seconds"] = {}

def mark(name, since=launched):
    data["timings_seconds"].setdefault(name, round(time.monotonic() - since, 3))

def command(*args, timeout=8, check=True):
    return subprocess.run([adb, '-s', serial, *args], capture_output=True,
                          timeout=timeout, check=check)
def prop(name):
    return command("shell", "getprop", name).stdout.decode().strip()
try:
    boot_budget = int(os.environ.get("QA_ANDROID_BOOT_SECONDS", "360"))
    if boot_budget < 1:
        raise RuntimeError("QA_ANDROID_BOOT_SECONDS must be positive")
    deadline = start + boot_budget
    last_transport = ""
    iteration = 0
    while time.monotonic() < deadline:
        try:
            existing = command("get-state", check=False)
            note = (existing.stdout or existing.stderr).decode(errors="replace").strip()
            if note != last_transport:
                print("ADB transport:", serial, note, flush=True)
                last_transport = note
            if note != "device" and loopback and iteration % 4 == 0:
                link = subprocess.run([adb, "connect", loopback], capture_output=True, timeout=8, check=False)
                via = subprocess.run([adb, "-s", loopback, "get-state"], capture_output=True, timeout=8, check=False)
                if via.stdout.strip() == b"device":
                    serial = loopback
                    data["serial"] = serial
                else:
                    data["last_connect"] = link.stdout.decode(errors="replace").strip()
            if note == "device" or serial == loopback:
                mark("adb_ready")
            if prop("sys.boot_completed") == "1":
                mark("boot_complete")
                break
        except (subprocess.SubprocessError, OSError):
            pass
        iteration += 1
        time.sleep(max(0, min(3, deadline - time.monotonic())))
    else:
        raise RuntimeError("ADB did not report sys.boot_completed=1 within the polling budget")
    data["api"] = prop("ro.build.version.sdk")
    data["release"] = prop("ro.build.version.release")
    data["abi"] = prop("ro.product.cpu.abi")
    if os.environ.get("QA_ANDROID_VARIANT") == "aosp_atd":
        service = command("shell", "service", "check", "package", timeout=15).stdout.decode().strip()
        if data["api"] != "34" or service != "Service package: found":
            raise RuntimeError("ATD API 34 and live PackageManager required")
        data["status"] = "passed"
        data["scope"] = "ATD system boot and PackageManager only; no app instrumentation or screenshot"
        raise SystemExit(0)
    result = command("shell", "pm", "list", "packages", "com.android.settings", timeout=15)
    if "package:com.android.settings" not in result.stdout.decode():
        raise RuntimeError("Android Settings package not available")
    result = command("shell", "am", "start", "-W", "-a", "android.settings.SETTINGS", timeout=90)
    data["settings_launch"] = result.stdout.decode()
    if "Status: ok" not in data["settings_launch"]:
        raise RuntimeError("Settings activity did not report successful launch")
    mark("settings_ready")
    shot_start = time.monotonic()
    raw = command("exec-out", "screencap", "-p", timeout=30).stdout
    if not raw.startswith(b"\x89PNG\r\n\x1a\n") or len(raw) < 4096:
        raise RuntimeError("Screenshot is not a usable PNG")
    (out / "android-settings.png").write_bytes(raw)
    mark("capture_elapsed", shot_start)
    data["status"] = "passed"
except (OSError, RuntimeError, subprocess.SubprocessError) as e:
    data["error"] = str(e)
finally:
    data["verification_seconds"] = round(time.monotonic() - start, 1)
    (out / "android-smoke.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))
sys.exit(data["status"] != "passed")
