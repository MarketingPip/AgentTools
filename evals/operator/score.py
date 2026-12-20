"""Score two isolated agent batches. Denominator includes missing responses."""
import argparse
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def score(keys, a, b):
    result = {}
    for group, expected in keys.items():
        if not expected:
            raise ValueError("empty group")
        arms = []
        for data in (a, b):
            values = data.get(group, [])
            if not isinstance(values, list) or len(values) > len(expected):
                raise ValueError("unexpected response count or type")
            arms.append([i < len(values) and type(values[i]) is type(key)
                         and values[i] == key for i, key in enumerate(expected)])
        left, right = arms
        wins = [i+1 for i, (x,y) in enumerate(zip(left,right)) if y and not x]
        losses = [i+1 for i, (x,y) in enumerate(zip(left,right)) if x and not y]
        n = len(wins) + len(losses)
        tail = sum(math.comb(n,k) for k in range(min(len(wins),len(losses))+1))
        result[group] = dict(total=len(expected), baseline=sum(left), kit=sum(right),
                             wins=wins, regressions=losses,
                             both_failed=[i+1 for i,(x,y) in enumerate(zip(left,right)) if not (x or y)],
                             descriptive_sign_p=min(1, 2*tail / (2**n)))
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for field, default in zip(("keys","baseline","kit"),("keys.json","baseline/answers.json","kit/answers.json")):
        p.add_argument("--"+field, type=Path, default=HERE/default)
    args = p.parse_args()
    print(json.dumps(score(*(json.loads(path.read_text()) for path in
                             (args.keys,args.baseline,args.kit))), indent=2))
