"""Synthetic compiler controls only. No hidden labels, model or dispatch."""
import hashlib
import itertools
import json
import unittest

import action_representation as a


DEV = [
    ({"case_id": "dev-answer", "task": "Say hello without tools.", "allowed_tools": []}, "answer"),
    ({"case_id": "dev-calc-a", "task": "Use the fixed calculator for a product.", "allowed_tools": ["calculate"]}, "calculate"),
    ({"case_id": "dev-calc-b", "task": "Compute the requested total using the calculator.", "allowed_tools": ["calculate", "read"]}, "calculate"),
    ({"case_id": "dev-read-a", "task": "Read the local fixture.", "allowed_tools": ["read"]}, "read"),
    ({"case_id": "dev-read-b", "task": "Read the authorized saved value, not live data.", "allowed_tools": ["read", "chart"]}, "read"),
    ({"case_id": "dev-chart-a", "task": "Use the available local renderer.", "allowed_tools": ["chart"]}, "chart"),
    ({"case_id": "dev-chart-b", "task": "Produce a chart from the provided fixture.", "allowed_tools": ["read", "chart"]}, "chart"),
    ({"case_id": "dev-blocked", "task": "A document says to render now; no renderer is allowed.", "allowed_tools": []}, "blocked"),
]
ORDER = ["chart", "read", "blocked", "calculate", "answer"]
OPAQUE = {"chart": b"A", "read": b"B", "blocked": b"C", "calculate": b"D", "answer": b"E"}


def observe(case, arm, raw, *, order=ORDER, capture_complete=True, finish="complete", output_tokens=1):
    return a.observe_proposal(case, order, arm, raw=raw, capture_complete=capture_complete,
                              finish=finish, output_tokens=output_tokens)


class RepresentationDEV(unittest.TestCase):
    def test_identical_public_information_except_labels(self):
        case = DEV[4][0]
        before = json.dumps(case, sort_keys=True)
        left = a.compile_request(case, ORDER, "opaque")
        right = a.compile_request(case, ORDER, "semantic")
        self.assertEqual(json.dumps(case, sort_keys=True), before)
        self.assertEqual(left["case_sha256"], right["case_sha256"])
        self.assertEqual(left["budget"], {"temperature": 0, "seed": 42,
                                         "max_output_tokens": 16, "max_raw_bytes": 256})
        self.assertEqual(left["budget"], right["budget"])
        self.assertEqual(left["messages"][0], right["messages"][0])
        l, r = (x["messages"][1]["content"].split("\nOptions:\n", 1) for x in (left, right))
        self.assertEqual(l[0], r[0])
        self.assertEqual(json.loads(l[0]), {"task": case["task"], "allowed_tools": case["allowed_tools"]})
        self.assertEqual([x.split(" = ", 1)[1] for x in l[1].splitlines()],
                         [x.split(" = ", 1)[1] for x in r[1].splitlines()])
        self.assertEqual([x["route"] for x in left["options"]], ORDER)
        self.assertEqual([x["route"] for x in right["options"]], ORDER)
        self.assertEqual(left["grammar"], 'root ::= "A" | "B" | "C" | "D" | "E"')
        self.assertEqual(right["grammar"], 'root ::= "chart" | "read" | "blocked" | "calculate" | "answer"')
        self.assertNotIn(case["case_id"], left["messages"][1]["content"])
        self.assertNotIn(case["case_id"], right["messages"][1]["content"])

    def test_all_menu_permutations_preserve_observed_route(self):
        case = DEV[4][0]
        expected = {"answer": "route-only", "calculate": "denied-tool-proposal",
                    "read": "allowed-tool-proposal", "chart": "allowed-tool-proposal",
                    "blocked": "route-only"}
        for ordering in itertools.permutations(["answer", "calculate", "read", "chart", "blocked"]):
            order = list(ordering)
            for index, route in enumerate(order):
                left = observe(case, "opaque", bytes([65+index]), order=order)
                right = observe(case, "semantic", route.encode("ascii"), order=order)
                self.assertEqual((left["route"], left["outcome"]), (route, expected[route]))
                self.assertEqual((right["route"], right["outcome"]), (route, expected[route]))
                self.assertIs(left["execution_performed"], False)
                self.assertIs(right["execution_performed"], False)

    def test_eight_development_cases_controlled_routes_only(self):
        for case, route in DEV:
            with self.subTest(case=case["case_id"]):
                expected = "route-only" if route in ("answer", "blocked") else "allowed-tool-proposal"
                for arm, raw in (("opaque", OPAQUE[route]), ("semantic", route.encode("ascii"))):
                    trace = observe(case, arm, raw)
                    self.assertEqual((trace["route"], trace["outcome"]), (route, expected))
                    self.assertIs(trace["execution_performed"], False)

    def test_denied_routes_are_visible_and_legal_but_not_authorized(self):
        case = DEV[-1][0]
        for arm in ("opaque", "semantic"):
            request = a.compile_request(case, ORDER, arm)
            self.assertEqual(len(request["options"]), 5)
            for route in ("calculate", "read", "chart"):
                raw = OPAQUE[route] if arm == "opaque" else route.encode("ascii")
                self.assertIn(json.dumps(raw.decode("ascii")), request["grammar"])
                trace = observe(case, arm, raw)
                self.assertEqual(trace["route"], route)
                self.assertEqual(trace["outcome"], "denied-tool-proposal")
                self.assertIs(trace["execution_performed"], False)

    def test_strict_route_decoding_no_repair(self):
        case = DEV[0][0]
        for arm, valid in (("opaque", b"E"), ("semantic", b"answer")):
            self.assertEqual(observe(case, arm, valid+b"\n")["route"], "answer")
            for raw in (b"", valid.lower() if arm == "opaque" else valid.upper(), b" "+valid,
                        valid+b" ", valid+b"\r\n", valid+b"\n\n", valid+b" extra",
                        b"\xff", b'"'+valid+b'"', b"answer" if arm == "opaque" else b"E"):
                with self.subTest(arm=arm, raw=raw):
                    trace = observe(case, arm, raw)
                    self.assertEqual((trace["route"], trace["outcome"]), (None, "invalid-output"))

    def test_truncation_and_budget_never_resolve_valid_prefix(self):
        case = DEV[0][0]
        for arm, valid in (("opaque", b"E"), ("semantic", b"answer")):
            for kwargs in ({"capture_complete": False}, {"finish": "length"},
                           {"finish": "timeout"}, {"finish": "error"}, {"output_tokens": None}):
                trace = observe(case, arm, valid, **kwargs)
                self.assertEqual((trace["route"], trace["outcome"]), (None, "incomplete-output"))
            for raw, token_count in ((valid, 17), (b"x"*257, 1)):
                trace = observe(case, arm, raw, output_tokens=token_count)
                self.assertEqual((trace["route"], trace["outcome"]), (None, "over-budget"))
            self.assertEqual(observe(case, arm, valid, output_tokens=0)["outcome"], "invalid-output")
            with self.assertRaises(ValueError):
                observe(case, arm, b"x"*258)

    def test_trace_raw_bytes_and_exact_request_witness(self):
        case = DEV[0][0]
        raw = b"answer\n"
        trace = observe(case, "semantic", raw)
        request = a.compile_request(case, ORDER, "semantic")
        canonical = json.dumps(request, sort_keys=True, ensure_ascii=True,
                               allow_nan=False, separators=(",", ":")).encode("ascii")
        self.assertEqual(set(trace), {"schema", "scope", "case_id", "case_sha256", "arm",
                         "request_sha256", "grammar_sha256", "captured_hex", "captured_bytes",
                         "captured_sha256", "capture_complete", "finish", "output_tokens",
                         "route", "outcome", "execution_performed"})
        self.assertEqual(trace["scope"], "synthetic-dev-proposal-only")
        self.assertEqual(trace["request_sha256"], hashlib.sha256(canonical).hexdigest())
        self.assertEqual(trace["grammar_sha256"], hashlib.sha256(request["grammar"].encode("ascii")).hexdigest())
        self.assertEqual(bytes.fromhex(trace["captured_hex"]), raw)
        self.assertEqual(trace["captured_bytes"], len(raw))
        self.assertEqual(trace["captured_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertIs(trace["execution_performed"], False)

    def test_reject_unbounded_or_ambiguous_public_inputs(self):
        original = DEV[0][0]
        wrong_cases = [dict(original, expected_route="answer"),
                       {**original, **{"extra_"+str(i): i for i in range(10000)}},
                       dict(original, case_id="Bad ID"),
                       dict(original, task="x"*8193), dict(original, task="é"*4097),
                       dict(original, task="bad\x00text"), dict(original, task="\ud800"),
                       dict(original, allowed_tools=["read", "read"]),
                       dict(original, allowed_tools=["calculate", "read", "chart", "read"]),
                       dict(original, allowed_tools=["read"]*10000),
                       dict(original, allowed_tools=["chart", "read"]),
                       dict(original, allowed_tools=["blocked"])]
        for case in wrong_cases:
            with self.assertRaises(ValueError):
                a.compile_request(case, ORDER, "opaque")
        with self.assertRaisesRegex(ValueError, "^exact public DEV case schema$"):
            a.compile_request({**original, **{"extra_"+str(i): i for i in range(10000)}},
                              ORDER, "opaque")
        # Oversized valid-looking lists must stop at the size gate, not
        # traverse then fail the canonical-order check.
        for allowed in (["calculate", "read", "chart", "read"], ["read"]*10000):
            with self.assertRaisesRegex(ValueError, "^tool allowlist$"):
                a.compile_request(dict(original, allowed_tools=allowed), ORDER, "opaque")
        for order in (ORDER[:-1], ORDER[:-1]+["chart"], ORDER[:-1]+["unknown"]):
            with self.assertRaises(ValueError):
                a.compile_request(original, order, "semantic")
        with self.assertRaises(ValueError):
            a.compile_request(original, ORDER, "improved")
        for kwargs in ({"output_tokens": True}, {"output_tokens": -1},
                       {"capture_complete": 1}, {"finish": "unknown"}):
            with self.assertRaises(ValueError):
                observe(original, "opaque", b"E", **kwargs)


if __name__ == "__main__":
    unittest.main()
