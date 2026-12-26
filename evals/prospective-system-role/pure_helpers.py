"""Frozen, statically extracted pure AgentTools helpers (MIT).
See README for exact provenance. No historical module imports or execution.
"""
# Copyright (c) 2026 MarketingPip; MIT (repository LICENSE).
import hashlib
import json
import math
import re

MAX_BYTES = 2 * 1024 * 1024
HEX = re.compile(r"[0-9a-f]{64}\Z")
ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}\Z")


# Exact pure functions from action_representation.py (see README).

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True,
                      allow_nan=False, separators=(",", ":")).encode("ascii")

def digest(raw):
    return hashlib.sha256(raw).hexdigest()


# Exact pure functions from cohort_receipt.py (see README).

def require(condition, message):
    if not condition:
        raise ValueError(message)

def exact(o, fields, message):
    require(type(o) is dict and set(o) == set(fields.split()), message)

def hash_ok(x):
    return type(x) is str and HEX.fullmatch(x) is not None

def id_ok(x):
    return type(x) is str and ID.fullmatch(x) is not None

def integer(x, low, high):
    return type(x) is int and low <= x <= high

def duplicate_free(pairs):
    out = {}
    for k, v in pairs:
        require(k not in out, "duplicate JSON key")
        out[k] = v
    return out

def refuse_number(_):
    raise ValueError("unsupported noninteger JSON number")

def parse(raw):
    require(type(raw) is bytes and 0 < len(raw) <= MAX_BYTES, "receipt byte cap")
    try:
        return json.loads(raw.decode("utf-8", "strict"),
                          object_pairs_hook=duplicate_free,
                          parse_constant=refuse_number, parse_float=refuse_number)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError("invalid receipt JSON") from exc

def parse_pinned(raw, pin):
    require(hash_ok(pin) and type(raw) is bytes and 0 < len(raw) <= MAX_BYTES,
            "independent pin or input byte cap")
    require(digest(raw) == pin, "independent raw digest mismatch")
    return parse(raw)


# Exact pure functions from hosted_smol_public_dev.py (see README).

def need(ok,code):
    if not ok:raise ValueError(code)

def route_score(content,arm):
    # A refusal/extra prose/case mismatch/unknown label is a semantic failure, never omitted.
    # Trim only the explicit ASCII transport whitespace, not all Unicode whitespace.
    if type(content) is not str:return {"trimmed":None,"selected_route":None,"format_valid":False,"success":False}
    trimmed=content.strip(" \t\r\n")
    selected=arm["label_to_route"].get(trimmed)
    return {"trimmed":trimmed,"selected_route":selected,"format_valid":selected is not None,"success":trimmed==arm["expected_label"] and selected is not None}

def binomial_tail(n,k,p):
    return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))

def conditional_exact_interval(wins,total):
    # Equal-tailed Clopper-Pearson 95% conditional on discordance, not a population uplift CI.
    if total==0:return None
    def lower(k):
        if k==0:return 0.0
        lo=0.0;hi=1.0
        for _ in range(80):
            mid=(lo+hi)/2
            if binomial_tail(total,k,mid)<0.025:lo=mid
            else:hi=mid
        return (lo+hi)/2
    return [lower(wins),1-lower(total-wins)]

def paired_counts(rows):
    n=len(rows);need(n>0 and all(type(r["baseline_success"]) is bool and type(r["constrained_success"]) is bool for r in rows),"PAIRED_SCORE_TYPES")
    both=sum(r["baseline_success"] and r["constrained_success"] for r in rows)
    neither=sum(not r["baseline_success"] and not r["constrained_success"] for r in rows)
    b=sum(r["baseline_success"] and not r["constrained_success"] for r in rows)
    c=sum(r["constrained_success"] and not r["baseline_success"] for r in rows)
    d=b+c
    numerator=min(2**d,2*sum(math.comb(d,k) for k in range(min(b,c)+1))) if d else 1
    denominator=2**d
    return {"pairs":n,"baseline_correct":both+b,"constrained_correct":both+c,"both_correct":both,"both_wrong":neither,
            "baseline_only":b,"constrained_only":c,"paired_accuracy_delta_fraction":{"numerator":c-b,"denominator":n},
            "exact_two_sided_mcnemar":{"numerator":numerator,"denominator":denominator,"p":numerator/denominator},
            "conditional_discordant_constrained_win_fraction":c/d if d else None,
            "conditional_discordant_constrained_win_exact_95_ci":conditional_exact_interval(c,d)}
