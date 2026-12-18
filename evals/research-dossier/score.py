#!/usr/bin/env python3
"""Grade actual offline research ledgers with a fixed, fixture-specific key."""
import argparse, copy, json, sys
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parent
KEY={
 ("A","C1"):("documented","2025-04-12",None,["R1:1"],["R1:1"]),
 ("A","C2"):("attributed",None,"Jordan Vale",["R2:1"],["R2:1","R2:2","R3:1"]),
 ("A","C3"):("not_established",None,None,[],[]),
 ("B","C1"):("documented",None,None,["R1:1"],["R1:1"]),
 ("B","C2"):("not_established",None,None,["R2:1"],["R1:1","R2:1"]),
 ("B","C3"):("documented","2025-06-17",None,["R3:1"],["R3:1"]),
}
GROUPS={(c["id"],f'{r["id"]}:{i}'):r["group"] for c in json.loads((ROOT/"packet.json").read_text())["cases"] for r in c["records"] for i in r["lines"]}

def score(data):
    rows={}
    for c in data["cases"]:
        for row in c["claims"]:
            k=(c["id"],row["id"])
            if k in rows or k not in KEY:
                raise ValueError(f"duplicate or unknown claim {k}")
            rows[k]=row
    errors={}
    for k,(status,date,source,required,allowed) in KEY.items():
        row=rows.get(k)
        problem=[]
        if not row:
            problem.append("missing")
        else:
            if row["status"]!=status: problem.append("status")
            if row["event_date"]!=date: problem.append("chronology")
            if row["attributed_to"]!=source: problem.append("attribution")
            refs=row["sources"]; groups=row["independent_groups"]
            if len(refs)!=len(set(refs)) or not set(required)<=set(refs)<=set(allowed):
                problem.append("locator")
            expected={GROUPS.get((k[0],ref)) for ref in refs}
            if None in expected or set(groups)!=expected or len(groups)!=len(set(groups)):
                problem.append("provenance")
        if problem: errors[":".join(k)]=problem
    return {"passed_claims":len(KEY)-len(errors),"required_claims":len(KEY),"failures":errors}

def self_test():
    cases={"A":[],"B":[]}
    for (cid,i),(status,date,source,req,_) in KEY.items():
        cases[cid].append(dict(id=i,status=status,event_date=date,attributed_to=source,sources=req,independent_groups=sorted({GROUPS[(cid,r)] for r in req})))
    gold={"cases":[dict(id=k,claims=v) for k,v in cases.items()]}
    assert score(gold)["passed_claims"]==6
    tests=[("promoted allegation",0,1,{"status":"documented"},"status"),("mirror double count",0,1,{"sources":["R2:1","R3:1"],"independent_groups":["interview-a","interview-a"]},"provenance"),("agenda mistaken for attendance",1,1,{"status":"documented"},"status"),("proposed date substituted",1,0,{"event_date":"2025-06-09"},"chronology"),("related but unsupported citation",0,2,{"sources":["R1:1"],"independent_groups":["register-a"]},"locator"),("fabricated page",1,2,{"sources":["R3:99"]},"locator")]
    for name,c,i,patch,error in tests:
        bad=copy.deepcopy(gold); bad["cases"][c]["claims"][i].update(patch)
        finding=score(bad)["failures"]
        k=bad["cases"][c]["id"]+":"+bad["cases"][c]["claims"][i]["id"]
        assert error in finding.get(k,[]),name
    return {"negative_controls_rejected":len(tests),"positive_control_passed":True}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--baseline",type=Path,nargs="*",default=[]); parser.add_argument("--kit",type=Path,nargs="*",default=[]); parser.add_argument("--require-kit-all",action="store_true"); args=parser.parse_args()
    report={"controls":self_test()}
    for label,paths in (("baseline",args.baseline),("kit",args.kit)):
        runs=[]
        for p in paths:
            try:
                entry=score(json.loads(p.read_text(encoding="utf-8"))); entry["dossier_present"]=p.with_name("dossier.md").is_file() and p.with_name("dossier.md").stat().st_size>0
            except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
                entry={"passed_claims":0,"required_claims":len(KEY),"dossier_present":False,"error":str(e)}
            runs.append(entry)
        report[label]={"runs":runs,"passed_claims":sum(r["passed_claims"] for r in runs),"required_claims":sum(r["required_claims"] for r in runs),"complete_ledgers_and_dossiers":sum(r["passed_claims"]==len(KEY) and r["dossier_present"] for r in runs),"failures_by_gate":dict(Counter(e for r in runs for es in r.get("failures",{}).values() for e in es))}
    print(json.dumps(report,indent=2,sort_keys=True))
    return int(args.require_kit_all and (not args.kit or report["kit"]["complete_ledgers_and_dossiers"]!=len(args.kit)))
if __name__=="__main__": sys.exit(main())
