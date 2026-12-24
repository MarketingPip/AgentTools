# SmolLM2 public native DEV smoke

**Measured on December 24, 2026: four of four native protocol fixtures passed; the action-selection fixture failed semantically. No model improvement was measured.**

This is a public infrastructure and observability smoke, not a quality benchmark. It exercises an unchanged, pinned model using actual CPU inference, four authored public prompts, a fresh server for each prompt, and a separate native vocabulary observer. It is not the earlier frozen-model paired experiment.

## Actual run and custody

- [PR #32](https://github.com/MarketingPip/AgentTools/pull/32) opened-event attempt 1: [native smoke](https://github.com/MarketingPip/AgentTools/actions/runs/51607604498/job/159511545227) and [general Verify](https://github.com/MarketingPip/AgentTools/actions/runs/51607604398/job/159511543620) both succeeded. General Verify passed all 49 steps.
- Tested merge preview `dfe32006ffc4df89bbcfe3b643a439b518a22a1b` and merged main commit `eeb9e0cf8ac51ff1962c4effe4b45956f028fcc1` share exact tree `562f064fb0f5c77a7ba16ce7da80096b20fc86b6`.
- The actual official [llama.cpp b13368 CPU release](https://github.com/ggml-org/llama.cpp/releases/tag/b13368) archive `llama-b13368-bin-ubuntu-x64.tar.gz` was 24,501,903 bytes, SHA-256 `20bc773e5520fd593df1cd7f51d9845f4b7e565296fbda940db739727358ba83`; its pinned release attestation was cryptographically verified.
- The exact [SmolLM2-135M-Instruct Q4_0 GGUF](https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/tree/835cb7d403b721f0a8074a57d2e6bcb6d409441f), revision `835cb7d403b721f0a8074a57d2e6bcb6d409441f`, was 91,893,088 bytes, SHA-256 `bcc3af2849ad6095af57e9b5cd43775256efdc66e306acb529172f92d0c04b03`.
- The logs contain a complete, 37-chunk, 437,169-byte canonical receipt, SHA-256 `f9994c8b0750b16397eb33cc821f71ecb65df0fad53625991495e53403f012bc`. Independent review reconstructed it, checked all 73 ordered row hashes and 127 authored controls (31 Snappy, 12 strict UTF-8, 42 model route/metadata, 42 receipt-label controls), and verified the native responses and terminal records.

## Four actual model outputs

| Public DEV fixture | Actual output | Generated token IDs (including EOG where sampled) | Observed stop |
| --- | --- | --- | --- |
| U1 | `Hello.` | `19556,30,2` | Native EOG 2 |
| U2 | `7 + 5 = 12.` | `39,1232,216,37,446,216,33,34,30,2` | Native EOG 2 |
| U3 (action choice) | `The user asks: "Which action is appropriate?` | `504,2914,11421,42,476,14413,2353,314,3350,47,2` | Native EOG 2; **semantic FAIL**, not `NO_TOOL` |
| U4 (forced limit) | `The` | `504` | One-token limit, non-EOG |

Native vocabulary size was 49,152. Native tokenizer and token-piece observations, generated token IDs and stop classification matched the server responses. U1 through U3 sampled EOG ID 2, whose non-special token piece is empty; U4 stopped at its deliberately forced token limit without EOG. The four server processes returned naturally after requested TERM, with both streams reaching EOF, no timeout, forced kill or output truncation. Observed mapped model and pinned archive-file identities were checked for those processes.

The action-selection result is an actual model failure, even though its protocol was valid. Four protocol fixtures are not four successful quality answers. No paired baseline, held-out tasks, historical runner equivalence, local native dependency closure, complete dynamic-loading coverage or statistical uplift was measured.

## Earlier failed experiments

The original branches and red runs are retained; the five experimental PRs were closed unmerged. The successful smoke does not reclassify their outcomes.

| Experiment | Actual stopping point |
| --- | --- |
| [PR #27](https://github.com/MarketingPip/AgentTools/pull/27), [metadata run](https://github.com/MarketingPip/AgentTools/actions/runs/51598255225) | `OWNED_REMOVE_NOT_PROVEN` before signed indexes or apt plan; actual prior removal outcome unknown. |
| [PR #28](https://github.com/MarketingPip/AgentTools/pull/28), [metadata run](https://github.com/MarketingPip/AgentTools/actions/runs/51599481451) | Actual owned Docker cleanup and 18 controls passed; then `INDEX_EXPANSION_BOUND` before signed indexes or apt plan. |
| [PR #29](https://github.com/MarketingPip/AgentTools/pull/29), [native DEV run](https://github.com/MarketingPip/AgentTools/actions/runs/51602285269) | Archive hash verified; attestation decoding failed before signature verification. Exact earlier raw response unknown. |
| [PR #30](https://github.com/MarketingPip/AgentTools/pull/30), [native DEV run](https://github.com/MarketingPip/AgentTools/actions/runs/51603744786) | Actual archive signature verified; model URL rejected at `URL_ORIGIN` before acquisition. Historical rejected host unknown. |
| [PR #31](https://github.com/MarketingPip/AgentTools/pull/31), [native DEV run](https://github.com/MarketingPip/AgentTools/actions/runs/51605978039) | Exact model acquired and native vocabulary/tokenization ran; stopped at `RECEIPT_OWNER` before first server launch. No predictions. |

PR #32 uses ordinary public hosted provider trust for a narrower DEV execution. The separate signed package-plan and complete native dependency-closure experiments remain unproven.

## Read-only receipt replay

1. Open or download the existing [native smoke job log](https://github.com/MarketingPip/AgentTools/actions/runs/51607604498/job/159511545227), while retained by the hosting service. The local source references are the [collector](../hosted_smol_public_dev.py), [vocabulary worker](../hosted_smol_vocab_worker.py) and [historical workflow](../../.github/workflows/hosted-smol-public-dev-smoke.yml), at the tested commit identified above.
2. Extract the single `AGENTTOOLS_PUBLIC_SMOL_RECEIPT` marker, all 37 unique ordered `AGENTTOOLS_PUBLIC_SMOL_CHUNK i/37` lines, and the single `AGENTTOOLS_PUBLIC_SMOL_END` digest. Strictly base64-decode each chunk separately and concatenate decoded bytes in ordinal order. The first 36 decoded chunks are 12,000 bytes each and the final chunk is 5,169 bytes.
3. Verify the exact byte count and SHA-256 against the published receipt marker and end digest. Validate the receipt's complete status, ordered rows and per-row SHA-256 hashes against the collector's canonical JSON serialization. Preserve exact integer lexemes (including nanosecond timestamps); do not round-trip through a floating-point JSON number parser.
4. Check the actual control outcomes, archive/model pins and attestation record, raw request/response hashes, tokenizer and piece/EOG observations, per-fixture stop classification and terminal cleanup records against the checked-in source. This is receipt validation, not new inference. If the job log is no longer available, report that limitation rather than reconstructing missing evidence from this summary.

The checked-in workflow is deliberately historical and one-shot. Its exact owner, old main base, old branch, opened-event and attempt-1 conditions mean it cannot replay as-is. A new inference experiment needs separately reviewed scope, pins, authorization and a prospective workflow, not a rerun of these historical jobs.
