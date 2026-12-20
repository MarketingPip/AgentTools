"""Build a selected portable skill ZIP from reviewed tracked files only."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ("web-table-chart", "document-export", "table-to-office", "dossier-video", "decision-lab", "skill-discovery",
            "native-capability-map", "bounded-reviewer", "fetch-workbench", "evidence-review", "task-memory")


def pack(output, names, limit):
    if not names or not set(names).issubset(PACKAGES):
        raise ValueError("choose portable packages")
    files = {"TASK.txt": (ROOT/"RUN-ANY-TASK.md").read_bytes().split(b"## What this looks like")[0]}
    files["TASK.txt"] = b"\n".join(line for line in files["TASK.txt"].splitlines() if not line.startswith(b"[Worked tasks]"))
    for name in sorted(set(names)):
        prefix = ".agents/skills/" + name + "/"
        paths = subprocess.check_output(["git","ls-files","-z","--",prefix],cwd=ROOT).decode().split("\0")
        if prefix+"SKILL.md" not in paths:
            raise ValueError("missing package " + name)
        for rel in filter(None,paths):
            path = ROOT/rel
            if path.resolve() != path or not path.is_file():
                raise ValueError("expected regular file")
            files[rel] = path.read_bytes()
    files["SHA256.json"] = json.dumps({k:hashlib.sha256(v).hexdigest() for k,v in files.items()},
                                      indent=2,sort_keys=True).encode()
    size = sum(map(len,files.values()))
    if size > limit:
        raise ValueError(f"needs {size} uncompressed bytes")
    with zipfile.ZipFile(output,"x") as z:
        for name,data in sorted(files.items()):
            z.writestr(zipfile.ZipInfo(name),data,zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(output) as z:
        if any(z.read(k)!=v for k,v in files.items()):
            raise ValueError("archive verification failed")
    print(f"Verified {len(files)} entries, {size} expanded bytes, {output.stat().st_size} compressed bytes")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    p.add_argument("skills",nargs="+",choices=PACKAGES)
    p.add_argument("--max-bytes",type=int,default=2_000_000)
    a = p.parse_args()
    pack(a.output,a.skills,a.max_bytes)
