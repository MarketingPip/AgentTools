"""Read-only relation checks over bounded explicit typed JSON tables.

Trusted in-process fixture API, not a sandbox, task oracle or file publisher.
"""
import json
from collections import Counter

MAX_BYTES = 65536
MAX_CONTRACT = 8192
MAX_ROWS = 512
MAX_FIELDS = 32
MAX_TEXT = 4096
SLOTS = {"source1", "source2", "result1", "result2", "original1", "original2"}
TYPES = {"string", "int64", "bool", "null"}
FIELDS = {
    "presence": {"slot", "present"},
    "preserved": {"slot", "original"},
    "schema": {"left", "right"},
    "membership": {"left", "right", "fields"},
    "ordered_equal": {"left", "right", "fields"},
    "unique": {"slot", "fields"},
    "count_equal": {"left", "right"},
    "sum_equal": {"left", "right", "left_field", "right_field"},
}


def _reject(_):
    raise ValueError("unsupported numeric type")


def _integer(s):
    if len(s) > 20:
        raise ValueError("integer bound")
    n = int(s)
    if not -(1 << 63) <= n < (1 << 63):
        raise ValueError("integer bound")
    return n


def _pairs(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError("duplicate key")
        result[k] = v
    return result


def _text(blob, limit):
    if type(blob) is not bytes or len(blob) > limit:
        raise ValueError("byte bound")
    return blob.decode("utf-8", "strict")


def _decode(blob, limit):
    text = _text(blob, limit)
    # Limit nesting before passing input to the platform decoder.
    depth = 0
    quoted = escaped = False
    for ch in text:
        if quoted:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                quoted = False
        elif ch == '"':
            quoted = True
        elif ch in "[{":
            depth += 1
            if depth > 6:
                raise ValueError("nesting bound")
        elif ch in "]}":
            depth -= 1
            if depth < 0:
                raise ValueError("invalid nesting")
    return json.loads(text, object_pairs_hook=_pairs, parse_int=_integer,
                      parse_float=_reject, parse_constant=_reject)


def _name(s):
    return (type(s) is str and 1 <= len(s.encode("utf-8")) <= 64
            and not any(ord(c) < 32 for c in s))


def _names(seq):
    return (type(seq) is list and 1 <= len(seq) <= MAX_FIELDS
            and all(_name(x) for x in seq) and len(set(seq)) == len(seq))


def _cell(v, kind):
    if kind == "string":
        return type(v) is str and len(v.encode("utf-8")) <= MAX_TEXT
    if kind == "int64":
        return type(v) is int and -(1 << 63) <= v < (1 << 63)
    if kind == "bool":
        return type(v) is bool
    return v is None


def _table(blob):
    table = _decode(blob, MAX_BYTES)
    if type(table) is not dict or set(table) != {"columns", "rows"}:
        raise ValueError("table shape")
    cols, rows = table["columns"], table["rows"]
    if type(cols) is not list or not 1 <= len(cols) <= MAX_FIELDS:
        raise ValueError("column bound")
    if any(type(c) is not dict or set(c) != {"name", "type"} or
           not _name(c["name"]) or type(c["type"]) is not str or
           c["type"] not in TYPES for c in cols):
        raise ValueError("column schema")
    names = [c["name"] for c in cols]
    if len(set(names)) != len(names):
        raise ValueError("duplicate column")
    types = tuple((c["name"], c["type"]) for c in cols)
    if type(rows) is not list or len(rows) > MAX_ROWS:
        raise ValueError("row bound")
    for r in rows:
        if type(r) is not list or len(r) != len(cols) or not all(
                _cell(v, kind) for v, (_, kind) in zip(r, types)):
            raise ValueError("row type/shape")
    return types, rows


def _contract(blob):
    ps = _decode(blob, MAX_CONTRACT)
    if type(ps) is not list or not 1 <= len(ps) <= 16:
        raise ValueError("predicate bound")
    for p in ps:
        if type(p) is not dict or type(p.get("kind")) is not str:
            raise ValueError("predicate shape")
        kind = p["kind"]
        if kind not in FIELDS or set(p) != {"kind"} | FIELDS[kind]:
            raise ValueError("predicate shape")
        for k in FIELDS[kind]:
            v = p[k]
            if k in {"slot", "original", "left", "right"}:
                if type(v) is not str or v not in SLOTS:
                    raise ValueError("slot")
            elif k == "present":
                if type(v) is not bool:
                    raise ValueError("presence value")
            elif k == "fields":
                if not _names(v):
                    raise ValueError("fields")
            elif not _name(v):
                raise ValueError("field")
        if kind == "preserved" and (p["slot"] not in {"result1", "result2"}
                                    or p["original"] not in {"original1", "original2"}):
            raise ValueError("preserved slots")
    return ps


def check(contract, slots):
    """Return ordered (category, status) tuples; invalid envelope raises ValueError.

    slots is a trusted-host dict of names to immutable UTF-8 bytes or None.
    No path, file access, model, scheduler, or caller-provided executable code.
    """
    try:
        predicates = _contract(contract)
        if type(slots) is not dict or any(type(k) is not str or k not in SLOTS for k in slots):
            raise ValueError("slot map")
        # All provided slots, even unused/opaque/presence-only, obey byte bounds.
        for data in slots.values():
            if data is not None:
                _text(data, MAX_BYTES)
    except (ValueError, UnicodeError, TypeError, OverflowError):
        raise ValueError("invalid envelope") from None
    cache = {}

    def table(name):
        if name not in cache:
            cache[name] = _table(slots.get(name))
        return cache[name]

    def projection(name, fields):
        schema, values = table(name)
        names = [n for n, _ in schema]
        indexes = [names.index(f) for f in fields]
        return tuple(schema[i][1] for i in indexes), [tuple(r[i] for i in indexes) for r in values]

    def total(name, field):
        types, rows = projection(name, [field])
        if types != ("int64",):
            raise ValueError("sum requires int64")
        # Exact integer arithmetic, refuse aggregate beyond int64.
        return _integer(str(sum(r[0] for r in rows)))

    results = []
    for p in predicates:
        kind = p["kind"]
        try:
            if kind == "presence":
                ok = (slots.get(p["slot"]) is not None) == p["present"]
            elif kind == "preserved":
                v = slots.get(p["slot"])
                ok = v is not None and v == slots.get(p["original"])
            elif kind == "schema":
                ok = table(p["left"])[0] == table(p["right"])[0]
            elif kind in {"membership", "ordered_equal"}:
                lt, left = projection(p["left"], p["fields"])
                rt, right = projection(p["right"], p["fields"])
                if lt != rt:
                    ok = False
                elif kind == "membership":
                    ok = Counter(left) <= Counter(right)
                else:
                    ok = left == right
            elif kind == "unique":
                _, rows = projection(p["slot"], p["fields"])
                ok = len(set(rows)) == len(rows)
            elif kind == "count_equal":
                ok = len(table(p["left"])[1]) == len(table(p["right"])[1])
            else:
                ok = total(p["left"], p["left_field"]) == total(p["right"], p["right_field"])
            status = "PASS" if ok else "FAIL"
        except (ValueError, TypeError, UnicodeError, OverflowError):
            status = "UNKNOWN"
        results.append((kind, status))
    return tuple(results)
