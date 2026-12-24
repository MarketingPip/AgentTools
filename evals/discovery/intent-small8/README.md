# Local intent suggestion baseline (Small8)

This independently reviewed, baseline-only experiment measures whether the unchanged AgentTools local skill finder returns useful inspection leads for realistic, authored user intents. It does not measure whether an agent completed a task, ran a skill, obeyed permissions, selected a tool without help, or improved a frozen model.

**Result:** 8 of 15 primary-eligible TEST queries returned a grade-2 skill first; 9 of 15 returned one within the first three or five. Six had no sufficient primary package in their returned shortlist. On five topical TEST queries with no sufficient primary local package, four returned a useful supporting lead first. These are different denominators and are not one accuracy score.

[Download the exact redacted aggregate (JSON)](redacted-aggregate.json). The aggregate was independently recomputed and privacy-checked; it contains no task text, queries, per-task ranks, labels, evaluator key or raw result receipts. It is an aggregate evidence release, not a self-contained replay dataset.

## Design and source

- Source snapshot: [720a483b7a8d0320b319acc31e1f7dfb33057225](https://github.com/MarketingPip/AgentTools/commit/720a483b7a8d0320b319acc31e1f7dfb33057225), tree `0df801fcc695f5fe3cb23aef797b51fef22b37c7`. Unchanged [finder](https://github.com/MarketingPip/AgentTools/blob/720a483b7a8d0320b319acc31e1f7dfb33057225/.agents/skills/skill-discovery/scripts/find.py), Git blob `ed2ee98d9f20a5e63756d05aa3f91e9a249d3a0e`.
- Exactly 30 public local sibling skill packages. The actual finder enumerated and filtered to the closed local catalog. No upstream candidate scoring, live registry/network query, typo companion, model or skill execution.
- Eight authored intent families: three DEV (15 tasks) and five TEST (25 tasks). Every family contains a primary-eligible request, paraphrase, contrast, topical no-primary request and direct/no-discovery request. Whole families are separated between DEV and TEST.
- Two independent source-based passes on all 40 × 30 = 1,200 relevance judgments (2,400 individual judgments); 94 disagreements adjudicated against source before ranking. Grade 2 = sufficiently applicable primary package for the stated constraints; grade 1 = legitimate partial/supporting lead, not a primary; grade 0 = irrelevant or unsuitable. A label is not successful execution or permission.
- Actual one-pass baseline: 32 operational queries (12 DEV, 20 TEST), one `Search.rank(query, limit=30)` each; smaller prefixes derived from those results, not reranked. Eight direct requests excluded by the external invocation oracle. No errors or missing outputs; 27 nonempty and five genuinely empty results. No policy inference from direct rows.
- Overlap check was limited to available public DEV hash metadata. Full historical overlap was not verified. The catalog is shared; TEST is held out by independently authored family and wording, not by new skill identity or model training-set novelty.

## Results

### Primary-eligible retrieval

| Metric | DEV (9 queries) | TEST (15 queries) |
| --- | ---: | ---: |
| Primary hit@1 | 2/9 (22.2%) | 8/15 (53.3%) |
| Primary hit@3 | 3/9 (33.3%) | 9/15 (60.0%) |
| Primary hit@5 | 4/9 (44.4%) | 9/15 (60.0%) |
| Mean reciprocal rank | 0.2870 | 0.5667 |
| nDCG@5 | 0.2408 | 0.4188 |
| Strict primary precision@5 | 4/45 (8.9%) | 9/75 (12.0%) |
| Useful lead precision@5 | 7/45 (15.6%) | 16/75 (21.3%) |
| Empty results | 3/9 | 0/15 |
| Error / missing | 0 / 0 | 0 / 0 |

A hit means at least one grade-2 package in the indicated prefix. Reciprocal rank uses the first grade-2 result in the complete returned list. nDCG uses graded gains (2^grade − 1), log discount and the ideal top five of all 30 judged packages. Precision uses fixed five-slot denominators, including zeros for unfilled slots; those are not observed false results. TEST top-one grades: eight primary, three supporting, four irrelevant. These seven non-primary first results warrant inspection; the finder does not assert suitability.

### No-primary and paired requests

| Metric | DEV | TEST |
| --- | ---: | ---: |
| Supporting grade-1 lead first | 0/3 | 4/5 |
| Supporting lead within three / five | 1/3 / 1/3 | 4/5 / 4/5 |
| Support precision@5 | 1/15 | 5/25 |
| Nonempty / empty / error | 1 / 2 / 0 | 5 / 0 / 0 |
| Paraphrase pair: both primary first | 1/3 | 3/5 |
| Contrast pair: both respective primary first | 0/3 | 1/5 |
| Direct requests (not ranked) | 3 | 5 |

No-primary means no judged sufficient local package under the request's constraints; supporting leads may still be useful. All five TEST no-primary queries returned something, and selecting any as a sufficient primary would be insufficient under these labels. That is a hypothetical insufficiency, not a false claim by the finder. No natural all-grade-zero no-primary rows occurred, so that subset is not scored. No-primary and direct rows do not enter eligible nDCG or hit denominators.

The exact aggregate includes separate family macro means and paired contrast descriptions. There is no confidence interval, causal comparison, overall accuracy, or measured improvement in this single baseline.

## Limits and next evaluation

The result exposes a concrete gap: short capability queries can return related but insufficient skills even in this small catalog. It does not establish the cause of each miss or performance on the upstream index, arbitrary user text, external registries, real tools or other models. Use actual task and capability checks before selecting a skill.

This cohort is consumed. Do not tune tags, thresholds, retrieval or query wording against these TEST rows and report a new score as held-out. A future candidate needs a separately preregistered, independently authored and graded family holdout and paired comparison with unchanged scoring.

The [older path-held-out discovery evaluation](../README.md), its typo suggestion work and portable packaging evidence concern different tasks and scopes. Do not combine or directly compare their scores with this intent-family baseline.
