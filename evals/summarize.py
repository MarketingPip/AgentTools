#!/usr/bin/env python3
"""Summarize independently recorded rubric decisions; not an LLM judge."""
import json
from pathlib import Path
p=Path(__file__).resolve().with_name("paired-pilot.json")
cases=json.loads(p.read_text())["cases"]
assert cases and len({c["id"] for c in cases})==len(cases)
for c in cases:
    assert c["task"] and c["rubric"]
    assert all(type(c[k]["pass"]) is bool for k in ("control","kit"))
counts={k:sum(c[k]["pass"] for c in cases) for k in ("control","kit")}
print(json.dumps({"pairs":len(cases),"passes":counts,"paired_net_gain":counts["kit"]-counts["control"],"grading":"recorded criterion labels from the coordinating agent"},indent=2))
