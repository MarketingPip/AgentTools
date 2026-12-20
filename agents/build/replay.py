"""Offline Build pairing replay. The supplied materials are data only."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def event(action, **details):
    print(json.dumps(dict(action=action, **details)), flush=True)


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def pinned(filename, expected):
    path = ROOT / filename
    check(not path.is_symlink() and path.stat().st_size < 500000, "Unexpected input")
    data = path.read_bytes()
    check(digest(data) == expected, "Source changed. Reinspect before updating fixture.")
    event("read", file=filename, sha256=expected)
    return data


def sources():
    from io import BytesIO
    prompt = pinned("promptForBuild.md",
                    "6bcff458b1c95b4d80472d31ce8db60aa776ce93525a428b29f5da9dc17fb550")
    archive = pinned("EDrdG7LnuLR5qd7I-grok-workspace.zip",
                     "40d33a6d02b1acd217e82fe084d82e1edfc0ae985b691e3c246164eae2a6a219")
    check(b"design-ui" in prompt and b"browser-qa.md" in prompt, "Pairing missing")
    with ZipFile(BytesIO(archive)) as z:
        for member in (".grok/skills/design-ui/SKILL.md", ".grok/references/browser-qa.md"):
            data = z.read(member)
            event("selected_reference", member=member, sha256=digest(data))


def main():
    sources()
    event("route", selected="offline handlers", app=digest((HERE / "index.html").read_bytes()))
    subprocess.run(["node", str(HERE / "handlers.mjs")], check=True, timeout=10)
    if len(sys.argv) == 1:
        event("unverified", checks=["browser", "layout", "keyboard", "touch"])
        return
    check(len(sys.argv) == 2, "Pass a single fresh screenshot directory")
    subprocess.run(["node", str(HERE / "browser.mjs"), sys.argv[1]], check=True, timeout=90)


if __name__ == "__main__":
    main()
