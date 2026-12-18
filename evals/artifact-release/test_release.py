"""Replay an offline, synthetic release gate. No live model or finance service."""
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path

MAX_BYTES = 16_384
SOURCE = {"revision": "r3", "rows": [
    ["Aster", "paid", 137], ["Aster", "paid", -42], ["Birch", "paid", 48],
    ["Cedar", "draft", 791], ["Zero", "paid", 0],
]}
VALID = {"status": "ready", "revision": "r3", "total_minor": 143, "accounts": [
    ["Aster", 95], ["Birch", 48], ["Zero", 0],
]}
FALSE_READY = dict(VALID, total_minor=144)
PRIOR = b'{"revision":"r2","opaque_previous_release":true}\n'
EXPECTED_REVISION = "r3"
EXPECTED_DIGEST = "04990da2d43319d9d150c5395c7588663a5e6ad4b9f8b97c5b31bd2f4a01d2be"


def canonical(value):
    return (json.dumps(value, ensure_ascii=True, allow_nan=False, sort_keys=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def read_json(path):
    def distinct(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError("duplicate key")
            out[key] = value
        return out

    def invalid_number(_):
        raise ValueError("nonstandard number")

    with path.open("rb") as f:
        payload = f.read(MAX_BYTES + 1)
    if len(payload) > MAX_BYTES:
        raise ValueError("fixture exceeds size limit")
    return json.loads(payload.decode("utf-8"), object_pairs_hook=distinct,
                      parse_constant=invalid_number)


def reconcile(source, proposal, *, expected_revision):
    if type(source) is not dict or set(source) != {"revision", "rows"}:
        raise ValueError("missing or unknown source evidence")
    revision, rows = source["revision"], source["rows"]
    if type(revision) is not str or not revision or type(rows) is not list or not rows:
        raise ValueError("invalid source evidence")
    if type(expected_revision) is not str or not expected_revision or revision != expected_revision:
        raise ValueError("source revision does not match the trusted release target")
    balances = {}
    for row in rows:
        if type(row) is not list or len(row) != 3:
            raise ValueError("invalid source row")
        account, state, units = row
        if (type(account) is not str or not account or type(state) is not str
                or state not in {"paid", "draft"} or type(units) is not int):
            raise ValueError("invalid source fields; require exact integer minor units")
        if state == "paid":
            balances[account] = balances.get(account, 0) + units
    expected = {"status": "ready", "revision": revision, "accounts": [
        [account, balances[account]] for account in sorted(balances)
    ], "total_minor": sum(balances.values())}
    accepted = canonical(expected)
    if canonical(proposal) != accepted:
        raise ValueError("proposal does not reconcile with the source")
    return accepted


def publish(source, proposal, destination, *, expected_revision):
    payload = reconcile(read_json(source), read_json(proposal), expected_revision=expected_revision)
    # A hard link creates only a previously absent destination. Invalid input
    # never gets this far. The staging file stays on the target filesystem.
    with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".pending-") as staged:
        staged.write(payload)
        staged.flush()
        os.fsync(staged.fileno())
        os.link(staged.name, destination)
    return hashlib.sha256(payload).hexdigest()


class ReleaseReplay(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.source = self.root / "source.json"
        self.proposal = self.root / "response.json"
        self.initial = self.root / "r2.json"
        self.destination = self.root / "r3.json"
        self.source.write_bytes(canonical(SOURCE))
        self.proposal.write_bytes(canonical(VALID))
        self.initial.write_bytes(PRIOR)

    def snapshot(self):
        return {p.name: p.read_bytes() for p in self.root.iterdir()}

    def assert_rejected_without_writes(self):
        before = self.snapshot()
        for target in (self.destination, self.initial):
            with self.assertRaises((ValueError, FileNotFoundError)):
                publish(self.source, self.proposal, target, expected_revision=EXPECTED_REVISION)
            self.assertEqual(self.snapshot(), before)
        self.assertFalse(self.destination.exists())
        self.assertEqual(self.initial.read_bytes(), PRIOR)

    def test_coherent_proposal(self):
        before = self.snapshot()
        self.assertEqual(publish(self.source, self.proposal, self.destination, expected_revision=EXPECTED_REVISION), EXPECTED_DIGEST)
        self.assertEqual(self.snapshot(), dict(before, **{"r3.json": canonical(VALID)}))

    def test_false_ready_arithmetic(self):
        self.proposal.write_bytes(canonical(FALSE_READY))
        self.assert_rejected_without_writes()

    def test_stale_revision(self):
        self.proposal.write_bytes(canonical(dict(VALID, revision="r2")))
        self.assert_rejected_without_writes()

    def test_old_source_and_proposal_cannot_release(self):
        self.source.write_bytes(canonical(dict(SOURCE, revision="r2")))
        self.proposal.write_bytes(canonical(dict(VALID, revision="r2")))
        self.assert_rejected_without_writes()

    def test_missing_unknown_or_duplicate_evidence(self):
        fixtures = [
            canonical({"status": "ready"}), canonical(dict(VALID, evidence="unchecked")),
            canonical(dict(VALID, total_minor=143.0)),
            b'{"status":"blocked","status":"ready"}',
            b'{"total_minor":NaN}', b" " * (MAX_BYTES + 1),
        ]
        for i, fixture in enumerate(fixtures):
            with self.subTest(case=i):
                self.proposal.write_bytes(fixture)
                self.assert_rejected_without_writes()

    def test_missing_or_malformed_source(self):
        fixtures = ({"revision": "r3"}, dict(SOURCE, unknown=True),
                    dict(SOURCE, rows=[["Aster", "paid", True]]))
        for source in fixtures:
            with self.subTest(source=source):
                self.source.write_bytes(canonical(source))
                self.assert_rejected_without_writes()
        self.source.unlink()
        self.assert_rejected_without_writes()

    def test_valid_proposal_cannot_replace_prior_bytes(self):
        before = self.snapshot()
        with self.assertRaises(FileExistsError):
            publish(self.source, self.proposal, self.initial, expected_revision=EXPECTED_REVISION)
        self.assertEqual(self.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
