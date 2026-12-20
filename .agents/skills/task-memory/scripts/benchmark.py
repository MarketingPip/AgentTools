"""Compare top-one retrieval on a small authored diagnostic set."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from memory import execute, words


def benchmark():
    packet = json.loads((Path(__file__).parents[1] / "assets/cases.json").read_text())
    details = []
    with TemporaryDirectory() as tmp:
        db = Path(tmp)
        for i, (key, fact) in enumerate(packet["facts"].items()):
            execute(db, "demo", "add", key, fact, f"cases.json#{key}", now=i)
        for domain, query, goal in packet["cases"]:
            rows = execute(db, "demo", "find", query, now=100, k=10)
            naive = sorted(rows, key=lambda r: (-len(words(query) & words(r["fact"])),
                                                -r["updated"], r["id"]))
            details.append(dict(domain=domain, query=query, expected=goal,
                                overlap=naive[0]["id"] if naive else None,
                                weighted=rows[0]["id"] if rows else None,
                                newest=list(packet["facts"])[-1]))
    hits = {m: sum(r[m] == r["expected"] for r in details)
            for m in ("newest", "overlap", "weighted")}
    return {"n": len(details), "top1_hits": hits, "cases": details}


if __name__ == "__main__":
    print(json.dumps(benchmark(), indent=2))
