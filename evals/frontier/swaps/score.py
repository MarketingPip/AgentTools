"""Follow each final owner backwards to independently recover the initial item."""
from pathlib import Path
import json

here = Path(__file__).resolve().parent
owners = "ABCDEFG"


def answer(line):
    steps = line.split()
    result = []
    for owner in owners:
        for a,b in reversed(steps):
            owner = b if owner == a else a if owner == b else owner
        result.append(str(owners.index(owner)+1))
    return "".join(result)


if __name__=="__main__":
    expected = [answer(row) for row in (here/"task.txt").read_text().splitlines()[1:]]
    for arm in ("base","guide"):
        guesses=json.loads((here/(arm+".json")).read_text())
        if len(guesses)!=len(expected):
            raise ValueError("unexpected batch length")
        print(arm,sum(a==b for a,b in zip(expected,guesses)),len(expected))
