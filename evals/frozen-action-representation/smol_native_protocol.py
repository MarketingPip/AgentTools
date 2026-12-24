"""Native b13368 /completion source-only protocol and inert response checks.

No sockets, process, model, file, provider or actual inference. Independent
runtime/observer/sandbox evidence is required before any actual launch.
"""
import hashlib
import json
import math
import re

from action_representation import canonical, compile_request, observe_proposal

MODEL_SHA = "bcc3af2849ad6095af57e9b5cd43775256efdc66e306acb529172f92d0c04b03"
ARCHIVE_SHA = "20bc773e5520fd593df1cd7f51d9845f4b7e565296fbda940db739727358ba83"
RUNTIME_COMMIT = "7b923e60af99239b876f33c192b736623ab573cf"
MODEL_ALIAS = "smol-frozen-q4_0"
MODEL_REVISION = "09816acd5d99df7be770d85ea30822623dab342c"
REQUEST_ID = re.compile(r"[a-f0-9]{32}\Z")
CAP = 16
CONTEXT = 1024
RAW_CAP = 256
BODY_CAP = 32768
SHA = re.compile(r"[a-f0-9]{64}\Z")
ID_FIELDS = {"scope", "model_sha256", "model_bytes", "model_revision", "archive_sha256", "archive_bytes", "runtime_commit",
             "server_sha256", "libraries_sha256", "observer_sha256", "tokenizer_sha256",
             "template_sha256", "vocab_size"}
SETTINGS_FIELDS = {"seed","temperature","dynatemp_range","dynatemp_exponent","top_k","top_p","min_p","top_n_sigma","xtc_probability","xtc_threshold","typical_p","repeat_last_n","repeat_penalty","presence_penalty","frequency_penalty","dry_multiplier","dry_base","dry_allowed_length","dry_penalty_last_n","dry_sequence_breakers","mirostat","mirostat_tau","mirostat_eta","adaptive_target","adaptive_decay","stop","max_tokens","n_predict","n_keep","n_discard","ignore_eos","stream","logit_bias","n_probs","min_keep","grammar","grammar_lazy","grammar_triggers","preserved_tokens","chat_format","reasoning_format","reasoning_in_content","generation_prompt","samplers","speculative.types","timings_per_token","post_sampling_probs","backend_sampling","lora"}
RESPONSE_FIELDS = {"index", "content", "tokens", "id_slot", "stop", "model",
                   "tokens_predicted", "tokens_evaluated", "generation_settings", "prompt",
                   "has_new_line", "truncated", "stop_type", "stopping_word", "tokens_cached", "timings"}
TIMING_COUNTS = {"cache_n", "prompt_n", "predicted_n"}
TIMING_VALUES = {"prompt_ms", "prompt_per_token_ms", "prompt_per_second",
                 "predicted_ms", "predicted_per_token_ms", "predicted_per_second"}
TIMING_FIELDS = TIMING_COUNTS | TIMING_VALUES


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def hash_ok(v):
    return type(v) is str and SHA.fullmatch(v) is not None


def checked_identity(identity):
    require(type(identity) is dict and len(identity) == len(ID_FIELDS) and set(identity) == ID_FIELDS,
            "identity fields")
    require(type(identity["scope"]) is str and identity["scope"] == "synthetic-inert", "inert scope")
    for k, expected in (("model_sha256", MODEL_SHA), ("archive_sha256", ARCHIVE_SHA),
                        ("runtime_commit", RUNTIME_COMMIT), ("model_revision", MODEL_REVISION)):
        require(type(identity[k]) is str and identity[k] == expected, "historical pin")
    require(type(identity["model_bytes"]) is int and identity["model_bytes"] == 91893088 and
            type(identity["archive_bytes"]) is int and identity["archive_bytes"] == 24501903, "historical sizes")
    for k in ("server_sha256", "libraries_sha256", "observer_sha256",
              "tokenizer_sha256", "template_sha256"):
        require(hash_ok(identity[k]), "inert identity digest")
    require(type(identity["vocab_size"]) is int and 1 <= identity["vocab_size"] <= 1000000,
            "vocabulary bound")
    return sha(canonical(identity))


def valid_ids(ids, limit, vocab):
    require(type(ids) is list and len(ids) <= limit, "token count bound")
    require(all(type(i) is int and 0 <= i < vocab for i in ids), "token ID range")


def build_native_hold_plan(case, order, arm, *, expected_identity, observed_identity, prompt_witness, request_id, expected_settings):
    """Construct a review-only native request, never a launch permit.

    prompt_ids are inert separately supplied observer evidence; this pure
    function does not prove they came from the actual rendered/tokenized prompt.
    """
    pin = checked_identity(expected_identity)
    require(pin == checked_identity(observed_identity) and expected_identity == observed_identity,
            "inert identity changed")
    request = compile_request(case, order, arm)
    require(type(request_id) is str and REQUEST_ID.fullmatch(request_id) is not None, "inert request ID")
    fields = {"scope", "compiler_request_sha256", "tokenizer_sha256", "template_sha256",
              "rendered_prompt_sha256", "prompt_ids"}
    require(type(prompt_witness) is dict and len(prompt_witness) == len(fields) and set(prompt_witness) == fields,
            "inert prompt witness schema")
    require(type(prompt_witness["scope"]) is str and prompt_witness["scope"] == "synthetic-inert", "inert prompt scope")
    texts = [m["content"] for m in request["messages"]]
    require(not any(mark in text for text in texts for mark in ("<|im_start|>", "<|im_end|>", "<|endoftext|>")),
            "reserved prompt marker")
    rendered = ("<|im_start|>system\n" + texts[0] + "<|im_end|>\n<|im_start|>user\n" + texts[1] +
                "<|im_end|>\n<|im_start|>assistant\n").encode("utf-8")
    require(len(rendered) <= 16384, "rendered prompt cap")
    for key, expected in (("compiler_request_sha256", sha(canonical(request))),
                          ("tokenizer_sha256", expected_identity["tokenizer_sha256"]),
                          ("template_sha256", expected_identity["template_sha256"]),
                          ("rendered_prompt_sha256", sha(rendered))):
        require(hash_ok(prompt_witness[key]) and prompt_witness[key] == expected, "inert prompt binding")
    prompt_ids = prompt_witness["prompt_ids"]
    valid_ids(prompt_ids, CONTEXT-CAP, observed_identity["vocab_size"])
    require(len(prompt_ids) > 0, "empty inert prompt")
    body = {"prompt": list(prompt_ids), "stream": False, "return_tokens": True,
            "n_predict": CAP, "temperature": 0, "seed": 42, "grammar": request["grammar"],
            "grammar_lazy": False, "ignore_eos": False, "stop": [], "n_cmpl": 1,
            "cache_prompt": False, "n_probs": 0, "n_indent": 0, "t_max_predict_ms": -1,
            "speculative.type": "none"}
    check_settings(expected_settings, expected_settings, body)
    settings_bytes = canonical(expected_settings)
    require(len(settings_bytes) <= BODY_CAP, "expected settings byte cap")
    return {"schema": "smol-native-protocol-plan-v1.1", "scope": "synthetic-inert",
            "launch_allowed": False, "actual_runtime_proof": False,
            "cohort": "native-b13368-distinct-from-historical-cli",
            "compiler_request_sha256": sha(canonical(request)), "identity_sha256": pin,
            "request_id": request_id, "prompt_witness_sha256": sha(canonical(prompt_witness)),
            "expected_settings_sha256": sha(settings_bytes),
            "rendered_prompt_sha256": sha(rendered), "rendered_prompt_hex": rendered.hex(),
            "endpoint": "/completion", "transport": "owned-AF_UNIX-required",
            "body": body, "body_sha256": sha(canonical(body)),
            "external_wall_seconds": 16, "body_cap": BODY_CAP}


def duplicate_free(pairs):
    d = {}
    for k, v in pairs:
        require(k not in d, "duplicate JSON key")
        d[k] = v
    return d


def reject_nonfinite(_):
    raise ValueError("nonfinite JSON")


def finite_float(text):
    result = float(text)
    require(math.isfinite(result), "nonfinite JSON float")
    return result


def parse_native(raw):
    require(type(raw) is bytes and 0 < len(raw) <= BODY_CAP, "response byte cap")
    try:
        data = json.loads(raw.decode("utf-8", "strict"), object_pairs_hook=duplicate_free,
                          parse_constant=reject_nonfinite, parse_float=finite_float)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError("invalid native JSON") from exc
    require(type(data) is dict and len(data) == len(RESPONSE_FIELDS) and
            set(data) == RESPONSE_FIELDS, "native response fields")
    return data


def exact_int(value, expected):
    return type(value) is int and value == expected


def check_settings(settings, expected_settings, body):
    # Full expected settings are supplied by an inert independent witness.
    # Actual exact runtime settings cannot be certified from this synthetic input.
    require(type(settings) is dict and len(settings) == len(SETTINGS_FIELDS) and set(settings) == SETTINGS_FIELDS and
            type(expected_settings) is dict and len(expected_settings) == len(SETTINGS_FIELDS) and
            set(expected_settings) == SETTINGS_FIELDS, "effective settings schema")
    require(canonical(settings) == canonical(expected_settings), "effective settings differ")
    for key in ("seed", "n_predict", "max_tokens", "n_probs"):
        target = body["n_predict"] if key == "max_tokens" else body[key]
        require(exact_int(settings.get(key), target), "effective integer setting")
    require(type(settings.get("temperature")) in (int, float) and settings["temperature"] == 0,
            "effective temperature")
    for key in ("stream", "grammar_lazy", "ignore_eos"):
        require(settings.get(key) is False, "effective disabled flag")
    require(settings.get("grammar") == body["grammar"] and settings.get("stop") == [] and
            settings.get("preserved_tokens") == [] and settings.get("lora") == [] and
            settings.get("speculative.types") == "none", "effective grammar/stop/speculative settings")


def verification_plan(plan, token_witness):
    """Post-observation witness binding; not a pre-generation prediction."""
    require(type(token_witness) is dict and len(token_witness) <= CAP and
            all(type(k) is int and 0 <= k < 1000000 and type(v) is dict and len(v) == 3 and
                set(v) == {"eog", "control", "piece"} and type(v["eog"]) is bool and
                type(v["control"]) is bool and type(v["piece"]) is bytes and len(v["piece"]) <= RAW_CAP
                for k, v in token_witness.items()), "inert token witness")
    normalized = [{"id": k, "piece_hex": token_witness[k]["piece"].hex(),
                   "eog": token_witness[k]["eog"], "control": token_witness[k]["control"]}
                  for k in sorted(token_witness)]
    return {"schema": "smol-native-inert-verification-plan-v1.1",
            "request_plan_sha256": sha(canonical(plan)),
            "expected_settings_sha256": plan["expected_settings_sha256"],
            "token_witness_sha256": sha(canonical(normalized)),
            "launch_allowed": False, "actual_runtime_proof": False}


def check_inert_native_response(case, order, arm, *, expected_identity, observed_identity,
                               prompt_witness, request_id, raw_response, expected_settings, token_witness,
                               receipt_binding):
    """Check raw native JSON shape with independently supplied inert pieces/EOG.

    No actual transport/process, tokenizer, identity or receipt authorization.
    On unsupported or inconsistent evidence, raise; no route promotion.
    """
    plan = build_native_hold_plan(case, order, arm, expected_identity=expected_identity,
                                  observed_identity=observed_identity, prompt_witness=prompt_witness,
                                  request_id=request_id, expected_settings=expected_settings)
    verification = verification_plan(plan, token_witness)
    prompt_ids = plan["body"]["prompt"]
    binding_fields = {"scope", "request_id", "request_sha256", "plan_sha256", "raw_response_sha256",
                      "expected_settings_sha256", "token_witness_sha256", "verification_plan_sha256"}
    require(type(receipt_binding) is dict and len(receipt_binding) == len(binding_fields) and
            set(receipt_binding) == binding_fields, "inert receipt binding schema")
    require(type(receipt_binding["scope"]) is str and receipt_binding["scope"] == "synthetic-inert" and
            type(receipt_binding["request_id"]) is str and receipt_binding["request_id"] == request_id,
            "inert receipt scope/request ID")
    require(type(raw_response) is bytes and 0 < len(raw_response) <= BODY_CAP, "response byte cap")
    for key, expected in (("request_sha256", plan["body_sha256"]), ("plan_sha256", sha(canonical(plan))),
                          ("raw_response_sha256", sha(raw_response)),
                          ("expected_settings_sha256", plan["expected_settings_sha256"]),
                          ("token_witness_sha256", verification["token_witness_sha256"]),
                          ("verification_plan_sha256", sha(canonical(verification)))):
        require(hash_ok(receipt_binding[key]) and receipt_binding[key] == expected, "exact inert receipt binding")
    data = parse_native(raw_response)
    check_settings(data["generation_settings"], expected_settings, plan["body"])
    require(exact_int(data["index"], 0) and exact_int(data["id_slot"], 0) and
            data["stop"] is True and data["truncated"] is False and
            type(data["model"]) is str and data["model"] == MODEL_ALIAS and
            data["stopping_word"] == "", "native final scope")
    require(type(data["has_new_line"]) is bool and type(data["prompt"]) is str and
            len(data["prompt"]) <= BODY_CAP and type(data["tokens_cached"]) is int and
            0 <= data["tokens_cached"] <= CONTEXT, "native final metadata")
    ids = data["tokens"]
    valid_ids(ids, CAP, observed_identity["vocab_size"])
    require(exact_int(data["tokens_predicted"], len(ids)) and
            exact_int(data["tokens_evaluated"], len(prompt_ids)), "native token counts")
    timings = data["timings"]
    require(type(timings) is dict and len(timings) == len(TIMING_FIELDS) and
            set(timings) == TIMING_FIELDS, "native timing schema")
    require(exact_int(timings["cache_n"], 0) and
            exact_int(timings["prompt_n"], len(prompt_ids)) and
            exact_int(timings["predicted_n"], len(ids)), "native no-cache/count witness")
    require(all(type(timings[k]) in (int, float) and 0 <= timings[k] and
                (type(timings[k]) is int or math.isfinite(timings[k]))
                for k in TIMING_VALUES), "native timing nonnegative finite values")
    require(set(token_witness) == set(ids), "inert token witness IDs")
    eog = [i for i, token in enumerate(ids) if token_witness[token]["eog"]]
    stop = data["stop_type"]
    if stop == "eos":
        require(bool(ids) and eog == [len(ids)-1] and token_witness[ids[-1]]["piece"] == b"",
                "EOS must include exact terminal empty EOG")
        content_ids = ids[:-1]
        finish = "complete"
    elif stop == "limit":
        require(not eog and len(ids) == CAP, "unsupported short/native limit")
        content_ids = ids
        # Compiler length classification is incomplete only; retain generic
        # native limit and do not assert its underlying coalesced cause.
        finish = "length"
    else:
        raise ValueError("unsupported native stop type")
    require(all(not token_witness[i]["control"] and not token_witness[i]["eog"] for i in content_ids),
            "unexpected control token")
    decoded = b"".join(token_witness[i]["piece"] for i in content_ids)
    require(type(data["content"]) is str and len(data["content"]) <= RAW_CAP, "content bound")
    try:
        content = data["content"].encode("utf-8", "strict")
    except UnicodeError as exc:
        raise ValueError("native content UTF-8") from exc
    require(len(decoded) <= RAW_CAP and content == decoded, "native decoded bytes mismatch")
    if stop == "eos":
        options = compile_request(case, order, arm)["options"]
        require(content in {x["id"].encode("ascii") for x in options},
                "native EOS grammar contradiction")
    trace = observe_proposal(case, order, arm, raw=content, capture_complete=True,
                             finish=finish, output_tokens=len(ids))
    return {"schema": "smol-native-inert-receipt-v1.1", "scope": "synthetic-inert",
            "launch_allowed": False, "actual_runtime_proof": False,
            "request_id": request_id, "request_sha256": plan["body_sha256"],
            "raw_response_sha256": sha(raw_response), "native_limit_reason_unknown": stop == "limit",
            "plan_sha256": sha(canonical(plan)),
            "expected_settings_sha256": plan["expected_settings_sha256"],
            "token_witness_sha256": verification["token_witness_sha256"],
            "verification_plan_sha256": sha(canonical(verification)),
            "raw_response_bytes": len(raw_response), "native_stop_type": stop,
            "observed_token_ids": list(ids), "trace": trace}
