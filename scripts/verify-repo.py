#!/usr/bin/env python3
"""Verify repository structure and locally committed synthetic evidence."""
import ast
import hashlib
import runpy
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parent.parent

def check(condition, message):
    if not condition:
        raise SystemExit(message)

for name in ["README.md", "AGENTS.md", "skills/README.md", "templates/task-handoff.md"]:
    check((ROOT/name).is_file(), f"Missing {name}")

docs=[p for p in ROOT.rglob("*.md") if ".git" not in p.relative_to(ROOT).parts
      and not any(x in p.relative_to(ROOT).parts for x in ("node_modules",".browsers","run-results"))]
for p in docs:
    # Backtick code examples can contain literal Markdown syntax.
    markup = re.sub(r"(?<!`)`([^`\n]+)`(?!`)", "", p.read_text(encoding="utf-8"))
    for raw in re.findall(r"\]\(([^ )]+)\)", markup):
        if "://" in raw or raw.startswith(("mailto:", "#")):
            continue
        target=unquote(raw.split("#",1)[0])
        dest=(p.parent/target).resolve()
        check(dest.is_relative_to(ROOT) and dest.exists(), f"{p.relative_to(ROOT)}: broken or out-of-repo link {raw}")

check_examples=runpy.run_path(str(ROOT/"scripts/example-link-policy.py"))["example_violations"]
violations=check_examples(ROOT/"examples")
check(not violations, "Examples must use repo fixtures, not conversation links: "
      + ", ".join(map(str, violations)))


catalog=(ROOT/"skills/README.md").read_text()
skills=sorted((ROOT/"skills").glob("*/SKILL.md"))
check(len(skills)>=1, "No skills")
for p in skills:
    body=p.read_text()
    parts=body.split("---",2)
    check(len(parts)==3 and not parts[0].strip(),f"Missing skill metadata: {p.parent.name}")
    check(f"name: {p.parent.name}\n" in parts[1] and re.search(r"(?m)^description: .+",parts[1]),
          f"Missing skill name or trigger: {p.parent.name}")
    check(f"({p.parent.name}/SKILL.md)" in catalog, f"Unlisted skill: {p.parent.name}")

project_skills=sorted((ROOT/".agents/skills").glob("*/SKILL.md"))
check(len(project_skills)>=1,"No project-discoverable skills")
index=(ROOT/".agents/README.md").read_text()
for p in project_skills:
    name=p.parent.name
    check(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name) and len(name)<=64,f"Invalid project skill name: {name}")
    chunks=p.read_text().split("---",2)
    check(len(chunks)==3 and not chunks[0].strip(),f"Missing project skill frontmatter: {name}")
    check(re.search(r"(?m)^name: "+name+r"$",chunks[1]) and re.search(r"(?m)^description: .+",chunks[1]),f"Invalid project metadata: {name}")
    check(f"(skills/{name}/SKILL.md)" in index,f"Unlisted project package: {name}")

project_names=[p.parent.name for p in project_skills]
reference_names=[p.parent.name for p in skills]
check(not (set(project_names) & set(reference_names)), "Package names overlap legacy references")
check(project_names==sorted(re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)",index)),
      "Canonical package index must list each package exactly once")
check(reference_names==sorted(re.findall(r"\]\(([a-z0-9-]+)/SKILL\.md\)",catalog)),
      "Legacy reference index must list each guide exactly once")
packable=runpy.run_path(str(ROOT/"scripts/pack-offline.py"))["PACKAGES"]
check(bool(packable) and len(set(packable))==len(packable) and set(packable)<=set(project_names),
      "Offline package list must contain only distinct canonical project packages")

kit=ROOT/"tools/device-qa-kit"
checksums=(kit/"SHA256SUMS").read_text().splitlines()
for line in checksums:
    expected, rel=line.split("  ",1)
    path=(kit/rel).resolve()
    check(path.is_relative_to(kit) and path.is_file(), f"Missing kit file: {rel}")
    check(hashlib.sha256(path.read_bytes()).hexdigest()==expected, f"Kit hash mismatch: {rel}")

report=json.loads((kit/"evidence/browser-report.json").read_text())
runs=report["runs"]
check({r["engine"] for r in runs}=={"chromium","firefox","webkit"},"Unexpected engine evidence")
check(all(r["status"]=="pass" and len(r["checks"])==2 for r in runs),"Invalid baseline evidence")
check(sum(len(c["checks"]) for r in runs for c in r["checks"])==42,"Unexpected baseline count")
for r in runs:
    for c in r["checks"]:
        p=kit/"browser/artifacts"/c["screenshot"]
        check(p.is_file() and p.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"),f"Invalid PNG: {p.name}")

for p in [*kit.glob("*.py"),*list((ROOT/".agents/skills").rglob("*.py")),Path(__file__)]:
    ast.parse(p.read_text(),filename=str(p))
for p in [*kit.glob("*.sh"),kit/"browser/run-local.sh"]:
    subprocess.run(["bash","-n",str(p)],check=True)

print(f"PASS: {len(skills)} reference entries, {len(project_skills)} project-discoverable skills, {len(docs)} Markdown files, {len(checksums)} kit checksums, 6 browser screenshots, and shell/Python syntax.")
print("This verifies the committed baseline; it does not rerun Android or browser engines.")
