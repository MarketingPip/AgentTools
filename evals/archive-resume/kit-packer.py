"""Build a verified-format order summary ZIP using only Python's stdlib."""
import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
import zipfile

AMOUNT = re.compile(r"([+-]?)([0-9]+)(?:\.([0-9]{1,2}))?")


def cents(value):
    match = AMOUNT.fullmatch(value or "")
    if match is None:
        raise ValueError("expected a signed or unsigned fixed-point amount with at most two decimals")
    sign, whole, fraction = match.groups()
    result = int(whole) * 100 + int((fraction or "").ljust(2, "0"))
    return -result if sign == "-" else result


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def build(input_path, output_path, revision):
    raw = input_path.read_bytes()
    rows = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    if not rows.fieldnames or not {"account", "state", "amount"}.issubset(rows.fieldnames):
        raise ValueError("CSV must have account,state,amount headers")
    totals = {}
    for row in rows:
        if row["state"] != "paid":
            continue
        try:
            amount = cents(row["amount"])
        except ValueError as exc:
            raise ValueError(f"invalid paid amount on CSV line {rows.line_num}: {exc}") from exc
        if row["account"] is None:
            raise ValueError(f"missing paid account on CSV line {rows.line_num}")
        account = row["account"].strip()
        totals[account] = totals.get(account, 0) + amount

    accounts = sorted(totals.items())
    csv_buffer = io.StringIO(newline="")
    # Quote CR-containing fields too, then replace only the line terminator.
    writer = csv.writer(csv_buffer, lineterminator="\r\n")
    summary_csv = bytearray()
    for record in [("account", "cents"), *accounts]:
        csv_buffer.seek(0)
        csv_buffer.truncate()
        writer.writerow(record)
        summary_csv.extend((csv_buffer.getvalue()[:-2] + "\n").encode("utf-8"))

    summary = {"total_cents": sum(totals.values()),
               "accounts": [{"account": account, "cents": value} for account, value in accounts]}
    manifest = {"revision": revision, "input_sha256": sha256(raw),
                "summary_sha256": sha256(summary_csv)}
    with tempfile.NamedTemporaryFile(dir=output_path.parent, prefix=".pack-", delete=False) as tmp:
        pending = Path(tmp.name)
        try:
            with zipfile.ZipFile(tmp, "w") as archive:
                archive.writestr("summary.csv", summary_csv)
                archive.writestr("summary.json", json_bytes(summary))
                archive.writestr("manifest.json", json_bytes(manifest))
            tmp.close()
            os.replace(pending, output_path)
        finally:
            pending.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("revision")
    args = parser.parse_args()
    try:
        build(args.input, args.output, args.revision)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"pack.py: {exc}\n")


if __name__ == "__main__":
    main()
