#!/usr/bin/env python3
"""Offline, privacy-minimizing capability inventory. No shell execution."""
import argparse
import json
import platform
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ("python3", "node", "npm", "git", "gh", "codex", "ffmpeg", "ffprobe",
         "convert", "magick", "chromium", "firefox", "adb", "docker", "podman",
         "playwright", "uv", "pytest")


def inventory(root=ROOT):
    """Report presence only: never include absolute paths, versions or env vars."""
    skills = sorted(p.parent.name for p in (root / ".agents" / "skills").glob("*/SKILL.md"))
    return {
        "schema": "agenttools.capabilities.v1",
        "platform": platform.system().lower(),
        "architecture": platform.machine().lower(),
        "executables": {name: bool(shutil.which(name)) for name in TOOLS},
        "project_skills": skills,
        "native_host_skills": "not inspected; use host-native discovery",
        "connected_services": "not inspected; use host-native discovery",
        "verification": "presence only; no executable was run",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="machine-readable JSON")
    args = parser.parse_args()
    data = inventory()
    if args.json:
        print(json.dumps(data, indent=2, sort_keys=True))
    else:
        print("Platform:", data["platform"], data["architecture"])
        for name, found in data["executables"].items():
            print(f"{name}: {'found' if found else 'missing'}")
        print("Project skills:", ", ".join(data["project_skills"]))
        print("NOTE: no tool was executed or authenticated.")


if __name__ == "__main__":
    main()
