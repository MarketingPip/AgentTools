"""Run reviewed local examples only. No prompt becomes a shell command."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
SKILLS = ROOT / ".agents/skills"
JOBS = {
    "chart": ("web-table-chart", "Saved HTML and an explicit table recipe need only the standard library.", 1),
    "brief": ("document-export", "The requested A4 file needs a renderer and a read-back check.", 4),
    "video": ("dossier-video", "A reviewed packet can be narrated locally without another search.", 64),
    "bowling": ("game-studio-qa", "Run deterministic scoring first. Browser play needs a separate check.", 1),
}


def digest(path):
    # Only review regular files at their exact local paths. A symlink is not
    # evidence that the checkout (or newly created output) owns these bytes.
    if path.resolve(strict=True) != path or not path.is_file():
        raise OSError("expected a regular local file")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(job, out, budget=None):
    skill, reason, minimum = JOBS[job]
    folder = SKILLS / skill
    out = out.resolve()
    out.mkdir(exist_ok=False)
    with (out / "events.jsonl").open("x", encoding="utf8") as stream:
        def record(event, **fields):
            row = json.dumps(dict(event=event, job=job, **fields), sort_keys=True)
            print(row, file=stream, flush=True)
            print(row, flush=True)

        def stop(status, why):
            record(status, reason=why)
            return 2 if status == "blocked" else 1

        guide = folder / "SKILL.md"
        try:
            guide_hash = digest(guide)
        except (OSError, RuntimeError):
            return stop("blocked", "Missing or unavailable skill package")
        record("selected", skill=skill, reason=reason, guide_sha256=guide_hash)
        try:
            free = shutil.disk_usage(out).free // 2**20
        except OSError:
            return stop("blocked", "Scratch budget unavailable")
        available = free if budget is None else min(free, budget)
        record("preflight", available_mib=available, minimum_mib=minimum)
        if available < minimum:
            return stop("blocked", "Insufficient scratch budget. Keep the editable input.")
        commands = {
            "chart": (["python", "-I", "-S", "scripts/chart.py", "@out/chart"],
                      ["chart/series.csv","chart/chart.svg","chart/receipt.json"]),
            "brief": (["python","-B","scripts/export.py","assets/brief.md","@out/brief.pdf"],["brief.pdf"]),
            "video": (["python","-B","scripts/render.py","assets/web.json","@out/video"],
                      ["video/preview.mp4","video/dossier.json"]),
            "bowling": (["node","examples/bowling/test.mjs"],[]),
        }
        cmd, outputs = commands[job]
        cwd = ROOT if job == "bowling" else folder
        if cmd[0] == "node" and not shutil.which("node"):
            return stop("blocked", "Node unavailable. Review the supplied Gherkin cases.")
        entry = next(a for a in cmd if a.endswith((".py", ".mjs")))
        try:
            entry_hash = digest(cwd / entry)
        except (OSError, RuntimeError):
            return stop("blocked", "Missing or unavailable reviewed entry")
        record("start", argv=cmd, cwd=str(cwd.relative_to(ROOT)), entry_sha256=entry_hash)
        argv = [sys.executable if a == "python" else a.replace("@out",str(out)) for a in cmd]
        start = time.monotonic()
        try:
            run = subprocess.run(argv, cwd=cwd, timeout=120, capture_output=True)
        except (subprocess.TimeoutExpired, OSError) as exc:
            return stop("failed", type(exc).__name__)
        record("exit", code=run.returncode, elapsed_ms=round(1000*(time.monotonic()-start)),
               stdout_sha256=hashlib.sha256(run.stdout).hexdigest())
        if run.returncode:
            sys.stderr.buffer.write(run.stderr[-2000:])
            return stop("failed", "Inspect local stderr. Retry only after correcting the cause.")
        for rel in outputs:
            p = out / rel
            try:
                actual_hash = digest(p)
                size = p.stat().st_size
                if not size:
                    return stop("failed", "Missing or empty " + rel)
                if job == "chart" and actual_hash != digest(folder / "example" / p.name):
                    return stop("failed", "Chart replay diverged from fixture")
            except (OSError, RuntimeError):
                return stop("failed", "Cannot verify local artifact " + rel)
            record("artifact", path=rel, sha256=actual_hash, bytes=size)
        record("passed", scope={"chart":"fixture match","brief":"PDF exporter checks",
                                "video":"stream decode","bowling":"rules only"}[job])
        return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("job", choices=JOBS)
    ap.add_argument("out", type=Path)
    ap.add_argument("--budget-mib", type=int, help="Planning ceiling, not OS quota enforcement")
    args = ap.parse_args()
    sys.exit(replay(args.job, args.out, args.budget_mib))
