#!/usr/bin/env python3
"""Normalize a vetted Bank of Canada Valet daily FX capture, offline."""
import argparse
from datetime import date, datetime
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

DOMAIN = "https://www.bankofcanada.ca"
DECIMAL = re.compile(r"[0-9]{1,40}(?:\.[0-9]{1,20})?")
CURRENCY = re.compile(r"[A-Z]{3}")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("expected a YYYY-MM-DD date")
    return date.fromisoformat(value)


def decimal(value, label):
    if not isinstance(value, str) or not DECIMAL.fullmatch(value):
        raise ValueError(f"{label} must be an unsigned decimal string")
    return Fraction(value)


def round_half_even(value, precision):
    scaled = value * 10**precision
    whole, remainder = divmod(scaled.numerator, scaled.denominator)
    if 2 * remainder > scaled.denominator or (
        2 * remainder == scaled.denominator and whole % 2
    ):
        whole += 1
    units, fractional = divmod(whole, 10**precision)
    return f"{units}.{fractional:0{precision}d}" if precision else str(units)


def normalize(raw, manifest, day_string, from_currency, to_currency, amount, precision=2):
    """Return an observation receipt. Failure and absence never contain an amount."""
    if manifest["http_status"] != 200:
        raise ValueError(f"source unavailable (HTTP {manifest['http_status']})")
    if manifest["kind"] not in {"synthetic", "official_capture"}:
        raise ValueError("unsupported capture kind")
    as_of = datetime.fromisoformat(manifest["retrieved_at"])
    if as_of.utcoffset() is None:
        raise ValueError("retrieval time must include timezone")
    retrieval_day_et = as_of.astimezone(ZoneInfo("America/Toronto")).date()
    request_day = day(day_string)
    foreign = manifest["foreign"]
    if not isinstance(foreign, str) or not CURRENCY.fullmatch(foreign) or foreign == "CAD":
        raise ValueError("invalid foreign currency")
    series = f"FX{foreign}CAD"
    if foreign != "USD":
        raise ValueError("only the audited USD/CAD series is supported")
    units = f"CAD per 1 {foreign}"
    if manifest["units"] != units or manifest["series"] != series:
        raise ValueError("wrong audited capture units or series")
    if {from_currency, to_currency} != {"CAD", foreign}:
        raise ValueError("conversion currencies do not match captured series")
    if type(precision) is not int or not 0 <= precision <= 12:
        raise ValueError("precision must be 0–12 decimal places")
    start, end = day(manifest["start_date"]), day(manifest["end_date"])
    expected_url = f"{DOMAIN}/valet/observations/{series}/json?start_date={start}&end_date={end}"
    if manifest["source_url"] != expected_url or not start <= request_day <= end:
        raise ValueError("wrong source URL or date outside capture window")
    if request_day > retrieval_day_et:
        raise ValueError("requested date is newer than capture")
    original = decimal(amount, "amount")
    data = json.loads(raw, object_pairs_hook=unique_object)
    metadata = data["seriesDetail"]
    expected_label = f"{foreign}/CAD"
    if set(metadata) != {series} or metadata[series]["label"] != expected_label:
        raise ValueError("source series metadata conflicts with expected direction")
    detail = metadata[series]
    if detail["metadata"]["unit"] != "Canadian dollars per US dollar" or detail["dateFormat"] != "daily":
        raise ValueError("unsupported or contradictory source unit or frequency")
    rows = data["observations"]
    if not isinstance(rows, list):
        raise ValueError("observations must be a list")
    seen = set()
    selected = None
    for row in rows:
        observed = day(row["d"])
        if observed in seen or not start <= observed <= end or observed > retrieval_day_et:
            raise ValueError("duplicate, future, or out-of-range observation")
        seen.add(observed)
        if observed == request_day:
            selected = row.get(series, {}).get("v")
    receipt = dict(
        status="unavailable", capture_kind=manifest["kind"], source_url=expected_url,
        source_sha256=sha256(raw).hexdigest(), series=series, units=units,
        requested_date=day_string, observation_date=None, retrieved_at=manifest["retrieved_at"],
        from_currency=from_currency, to_currency=to_currency,
    )
    if selected in (None, ""):
        return receipt
    rate = decimal(selected, "rate")
    if rate == 0:
        raise ValueError("rate must be positive")
    is_forward = from_currency == foreign
    computed = original * rate if is_forward else original / rate
    return {
        **receipt, "status": "verified_capture_observation", "observation_date": day_string,
        "published_rate": selected, "input_amount": amount, "operation": "multiply" if is_forward else "divide",
        "rounded_amount": round_half_even(computed, precision), "rounding": "half_even",
        "decimal_places": precision,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("capture", "manifest", "date", "from_currency", "to_currency", "amount"):
        parser.add_argument(name)
    parser.add_argument("--precision", type=int, default=2)
    args = parser.parse_args()
    try:
        manifest = json.loads(Path(args.manifest).read_bytes(), object_pairs_hook=unique_object)
        raw = Path(args.capture).read_bytes() if manifest["http_status"] == 200 else b""
        result = normalize(raw, manifest, args.date, args.from_currency, args.to_currency, args.amount, args.precision)
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}))
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["status"] != "unavailable" else 2


if __name__ == "__main__":
    sys.exit(main())
