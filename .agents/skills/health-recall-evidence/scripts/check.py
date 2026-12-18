#!/usr/bin/env python3
"""Check exact product and lot against a normalized Canadian recall snapshot (offline)."""
import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def need(test, message):
    if not test:
        raise ValueError(message)


def iso(value, label):
    need(isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value), f"{label}: expected YYYY-MM-DD")
    return date.fromisoformat(value)


def ident(value, label):
    need(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9./_-]{0,63}", value), f"{label}: invalid identifier")
    return value


def check_din(value):
    need(isinstance(value, str) and re.fullmatch(r"[0-9]{8}", value), "DIN must be an exact eight-character string (including leading zeros)")
    return value


def notice_link(value, synthetic):
    need(isinstance(value, str), "missing notice URL")
    parts = urlsplit(value)
    host = "example.invalid" if synthetic else "recalls-rappels.canada.ca"
    need(parts.scheme == "https" and parts.netloc == host and not parts.query and not parts.fragment
         and re.fullmatch(r"/(?:en/alert-recall|fr/avis-rappel)/[A-Za-z0-9_-]+/?", parts.path),
         "notice URL must be a direct, canonical source link")
    return value


def evaluate(snapshot, din, lot, as_of, max_age_days):
    check_din(din)
    ident(lot, "lot")
    need(isinstance(snapshot, dict) and type(snapshot.get("schema_version")) is int and snapshot["schema_version"] == 1, "expected snapshot schema version 1")
    kind = snapshot.get("kind")
    need(kind in ("synthetic", "operator_transcribed"), "unknown snapshot kind")
    need(snapshot.get("jurisdiction") == "CA", "this workflow checks Canadian notices only")
    need(snapshot.get("collection_status") in ("complete_for_scope", "incomplete", "unavailable"), "invalid collection status")
    captured = iso(snapshot.get("captured_on"), "captured_on")
    need(captured <= as_of, "snapshot was captured after as-of date")
    check_din(snapshot.get("scope_din"))
    if kind == "operator_transcribed":
        need(isinstance(snapshot.get("source_bundle_sha256"), str)
             and re.fullmatch(r"[0-9a-f]{64}", snapshot["source_bundle_sha256"]), "source bundle SHA-256 required")
    need(isinstance(snapshot.get("notices"), list), "notices must be a list")
    revisions, seen = {}, set()
    for row in snapshot["notices"]:
        need(isinstance(row, dict), "invalid notice")
        key = ident(row.get("notice_id"), "notice_id")
        rev = row.get("revision")
        need(type(rev) is int and rev >= 1 and (key, rev) not in seen, "invalid or duplicate notice revision")
        seen.add((key, rev))
        updated = iso(row.get("updated_on"), "updated_on")
        need(updated <= captured, "notice was updated after snapshot")
        notice_link(row.get("url"), synthetic=(kind == "synthetic"))
        need(row.get("state") in ("active", "withdrawn"), "invalid notice state")
        products = row.get("products")
        need(isinstance(products, list), "products must be a list")
        need(row["state"] != "active" or bool(products), "active notice must identify at least one product")
        product_dins = set()
        for product in products:
            need(isinstance(product, dict), "invalid product")
            product_din = check_din(product.get("din"))
            need(product_din not in product_dins, "duplicate DIN in notice revision")
            product_dins.add(product_din)
            scope = product.get("lot_scope")
            lots = product.get("lots")
            need(scope in ("listed_lots", "all_lots", "unspecified") and isinstance(lots, list), "invalid lot scope or list")
            need(bool(lots) == (scope == "listed_lots"), "list only explicitly affected lots")
            for code in lots:
                ident(code, "affected lot")
            need(len(lots) == len(set(lots)), "duplicate affected lot")
        revisions.setdefault(key, []).append(row)
    latest = {}
    for key, rows in revisions.items():
        ordered = sorted(rows, key=lambda row: row["revision"])
        dates = [row["updated_on"] for row in ordered]
        need(dates == sorted(dates), "contradictory revision chronology")
        latest[key] = ordered[-1]

    result = {"kind": kind, "jurisdiction": "CA", "query": {"din": din, "lot": lot},
              "as_of": as_of.isoformat(), "captured_on": captured.isoformat(),
              "collection_status": snapshot["collection_status"], "scope_din": snapshot["scope_din"],
              "max_age_days": max_age_days, "matches": [], "uncertain_notices": [],
              "limits": ["Public notice evidence only; this is not a product safety determination.",
                         "The checker does not fetch or authenticate source material."]}
    if kind == "operator_transcribed":
        result["source_bundle_sha256"] = snapshot["source_bundle_sha256"]
    if snapshot["scope_din"] != din:
        return dict(result, status="unverified", reason="snapshot_outside_requested_scope")
    if snapshot["collection_status"] != "complete_for_scope":
        return dict(result, status="unverified", reason="source_collection_incomplete_or_unavailable")
    if (as_of - captured).days > max_age_days:
        return dict(result, status="unverified", reason="snapshot_stale")

    for row in sorted(latest.values(), key=lambda item: item["notice_id"]):
        if row["state"] != "active":
            continue
        cited = {name: row[name] for name in ("notice_id", "revision", "updated_on", "url")}
        scopes = {p["lot_scope"] for p in row["products"] if p["din"] == din
                  and (p["lot_scope"] != "listed_lots" or lot in p["lots"])}
        if scopes & {"listed_lots", "all_lots"}:
            result["matches"].append(dict(cited, basis="listed_lot" if "listed_lots" in scopes else "explicit_all_lots"))
        elif "unspecified" in scopes:
            result["uncertain_notices"].append(cited)
    if result["matches"]:
        return dict(result, status="matched_notice", reason="exact_din_and_lot_or_explicit_all_lots")
    if result["uncertain_notices"]:
        return dict(result, status="unverified", reason="notice_lot_scope_unspecified")
    return dict(result, status="no_exact_match_in_snapshot", reason="no_current_exact_match_in_supplied_snapshot")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot", type=Path)
    p.add_argument("--din", required=True)
    p.add_argument("--lot", required=True)
    p.add_argument("--as-of", required=True, help="Canadian calendar date in YYYY-MM-DD")
    p.add_argument("--max-age-days", type=int, required=True, help="Caller-defined freshness rule, not a regulatory threshold")
    args = p.parse_args()
    try:
        need(0 <= args.max_age_days <= 30, "max age must be between 0 and 30 days")
        raw = args.snapshot.read_bytes()
        snapshot = json.loads(raw, object_pairs_hook=unique_object)
        result = evaluate(snapshot, args.din, args.lot, iso(args.as_of, "as-of"), args.max_age_days)
        result["snapshot_sha256"] = hashlib.sha256(raw).hexdigest()
    except (ValueError, OSError, UnicodeError) as exc:
        print(json.dumps({"status": "unverified", "reason": "invalid_or_unreadable_input", "detail": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
