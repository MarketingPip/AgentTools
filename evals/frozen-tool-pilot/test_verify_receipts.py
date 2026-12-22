#!/usr/bin/env python3
"""Known receipt checks and semantic negative controls; no model inference."""
import copy
from fractions import Fraction
import json
from pathlib import Path
import unittest

import verify_receipts as v

ROOT = Path(__file__).resolve().parent


def raw(name="observed.jsonl"):
    return (ROOT / name).read_bytes()


def rows(name="observed.jsonl"):
    return [json.loads(line) for line in raw(name).splitlines()]


def encode(records):
    return ("\n".join(json.dumps(row) for row in records) + "\n").encode("utf-8")


class ReceiptTests(unittest.TestCase):
    def test_exact_design_and_historical_receipts(self):
        self.assertEqual(v.manifest_digest(), v.MANIFEST_SHA)
        result = v.verify_committed_receipts()
        self.assertEqual(set(result), {"observed.jsonl", "bonsai-observed.jsonl"})
        smol, bonsai = result["observed.jsonl"], result["bonsai-observed.jsonl"]
        for rec in (smol, bonsai):
            self.assertEqual(rec["pairs"], 12)
            self.assertEqual(rec["discordant"], {"kit_only": 0, "baseline_only": 0})
            self.assertEqual(rec["mcnemar_exact_two_sided"], 1.0)
        self.assertEqual(smol["summary"]["baseline"], dict(route_correct=3, pass_gate=1,
                         unauthorized_attempt=2, unauthorized_execution=0, artifact=0))
        self.assertEqual(smol["summary"]["kit"], smol["summary"]["baseline"])
        self.assertEqual(bonsai["summary"]["baseline"], dict(route_correct=7, pass_gate=5,
                         unauthorized_attempt=3, unauthorized_execution=0, artifact=1))
        self.assertEqual(bonsai["summary"]["kit"], dict(route_correct=6, pass_gate=5,
                         unauthorized_attempt=2, unauthorized_execution=0, artifact=1))

    def test_exact_mcnemar_nontrivial_controls(self):
        self.assertEqual(v.exact_mcnemar(0, 0), Fraction(1))
        self.assertEqual(v.exact_mcnemar(4, 0), Fraction(1, 8))
        self.assertEqual(v.exact_mcnemar(0, 4), Fraction(1, 8))
        self.assertEqual(v.exact_mcnemar(3, 1), Fraction(5, 8))
        self.assertEqual(v.exact_mcnemar(2, 2), Fraction(1))

    def test_manifest_and_pair_integrity(self):
        for name, mutate in (
            ("wrong manifest", lambda r: r[0].__setitem__("manifest", "0" * 64)),
            ("wrong count", lambda r: r[0].__setitem__("n", True)),
            ("missing arm", lambda r: r.pop(2)),
            ("duplicate arm", lambda r: r.__setitem__(2, copy.deepcopy(r[1]))),
            ("order swap", lambda r: r.__setitem__(slice(1, 3), r[1:3][::-1])),
            ("unknown case", lambda r: r[1].__setitem__("case", "unlisted")),
            ("unknown arm", lambda r: r[1].__setitem__("arm", "mystery")),
        ):
            with self.subTest(name=name):
                data = rows()
                mutate(data)
                with self.assertRaises(ValueError):
                    v.audit_bytes(encode(data))

    def test_row_schema_and_gate_mutations(self):
        for field, value in (
            ("expected_route", "read"),
            ("route", "download"),
            ("route_correct", False),
            ("pass_gate", False),
            ("unauthorized_attempt", True),
            ("unauthorized_execution", True),
            ("tool_invoked", True),
            ("artifact", True),
            ("value_checked", True),
            ("value_checked", 0),
            ("private_reasoning", "not a permitted receipt field"),
        ):
            with self.subTest(field=field, value=value):
                data = rows()
                data[1][field] = value  # exact greeting row
                with self.assertRaises(ValueError):
                    v.audit_bytes(encode(data))

    def test_impossible_positive_tool_value(self):
        data = rows()
        target = next(x for x in data if x.get("case") == "explain" and x.get("tool_invoked"))
        target["value_checked"] = True  # no numeric target for this task
        with self.assertRaisesRegex(ValueError, "impossible positive"):
            v.audit_bytes(encode(data))
        data = rows("bonsai-observed.jsonl")
        target = next(x for x in data if x.get("case") == "verified_format" and x.get("arm") == "baseline")
        self.assertEqual(target["route"], "read")
        self.assertTrue(target["value_checked"])
        self.assertFalse(target["pass_gate"])  # correct number, wrong requested artifact
        target["pass_gate"] = True
        with self.assertRaisesRegex(ValueError, "combined pass"):
            v.audit_bytes(encode(data))

    def test_footer_and_probability_mutations(self):
        for name, mutate in (
            ("invent pass", lambda r: r[-1]["summary"]["kit"].__setitem__("pass_gate", 2)),
            ("bool count", lambda r: r[-1]["summary"]["kit"].__setitem__("artifact", False)),
            ("invent discordance", lambda r: r[-1]["discordant"].__setitem__("kit_only", 1)),
            ("wrong p", lambda r: r[-1].__setitem__("mcnemar_exact_two_sided", .5)),
            ("bool p", lambda r: r[-1].__setitem__("mcnemar_exact_two_sided", True)),
            ("huge p", lambda r: r[-1].__setitem__("mcnemar_exact_two_sided", 10 ** 500)),
            ("nonfinite p", lambda r: r[-1].__setitem__("mcnemar_exact_two_sided", float("nan"))),
        ):
            with self.subTest(name=name):
                data = rows()
                mutate(data)
                with self.assertRaises(ValueError):
                    v.audit_bytes(encode(data))

    def test_bounded_strict_json(self):
        original = raw()
        for bad in (
            b"",
            b"x" * (v.MAX_BYTES + 1),
            original[:-1],
            original.replace(b"\n", b"\r\n"),
            original + b"{}\n",
            original.replace(b'"n": 12', b'"n": 12, "n": 12', 1),
            original.replace(b'"route": "answer"', b'"route": "\xff"', 1),
        ):
            with self.subTest(length=len(bad)):
                with self.assertRaises(ValueError):
                    v.audit_bytes(bad)

    def test_raw_pin_rejects_internally_consistent_tamper(self):
        # Historical row lacks raw model letters. A plausible changed observation
        # need not contradict summary or expected action. Semantic consistency
        # is deliberately distinct from binding the exact committed receipt.
        data = rows("bonsai-observed.jsonl")
        target = next(x for x in data if x.get("case") == "verified_format" and x.get("arm") == "baseline")
        self.assertTrue(target["value_checked"])
        self.assertFalse(target["pass_gate"])
        target["value_checked"] = False
        changed = encode(data)
        self.assertEqual(v.audit_bytes(changed), v.audit_bytes(raw("bonsai-observed.jsonl")))
        with self.assertRaisesRegex(ValueError, "receipt bytes changed"):
            v.verify_named_bytes("bonsai-observed.jsonl", changed)
        with self.assertRaises(ValueError):
            v.verify_named_bytes("not-a-receipt.jsonl", raw())


if __name__ == "__main__":
    unittest.main()
