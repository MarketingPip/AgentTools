#!/usr/bin/env python3
"""Offline, privacy-minimizing capability inventory. No shell execution."""
import argparse
import json
import platform
import shutil
import stat
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ("python3", "node", "npm", "git", "gh", "codex", "ffmpeg", "ffprobe",
         "convert", "magick", "chromium", "firefox", "adb", "docker", "podman",
         "playwright", "uv", "pytest")


def mode(path):
    try:
        return path.lstat().st_mode
    except (FileNotFoundError, NotADirectoryError):
        return 0


def project_skill_names(root):
    """Admit regular local markers without opening them or following symlinks."""
    root = Path(root)
    directory = root / ".agents" / "skills"
    try:
        for container in (root, root / ".agents", directory):
            kind = mode(container)
            if not kind:
                return [], container == root
            if not stat.S_ISDIR(kind):
                return [], True
    except OSError:
        return [], True

    names = []
    incomplete = False
    try:
        for package in directory.iterdir():
            try:
                if stat.S_ISDIR(mode(package)) and stat.S_ISREG(mode(package / "SKILL.md")):
                    names.append(package.name)
            except OSError:
                incomplete = True
    except OSError:
        incomplete = True
    return sorted(names), incomplete


def inventory(root=ROOT):
    """Report presence only: never include absolute paths, versions or env vars."""
    skills, incomplete = project_skill_names(root)
    return {
        "schema": "agenttools.capabilities.v1",
        "platform": platform.system().lower(),
        "architecture": platform.machine().lower(),
        "executables": {name: bool(shutil.which(name)) for name in TOOLS},
        "project_skills": skills,
        "project_skills_incomplete": incomplete,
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
        if data["project_skills_incomplete"]:
            print("NOTE: project skill marker inspection incomplete.")
        print("NOTE: no tool was executed or authenticated.")


if __name__ == "__main__":
    main()
