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

def load_ledger(raw):
    def unique_object(pairs):
        result={}
        for key,value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key]=value
        return result
    return json.loads(raw,object_pairs_hook=unique_object)

def score(data):
    if type(data) is not dict or type(data.get("cases")) is not list:
        raise ValueError("cases must be an array")
    rows={}
    seen_cases=set()
    case_ids={cid for cid,_ in KEY}
    for c in data["cases"]:
        if type(c) is not dict or type(c.get("id")) is not str or c["id"] not in case_ids or c["id"] in seen_cases or type(c.get("claims")) is not list:
            raise ValueError("duplicate, unknown or malformed case")
        seen_cases.add(c["id"])
        for row in c["claims"]:
            if type(row) is not dict or type(row.get("id")) is not str:
                raise ValueError("malformed claim")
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
            valid_refs=type(refs) is list and all(type(ref) is str for ref in refs)
            valid_groups=type(groups) is list and all(type(group) is str for group in groups)
            if not valid_refs or len(refs)!=len(set(refs)) or not set(required)<=set(refs)<=set(allowed):
                problem.append("locator")
            expected={GROUPS.get((k[0],ref)) for ref in refs} if valid_refs else None
            if not valid_groups or expected is None or None in expected or set(groups)!=expected or len(groups)!=len(set(groups)):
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
    # The task requires actual JSON arrays, not objects with equivalent keys.
    malformed_arrays=0
    for field,error in (("sources","locator"),("independent_groups","provenance")):
        for invalid in ({}, "", [None], {"R1:1":True}):
            bad=copy.deepcopy(gold)
            bad["cases"][0]["claims"][2][field]=invalid
            assert error in score(bad)["failures"].get("A:C3",[]),(field,invalid)
            malformed_arrays+=1
    for field,error in (("sources","locator"),("independent_groups","provenance")):
        bad=copy.deepcopy(gold)
        row=bad["cases"][0]["claims"][0]
        row[field]={key:True for key in row[field]}
        assert error in score(bad)["failures"].get("A:C1",[]),field
        malformed_arrays+=1
    malformed_cases=0
    for extra in ({"id":"A","claims":[]},{"id":"extra","claims":[]},{"id":"B","claims":{}}):
        bad=copy.deepcopy(gold)
        bad["cases"].append(extra)
        try: score(bad)
        except ValueError: malformed_cases+=1
        else: raise AssertionError("malformed case accepted")
    for raw in ('{"cases":[],'+json.dumps(gold)[1:],json.dumps(gold).replace('"status": "documented"','"status":"unsupported","status":"documented"',1)):
        try: load_ledger(raw)
        except ValueError: malformed_cases+=1
        else: raise AssertionError("duplicate JSON key accepted")
    return {"negative_controls_rejected":len(tests)+malformed_arrays+malformed_cases,"positive_control_passed":True}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--baseline",type=Path,nargs="*",default=[]); parser.add_argument("--kit",type=Path,nargs="*",default=[]); parser.add_argument("--require-kit-all",action="store_true"); args=parser.parse_args()
    report={"controls":self_test()}
    for label,paths in (("baseline",args.baseline),("kit",args.kit)):
        runs=[]
        for p in paths:
            try:
                entry=score(load_ledger(p.read_text(encoding="utf-8"))); entry["dossier_present"]=p.with_name("dossier.md").is_file() and p.with_name("dossier.md").stat().st_size>0
            except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
                entry={"passed_claims":0,"required_claims":len(KEY),"dossier_present":False,"error":str(e)}
            runs.append(entry)
        report[label]={"runs":runs,"passed_claims":sum(r["passed_claims"] for r in runs),"required_claims":sum(r["required_claims"] for r in runs),"complete_ledgers_and_dossiers":sum(r["passed_claims"]==len(KEY) and r["dossier_present"] for r in runs),"failures_by_gate":dict(Counter(e for r in runs for es in r.get("failures",{}).values() for e in es))}
    print(json.dumps(report,indent=2,sort_keys=True))
    return int(args.require_kit_all and (not args.kit or report["kit"]["complete_ledgers_and_dossiers"]!=len(args.kit)))
if __name__=="__main__": sys.exit(main())
