"""Compare feasible plans under uncertainty or update a binary hypothesis."""
import argparse
import json
import math
from pathlib import Path


def number(value):
    if type(value) not in (int,float) or not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("probabilities and normalized utilities must be in [0,1]")
    return value


def unique_object(pairs):
    """Reject ambiguous input instead of silently overriding a decision fact."""
    result = {}
    for key, value in pairs:
        if key in result:
            # Do not echo arbitrary caller-provided option or constraint names.
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def assess(task):
    if task["mode"] == "bayes":
        prior, positive, false_positive = (number(task[k]) for k in ("prior","p_e_if_h","p_e_if_not_h"))
        joint = prior * positive
        evidence = joint + (1-prior)*false_positive
        if not evidence:
            raise ValueError("observation impossible under both hypotheses")
        return {"p_e":evidence,"posterior":joint/evidence,"prior":prior}
    if task["mode"] != "regret":
        raise ValueError("unknown method")
    scenarios = task["scenarios"]
    checks = task["required"]
    for labels in (scenarios,checks):
        if (not isinstance(labels,list) or not labels or
            not all(isinstance(x,str) and x.strip() for x in labels) or len(set(labels))!=len(labels)):
            raise ValueError("need distinct scenario and constraint names")
    eligible, blocked = {}, {}
    for name, option in task["options"].items():
        if not name.strip() or not isinstance(option["checks"],dict):
            raise ValueError("invalid option")
        failed = [key for key in checks if option["checks"].get(key) is not True]
        if failed:
            blocked[name] = failed
            continue
        if set(option["utility"]) != set(scenarios):
            raise ValueError("missing or extra scenario")
        eligible[name] = {s:number(option["utility"][s]) for s in scenarios}
    if not eligible:
        return {"status":"blocked","blocked":blocked,"choices":[]}
    best = {s:max(row[s] for row in eligible.values()) for s in scenarios}
    regret = {k:max(best[s]-v[s] for s in scenarios) for k,v in eligible.items()}
    lowest = min(regret.values())
    return {"status":"compared","blocked":blocked,"best_by_scenario":best,
            "max_regret":regret,"choices":sorted(k for k,v in regret.items() if math.isclose(v,lowest,abs_tol=1e-12))}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("case",type=Path)
    args = p.parse_args()
    try:
        result = assess(json.loads(args.case.read_text(encoding="utf8"), object_pairs_hook=unique_object))
    except (ValueError,KeyError,TypeError,AttributeError,OSError,OverflowError) as exc:
        p.error(str(exc))
    print(json.dumps(result,indent=2))
    raise SystemExit(int(result.get("status")=="blocked"))
