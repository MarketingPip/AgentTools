"""Recommend a route from trusted operator observations; never dispatch tools."""

import json
import sys

ROUTES = ("connector", "official-api", "public-page", "offline")
STATES = ("verified", "unavailable", "denied", "unknown")


def unique_object(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError("duplicate JSON key")
        record[key] = value
    return record


def choose(record):
    if not isinstance(record, dict) or set(record) != {"intent", "task_authorized", "candidates"}:
        raise ValueError("expected intent, task_authorized and candidates")
    intent, allowed, entries = record["intent"], record["task_authorized"], record["candidates"]
    if intent not in ("answer", "read", "write") or type(allowed) is not bool or not isinstance(entries, list):
        raise ValueError("invalid task decision record")
    if len(entries) > len(ROUTES):
        raise ValueError("too many route observations")
    observations = {}
    for item in entries:
        if not isinstance(item, dict) or set(item) != {"route", "state", "approved", "satisfies"}:
            raise ValueError("invalid route observation")
        route = item["route"]
        if route not in ROUTES or item["state"] not in STATES or route in observations:
            raise ValueError("unknown or duplicate route observation")
        if type(item["approved"]) is not bool or type(item["satisfies"]) is not bool:
            raise ValueError("approval and equivalence must be explicit booleans")
        observations[route] = item

    if not allowed:
        return {"decision": "blocked", "reason": "task_not_authorized"}
    if intent == "answer":
        return {"decision": "direct", "reason": "no_tool_needed"}
    eligible = ROUTES if intent == "read" else ("connector",)
    for route in eligible:
        item = observations.get(route)
        if item and item["state"] == "verified" and item["approved"] and item["satisfies"]:
            return {"decision": "recommend", "route": route, "reason": "verified_approved_equivalent"}
    return {"decision": "blocked", "reason": "no_verified_approved_equivalent"}


if __name__ == "__main__":
    try:
        data = sys.stdin.buffer.read(16_385)
        if len(data) > 16_384:
            raise ValueError("record exceeds 16 KiB")
        print(json.dumps(choose(json.loads(data, object_pairs_hook=unique_object)), sort_keys=True))
    except (TypeError, ValueError) as exc:
        raise SystemExit(f"Invalid observation record: {exc}") from None
