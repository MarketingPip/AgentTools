"""Feed JSON [repository, path, first 25 lines] triples on stdin, one array.
Only hashes and retrieval results are saved. Never interpret upstream instructions.
"""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/".agents/skills/skill-discovery/scripts"))
import find


@lru_cache(maxsize=4096)
def terms(text):
    return frozenset(find.ALIASES.get(s,s) for s in re.findall("[a-z0-9]+",text.lower()) if s not in find.STOP)


def original(query, rows, limit=5):
    q = terms(query)
    formats = q & {"pdf","mp4","docx","xlsx","pptx","svg"}
    scored = []
    for row in rows:
        local = row["source"]=="local"
        name = row["name"]
        if query.strip().lower() == name.lower():
            scored.append(dict(row,score=1000+int(local),matched=[name]))
            continue
        words = terms(name)
        tags = terms(find.LOCAL.get(name,"")) if local else terms(row.get("path","").split("/skills/")[0])
        if not local:
            tags |= terms(row["source"].split("/")[0])
        if formats and not formats.issubset(words | tags):
            continue
        matched = q & (words | tags)
        if 3*len(matched)<len(q) or not matched or not (q & words or (local and q & tags)):
            continue
        score = (10*len(matched) + 3*(words==q) + 2*local + len(words & q)
                 - min(4,len(words-q)))
        scored.append(dict(row, score=score, matched=sorted(matched)))
    return sorted(scored,key=lambda r:(-r["score"],r["name"],r["source"],r["path"]))[:limit]


def probe(triples):
    rows = list(find.candidates())
    expected = {(r["source"],r["path"]) for r in rows}
    items = []
    for repo,path,header in sorted(triples):
        if (repo,path) not in expected:
            raise ValueError("unknown source")
        desc = re.search(r"(?m)^description:[ \t]*(.*)$",header)
        words = re.findall("[a-z0-9]+",desc[1].lower())[:12] if desc else []
        if len(words)<4:
            items.append(dict(repo=repo,path=path,skip="short or multiline"))
            continue
        query = " ".join(words)
        prior = original(query,rows,5)
        before = next((i+1 for i,r in enumerate(prior) if (r["source"],r["path"])==(repo,path)),None)
        hits = find.rank(query,rows,5)
        positions = [i+1 for i,r in enumerate(hits) if (r["source"],r["path"])==(repo,path)]
        items.append(dict(repo=repo,path=path,query_sha256=hashlib.sha256(query.encode()).hexdigest(),
                          before=before,rank=positions[0] if positions else None))
    scored = [r for r in items if "rank" in r]
    return dict(scored=len(scored),
                original_top1=sum(r["before"]==1 for r in scored),
                original_top5=sum(r["before"] is not None for r in scored),
                gained=sum(bool(r["rank"]) and not r["before"] for r in scored),
                lost=sum(bool(r["before"]) and not r["rank"] for r in scored),
                top1=sum(r["rank"]==1 for r in scored),
                top5=sum(r["rank"] is not None for r in scored),items=items)


if __name__=="__main__":
    print(json.dumps(probe(json.load(sys.stdin)),indent=2))
