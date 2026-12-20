"""Offline verification or matched inference on named, approved loopback models."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import time
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler
from solvers import SUPPORTED, solve

HERE = Path(__file__).resolve().parent
MANIFEST = json.loads((HERE/"manifest.json").read_text())
GUIDE = (HERE/"guide.txt").read_text()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load(root):
    cases = {}
    for filename, digest in MANIFEST["files"].items():
        path = root/filename
        if path.stat().st_size > 500000:
            raise ValueError(filename)
        raw = path.read_bytes()
        if sha(raw)!=digest:
            raise ValueError("digest mismatch: "+filename)
        rows = json.loads(raw)["examples"]
        if len(rows)!=250:
            raise ValueError(filename)
        for i,row in enumerate(rows):
            cases[(path.stem,i)] = row["input"],row["target"]
    return cases


def offline(cases):
    report = {}
    for (family,i),(question,key) in cases.items():
        counts = report.setdefault(family,Counter())
        counts["validated"] += 1
        if family not in SUPPORTED:
            counts["no_solver"] += 1
            continue
        try:
            guess = solve(family,question)
            counts["correct" if guess==key else "wrong"] += 1
        except (ValueError,IndexError,KeyError,SyntaxError):
            counts["unsupported_input"] += 1
    return report


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None


def complete(port, model, prompt):
    payload = dict(model=model,temperature=0,max_tokens=256,stream=False,
                   messages=[dict(role="user",content=prompt)])
    req = Request(f"http://127.0.0.1:{port}/v1/chat/completions",
                  json.dumps(payload).encode(),{"Content-Type":"application/json"})
    with build_opener(ProxyHandler({}),NoRedirect()).open(req,timeout=60) as r:
        data = json.loads(r.read(1_000_000))
    if data["model"]!=model:
        raise ValueError("model mismatch")
    return data["choices"][0]["message"]["content"].strip()


def trial(cases, models, limit, seed, out, port, cap):
    rng = random.Random(seed)
    chosen = []
    for family in sorted({k[0] for k in cases}):
        keys = [k for k in cases if k[0]==family]
        chosen.extend(rng.sample(keys,min(limit,len(keys))))
    jobs = [(m,k,arm) for m in models for k in chosen for arm in ("base","guide")]
    if not jobs or len(jobs)>cap or len(set(models))!=len(models):
        raise ValueError(f"need distinct models and sufficient call budget for {len(jobs)} requests")
    rng.shuffle(jobs)
    errors = 0
    with out.open("x",encoding="utf8") as stream:
        for model,key,arm in jobs:
            question,target = cases[key]
            prompt = ((GUIDE if arm=="guide" else "")+
                      "Return only the exact answer. For multiple choice return (A) or the appropriate letter in parentheses.\n"+question)
            event = dict(model=model,case=key,arm=arm,seed=seed,request_sha256=sha(prompt.encode()))
            start = time.monotonic()
            try:
                answer = complete(port,model,prompt)
                event.update(correct=answer==target,answer_sha256=sha(answer.encode()))
                errors = 0
            except (OSError,ValueError,KeyError,TypeError,IndexError,AttributeError) as e:
                event.update(error=type(e).__name__)
                errors += 1
            event["ms"] = round((time.monotonic()-start)*1000)
            print(json.dumps(event),file=stream,flush=True)
            if errors>=3:
                raise RuntimeError("incomplete run: endpoint failures")
    return summarize(out,len(jobs))


def summarize(out,count):
    pairs = {}
    for line in out.read_text().splitlines():
        e = json.loads(line)
        pair = pairs.setdefault((e["model"],tuple(e["case"])),{})
        if e["arm"] in pair:
            raise ValueError("duplicate event")
        pair[e["arm"]] = e.get("correct")
    if len(pairs)*2!=count or any(set(x)!={"base","guide"} for x in pairs.values()):
        raise ValueError("incomplete pairs")
    report = {}
    for (model,_),pair in pairs.items():
        a,b = pair["base"],pair["guide"]
        category = ("error_pair" if None in (a,b) else "both_pass" if a and b else
                    "regression" if a else "gain" if b else "both_fail")
        report.setdefault(model,Counter())[category]+=1
    return report


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path)
    p.add_argument("--model",action="append")
    p.add_argument("--port",type=int,default=8080)
    p.add_argument("--per-family",type=int,default=1)
    p.add_argument("--max-calls",type=int,default=48)
    p.add_argument("--seed",type=int,default=517)
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    data=load(a.root)
    if a.model and not a.out:
        p.error("choose a fresh --out path")
    result=trial(data,a.model,a.per_family,a.seed,a.out,a.port,a.max_calls) if a.model else offline(data)
    print(json.dumps(result,indent=2))
