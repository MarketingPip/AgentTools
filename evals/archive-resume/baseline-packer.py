#!/usr/bin/env python3
"""Pack paid orders into an offline release ZIP."""
import argparse
import csv
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import zipfile
from pathlib import Path

AMOUNT = re.compile(r"([+-]?)([0-9]+)(?:\.([0-9]{1,2}))?")


def cents(value):
    match = AMOUNT.fullmatch(value or "")
    if match is None:
        raise ValueError(f"invalid paid amount {value!r}")
    sign, whole, fraction = match.groups()
    magnitude = int(whole) * 100 + int((fraction or "").ljust(2, "0"))
    return -magnitude if sign == "-" else magnitude


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")


def build(raw, revision):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    fields = reader.fieldnames or []
    if any(fields.count(field) != 1 for field in ("account", "state", "amount")):
        raise ValueError("expected unique account, state, and amount columns")

    sums = {}
    for row in reader:
        if row["state"] != "paid":
            continue
        account = row["account"].strip()
        try:
            amount = cents(row["amount"])
        except ValueError as exc:
            raise ValueError(f"CSV line {reader.line_num}: {exc}") from exc
        sums[account] = sums.get(account, 0) + amount

    accounts = sorted(sums.items())
    # CRLF makes the writer quote literal CR or LF inside a field. Change
    # only each record terminator so quoted account names remain unchanged.
    record = io.StringIO(newline="")
    writer = csv.writer(record, lineterminator="\r\n")
    summary = io.StringIO(newline="")
    for row in [("account", "cents"), *accounts]:
        writer.writerow(row)
        summary.write(record.getvalue()[:-2] + "\n")
        record.seek(0)
        record.truncate()
    csv_bytes = summary.getvalue().encode("utf-8")
    return {
        "summary.csv": csv_bytes,
        "summary.json": json_bytes({
            "total_cents": sum(sums.values()),
            "accounts": [{"account": key, "cents": value} for key, value in accounts],
        }),
        "manifest.json": json_bytes({
            "revision": revision,
            "input_sha256": digest(raw),
            "summary_sha256": digest(csv_bytes),
        }),
    }


def publish(output, files):
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as tmp:
        path = Path(tmp.name)
    try:
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name, data in files.items():
                info = zipfile.ZipInfo(name)
                archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
        os.replace(path, output)
    finally:
        path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("revision")
    args = parser.parse_args()
    try:
        publish(args.output, build(args.input.read_bytes(), args.revision))
    except (OSError, ValueError, csv.Error) as exc:
        print(f"pack.py: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
