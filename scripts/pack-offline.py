"""Build a selected portable skill ZIP from exact staged regular files only."""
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
    prefixes = [".agents/skills/" + name + "/" for name in sorted(set(names))]
    # Capture the index roster once. Only stage-0 regular files are eligible;
    # worktree bytes must match the selected staged objects exactly.
    records = subprocess.check_output(
        ["git", "ls-files", "--stage", "-z", "--", "RUN-ANY-TASK.md", *prefixes],
        cwd=ROOT).decode().split("\0")
    # An empty intent-to-add entry looks like a normal stage-0 empty blob.
    # Compare cached status/path records with ITA visible vs invisible;
    # unlike a worktree diff this also sees assume-unchanged/skip-worktree.
    # Use status as well as path: a deleted HEAD path re-added with ITA can
    # appear modified in one view and deleted in the other.
    def cached_records(visibility):
        parts = subprocess.check_output(
            ["git", "diff", "--cached", "--name-status", visibility, "--no-renames",
             "--no-ext-diff", "-z", "--", "RUN-ANY-TASK.md", *prefixes],
            cwd=ROOT).decode().split("\0")
        if parts[-1] != "" or len(parts) % 2 != 1:
            raise ValueError("invalid cached status records")
        return set(zip(parts[0:-1:2], parts[1:-1:2]))
    intents = cached_records("--ita-visible-in-index") ^ cached_records("--ita-invisible-in-index")
    if intents:
        raise ValueError("intent-to-add is not staged content: " + sorted(path for _, path in intents)[0])
    tracked = {}
    for record in filter(None, records):
        metadata, rel = record.split("\t", 1)
        mode, oid, stage = metadata.split()
        if stage != "0" or mode not in ("100644", "100755") or rel in tracked:
            raise ValueError("expected one regular staged file: " + rel)
        tracked[rel] = oid
    if "RUN-ANY-TASK.md" not in tracked:
        raise ValueError("missing tracked task prompt")
    for prefix in prefixes:
        if prefix + "SKILL.md" not in tracked:
            raise ValueError("missing package " + prefix.split("/")[-2])
    files = {}
    for rel, oid in tracked.items():
        path = ROOT / rel
        if path.resolve() != path or not path.is_file():
            raise ValueError("expected regular file: " + rel)
        data = path.read_bytes()
        actual = subprocess.check_output(
            ["git", "hash-object", "--no-filters", "--stdin"], input=data, cwd=ROOT
        ).decode().strip()
        if actual != oid:
            raise ValueError("unstaged file differs from index: " + rel)
        if rel == "RUN-ANY-TASK.md":
            prompt = data.split(b"## What this looks like")[0]
            files["TASK.txt"] = b"\n".join(line for line in prompt.splitlines() if not line.startswith(b"[Worked tasks]"))
        else:
            files[rel] = data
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
