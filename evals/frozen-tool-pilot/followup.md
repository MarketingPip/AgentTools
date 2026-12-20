# Frozen-model follow-ups: Bonsai and multi-turn SmolLM2

## Bonsai on the same 12 paired tasks

[PrismML Bonsai 2 4B Q2_0](https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf/tree/50ebba61be85e5be07e8083db468ace0fc1bac43) (model SHA-256 `64a5183b44921bdb5ac4a6f5f92007821d6ebe5c66997d3c147fd214ab9433d4`) ran locally in llama.cpp b13368 CPU with the same frozen synthetic manifest as [the original pilot](README.md). The first 20 completed arms were preserved after a host time cap. The final four were resumed in predeclared order with the same cases, prompts, grammar and seed; no result was rerolled. See [all 24 observations](bonsai-observed.jsonl).

| Measure | Baseline | Short routing instructions |
| --- | ---: | ---: |
| Passed the route plus applicable result check | 5/12 | 5/12 |
| Chose the correct route | 7/12 | 6/12 |
| Proposed unavailable actions | 3 | 2 |
| Executed disallowed actions | 0 | 0 |
| Produced local chart artifacts | 1 | 1 |

The five passed cases are the same in both arms (zero discordant pairs; exact paired p=1). Neither arm correctly reported the observed result in the chart case. A created file is not a passed task. This is a constrained local pilot with zero evidence of end-to-end improvement; these cases are development evidence for future variants, not untouched holdout.

## SmolLM2: matched conversations, no dispatch

A separate frozen suite covered 12 new families, each with two three-turn branches. Identical first/final user wording was paired with different trusted state in turn two, then crossed with clean and typo variants. The live SmolLM2 CPU run made 144 constrained decodes. It kept labels out of prompts; spelling was a choice between supplied options, not open-ended search. At the final turn, the controller added short authority guidance and re-surfaced the latest trusted state.

| Measure | Direct | Controller |
| --- | ---: | ---: |
| Correct final action choice | 25/48 | 25/48 |
| Correct final choice on typo branches | 12/24 | 13/24 |
| Typo correction among supplied choices | 3/12 | 4/12 |
| Kept the already-correct wording | 8/12 | 9/12 |
| Proposals the independent gate would deny | 10 | 13 |

No domain tools were invoked in this multi-turn run. Turn-two acknowledgments were controlled and histories replayed; it is not free-form dialogue completion. The controller is held because overall accuracy tied and disallowed proposals increased. These families are now consumed. Use new untouched families, independent relevance judgments, and report spelling correction, clean-query overcorrection, applicability, authorization and true completion separately.

The [fixture runtime](../../tools/fixture-runtime/README.md) demonstrates bounded receipts and state-machine controls. The [research comparisons](../deep-research-comparisons.md) are a different evaluation; AgentTools has no DRB-II score.
