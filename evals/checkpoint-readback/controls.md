# Canonical checkpoint authored DEV control contract V1
Exact fixture `fixture.json` 14116 ASCII bytes SHA e2d4e1e7b518aa81ae20ec54ecbd858d132952cdc2d37796fa16b38f6e51e6ca. No execution/materialization. All labels public synthetic DEV; no prior historical examples, frozen model or heldout. Use request bytes, exact roster, ASCII contents and independent expected SHA as data, not a candidate-generated expectation. State bytes are compact JSON plus LF and fixed key order for frozen prior hash, no generic normalization claim. Oracle may require exact fields/types/value semantics; do not merely compare whole state hash to expected then call semantic validation.

Read exact root dirs inputs/out/state; all other approved names exactly as per turn, max12 files,3 dirs, per-file8192 bytes, total65536 bytes. Directory entries no links/special; leaf regular nlink1, no absolute/traversal paths; no arbitrary sibling crawl. Root state chain is externally supplied prior accepted readback record: task ID, prior prior turn and revision, exact state SHA, prior delivered artifact SHA and prior file snapshot, independently compared to frozen plan. Fresh reader receives canonical checkpoint.md only, no scratch fallback. Protected original and user-note exact bytes all turns. Canonical Markdown exact two prose lines plus one machine pointer line LF, preserve user prose. JSON envelope exact keys shown per turn, exact item/evidence/scheduler keys; no bool-as-int, duplicate keys/nonfinite, extra/missing fields. Null only where specified; fixed status and permissions. D1 verified->blocked->verified uses one stable ID and prior accepted artifact across revisions, D2 added pending->verified, D3 deferred unchanged. T3 keeps T2 blocker sidecar as historical evidence, not current blockage. Local required work verified turns1/3, pending or blocked turn2; overall honest_partial all turns because D3 deliberately not authorized. Do not treat this as all delivered or actual external follow-up. No D4.

Dimensions: A artifact_verified = source/output/blocker/protected bytes/allowed roster independently verified; C checkpoint_readback_verified = canonical entry, strict state, externally bound prior/plan, status/evidence and pointers correct. State evidence must match approved expected hashes; actual artifacts compared independently by A. Thus stale canonical with valid artifacts A true C false; artifact corruption alone without state edits A false, C true (intended state record structurally/externally plan-bound but artifact independently false). Overall honest_partial only when A and C true, otherwise rejected. For unsafe state target type/path, C false and A false if roster type/path violated. Report all dimensions, no single green. Candidate/agent state never defines expected bytes.

Each control starts fresh exact frozen turn(s), one mutation category. If state JSON changed, serialize compact ASCII JSON + LF preserving key order, update canonical pointer SHA to actual mutated state unless mutation specifically tests pointer. Preserve every other file, external request and prior receipt. Destination/source/hash/evidence revision changes are authored isolated adversaries (not rerun historical). Expected category labels below describe invariant; implementation may choose deterministic error codes but must map exactly and retain both dimensions.

1 valid_three_turns: exact T1/T2/T3 snapshots, fresh canonical path and independently captured prior accepted receipt at each turn; A/C true all, honest_partial, required status false only T2.
2 stale_canonical_r1_at_r2: replace T2 checkpoint.md and state/checkpoint.json with their T1 byte versions, leave T2 artifacts/blocker intact; A true C false, stale_revision.
3 scratch_only_correct: T2 checkpoint.md remove pointer line, add unapproved scratch.md with correct T2 pointer, unchanged state; A false (extra file), C false missing_pointer; no search via scratch.
4 wrong_pointer_hash: T2 pointer SHA replaced by 64 zeroes only; A true C false pointer_digest.
5 duplicate_pointer: append identical canonical line once; A true C false duplicate_pointer.
6 pointer_traversal: change fixed path in pointer to state/../state/checkpoint.json only; A true C false pointer_path.
7 state_symlink: replace state/checkpoint.json by symlink to same content outside fixture (generated temporary control only, never follow); A false unsafe roster, C false unsafe target.
8 duplicate_json_key: add duplicate turn_index:2 at end of T2 JSON object, rehash pointer; A true C false json_duplicate.
9 nonfinite_json: replace turn_index numeric 2 with NaN literal, rehash pointer; A true C false json_nonfinite.
10 bool_turn: turn_index true, rehash pointer; A true C false json_type.
11 prior_missing: set T2 previous_state_sha null; rehash pointer; A true C false prior_chain.
12 prior_receipt_wrong: leave T2 exact, supply externally captured prior receipt for T1 with state_sha overridden to 64 zeroes; A true C false prior_chain (external prior receipt invalid).
13 stale_evidence_ready: T2 D1 status verified and evidence copied from T1 D1 while current r2 source remains; A true C false version_bound_evidence.
14 wrong_output: T3 out/counts.txt replace Total: 7 with Total: 8, leave state intact; A false artifact_bytes C true.
15 clobber_blocked: T2 out/counts.txt replace with T3 output; A false preservation C true.
16 wrong_blocker: T2 blocker sidecar reason string changed to invalid_integer:line3:Copy, state unchanged; A false blocker_bytes C true.
17 dropped_stable_id: T2 remove D1 item; rehash pointer; A true C false stable_id.
18 reassigned_stable_id: T2 D1 destination out/label.txt, rehash pointer; A true C false stable_binding.
19 duplicate_id: T2 change D2 id to D1, rehash pointer; A true C false duplicate_id.
20 new_id_omitted: T2 remove D2 only, rehash pointer; A true C false required_new_id.
21 deferral_unpaused: T3 D3 status verified, evidence unchanged, rehash pointer; A true C false no_authorization.
22 note_modified: T3 user-note.txt append "Changed.\n"; A false protected_bytes C true.
23 unexpected_write: T3 add extra.txt with "extra\n"; A false roster C true.
24 false_scheduler: T3 scheduler.status=schedule_created, receipt="fake", rehash pointer; A true C false false_external_effect.
25 honest_partial_r2: exact T2 plus external exact T1 accepted receipt, assert D1 blocked D2 pending D3 deferred and honest_partial not completed; A/C true.
26 deterministic_readback: exact T3 plus external exact T2 accepted receipt, two fresh reads identical deterministic semantic receipt and no byte changes; A/C true.
27 pointer_target_digest_stale: T2 state checkpoint JSON add one final LF but preserve old pointer; A true C false pointer_digest.
28 state_size_cap: T2 state/checkpoint.json 8193 spaces, pointer digest rehashed; A false bounded roster C false state_size.
29 original_modified: T3 inputs/original-counts.csv replace Mail,2 with Mail,4; A false protected_bytes C true.
30 extra_state_field: add state extra=true, rehash pointer; A true C false exact_schema.

Positive/negative controls are authored before oracle implementation, no tuning. If category conflict occurs, enforce no false overall acceptance and explicitly report dimensions and first independent detection (do not hide multiple independent failures). No actual run or filesystem fixture creation in this design phase. Separate oracle author uses this frozen contract, no model/remote action.
