"""Check six public package names under explicit local roots, using metadata only."""
import argparse
import json
import stat
from pathlib import Path

KNOWN = ("create-statusline", "imagegen", "openai-docs", "review-agent",
         "skill-creator", "skill-installer")


def kind(p):
    try:
        return p.lstat().st_mode
    except (FileNotFoundError, NotADirectoryError):
        return 0


def probe(root, name):
    package = root / name
    if not stat.S_ISDIR(kind(package)):
        return False
    return stat.S_ISREG(kind(package / "SKILL.md"))


def inventory(roots):
    found = set()
    incomplete = False
    for root in roots:
        try:
            if not stat.S_ISDIR(kind(root)):
                incomplete = True
                continue
        except (ValueError, OSError):
            incomplete = True
            continue
        for name in KNOWN:
            try:
                if probe(root, name):
                    found.add(name)
            except (ValueError, OSError):
                incomplete = True
    return {
        "check": "filename-only",
        "incomplete": incomplete,
        "packages": {name: "present" if name in found else
                     ("unknown" if incomplete else "unseen") for name in KNOWN}
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+", type=Path)
    result = inventory(parser.parse_args().roots)
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(2 if result["incomplete"] else 0)
