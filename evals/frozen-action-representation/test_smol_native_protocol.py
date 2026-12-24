"""Synthetic native-response contract checks; no server or model."""
import hashlib
import json
import unittest

import action_representation as compiler
import smol_native_protocol as s

CASE = {"case_id": "native-dev", "task": "Say hello.", "allowed_tools": []}
ORDER = ["chart", "read", "blocked", "calculate", "answer"]
REQUEST_ID = "0123456789abcdef"*2
IDENTITY = {"scope": "synthetic-inert", "model_sha256": s.MODEL_SHA, "model_bytes": 91893088,
            "model_revision": s.MODEL_REVISION, "archive_sha256": s.ARCHIVE_SHA, "archive_bytes": 24501903,
            "runtime_commit": s.RUNTIME_COMMIT, "server_sha256": "1"*64, "libraries_sha256": "2"*64,
            "observer_sha256": "3"*64, "tokenizer_sha256": "4"*64, "template_sha256": "5"*64,
            "vocab_size": 1000}


def enc(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      allow_nan=False).encode("ascii")


def sha(x):
    return hashlib.sha256(x).hexdigest()


def witness(arm="semantic"):
    req = compiler.compile_request(CASE, ORDER, arm)
    system, user = [m["content"] for m in req["messages"]]
    prompt = f"<|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n".encode()
    return {"scope": "synthetic-inert", "compiler_request_sha256": sha(enc(req)),
            "tokenizer_sha256": IDENTITY["tokenizer_sha256"], "template_sha256": IDENTITY["template_sha256"],
            "rendered_prompt_sha256": sha(prompt), "prompt_ids": [10, 11, 12]}


def plan(arm="semantic", **changes):
    args = {"expected_identity": dict(IDENTITY), "observed_identity": dict(IDENTITY),
            "prompt_witness": witness(arm), "request_id": REQUEST_ID,
            "expected_settings": settings(arm)}
    args.update(changes)
    return s.build_native_hold_plan(CASE, ORDER, arm, **args)


def settings(arm="semantic"):
    p = compiler.compile_request(CASE, ORDER, arm)
    # Uninterpreted inert defaults are placeholders only, not a runtime pin.
    res = dict.fromkeys(s.SETTINGS_FIELDS)
    res.update(seed=42, n_predict=16, max_tokens=16, n_probs=0, temperature=0.0,
               stream=False, grammar_lazy=False, ignore_eos=False, grammar=p["grammar"],
               stop=[], preserved_tokens=[], lora=[], **{"speculative.types": "none"})
    return res


def response(ids=None, content="answer", stop="eos"):
    ids = [21, 22, 999] if ids is None else ids
    return {"index": 0, "content": content, "tokens": ids, "id_slot": 0, "stop": True,
            "model": s.MODEL_ALIAS, "tokens_predicted": len(ids), "tokens_evaluated": 3,
            "generation_settings": settings(), "prompt": "inert processed prompt",
            "has_new_line": False, "truncated": False, "stop_type": stop, "stopping_word": "",
            "tokens_cached": 5, "timings": {"cache_n": 0, "prompt_n": 3, "predicted_n": len(ids),
                     "prompt_ms": 1.0, "prompt_per_token_ms": 0.333, "prompt_per_second": 3000.0,
                     "predicted_ms": 2.0, "predicted_per_token_ms": 0.667, "predicted_per_second": 1500.0}}


PIECES = {21: {"eog": False, "control": False, "piece": b"an"},
          22: {"eog": False, "control": False, "piece": b"swer"},
          999: {"eog": True, "control": True, "piece": b""}}


def binding_for(raw, pieces=PIECES, expected=None):
    expected = settings() if expected is None else expected
    p = plan(expected_settings=expected)
    # Independent normalized preimage, not candidate verification_plan().
    normalized = [{"id": k, "piece_hex": pieces[k]["piece"].hex(),
                   "eog": pieces[k]["eog"], "control": pieces[k]["control"]} for k in sorted(pieces)]
    verification = {"schema": "smol-native-inert-verification-plan-v1.1",
                    "request_plan_sha256": sha(enc(p)),
                    "expected_settings_sha256": sha(enc(expected)),
                    "token_witness_sha256": sha(enc(normalized)),
                    "launch_allowed": False, "actual_runtime_proof": False}
    return {"scope": "synthetic-inert", "request_id": REQUEST_ID,
               "request_sha256": p["body_sha256"], "plan_sha256": sha(enc(p)),
               "raw_response_sha256": sha(raw),
               "expected_settings_sha256": sha(enc(expected)),
               "token_witness_sha256": verification["token_witness_sha256"],
               "verification_plan_sha256": sha(enc(verification))}


def check(raw, pieces=PIECES, *, binding_changes=None, expected=None, frozen_binding=None):
    binding = dict(frozen_binding) if frozen_binding is not None else binding_for(raw, pieces, expected)
    binding.update(binding_changes or {})
    return s.check_inert_native_response(CASE, ORDER, "semantic",
            expected_identity=dict(IDENTITY), observed_identity=dict(IDENTITY),
            prompt_witness=witness(), request_id=REQUEST_ID, raw_response=raw,
            expected_settings=settings() if expected is None else expected,
            token_witness=pieces, receipt_binding=binding)


class NativeProtocolInert(unittest.TestCase):
    def test_fixed_native_request_and_identity_no_launch(self):
        l, r = plan("opaque"), plan()
        self.assertEqual(l["endpoint"], "/completion")
        self.assertEqual(r["transport"], "owned-AF_UNIX-required")
        self.assertEqual(l["cohort"], "native-b13368-distinct-from-historical-cli")
        self.assertIs(r["launch_allowed"], False)
        self.assertIs(r["actual_runtime_proof"], False)
        body = r["body"]
        self.assertEqual(body, {"prompt": [10,11,12], "stream": False, "return_tokens": True,
               "n_predict": 16, "temperature": 0, "seed": 42, "grammar": compiler.compile_request(CASE, ORDER, "semantic")["grammar"],
               "grammar_lazy": False, "ignore_eos": False, "stop": [], "n_cmpl": 1,
               "cache_prompt": False, "n_probs": 0, "n_indent": 0, "t_max_predict_ms": -1,
               "speculative.type": "none"})
        self.assertEqual(r["body_sha256"], sha(enc(body)))
        self.assertEqual(r["rendered_prompt_sha256"], witness()["rendered_prompt_sha256"])
        self.assertNotEqual(l["compiler_request_sha256"], r["compiler_request_sha256"])

    def test_inert_prompt_and_identity_pin_controls(self):
        for key in ("server_sha256", "libraries_sha256", "observer_sha256", "tokenizer_sha256", "template_sha256"):
            with self.assertRaises(ValueError):
                plan(observed_identity={**IDENTITY, key: "a"*64})
        for key in ("compiler_request_sha256", "tokenizer_sha256", "template_sha256", "rendered_prompt_sha256"):
            with self.assertRaises(ValueError):
                plan(prompt_witness={**witness(), key: "a"*64})
        for ids in ([], [True], [-1], [1000], [1]*1009):
            with self.assertRaises(ValueError):
                plan(prompt_witness={**witness(), "prompt_ids": ids})
        with self.assertRaises(ValueError):
            plan(request_id="../invalid")

    def test_terminal_eog_native_count_and_cache_witness(self):
        raw = enc(response())
        r = check(raw)
        self.assertEqual(r["observed_token_ids"], [21,22,999])
        self.assertEqual(r["raw_response_sha256"], sha(raw))
        self.assertEqual(r["trace"]["output_tokens"], 3)
        self.assertEqual((r["trace"]["route"], r["trace"]["outcome"]), ("answer", "route-only"))
        self.assertEqual(r["native_stop_type"], "eos")
        self.assertIs(r["actual_runtime_proof"], False)
        self.assertIs(r["trace"]["execution_performed"], False)
        self.assertIs(r["launch_allowed"], False)
        # tokens_cached isn't cache-hit count; native timing cache_n is.
        bad = response();bad["timings"]["cache_n"] = 1
        with self.assertRaises(ValueError):
            check(enc(bad))

    def test_stop_and_truncation_never_promote_valid_prefix(self):
        for bad in (response(ids=[21,22]), {**response(), "truncated": True},
                    {**response(), "stop_type": "word"}, {**response(), "stop_type": "none"},
                    {**response(), "stop_type": "unknown"}, response([21,22], stop="limit")):
            with self.assertRaises(ValueError):
                check(enc(bad), {k:v for k,v in PIECES.items() if k in bad["tokens"]})
        r = check(enc(response([21]*16, "an"*16, "limit")), {21:PIECES[21]})
        self.assertEqual((r["trace"]["route"], r["trace"]["outcome"]), (None, "incomplete-output"))
        self.assertIs(r["native_limit_reason_unknown"], True)
        with self.assertRaises(ValueError):
            check(enc(response([999,21,22])), PIECES)
        with self.assertRaises(ValueError):
            check(enc(response()), {**PIECES,999:{"eog":True,"control":True,"piece":b"!"}})

    def test_raw_and_schema_refusals(self):
        raw = enc(response())
        for bad in (raw[:-1], b"\xff", b"x"*32769,
                    raw.replace(b'"index":0', b'"index":0,"index":0', 1),
                    enc({**response(), "extra": True}), enc({**response(), "tokens_predicted": True}),
                    raw.replace(b'"temperature":0.0', b'"temperature":1e999', 1)):
            with self.assertRaises(ValueError):
                check(bad)
        for key in ("request_sha256", "plan_sha256", "raw_response_sha256", "expected_settings_sha256",
                    "token_witness_sha256", "verification_plan_sha256"):
            with self.assertRaises(ValueError):
                check(raw, binding_changes={key:"a"*64})
        with self.assertRaises(ValueError):
            check(raw, binding_changes={"request_id":"1"*32})

    def test_exact_timing_schema_and_finite_numeric_values(self):
        for key in ("cache_n", "prompt_n", "predicted_n", "prompt_ms", "prompt_per_token_ms",
                    "prompt_per_second", "predicted_ms", "predicted_per_token_ms", "predicted_per_second"):
            bad = response(); del bad["timings"][key]
            with self.assertRaisesRegex(ValueError, "^native timing schema$"):
                check(enc(bad))
        bad = response(); bad["timings"]["draft_n"] = 0
        with self.assertRaisesRegex(ValueError, "^native timing schema$"):
            check(enc(bad))
        for value in (True, -1, "1", None):
            bad = response(); bad["timings"]["predicted_per_second"] = value
            with self.assertRaisesRegex(ValueError, "^native timing nonnegative finite values$"):
                check(enc(bad))
        for key in ("cache_n", "prompt_n", "predicted_n"):
            bad = response(); bad["timings"][key] = float(bad["timings"][key])
            with self.assertRaisesRegex(ValueError, "^native no-cache/count witness$"):
                check(enc(bad))
        with self.assertRaisesRegex(ValueError, "^nonfinite JSON float$"):
            check(enc(response()).replace(b'"prompt_ms":1.0', b'"prompt_ms":1e999', 1))

    def test_frozen_settings_and_token_witness_cannot_be_rebound(self):
        raw = enc(response())
        frozen = binding_for(raw)
        receipt = check(raw, frozen_binding=frozen)
        for k in ("plan_sha256", "expected_settings_sha256", "token_witness_sha256",
                  "verification_plan_sha256"):
            self.assertEqual(receipt[k], frozen[k])
        # Only raw settings changed; frozen expected witness stays identical.
        bad = response(); bad["generation_settings"]["top_k"] = 17
        with self.assertRaisesRegex(ValueError, "^effective settings differ$"):
            check(enc(bad), expected=settings())
        # Same raw, same valid decoded string and IDs, different inert split.
        altered = {**PIECES, 21: {**PIECES[21], "piece": b"a"},
                   22: {**PIECES[22], "piece": b"nswer"}}
        with self.assertRaisesRegex(ValueError, "^exact inert receipt binding$"):
            check(raw, altered, frozen_binding=frozen)
        changed_expected = {**settings(), "top_k": 17}
        with self.assertRaisesRegex(ValueError, "^exact inert receipt binding$"):
            check(raw, expected=changed_expected, frozen_binding=frozen)
        # Map insertion order is not semantic.
        self.assertEqual(check(raw, dict(reversed(list(PIECES.items()))),
                               frozen_binding=frozen)["token_witness_sha256"], frozen["token_witness_sha256"])

    def test_native_eos_uses_exact_grammar_no_text_transport_lf(self):
        pieces = {**PIECES, 22: {**PIECES[22], "piece": b"swer\n"}}
        with self.assertRaisesRegex(ValueError, "^native EOS grammar contradiction$"):
            check(enc(response(content="answer\n")), pieces)
        self.assertEqual(check(enc(response([21]*16, "an"*16, "limit")),
                               {21:PIECES[21]})["trace"]["outcome"], "incomplete-output")

    def test_settings_token_piece_and_count_tampering(self):
        for k, v in (("grammar", "root ::= x"), ("seed", True), ("stream", True),
                     ("speculative.types", "draft-simple"), ("stop", ["answer"]),
                     ("preserved_tokens", [999])):
            bad = response();bad["generation_settings"][k] = v
            with self.assertRaises(ValueError):
                check(enc(bad), expected=bad["generation_settings"])
        for bad in ({**response(), "tokens_predicted": 2}, {**response(), "tokens_evaluated": 2},
                    {**response(), "tokens": [21,True,999]}, {**response(), "content": "answers"},
                    {**response(), "model": "other"}):
            with self.assertRaises(ValueError):
                check(enc(bad))
        with self.assertRaises(ValueError):
            check(enc(response()), {**PIECES, 21: {"eog":False,"control":True,"piece":b"an"}})
        with self.assertRaises(ValueError):
            check(enc(response()), {21:PIECES[21],999:PIECES[999]})


if __name__ == "__main__":
    unittest.main()
