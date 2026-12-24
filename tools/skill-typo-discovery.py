#!/usr/bin/env python3
"""Optional, offline named-skill typo suggestions for the existing finder.

This companion deliberately leaves the packaged finder and its CLI unchanged.
Suggestions are path/revision leads, not installation or capability proof.
"""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FINDER = ROOT / ".agents" / "skills" / "skill-discovery" / "scripts"
sys.path.insert(0, str(FINDER))
import find

MAX_ROWS = 10_000
MAX_QUERY = 64
# These explicit output constraints, and their synonyms, are never corrected.
FORMAT_WORDS = frozenset(
    "pdf mp4 docx xlsx pptx svg excel spreadsheet powerpoint slides word "
    "workbook deck".split()
)
WORD = r"[a-z]{5,20}"
NAME_RE = re.compile(rf"{WORD}(?:-{WORD}){{1,2}}")
QUERY_RE = re.compile(rf"{WORD}(?:[ -]+{WORD}){{1,2}}")
BASE_REVIEW = "Match by name only. Inspect scope, license, scripts and dependencies. No installation."
TYPO_REVIEW = (
    "One possible named-skill typo suggestion only. Inspect scope, license, "
    "scripts and dependencies; no installation or capability proof."
)


def tokens(query):
    """Strict ordered words; no format aliases, punctuation or non-ASCII."""
    if type(query) is not str or not query.isascii() or len(query) > MAX_QUERY:
        return None
    q = query.lower().strip(" ")
    if QUERY_RE.fullmatch(q) is None:
        return None
    words = tuple(re.split(r"[ -]+", q))
    if any(w in FORMAT_WORDS or w in find.STOP for w in words):
        return None
    return words


def name_tokens(name):
    if type(name) is not str or len(name) > MAX_QUERY or NAME_RE.fullmatch(name) is None:
        return None
    words = tuple(name.split("-"))
    if any(w in FORMAT_WORDS or w in find.STOP for w in words):
        return None
    return words


def bigrams(word):
    padded = "^" + word + "$"
    return frozenset(padded[i:i+2] for i in range(len(padded)-1))


def osa_at_most_one(a, b):
    """Return 0/1 for OSA distance <=1, otherwise None.

    Exactly the zero/single insertion, deletion, substitution or adjacent
    transposition cases; no two-edit path or arbitrary fuzzy score.
    """
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 1:
        return None
    if len(a) == len(b):
        diff = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
        if len(diff) == 1:
            return 1
        if len(diff) == 2:
            i, j = diff
            if j == i + 1 and a[i] == b[j] and a[j] == b[i]:
                return 1
        return None
    short, long = (a, b) if len(a) < len(b) else (b, a)
    i = 0
    while i < len(short) and short[i] == long[i]:
        i += 1
    return 1 if short[i:] == long[i+1:] else None


def pinned_row(row):
    """Unpinned local matches are ambiguity evidence, never returned leads."""
    source, path, pin = row.get("source"), row.get("path"), row.get("pin")
    if (
        type(source) is not str or source.count("/") != 1 or not find.valid_path(source)
        or type(path) is not str or not find.valid_path(path)
        or not path.endswith("/SKILL.md")
        or path.split("/")[-2] != row.get("name")
        or type(pin) is not str or re.fullmatch(r"[0-9a-f]{40}", pin) is None
    ):
        return False
    return row.get("url") == f"https://github.com/{source}/blob/{pin}/{path}"


class NamedTypos:
    """Build a small positional character index over the existing names only."""

    def __init__(self, rows):
        self.rows = rows
        self.words = {}
        self.index = {}
        self.available = len(rows) <= MAX_ROWS
        if not self.available:
            return
        for i, row in enumerate(rows):
            if type(row) is not dict:
                self.available = False
                return
            parts = name_tokens(row.get("name"))
            if parts is None:
                continue
            self.words[i] = parts
            for pos, word in enumerate(parts):
                for gram in bigrams(word):
                    self.index.setdefault((len(parts), pos, gram), set()).add(i)

    def suggest(self, query):
        q = tokens(query)
        if q is None or not self.available:
            return []
        shortlist = None
        for pos, word in enumerate(q):
            nearby = set()
            for gram in bigrams(word):
                nearby.update(self.index.get((len(q), pos, gram), ()))
            shortlist = nearby if shortlist is None else shortlist & nearby
            if not shortlist:
                return []
        matches = []
        for i in sorted(shortlist):
            distances = tuple(osa_at_most_one(a, b) for a, b in zip(q, self.words[i]))
            if None not in distances and any(distances):
                matches.append((i, distances))
                # A local/unpinned match or duplicate still counts as ambiguity.
                if len(matches) > 1:
                    return []
        if len(matches) != 1:
            return []
        i, distances = matches[0]
        row = self.rows[i]
        if not pinned_row(row):
            return []
        # Explicitly project only safe finder row fields: no arbitrary payload.
        result = {k: row[k] for k in ("name", "source", "path", "url", "pin")}
        result.update(
            match_mode="named-typo-suggestion",
            query_tokens=list(q),
            corrected_tokens=list(self.words[i]),
            edit_distances=list(distances),
        )
        return [result]


class Search:
    """Lexical baseline first; optional character fallback only on zero hits."""

    def __init__(self, rows):
        self.rows = list(rows)
        self.baseline = find.Search(self.rows)
        self._typos = None

    def rank(self, query, limit=5, *, enabled=False):
        baseline = self.baseline.rank(query, limit)
        if baseline or enabled is not True or type(limit) is not int or not 1 <= limit <= 20:
            return baseline
        if self._typos is None:
            self._typos = NamedTypos(self.rows)
        return self._typos.suggest(query)


def response(results):
    typo = bool(results and results[0].get("match_mode") == "named-typo-suggestion")
    return dict(candidates=results, live={}, errors={}, review=TYPO_REVIEW if typo else BASE_REVIEW)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("query")
    p.add_argument("--limit", type=int, choices=range(1, 21), default=5)
    p.add_argument("--typo-suggestions", action="store_true", help="try a unique pinned named-skill suggestion on zero lexical hits")
    args = p.parse_args()
    rows = list(find.candidates())
    results = Search(rows).rank(args.query, args.limit, enabled=args.typo_suggestions)
    print(json.dumps(response(results), indent=2))
    return int(not results)


if __name__ == "__main__":
    sys.exit(main())
