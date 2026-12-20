"""Fresh paired, non-agentic calls to an existing local chat server."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import re
import time
from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler, Request
from score import HERE, score


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def dataset(gsm, limit):
    queries = json.loads((HERE/"tasks.json").read_text())
    keys = json.loads((HERE/"keys.json").read_text())
    if gsm:
        queries["math"], keys["math"] = [], []
        with gsm.open() as stream:
            for i, line in enumerate(stream):
                if i >= limit:
                    break
                item = json.loads(line)
                question, sep, answer = item["answer"].rpartition("####")
                number = answer.strip().replace(",", "")
                if not sep or not re.fullmatch(r"-?\d+",number) or not isinstance(item["question"],str):
                    raise ValueError(f"Expected integer GSM8K record {i+1}")
                queries["math"].append(item["question"])
                keys["math"].append(int(number))
    if any(len(queries[k]) != len(keys[k]) or not keys[k] for k in keys):
        raise ValueError("mismatched or empty batch")
    return queries, keys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--model",required=True)
    p.add_argument("--port",type=int,default=8080)
    p.add_argument("--gsm",type=Path)
    p.add_argument("--limit",type=int,default=100)
    p.add_argument("--seed",type=int,default=42)
    args = p.parse_args()
    queries, keys = dataset(args.gsm,args.limit)
    policy = (HERE.parents[1]/".agents/skills/agent-operator/assets-policy.txt").read_text()
    rubric = (HERE/"trial").read_text().split(" For math")[0]
    prompts = {"routes":rubric+" Return one label only. ","math":"Return the final integer only. "}
    arms = {k:{g:[None]*len(v) for g,v in queries.items()} for k in ("baseline","kit")}
    jobs = [(g,i,arm) for g in keys for i in range(len(keys[g])) for arm in arms]
    random.Random(args.seed).shuffle(jobs)
    args.out.mkdir()
    opener = build_opener(ProxyHandler({}),NoRedirect())
    url = f"http://127.0.0.1:{args.port}/v1/chat/completions"
    failures = 0
    with (args.out/"events.jsonl").open("x") as log:
        for group,i,arm in jobs:
            text = (policy if arm=="kit" else "")+prompts[group]+queries[group][i]
            payload = dict(model=args.model, messages=[dict(role="user",content=text)],
                           temperature=0,max_tokens=32,stream=False)
            req = Request(url,json.dumps(payload).encode(),{"Content-Type":"application/json"})
            event = dict(group=group,index=i+1,arm=arm,model=args.model,seed=args.seed,
                         prompt_sha256=hashlib.sha256(text.encode()).hexdigest())
            start = time.monotonic()
            try:
                with opener.open(req,timeout=60) as r:
                    response = json.loads(r.read(1024*1024))
                if response.get("model") != args.model:
                    raise ValueError("model mismatch")
                raw = response["choices"][0]["message"]["content"].strip()
                if group=="math":
                    value = int(raw) if re.fullmatch(r"-?\d{1,64}",raw) else None
                else:
                    value = raw if re.fullmatch("[a-z]{1,16}",raw) else None
                arms[arm][group][i] = value
                event.update(answer=value,passed=value==keys[group][i])
                failures = 0
            except (OSError,ValueError,KeyError,TypeError,IndexError,AttributeError) as exc:
                event["error"] = type(exc).__name__
                failures += 1
            event["seconds"] = round(time.monotonic()-start,3)
            print(json.dumps(event),file=log,flush=True)
            if failures >= 3:
                raise SystemExit("Three consecutive endpoint errors. Incomplete run.")
    for name, data in dict(arms,keys=keys).items():
        (args.out/(name+".json")).write_text(json.dumps(data))
    print(json.dumps(score(keys,arms["baseline"],arms["kit"]),indent=2))


if __name__ == "__main__":
    main()
