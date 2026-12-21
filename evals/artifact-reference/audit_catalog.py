"""Metadata-only census; no network, media, source execution, or benchmark claims."""
import argparse
import collections
import hashlib
import json
from pathlib import Path

CASE_SHA = "3b7373c2f12bfe245488fa240c1f5642d4eae5bbf8d23d493b91dbfd3e28e923"
RES_SHA = "59257e885b690a20ac4ba1b72da81db2025001d12bea8a994935c11ea10eac45"
CATEGORIES = set("av compare 3d games ui agents visuals official engineering dataviz education more".split())
SHARES = set("recipe code demo prompt notes".split())

def distinct(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate key")
        out[k] = v
    return out

def load_jsonl(path, expected, limit):
    with Path(path).open("rb") as f:
        raw = f.read(limit + 1)
    if len(raw) > limit or hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("size or digest mismatch")
    return [json.loads(line, object_pairs_hook=distinct) for line in raw.decode("utf-8").splitlines() if line.strip()]

def census(cases, resources):
    ids, posts, authors = set(), set(), set()
    cats, shares = collections.Counter(), collections.Counter()
    candidates = []
    starter = early = 0
    for r in cases:
        key, post, author = r["id"], r["post"], r["author"]["handle"].casefold()
        if not all(type(x) is str and x for x in (key, post, author)) or key in ids or post in posts:
            raise ValueError("missing or duplicate identity")
        if r["category"] not in CATEGORIES or type(r["shares"]) is not list or any(x not in SHARES for x in r["shares"]) or len(set(r["shares"])) != len(r["shares"]):
            raise ValueError("invalid category or shares")
        if type(r["earlyAccess"]) is not bool:
            raise ValueError("invalid early-access flag")
        ids.add(key); posts.add(post); authors.add(author)
        cats[r["category"]] += 1; shares.update(r["shares"])
        starter += bool(set(r["shares"]) & {"code", "demo", "prompt", "recipe"})
        early += r["earlyAccess"]
        if "code" in r["shares"] and r.get("prompt"):
            candidates.append(key)
    if len({x["id"] for x in resources}) != len(resources):
        raise ValueError("duplicate resource")
    return {"cases":len(cases), "unique_posts":len(posts), "authors_casefolded":len(authors), "early_access":early,
        "category_counts":dict(sorted(cats.items())), "share_counts_overlap":dict(sorted(shares.items())),
        "any_starter":starter,"code_and_nonempty_prompt_candidates_not_admitted":sorted(candidates),
        "resources":len(resources),"benchmark_admitted":0,"model_runs":0}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("resources")
    args = ap.parse_args()
    print(json.dumps(census(load_jsonl(args.cases, CASE_SHA, 8_000_000),load_jsonl(args.resources, RES_SHA, 100_000)),indent=2,sort_keys=True))
if __name__ == "__main__":
    main()
