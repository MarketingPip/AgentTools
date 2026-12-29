"""Optional local index of short, sourced project facts. Python 3.9+."""
import argparse
from collections import Counter
from contextlib import closing
import json
import math
import os
from pathlib import Path
import re
import sqlite3
import stat
import time


def words(text):
    return set(re.findall(r"\w+", text.casefold())) - set(
        "the is of for do how a can which to in where and on should i what".split())


def rank(rows, query, k=3):
    terms = words(query)
    docs = [(r, words(r["fact"])) for r in rows]
    counts = Counter(w for _, tokens in docs for w in tokens)
    hits = []
    for row, tokens in docs:
        common = sorted(tokens & terms)
        if common:
            score = sum(1 + math.log((len(docs)+1)/(counts[t]+1)) for t in common)
            hits.append(dict(row, matched=common, score=round(score, 5)))
    return sorted(hits, key=lambda r: (-r["score"], -r["updated"], r["id"]))[:k]


def valid(value, limit):
    if not isinstance(value, str) or not value.strip() or not value.isprintable() or len(value) > limit:
        raise ValueError(f"expected 1 to {limit} printable characters")
    return value


def private_entry(path, *, directory=False, optional=False):
    """Preflight a trusted local storage entry; never chmod existing data."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        if optional:
            return False
        raise
    if directory:
        if not stat.S_ISDIR(info.st_mode):
            raise ValueError("use a private, non-symlink directory")
    elif not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError("use a regular, singly linked non-symlink database and sidecars")
    if os.name == "posix" and (info.st_uid != os.getuid() or info.st_mode & 0o077):
        raise ValueError("memory storage must be owner-only on POSIX")
    return True


def execute(root, project, action, key="", fact="", source="", days=7, k=3, now=None):
    if not re.fullmatch("[a-z][a-z0-9-]{0,47}", project):
        raise ValueError("invalid project")
    if action not in {"add", "correct", "forget", "find", "prune"}:
        raise ValueError("unknown action")
    if action != "prune":
        valid(key, 256 if action == "find" else 64)
    if action in ("add", "correct"):
        valid(fact, 512)
        valid(source, 256)
    if not (1 <= days <= 365 and 1 <= k <= 10):
        raise ValueError("days 1..365 and k 1..10 required")
    now = int(time.time()) if now is None else now
    if not private_entry(root, directory=True, optional=action == "add"):
        root.mkdir(mode=0o700, exist_ok=True)
        private_entry(root, directory=True)
    path = root / ("memory-" + project + ".sqlite")
    # SQLite may open its journal/WAL/shared-memory sidecars implicitly.
    # Refuse unsafe existing entries before creating or opening the database.
    for suffix in ("-journal", "-wal", "-shm"):
        private_entry(path.with_name(path.name + suffix), optional=True)
    if not private_entry(path, optional=action == "add"):
        try:
            os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
        except FileExistsError:
            pass
        private_entry(path)
    # This preflight detects unsafe existing entries, not a race-proof sandbox
    # against privileged or same-owner processes moving the files concurrently.
    with closing(sqlite3.connect(path.absolute().as_uri()+"?mode=rw", uri=True)) as db, db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA secure_delete=ON")
        db.execute("BEGIN IMMEDIATE" if action != "find" else "BEGIN")
        if action == "add":
            db.execute("CREATE TABLE IF NOT EXISTS facts(project TEXT, id TEXT PRIMARY KEY, "
                       "fact TEXT, source TEXT, updated INTEGER, expires INTEGER)")
        if action == "find":
            rows = db.execute("SELECT * FROM facts WHERE project=? AND expires>?",
                              (project, now))
            return rank([dict(r) for r in rows], key, k)
        if action == "prune":
            cur = db.execute("DELETE FROM facts WHERE project=? AND expires<=?", (project, now))
            return {"pruned": cur.rowcount}
        values = (fact, source, now, now + days * 86400, project, key)
        if action == "add":
            cur = db.execute("INSERT INTO facts(fact,source,updated,expires,project,id) "
                             "VALUES(?,?,?,?,?,?)", values)
        elif action == "correct":
            cur = db.execute("UPDATE facts SET fact=?,source=?,updated=?,expires=? "
                             "WHERE project=? AND id=?", values)
        else:
            cur = db.execute("DELETE FROM facts WHERE project=? AND id=?", (project, key))
        if cur.rowcount != 1:
            raise ValueError("unknown fact ID")
        return {"action": action, "id": key, "project": project}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("project")
    sub = parser.add_subparsers(required=True, dest="action")
    for cmd in ("add", "correct", "forget", "find", "prune"):
        p = sub.add_parser(cmd)
        if cmd != "prune":
            p.add_argument("key", help="query for find, otherwise fact ID")
        if cmd in ("add", "correct"):
            p.add_argument("fact")
            p.add_argument("source")
            p.add_argument("--days", type=int, default=7)
        if cmd == "find":
            p.add_argument("-k", type=int, default=3)
    try:
        print(json.dumps(execute(**vars(parser.parse_args())), indent=2))
    except (ValueError, sqlite3.Error, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
