#!/usr/bin/env python3
"""Static, dependency-free Agent Skills metadata and local link audit."""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
LINK = re.compile(r"\]\(([^)]+)\)")
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def audit(root):
    errors = []
    files = sorted(root.glob("*/SKILL.md"))
    if not files:
        return ["No SKILL.md packages found"], 0
    names = set()
    for path in files:
        body = path.read_text(encoding="utf-8")
        m = FRONT.match(body)
        if not m:
            errors.append(f"{path}: missing YAML frontmatter")
            continue
        metadata = {}
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "\t")):
                key, val = line.split(":", 1)
                metadata[key.strip()] = val.strip().strip("'\"")
        name = metadata.get("name", "")
        if name != path.parent.name or not NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{path}: invalid or mismatched name")
        if name in names:
            errors.append(f"{path}: duplicate skill name")
        names.add(name)
        if not metadata.get("description"):
            errors.append(f"{path}: missing description")
        for raw in LINK.findall(body):
            raw = raw.strip().split(" ", 1)[0].strip("<>")
            if raw.startswith(("#", "mailto:")) or "://" in raw:
                continue
            decoded = unquote(raw.split("#", 1)[0])
            if not decoded:
                continue
            dest = (path.parent / decoded).resolve()
            if not dest.is_relative_to((root.parent.parent if root.name == 'skills' and root.parent.name == '.agents' else root).resolve()):
                errors.append(f"{path}: reference escapes allowed root: {raw}")
            elif not dest.exists():
                errors.append(f"{path}: missing local reference: {raw}")
    return errors, len(files)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(".agents/skills"))
    args = ap.parse_args()
    errors, count = audit(args.root)
    for error in errors:
        print("FAIL:", error, file=sys.stderr)
    if errors:
        raise SystemExit(1)
    print(f"PASS: {count} skills have valid frontmatter and local references (static audit only).")


if __name__ == "__main__":
    main()
