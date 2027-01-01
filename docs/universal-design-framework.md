# Universal design framework: Rand criteria, deterministic gates, keep-or-revert

How the Paul Rand suite ported into AgentTools on 2026-12-31 composes into one
design method usable by Muse, Patch, Codex, or any other agent — and where its
guardrails and honest limits are.

Skills: [paul-rand-design](../.agents/skills/paul-rand-design/SKILL.md) ·
[rand-svg-logo-pipeline](../.agents/skills/rand-svg-logo-pipeline/SKILL.md) ·
[design-laws-and-failure-modes](../.agents/skills/design-laws-and-failure-modes/SKILL.md) ·
[karpathy-ralph-casino-ux](../.agents/skills/karpathy-ralph-casino-ux/SKILL.md).
Evidence: [evals/paul-rand-logo](../evals/paul-rand-logo/README.md).
Provenance: user-built suite, MIT with attribution to Jared / MarketingPip;
Rand material paraphrased from his published writings, Karpathy loop credited
to Andrej Karpathy, Ralph loop to Geoffrey Huntley. See
[THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md).

## The stack, top to bottom

1. **Judgment — Rand's principles.** Form and content are one; simplicity is a
   by-product, not a starting style; play instinct under defined limits; a
   logo identifies, it does not sell (avoid literal cliché); contrast over
   matching; visual-verbal integration; reject trendiness. Mechanics: optical
   weight compensation, modular containment, radical element economy, earned
   continuity with an emotional hook, active negative space + spot color,
   human warmth against strict structure. Present deductively: problem ->
   audit conventions -> reveal idea -> geometry/rules -> mono+scale proof ->
   applications -> ONE recommendation, no option dump.
2. **Qualitative rubric — Rand's 7 criteria** (*Logos, Flags, and
   Escutcheons*, AIGA, 1991), 0-10 each, /70: Distinctiveness, Visibility,
   Useability (adaptability), Memorability (3-second glance recall),
   Universality, Durability (simplicity), Timelessness. Mandatory alongside
   the mechanical score, because distinctiveness/memorability/universality/
   timelessness have no mechanical proxy. Known gap: no calibration anchors
   or blind inter-rater protocol yet, so /70 alone is vibes.
3. **Deterministic backpressure — 6 gates + scalar M.** Implemented in
   `rand_svg_pipeline.py`; all IoU on binarized 512x512 foreground masks.

   | Gate | Pass condition |
   | --- | --- |
   | `one_color` | mono IoU >= 0.72 and reversed IoU >= 0.90 |
   | `fax_channel_loss` | fax-simulation IoU >= 0.78 |
   | `micro_scale` | 16px IoU >= 0.58 and 24px IoU >= 0.70 |
   | `blur_survival` | Gaussian blur sigma=8 IoU >= 0.60 |
   | `svg_economy` | 0 gradients/fx and <= 14 primitives |
   | `wcag_3_to_1` | min WCAG contrast >= 3.0:1 |

   `M = max(0, 0.22*economy + 0.20*one_color + 0.20*fax + 0.18*micro +
   0.12*blur + 0.08*contrast - balance_penalty)`, weights asserted, not
   calibrated against human recall. Production targets: M >= 88, fax >= 0.90,
   16px >= 0.60, |center-of-mass offset| <= 1.0%. M is compensatory
   (gate-failing controls scored 79-89), so the gates are the hard part.
4. **Iteration — Karpathy keep-or-revert loop.** Lock three primitives before
   editing: (1) one editable surface per iteration (geometry / type / color /
   grid / copy-hook), (2) one scalar metric committed in advance (M, or /70
   where M does not apply), (3) a fixed trial budget (3-5 rounds, stop early
   on gates-pass + diminishing returns). Cycle: hypothesize one
   reduction/contrast move -> edit only that surface -> run gates -> keep
   **only if M increases and all gates pass**, else clean revert + log the
   experiment. The same loop tunes engagement mechanics in the casino skill,
   with an adversarial Goodhart/ethics audit added — and, for real-money
   play, certified math is never the editable surface.
5. **Execution — Ralph fresh-context loop.** Read disk state -> pick one
   atomic task -> apply backpressure gates -> commit or revert and exit. In
   AgentTools this is [bounded-task-loop](../.agents/skills/bounded-task-loop/SKILL.md)
   (ledger, attempt budget, `scripts/gate.py`, Huntley attribution); the
   design skills defer to it instead of re-specifying it.
6. **Heuristics + failure laws.** `design-laws-and-failure-modes` (Hick,
   Fitts, Jakob, Tesler, Three-Click-as-heuristic; Murphy, Campbell, Little)
   audits the surface the mark/mechanic lives on, before and after engagement
   mechanics are added. Campbell's Law is the standing warning for M itself.

## How it composes with AgentTools

- **Operator prompt** ([RUN-ANY-TASK.md](../RUN-ANY-TASK.md)): the framework
  is a skill set, not extra permission. The operator still defines the
  outcome and proof first; design work then routes to these skills, with
  gates/M as the acceptance check and unavailable checks labeled, not faked.
- **Evals** ([evals/README.md](../evals/README.md) protocol): freeze model,
  task, budget; blind labels; deterministic artifact checks authoritative.
  The logo family is the worked example: paired baseline-vs-skill arms,
  blind scoring, denominators and nulls reported
  ([evals/paul-rand-logo](../evals/paul-rand-logo/README.md): round 1 mean
  M 70.89 -> 89.05, all-gates 0/5 -> 3/5; after one gate-feedback revision
  5/5 all-gates vs 0/5 baseline; n=5, one model, scorer is the suite's own
  gates — proves gate-passing robustness, not aesthetic superiority).
- **Bounded task loop**: multi-round design iteration runs inside the ledger/
  budget/gate discipline; a design round is one atomic task with M+gates as
  its completion evidence, and reverts are recorded, not hidden.
- **Adjacent skills**: `game-studio-qa` and `browser-user-journeys` execute
  UX audits that design-laws supplies heuristics for; `production-studio`
  owns packaging/handoff beyond the pipeline's versioned-folder rules;
  `spec-driven-tdd` can express gates as Gherkin; `skill-portability-audit`
  covers porting this family to other hosts.

## How each agent uses it

- **Muse / Patch / any full-checkout agent:** read the skill matching the
  job (`paul-rand-design` for judgment/critique, `rand-svg-logo-pipeline`
  for making/scoring marks, `design-laws-and-failure-modes` for UX audit,
  `karpathy-ralph-casino-ux` for engagement mechanics), install the pinned
  pipeline deps in a venv, run gates before claiming a mark works, and log
  keep/revert decisions. Proof over claims: attach M, gate table, and proof
  sheet, not adjectives.
- **Restricted hosts / no-exec agents:** the principles, /70 rubric, and
  design laws are prose and travel anywhere; M/gates do not. Label scores
  unrun and hand the SVG pair to an exec-capable agent or human with the
  scorer command from the eval README.
- **Humans:** the /70 rubric + proof sheet (color/mono/reversed/fax/blur/
  16px) is the review surface; gates replace "looks fine on my monitor".

## Casino / Ontario AGCO guardrails

Engagement mechanics are sorted legal / outside-only / banned for Ontario
real-money play in the casino skill's AGCO section, which is normative for
this framework: no auto-play/turbo/slam-stop, >=2.5s spin floor, no
engineered near-misses, no celebration on returns <= wager, no uncertified
multipliers or hidden pity, net CAD position visible, reality checks/limits/
self-exclusion/19+/KYC never bypassed by attract mode or frictionless
re-entry. Free/arcade/outside-Ontario play may use the full playbook; Ontario
real-money work may not, and a foreign licence does not change that. This is
a design guardrail summary, not legal advice or certification.

## Improvement backlog (from the 2026-12-31 deep dive, impact-ranked)

1. SVG sanitizer + WeasyPrint `url_fetcher` lockdown before auditing
   untrusted marks (currently: trusted SVG only).
2. Fix audit blindness: parse `style`/CSS classes, `rgb()`/named/alpha
   colors; count `<use>`/`<image>`/`<script>`; use path-command complexity.
3. DOM-based mono derivation + inversion (replace regex string surgery);
   validate mono<->color correspondence.
4. Ship or retire the original reference marks (Kestrel/KOVA/VGood have no
   source SVGs; currently labeled illustrative).
5. Calibrate M weights against human recall; area-weighted contrast; /70
   anchor examples + blind judging protocol; larger paired eval (more
   briefs, repeated samples, independent judge).
6. Bundle/pin fonts; proof-sheet text wrapping; subprocess timeouts +
   stderr capture; implement or de-scope GIF/card/signage/zip exports;
   JSON-serializable results; CLI entry point.
7. Full citations/DOIs for casino-psychology sources.

Done in this port: casino skills merged (subset folded into superset), AGCO
section added, frontmatter normalized to the repo contract, pinned
requirements + fixture tests, paired eval family shipped, Karpathy/Huntley
credited.
