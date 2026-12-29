#!/usr/bin/env python3
"""Gate the ledger's claimed completion. Does not execute work or verify evidence bytes."""
import json, sys
from pathlib import Path

def assessment(d):
    used, budget = d["attempts_used"], d["attempt_budget"]
    if type(used) is not int or type(budget) is not int or used<0 or budget<1:
        raise ValueError("invalid attempts or budget")
    checks=d["checks"]
    if not isinstance(checks,list) or not checks:
        raise ValueError("empty checks")
    ids=set(); blocked=[]
    for c in checks:
        k=c["id"]
        if not isinstance(k,str) or not k.strip() or k in ids:
            raise ValueError("invalid or duplicate criterion ID")
        ids.add(k)
        if type(c["required"]) is not bool or c["status"] not in {"pass","fail","blocked","not-run"}:
            raise ValueError("invalid check status or required flag")
        evidence=c.get("evidence","")
        if c["required"] and (c["status"]!="pass" or not isinstance(evidence,str) or not evidence.strip()):
            blocked.append(k)
    if not any(c["required"] for c in checks):
        raise ValueError("no required check")
    return {"complete":not blocked and used<=budget,"open_checks":blocked,"budget_exhausted":used>=budget,
            "evidence_review":"Verify referenced artifacts independently; this is a ledger gate only."}

def unique_object(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError("duplicate JSON object key")
        record[key] = value
    return record

def main():
    try:
        result=assessment(json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique_object))
    except (ValueError, KeyError, TypeError, OSError, IndexError) as e:
        print(json.dumps({"complete":False,"error":str(e)}))
        return 2
    print(json.dumps(result))
    return int(not result["complete"])
if __name__=="__main__":
    sys.exit(main())
