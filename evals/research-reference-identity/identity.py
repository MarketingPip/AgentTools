"""Development-only reference-identity calibration; offline, no report parser."""
import hashlib
import json
import re
import unicodedata
from urllib.parse import urlsplit
from pathlib import Path

def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).casefold().split())

def url_key(url):
    if not isinstance(url, str) or not url.isascii() or not url.startswith("https://"):
        return None
    if any(ord(c) <= 32 or ord(c) == 127 or c in "\\%?#" for c in url):
        return None
    try:
        u = urlsplit(url)
        host = u.hostname
        if not host or u.netloc.lower() != host or not u.path.startswith("/"):
            return None
    except ValueError:
        return None
    path = u.path.lower() if host == "doi.org" else u.path
    return (host, path)

# This calibration is intentionally closed over two verified development groups.
PINNED_SHA256 = "5012966bb03286fc14781295f4cbccced625d3c70cd9444509131581e1031756"
MAX_REGISTRY_BYTES = 16384
DOI_RE = re.compile(r"10\.[0-9]{4,9}/[a-z0-9][a-z0-9._/;()+:-]{0,159}", re.ASCII)
SHA_RE = re.compile(r"[0-9a-f]{64}", re.ASCII)
ALLOWED_URLS = {
    "10.1109/tse.2019.2934849": {
        "https://doi.org/10.1109/tse.2019.2934849",
        "https://clouds.cis.unimelb.edu.au/~rbuyya/papers/Graph-AutoScaleTSE.pdf",
    },
    "10.1145/3603532": {
        "https://doi.org/10.1145/3603532",
        "https://researchportal.ip-paris.fr/en/publications/efficient-computation-of-optimal-thresholds-in-cloud-auto-scaling/",
    },
}
EXCLUDED_URLS = {
    "https://cloudbus.cis.unimelb.edu.au/papers/Graph-AutoScaleTSE.pdf",
    "https://buyya.com/papers/Graph-AutoScaleTSE.pdf",
}

def _unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate JSON key")
        out[key] = value
    return out

def _reject_constant(value):
    raise ValueError("invalid JSON constant")

def _str(value, limit):
    return (type(value) is str and 0 < len(value) <= limit
            and bool(value.strip())
            and all(ord(c) >= 32 and ord(c) != 127 for c in value)
            and not any(0xD800 <= ord(c) <= 0xDFFF for c in value))

def _vector(value, max_items, max_chars):
    return (type(value) is list and 0 < len(value) <= max_items
            and all(_str(x, max_chars) for x in value))

def _closed(obj, fields):
    return type(obj) is dict and set(obj) == set(fields)

def load_registry(path, *, expected_sha256=PINNED_SHA256):
    """Read a single bounded byte snapshot with separately trusted digest.

    Never derive expected_sha256 from a candidate registry in real use.
    Custom digests permit trusted metadata serialization, not unverified aliases.
    """
    if type(expected_sha256) is not str or not SHA_RE.fullmatch(expected_sha256):
        raise ValueError("invalid expected SHA256")
    with Path(path).open("rb") as stream:
        raw = stream.read(MAX_REGISTRY_BYTES + 1)
    if len(raw) > MAX_REGISTRY_BYTES:
        raise ValueError("registry exceeds byte limit")
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise ValueError("registry digest mismatch")
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object,
                          parse_constant=_reject_constant)
    except (UnicodeDecodeError, RecursionError) as exc:
        raise ValueError("invalid registry JSON") from exc
    envelope = {"schema", "scope", "source_revision", "dataset_row_sha256",
                "groups", "unverified_aliases_excluded", "notes"}
    if (not _closed(data, envelope) or type(data["schema"]) is not int
        or data["schema"] != 1
        or data["scope"] != "DRB-II development task 46 only; identity calibration, not official score or claim-support validation"
        or data["source_revision"] != "ca2d511449646318535fd88c00790f4e85f18a7f"
        or data["dataset_row_sha256"] != "0a8ad9f51a5df763d6109efe32e8eea874d64e71154c067c9441954eebeb083e"
        or type(data["groups"]) is not list or len(data["groups"]) != len(ALLOWED_URLS)
        or not _vector(data["unverified_aliases_excluded"], 8, 512)
        or len(data["unverified_aliases_excluded"]) != len(EXCLUDED_URLS)
        or set(data["unverified_aliases_excluded"]) != EXCLUDED_URLS
        or not _vector(data["notes"], 16, 1024)):
        raise ValueError("invalid registry envelope")
    groups = {}
    aliases = {}
    for g in data["groups"]:
        if (not _closed(g, {"doi", "title", "authors", "urls", "verification"})
            or not _str(g["doi"], 180) or not DOI_RE.fullmatch(g["doi"])
            or not _str(g["title"], 512) or not _vector(g["authors"], 16, 128)
            or len({norm(x) for x in g["authors"]}) != len(g["authors"])
            or not _vector(g["urls"], 8, 512) or not _str(g["verification"], 1024)):
            raise ValueError("invalid reference group")
        doi = g["doi"]
        if doi not in ALLOWED_URLS or doi in groups:
            raise ValueError("unknown/duplicate DOI")
        if len(g["urls"]) != len(ALLOWED_URLS[doi]) or set(g["urls"]) != ALLOWED_URLS[doi]:
            raise ValueError("unverified or missing alias")
        for u in g["urls"]:
            k = url_key(u)
            if (k is None or k in aliases
                or (k[0] == "doi.org" and k[1] != "/" + doi)):
                raise ValueError("invalid/duplicate registry alias")
            aliases[k] = doi
        if aliases.get(("doi.org", "/" + doi)) != doi:
            raise ValueError("missing canonical DOI URL")
        groups[doi] = g
    if set(groups) != set(ALLOWED_URLS):
        raise ValueError("missing development DOI")
    return groups, aliases

def score(records, registry):
    groups, aliases = registry
    if not isinstance(records, list):
        raise TypeError("expected citation list")
    seen = set()
    decisions = []
    required = {"url", "title", "authors"}
    for index, rec in enumerate(records):
        reason = None
        doi = None
        if (not isinstance(rec, dict) or not required <= rec.keys()
            or set(rec) - (required | {"doi"})
            or not isinstance(rec["url"], str)
            or not isinstance(rec["title"], str)
            or not isinstance(rec["authors"], list)
            or not all(isinstance(a, str) for a in rec["authors"])
            or ("doi" in rec and not isinstance(rec["doi"], str))):
            reason = "schema"
        else:
            doi = aliases.get(url_key(rec["url"]))
            if doi is None:
                reason = "unknown_url"
            else:
                g = groups[doi]
                if "doi" in rec and rec["doi"].lower() != doi:
                    reason = "doi_mismatch"
                elif norm(rec["title"]) != norm(g["title"]):
                    reason = "title_mismatch"
                elif [norm(a) for a in rec["authors"]] != [norm(a) for a in g["authors"]]:
                    reason = "authors_mismatch"
                elif doi in seen:
                    reason = "duplicate"
                else:
                    seen.add(doi)
        decisions.append({"index": index, "group": doi, "accepted": reason is None,
                          "reason": reason})
    return {"metric": "development_reference_identity_only",
            "matched_groups": sorted(seen), "unique_count": len(seen),
            "registry_group_count": len(groups), "decisions": decisions}
