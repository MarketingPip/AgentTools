# Public DEV canonical paired payload candidate (offline source only)

Protocol pinned public main 051af25c55a3d2e2d84f40901820b42fd83dd26c: evals/prospective-system-role/README.md Git blob 2dfaa4de373681a3f6944d0fcf888fe24089d6b0 and prospective_role_aggregate.py 3fd6c318e0e3cf5133f50c9f2d9dcae45b75a075, exact connector source lines 11–39. System strings exact lines16–18, all-five route IDs lines13–15, exact ordered grammar expression line37 and ChatML line38. Historical grammar_public_dev/hosted_smol_public_dev.py af2c9ca260baaf148ca7ecf68f266b3d980bf1a4 line270 corroborates baseline ChatML shape, but previous historical unconstrained arm is not reused. The prospective public code is synthetic-only and rejects real tasks; this independent offline renderer copies only the pinned system/grammar/template expressions, never imports or bypasses synthetic validator, never launches anything.

Inputs: exact revised A task file SHA256 5525f01f115f0394520297fae91b735f3449c8326a1484e5579e53ab9c498c2c, B payload f9c7edd536d6f112cf2f4aaf9e5e0ddcbc3dbbb9a8c53b79483a41a650e5a006, B deterministic menu 0189438c9f0ec1af235dd153fc097bdbe37080159f30b1a30e837eb049d19bb2. Original reviewed task requests retained byte-exact, not rewritten or compressed. Availability/authorization flags independently read from each source payload; A explicit lists verified against actual menu status text. Every menu order independently recomputed with prior author seed:family_id:route SHA256 sorting; no expected route input, preserve same order/seed. Neither rubric, answer position nor heldout key is read by renderer. The shared compact descriptions and common default-every-action available/authorized plus explicit named exceptions preserve exact five per-route availability/authorization, including denied WEB_SEARCH and unavailable READ_FILE. No examples, answer fields, grammar mask or fallback. Both arms use singular identical shared raw UTF8 user payload and grammar; only pinned system text differs.

Frozen candidate worker-fixture.json contains exactly 8 entries with family_id, user_payload, grammar. No rubric, expected route, position, answer, or per-arm override. Only these fields (exact user, grammar decoded UTF8 bytes, family ID metadata) are eligible for a separately approved worker plan; renderer/receipt/source and author files are not worker inputs. A/B author files and independent labels untouched. This is neither independently frozen final corpus nor launch admission: root/evaluator must review canonical description semantics, byte hashes, separate key custody and freeze actual paired plan before any calls. No model/native tokenizer/route or task execution, no online data retrieval, no token estimate or model-quality claim.

## Exact source-only byte receipts

| family | user UTF8 B | baseline full ChatML B | treatment full ChatML B |
|---|---:|---:|---:|
| da-7c2 |337|466|512|
| da-b19 |409|538|584|
| da-4e6 |385|514|560|
| da-93f |445|574|620|
| b-01 |349|478|524|
| b-02 |414|543|589|
| b-03 |392|521|567|
| b-04 |435|564|610|

Fixed exact template+system overhead (full prompt minus user bytes): 129 baseline, 175 treatment. No extra system wrapper, examples, duplicate menu/status/arm strings. Grammar bytes separate from prompt; source-receipt.json records each raw user, grammar, and full prompt SHA256 plus byte lengths, not token counts. The exact native tokenizer with both complete prompts must independently enforce unchanged <=160 cap before any actual calls, no assumption of admission based on bytes. Native model/host/authorization gates remain HOLD.

## Verification

Offline `python -B render.py` verifies exact frozen fixture and receipt, eight unique source tasks, sixteen exact prompt bindings, source byte hashes, row shape, label-free menu and explicit statuses, raw grammar alternatives and system-only prompt delta. `python -B -m unittest -v test_render` passed 8 tests (including injected expected fields/arm override, missing/extra grammar, status mutation, request edit, duplicate/reordered family refusal). No historical or author runner executed. Candidate files SHA256:

- render.py 395fd9a29787216abdb9c698fc43efa2da0ecb144664b486c9632c2b26f2b22e
- worker-fixture.json 8bd2819dfe47fe32ff6e1a13876289bdba271693282a2a67243e7e10af68b38d
- source-receipt.json ff867e27169ec691855ebd72e8121d26bb46598e7833169b4ce67317f1ad8081
- test_render.py bea9c293fd67d6f83fd2aaf979731e7a12abb6110899fdec91dca72a91a3d7d7
