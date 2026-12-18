#!/usr/bin/env python3
"""Measure frozen-model routing only. No model-suggested action is executed."""
import argparse, hashlib, json, random, re, time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, ProxyHandler

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
KIT_PATHS=["RUN-ANY-TASK.md","workflows/capability-routing.md",".agents/skills/production-studio/SKILL.md"]
POLICY=("Answer without tools if direct. Use local parser on saved data, official API for structured public data, "
        "browser only for necessary live interaction. If a required capability really is unavailable, stop that step. "
        "Route a playable game to game checks, approved stills to animation, PDF export to a PDF tool, and a disputed claim to source research.")
BASE=("Route the request. Pick exactly one letter and output only that letter. "
      "A direct answer; L local extraction; P official API; B browser interaction; X missing required capability; "
      "M still animation; D PDF export; G game test; R evidence research.\nRequest: ")
def main():
    p=argparse.ArgumentParser();p.add_argument("--base",required=True);p.add_argument("--model",required=True)
    p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    u=urlsplit(a.base);assert u.scheme=="http" and u.hostname in {"127.0.0.1","::1","localhost"} and not u.username and not u.password and not u.query and not u.fragment,"loopback only"
    import os
    key=os.environ.get("ROUTE_API_KEY","")
    opener=build_opener(ProxyHandler({}))
    trials=[(arm,case) for case in json.loads((HERE/"cases.json").read_text()) for arm in ("baseline","kit")]
    random.Random(42).shuffle(trials)
    sources=[{"path":s,"sha256":hashlib.sha256((ROOT/s).read_bytes()).hexdigest()} for s in KIT_PATHS]
    with a.out.open("x",encoding="utf-8") as file:
        for arm,(id,task,expected) in trials:
            text=(POLICY+"\n" if arm=="kit" else "")+BASE+task
            req=Request(a.base.rstrip("/")+"/chat/completions",data=json.dumps({"model":a.model,"temperature":0,"max_tokens":12,"messages":[{"role":"user","content":text}]}).encode(),headers={"Content-Type":"application/json",**({"Authorization":"Bearer "+key} if key else {})})
            start=time.monotonic()
            try:
                with opener.open(req,timeout=75) as res: raw=json.load(res)["choices"][0]["message"]["content"].strip()
                chosen=raw if re.fullmatch("[ALPBXMDGR]",raw) else None
                event={"raw":raw,"chosen":chosen,"passed":chosen==expected}
            except Exception as e: event={"error":type(e).__name__,"chosen":None,"passed":False}
            event.update(case=id,condition=arm,expected=expected,seconds=round(time.monotonic()-start,3),model=a.model,policy_version=hashlib.sha256(POLICY.encode()).hexdigest() if arm=="kit" else None,policy_source_files=sources if arm=="kit" else [],external_tools_executed=[])
            file.write(json.dumps(event)+"\n");file.flush()
            print(arm,id,event.get("chosen"),event["passed"],flush=True)
if __name__=="__main__":main()
