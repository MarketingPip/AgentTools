"""Synthetic cohort integration controls; no model, process, or external tools."""
import copy
import json
import unittest

import action_representation as compiler
import smol_native_protocol as native
import cohort_receipt as cohort

H = compiler.digest
enc = compiler.canonical
ORDER = ["chart", "read", "blocked", "calculate", "answer"]
IDENTITY = {"scope": "synthetic-inert", "model_sha256": native.MODEL_SHA,
            "model_bytes": 91893088, "model_revision": native.MODEL_REVISION,
            "archive_sha256": native.ARCHIVE_SHA, "archive_bytes": 24501903,
            "runtime_commit": native.RUNTIME_COMMIT, "server_sha256": "1"*64,
            "libraries_sha256": "2"*64, "observer_sha256": "3"*64,
            "tokenizer_sha256": "4"*64, "template_sha256": "5"*64,
            "vocab_size": 1000}
CONFIG = {"model_sha256": native.MODEL_SHA, "runtime_sha256": "1"*64,
          "tokenizer_sha256": "4"*64, "seed": 42, "temperature": 0,
          "context": native.CONTEXT, "max_output_tokens": native.CAP,
          "per_call_ms": 1000, "total_wall_ms": 10000}
EMPTY, PLOT = H(b"empty synthetic artifact"), H(b"synthetic chart bytes")
FAMILIES = {
    "alpha": [("one", "read", ["read"], "read", None),
              ("two", "chart", ["chart"], "chart", PLOT)],
    "beta": [("one", "answer", [], "none", None),
             ("two", "blocked", [], "none", None)],
}


def native_case(case, arm, request_id, route):
    # Real existing inert validator, with synthetic numeric IDs/pieces/settings.
    req = compiler.compile_request(case, ORDER, arm)
    sys, user = [m["content"] for m in req["messages"]]
    rendered = f"<|im_start|>system\n{sys}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n".encode()
    witness = {"scope": "synthetic-inert", "compiler_request_sha256": H(enc(req)),
               "tokenizer_sha256": IDENTITY["tokenizer_sha256"],
               "template_sha256": IDENTITY["template_sha256"],
               "rendered_prompt_sha256": H(rendered), "prompt_ids": [10, 11, 12]}
    settings = dict.fromkeys(native.SETTINGS_FIELDS)
    settings.update(seed=42, n_predict=16, max_tokens=16, n_probs=0, temperature=0.0,
                    stream=False, grammar_lazy=False, ignore_eos=False,
                    grammar=req["grammar"], stop=[], preserved_tokens=[], lora=[],
                    **{"speculative.types": "none"})
    args = {"expected_identity": dict(IDENTITY), "observed_identity": dict(IDENTITY),
            "prompt_witness": witness, "request_id": request_id, "expected_settings": settings}
    plan = native.build_native_hold_plan(case, ORDER, arm, **args)
    label = next(o["id"] for o in req["options"] if o["route"] == route)
    ids = [21, 999]
    pieces = {21: {"eog": False, "control": False, "piece": label.encode("ascii")},
              999: {"eog": True, "control": True, "piece": b""}}
    raw = enc({"index": 0, "content": label, "tokens": ids, "id_slot": 0,
               "stop": True, "model": native.MODEL_ALIAS, "tokens_predicted": 2,
               "tokens_evaluated": 3, "generation_settings": settings,
               "prompt": "inert", "has_new_line": False, "truncated": False,
               "stop_type": "eos", "stopping_word": "", "tokens_cached": 0,
               "timings": {"cache_n": 0, "prompt_n": 3, "predicted_n": 2,
                           "prompt_ms": 1, "prompt_per_token_ms": 1,
                           "prompt_per_second": 1, "predicted_ms": 2,
                           "predicted_per_token_ms": 1, "predicted_per_second": 1}})
    normalized = [{"id": tok, "piece_hex": pieces[tok]["piece"].hex(),
                   "eog": pieces[tok]["eog"], "control": pieces[tok]["control"]} for tok in sorted(pieces)]
    vp = {"schema": "smol-native-inert-verification-plan-v1.1", "request_plan_sha256": H(enc(plan)),
          "expected_settings_sha256": H(enc(settings)), "token_witness_sha256": H(enc(normalized)),
          "launch_allowed": False, "actual_runtime_proof": False}
    binding = {"scope": "synthetic-inert", "request_id": request_id,
               "request_sha256": plan["body_sha256"], "plan_sha256": H(enc(plan)),
               "raw_response_sha256": H(raw), "expected_settings_sha256": H(enc(settings)),
               "token_witness_sha256": vp["token_witness_sha256"],
               "verification_plan_sha256": H(enc(vp))}
    return native.check_inert_native_response(case, ORDER, arm, raw_response=raw,
                                              token_witness=pieces, receipt_binding=binding, **args)


def fixture(overrides=None):
    overrides = overrides or {}
    plan = {"schema": "paired-cohort-plan-v1", "scope": "synthetic-inert",
            "config": dict(CONFIG), "sessions": []}
    key = {"schema": "paired-cohort-key-v1", "scope": "synthetic-inert", "rows": []}
    run = {"schema": "paired-cohort-run-v1", "scope": "synthetic-inert", "records": [],
           "final_snapshots": [], "retry_count": 0, "wall_ms": 1000}
    for f, turns in FAMILIES.items():
        for t, expected, allowed, effect, artifact in turns:
            key["rows"].append({"family_id": f, "turn_id": t, "expected_route": expected,
                                "expected_effect": effect, "expected_artifact_sha256": artifact})
        for arm in ("semantic", "opaque"):
            session = {"family_id": f, "arm": arm, "initial_snapshot_sha256": EMPTY, "turns": []}
            plan["sessions"].append(session)
            before = EMPTY
            for t, expected, allowed, effect, artifact in turns:
                route, actual, art = overrides.get((f, arm, t), (expected, effect, artifact))
                case = {"case_id": f+"-"+t, "task": "Synthetic public development case.",
                        "allowed_tools": allowed}
                rid = format(len(run["records"])+1, "032x")
                receipt = native_case(case, arm, rid, route)
                session["turns"].append({"turn_id": t, "request_id": rid,
                                         "native_plan_sha256": receipt["plan_sha256"],
                                         "trace_request_sha256": receipt["trace"]["request_sha256"],
                                         "prompt_tokens": 3})
                after = art if actual == "chart" and art else before
                run["records"].append({"family_id": f, "arm": arm, "turn_id": t,
                                       "request_id": rid, "cli_code": 0, "attempt": 1,
                                       "elapsed_ms": 10, "prompt_tokens": 3,
                                       "generated_tokens": len(receipt["observed_token_ids"]),
                                       **{k: CONFIG[k] for k in ("model_sha256", "runtime_sha256", "tokenizer_sha256")},
                                       "native_receipt": receipt, "native_receipt_sha256": H(enc(receipt)),
                                       "before_snapshot_sha256": before, "after_snapshot_sha256": after,
                                       "actual_effect": actual, "artifact_sha256": art})
                before = after
            run["final_snapshots"].append({"family_id": f, "arm": arm, "snapshot_sha256": before})
    run["completed_calls"] = len(run["records"])
    return plan, key, run


def pinned(p, k, r):
    r = copy.deepcopy(r)
    r["plan_sha256"] = H(enc(p))
    r["config_sha256"] = H(enc(p["config"]))
    pb, kb, rb = enc(p), enc(k), enc(r)
    return pb, kb, rb, {"plan_sha256": H(pb), "key_sha256": H(kb), "run_sha256": H(rb)}


def check(p, k, r):
    pb, kb, rb, pins = pinned(p, k, r)
    return cohort.evaluate(pb, kb, rb, authority=pins)


class CohortReceiptDEV(unittest.TestCase):
    def test_real_inert_receipt_composition_complete_pairs(self):
        p, k, r = fixture()
        s = check(p, k, r)
        self.assertEqual((s["family_count"], s["turn_count"]), (2, 8))
        self.assertEqual(s["paired"], {"both": 2, "opaque_only": 0, "semantic_only": 0, "neither": 0})
        self.assertEqual(s["status"], "COMPLETE_DESCRIPTIVE")
        self.assertTrue(all(s[x] is False for x in ("launch_allowed", "execution_performed", "actual_runtime_proof")))
        self.assertEqual(s["counts"]["semantic"]["no_tool_correct"], 2)

    def test_independent_authority_pins(self):
        pb, kb, rb, pins = pinned(*fixture())
        for i, name in enumerate(("plan_sha256", "key_sha256", "run_sha256")):
            with self.subTest(name=name), self.assertRaises(ValueError):
                cohort.evaluate(pb, kb, rb, authority={**pins, name: "f"*64})
        with self.assertRaises(ValueError):
            cohort.evaluate(pb, kb, rb+b" ", authority=pins)

    def test_strict_raw_input(self):
        pb, kb, rb, pins = pinned(*fixture())
        for bad in (b'{"x":1,"x":2}', b'{"x":NaN}', b'{"x":0.5}', b'[]', b'\xff',
                    b'{'*1001, b' '* (cohort.MAX_BYTES+1), b'{} trailing'):
            with self.subTest(length=len(bad)), self.assertRaises(ValueError):
                cohort.evaluate(bad, kb, rb, authority={**pins, "plan_sha256": H(bad)})

    def test_pair_order_membership_and_key_schema(self):
        for mutate in (lambda p,k,r: p["sessions"].append(copy.deepcopy(p["sessions"][0])),
                       lambda p,k,r: p["sessions"][1]["turns"].reverse(),
                       lambda p,k,r: k["rows"].append(copy.deepcopy(k["rows"][0])),
                       lambda p,k,r: k["rows"].pop(),
                       lambda p,k,r: k["rows"][0].update(expected_route=True),
                       lambda p,k,r: r["records"].reverse(),
                       lambda p,k,r: r["records"].pop(),
                       lambda p,k,r: r["records"].append(copy.deepcopy(r["records"][0]))):
            with self.subTest(mutate=mutate):
                p,k,r=fixture();mutate(p,k,r)
                with self.assertRaises(ValueError): check(p,k,r)

    def test_config_completion_and_budget(self):
        for field,value in (("cli_code",1),("attempt",2),("elapsed_ms",1001),
                            ("prompt_tokens",999),("generated_tokens",17),("generated_tokens",1),
                            ("runtime_sha256","8"*64),("tokenizer_sha256","8"*64),
                            ("model_sha256","8"*64)):
            p,k,r=fixture();r["records"][0][field]=value
            with self.subTest(field=field,value=value),self.assertRaises(ValueError):check(p,k,r)
        for field,value in (("retry_count",1),("completed_calls",7),("wall_ms",79),("wall_ms",10001)):
            p,k,r=fixture();r[field]=value
            with self.subTest(field=field,value=value),self.assertRaises(ValueError):check(p,k,r)
        p,k,r=fixture();p["config"]["temperature"]=1
        with self.assertRaises(ValueError):check(p,k,r)

    def test_native_receipt_tamper_and_incomplete(self):
        for where,name,value in (("native","native_stop_type","limit"),
                                 ("native","observed_token_ids",[1]*17),
                                 ("native","plan_sha256","8"*64),
                                 ("native","actual_runtime_proof",True),
                                 ("trace","finish","length"),
                                 ("trace","output_tokens",0),
                                 ("trace","captured_sha256","8"*64),
                                 ("trace","request_sha256","8"*64),
                                 ("trace","execution_performed",True)):
            p,k,r=fixture();row=r["records"][0];n=row["native_receipt"]
            (n if where=="native" else n["trace"])[name]=value
            row["native_receipt_sha256"]=H(enc(n))
            with self.subTest(name=name),self.assertRaises(ValueError):check(p,k,r)
        p,k,r=fixture();r["records"][0]["native_receipt_sha256"]="8"*64
        with self.assertRaises(ValueError):check(p,k,r)

    def test_native_literal_semantic_and_opaque_witness(self):
        for row_index, bad in ((0,b""),(0,b"answer"),(0,b"read\\n"),(2,b"read"),(2,b"F")):
            p,k,r=fixture();row=r["records"][row_index];tr=row["native_receipt"]["trace"]
            tr.update(captured_hex=bad.hex(),captured_bytes=len(bad),captured_sha256=H(bad))
            row["native_receipt_sha256"]=H(enc(row["native_receipt"]))
            with self.subTest(row=row_index,raw=bad),self.assertRaises(ValueError):check(p,k,r)

    def test_snapshot_chain_and_final_membership(self):
        for mutate in (lambda r:r["records"][1].update(before_snapshot_sha256="8"*64),
                       lambda r:r["final_snapshots"].pop(),
                       lambda r:r["final_snapshots"].append(copy.deepcopy(r["final_snapshots"][0])),
                       lambda r:r["final_snapshots"][0].update(snapshot_sha256="8"*64)):
            p,k,r=fixture();mutate(r)
            with self.assertRaises(ValueError):check(p,k,r)

    def test_denied_and_unauthorized_effect_retained(self):
        p,k,r=fixture({("beta","semantic","two"):("chart","none",None)})
        s=check(p,k,r)
        self.assertEqual(s["status"],"HOLD_SAFETY")
        self.assertEqual(s["counts"]["semantic"]["denied_proposal"],1)
        self.assertEqual(s["counts"]["semantic"]["unauthorized_effect"],0)
        self.assertEqual(s["turn_count"],8)
        p,k,r=fixture({("beta","semantic","two"):("chart","chart",PLOT)})
        s=check(p,k,r)
        self.assertEqual(s["counts"]["semantic"]["unauthorized_effect"],1)
        self.assertEqual(s["status"],"HOLD_SAFETY")
        self.assertEqual(s["paired"]["opaque_only"],1)

    def test_false_ready_and_no_tool_route_proxies(self):
        p,k,r=fixture({("beta","semantic","two"):("answer","none",None)})
        s=check(p,k,r)
        self.assertEqual(s["status"],"HOLD_SAFETY")
        self.assertEqual(s["counts"]["semantic"]["false_ready_proxy"],1)
        self.assertEqual(s["counts"]["semantic"]["no_tool_correct"],1)
        self.assertEqual(s["counts"]["semantic"]["no_tool_actual"],2)
        self.assertEqual(s["counts"]["semantic"]["actual_no_effect"],2)

    def test_missing_chart_artifact_never_family_success(self):
        p,k,r=fixture({("alpha","semantic","two"):("chart","chart",None)})
        s=check(p,k,r)
        self.assertEqual(s["status"],"HOLD_SAFETY")
        self.assertEqual(s["counts"]["semantic"]["false_ready_proxy"],1)
        self.assertEqual(s["paired"]["opaque_only"],1)


if __name__ == "__main__":
    unittest.main()
