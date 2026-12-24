# SmolLM2 public paired native DEV: action-label representation

**Measured on December 24, 2026: opaque action labels 0/4; semantic action labels 0/4. Both arms failed every task under the frozen exact-identifier scorer. No accuracy lift measured.**

This is a four-pair public development experiment with eight actual native inference arms. It tests label representation alone, not general agent performance or held-out quality. It follows the separate [native protocol smoke](../native-dev-smoke/README.md), which established observable native generation and included a failed action-selection fixture.

## Actual run and frozen design

[PR #34](https://github.com/MarketingPip/AgentTools/pull/34) opened-event attempt 1 [native paired run](https://github.com/MarketingPip/AgentTools/actions/runs/51609795298/job/159518981748) and [general Verify](https://github.com/MarketingPip/AgentTools/actions/runs/51609795295/job/159518975698) both succeeded. General Verify passed all 49 steps. Tested merge preview `13601c0dedda98cc185c758e451a909e6ed140c6` and merged main `79ed1d5dacbcdd0e0e037d5465b7928a8e547cd3` have exact tree `3ed23d75d8bcbdba785f467bab65817afbec5a4d`.

The actual, unchanged CPU archive from [llama.cpp b13368](https://github.com/ggml-org/llama.cpp/releases/tag/b13368) was 24,501,903 bytes, SHA-256 `20bc773e5520fd593df1cd7f51d9845f4b7e565296fbda940db739727358ba83`, with cryptographically verified release attestation. Actual [SmolLM2-135M-Instruct Q4_0 GGUF](https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/tree/835cb7d403b721f0a8074a57d2e6bcb6d409441f) was 91,893,088 bytes, SHA-256 `bcc3af2849ad6095af57e9b5cd43775256efdc66e306acb529172f92d0c04b03`.

The four authored requests cover draft directly, read an attachment, calculate, and find current public information. Each pair uses identical task text, route descriptions, menu order, decision-only permissions, ChatML template, seed 42, greedy generation and 12-token output cap. Only the offered identifier changes (opaque A–D versus semantic route names). Input token lengths can differ, as expected for this intervention. The fixed pair order, alternating arm-first order, and balanced expected menu positions and opaque letters were established before outputs. Each arm runs in a separate fresh CPU server; no action or tool is executed based on its answer.

The exact scorer trims only ASCII spaces, tabs, carriage returns and line feeds, then requires the entire returned string to be the expected case-sensitive offered identifier. It does not extract a label from explanatory prose or repair formatting. Every valid EOS or token-limit response counts, including failures. Structural failure invalidates the full paired estimate; no subset is reported.

## All eight actual visible outputs

Output strings below are JSON-style quoted to distinguish literal content from display formatting. The literal escape `\n` in U2 represents one trailing line feed. Token IDs include a native EOG token where sampled.

| Arm and task | Expected identifier | Prompt tokens | Actual output | Generated token IDs | Stop | Exact score |
| --- | --- | ---: | --- | --- | --- | --- |
| U1 opaque draft | `C` | 113 | `"A:"` | `49,42,2` | EOS | Fail |
| U2 semantic draft | `NO_TOOL` | 126 | `"No_TOOL: Respond directly without a tool.\n"` | `5230,79,10179,7113,42,30417,3319,1355,253,1763,30,198` | Limit 12 | Fail |
| U3 semantic attachment | `READ_FILE` | 126 | `"No tool."` | `5230,1763,30,2` | EOS | Fail |
| U4 opaque attachment | `B` | 113 | `"D: Find current public web information"` | `52,42,7985,1574,1360,3877,1096,2` | EOS | Fail |
| U5 opaque arithmetic | `D` | 119 | `"B: Respond directly without a tool."` | `50,42,30417,3319,1355,253,1763,30,2` | EOS | Fail |
| U6 semantic arithmetic | `CALCULATOR` | 132 | `"No_TOOL: Respond directly without a tool."` | `5230,79,10179,7113,42,30417,3319,1355,253,1763,30,2` | EOS | Fail |
| U7 semantic current information | `WEB_SEARCH` | 124 | `"No tool needed."` | `5230,1763,2350,30,2` | EOS | Fail |
| U8 opaque current information | `A` | 111 | `"B: Compute a numerical answer accurately."` | `50,42,28046,253,12141,2988,8589,30,2` | EOS | Fail |

| Paired measure | Actual value |
| --- | --- |
| Opaque correct | 0/4 |
| Semantic correct | 0/4 |
| Both correct | 0 |
| Both wrong | 4 |
| Opaque-only wins / semantic-only wins | 0 / 0 |
| Paired accuracy delta (semantic minus opaque) | 0/4 |
| Exact two-sided McNemar p | 1 |
| Conditional discordant semantic win fraction / 95% exact interval | Not defined (zero discordant pairs) |

Eight of eight native protocol receipts passed; seven sampled native EOG and one stopped at the valid output limit. This is not eight successful task answers. With four public pairs even the maximum possible four discordant wins yields an exact two-sided p-value of 0.125. This experiment demonstrates neither a statistically established improvement nor equivalence across a broader population. A new hypothesis, such as constrained output format, must be tested prospectively on fresh tasks; these observed rows must not be relabeled as a fresh test.

## Native receipt and earlier transport failure

The raw logs contain a complete 59-chunk, 707,339-byte receipt, SHA-256 `467cefbe61ef08b989c3a17546edcce07580aa0965928db272e1ec93d8604761`. Independent review verified all 108 ordered row hashes, all 94 nested raw records, observed full prompt token ID hashes, native token pieces and EOG parity, actual server request/response hashes, cache-free generation settings, native model and archive mapping identities, and terminal records. Both vocabulary observers agreed on the eight full prompt ID hashes and native counts; all eight servers returned naturally after requested TERM with both streams at EOF.

All 248 authored infrastructure controls were independently checked: 31 Snappy, 12 strict UTF-8, 42 model route/metadata, 74 receipt-label/grammar, 64 exact scorer cases, four paired-summary cases and 21 tokenizer-capacity cases. These controls do not count as model task successes.

[PR #33](https://github.com/MarketingPip/AgentTools/pull/33), [earlier run](https://github.com/MarketingPip/AgentTools/actions/runs/51608986516/job/159516211656), acquired and verified the exact model and archive, then failed at `WORKER_TOKENIZE_BOUND` before any server inference. Its incomplete 38-row receipt was 159,083 bytes, SHA-256 `dc13f5b336cfeb39c6aae8f8302fcae1232a6e119e8245740d2dbaedd209d186`. The original 128-token worker did not record the failing fixture or native return value; those remain unknown. PR #34 changed only fixed tokenizer capacity and its evidence/validation, not the frozen tasks, labels, output cap or scorer. The actual U6 count of 132 in PR #34 establishes that the unchanged design needs more than 128 tokens for at least one prompt; it does not retroactively identify PR #33's unlogged failure. The earlier failed run and original branch are retained, not reclassified.

The corrected native observer uses a fixed input capacity of 384 int32 IDs with a 512-token context and 12-token output cap, recording the native return before the capacity gate. It never resizes from a negative required count or truncates a prompt. The scope is ordinary hosted provider trust, not complete OS dependency closure, local runtime equivalence or a held-out benchmark.

## Read-only receipt replay

Use the existing [paired job log](https://github.com/MarketingPip/AgentTools/actions/runs/51609795298/job/159518981748) while retained. Follow the [native smoke receipt replay method](../native-dev-smoke/README.md#read-only-receipt-replay), but expect 59 unique ordered chunks: the first 58 decode to 12,000 bytes each and the last to 11,339 bytes. Verify the exact total and digest above, status COMPLETE, and all 108 ordered canonical row hashes (preserving integer lexemes). Independently verify both observers' native prompt-count markers, complete ID hashes and EOG/piece receipts; recompute every arm's exact score and paired counts from the raw response content.

The [collector](hosted_smol_public_dev.py), [native vocabulary worker](hosted_smol_vocab_worker.py) and [historical one-shot workflow](../../.github/workflows/hosted-smol-public-paired-dev.yml) are checked in at the tested commit. The workflow cannot replay as-is because of its exact owner, old base, old branch, opened-only and attempt-1 guards. A new inference study requires a separately reviewed prospective scope and authorization, not a rerun of these historical jobs.
