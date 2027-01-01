---
name: karpathy-ralph-casino-ux
description: Apply behavioral game-UX psychology (variable-ratio reinforcement, near-miss framing, losses disguised as wins, endowed progress, goal-gradient loops) with Karpathy keep-or-revert tuning and Ralph fresh-context execution, under Ontario AGCO guardrails for real-money play. Use when designing, auditing, or tuning reward loops, loot/gacha, streaks, onboarding, or retention mechanics.
---

# Karpathy + Ralph Casino UX

A framework for applying behavioral psychology ("the Casino effect") and real-world viral/arcade mechanics to games, apps, sales funnels, and mall cabinets, paired with two complementary iteration loops: the **Karpathy Loop** (bounded single-metric experiment hill-climbing) and the **Ralph Loop** (fresh-context task execution anchored by disk state and test/gate backpressure).

## When to Use

- Designing or auditing core gameplay loops, reward schedules, gacha/loot systems, or progression bars.
- Gamifying non-game apps (fintech, education, fitness, social, productivity, or sales/checkout funnels) using frictionless swipes, streaks, or micro-celebrations.
- Designing mall/arcade attraction cabinets (like Stacker or coin pushers) where attract modes, payout targets, and near-miss visual tension drive coin-in revenue.
- Diagnosing why a retention or session-length loop feels flat or causes player burnout.
- Setting up an iterative A/B, simulation, or agentic optimization loop (Karpathy Loop + Ralph Loop) to tune UI/UX parameters against engagement metrics while preventing dark-pattern or Goodhart degradation.

## Core Psychological Mechanisms & Real Examples

Every "Casino effect" mechanic relies on separating **dopamine anticipation** (wanting) from **outcome delivery** (liking), removing friction from an existing motor habit, and using perceptual framing to sustain effort.

### 1. Variable-Ratio Reinforcement & Habit Hijacking (Skinner, 1957; Fogg, 2009)
- **Psychology:** Unpredictable reward timing produces peak response rates and resistance to extinction. Pairing an unpredictable payload with a motor habit the user already performs automatically (like vertical thumb-flicking) eliminates activation energy.
- **UI/UX Implementation:**
  - Anchor on an existing motor habit (single tap, swipe, spacebar, or coin drop) with zero login/setup gate before the first reward.
  - Layer a **predictable baseline** (fixed ratio) with a **surprise bonus multiplier** (variable ratio, e.g., 15% chance of 2x-5x crit) and a **pity timer / bad-luck protection** ceiling.

### 2. The Near-Miss Effect, Anticipation Stretching & Payout Gates (Clark et al., 2009; Reid, 1986)
- **Psychology:** Outcomes perceived as "almost winning" activate reward circuitry (ventral striatum and insula) and frame failure as impending mastery rather than a dead end.
- **UI/UX Implementation:**
  - **Anticipation stretch:** Add a 300-800ms deceleration, LED sweep, or audio pitch climb right before the final step.
  - **Visual adjacency:** Show the exact gap between the player's result and the next tier.
  - **Skill attribution:** Tie near-misses to actionable skill feedback when possible so players feel agency rather than helpless RNG.

### 3. Losses Disguised as Wins (LDWs), Micro-Celebrations & "Juice" (Dixon et al., 2010)
- **Psychology:** Celebratory sensory cues on partial or sub-wager outcomes trigger arousal similar to a full win, sustaining momentum across rounds.
- **Ethical boundary:** Never disguise a real-money or paid-currency loss as a profit. Keep LDW-style framing on non-monetary progress, skill feedback, or transparent bonus perks.

### 4. Endowed Progress, Zeigarnik & Goal-Gradient Effects (Nunes & Dreze, 2006; Hull, 1932)
- **Psychology:** Users accelerate effort as they near a goal (Goal Gradient), persist when a loop is left open (Zeigarnik), and complete tasks at higher rates when given a head start (Endowed Progress).
- **UI/UX Implementation:** Pre-fill initial progress bars to 15-25% using real completed actions and keep late-stage steps brisk and legible.

### 5. Attract Mode, Timelessness & Frictionless Re-Entry (Csikszentmihalyi; Arcade Floor Design)
- **UI/UX Implementation:** Design a 3-second **Attract / First-Frame Hook** before asking for input or payment, and place the primary **Play Again / Next Action** control in an immediately reachable spot with zero blocking modals.

## Workflow: Applying & Tuning via Karpathy + Ralph Loops

1. **Map the Loop & Target Psychology**: Core Action, 2-3 mechanisms, concrete UI/timing specs.
2. **Define the Karpathy Loop Primitives**: Single Editable Surface, Single Scalar Metric ($M$), Fixed Trial Budget.
3. **Run the Ralph Loop Execution Cycle**: Read Disk State -> Pick One Atomic Task -> Apply Backpressure Gates -> Commit or Revert & Exit.
4. **Run the Adversarial Goodhart & Ethics Audit**: Retention health, Fairness/Legal compliance, Agency & Skill balance.

## Attribution and provenance

Ported 2026-12-31 from the user-built Paul Rand Design Suite (MIT, attribution
to Jared / MarketingPip; see [THIRD-PARTY-NOTICES.md](../../../THIRD-PARTY-NOTICES.md)).
Paul Rand's principles and 7 criteria are paraphrased from his published
writings (notably *Logos, Flags, and Escutcheons*, AIGA, 1991); "Paul Rand"
here is descriptive, not an endorsement. The keep-or-revert hill-climbing loop
is credited to Andrej Karpathy's autoresearch-style experiment loop; the
fresh-context Ralph loop is credited to Geoffrey Huntley
(<https://ghuntley.com/ralph/>) and is specified properly in
[bounded-task-loop](../bounded-task-loop/SKILL.md) — defer to that skill for
ledger, budget, and gate mechanics rather than re-deriving them here.
See the [universal design framework](../../../docs/universal-design-framework.md)
and the [paired logo eval](../../../evals/paul-rand-logo/README.md).

## Merge note

This skill is the merged port of two suite skills: `karpathy-ralph-casino-ux`
(kept, the superset) and `casino-effect-game-ux` (a strict subset — same 5
mechanisms, same citations, near-identical description causing discovery
collision). They were merged into one skill on 2026-12-31 rather than kept as
duplicates; nothing from the subset was lost. For the Ralph loop's ledger,
attempt budget, and completion gate, use
[bounded-task-loop](../bounded-task-loop/SKILL.md).

## Ontario AGCO guardrails (real-money gambling) — read before applying

The mechanisms above are a free-game / arcade / outside-Ontario playbook as
written. For Ontario real-money play under AGCO standards, sort every mechanic
before building it; a foreign licence or virtual currency does not shield an
Ontario owner, and engagement tuning must never modify certified game math.

**Banned in Ontario real-money play**

- Auto-play, turbo, and slam-stop; spins faster than the >=2.5s floor.
- Engineered or substituted near-misses, and visual adjacency that implies
  "almost won" on an RNG loss.
- Win celebration / "juice" on any outcome returning <= the wager (losses
  disguised as wins). Celebration must be proportional and only on a genuine
  win > wager.
- Surprise crit multipliers or pity outcomes that are not in the certified,
  disclosed paytable/math.
- Attract-mode timelessness, frictionless re-entry, and zero-modal flows that
  bypass reality checks, session reminders, deposit limits, self-exclusion,
  19+ age verification, or KYC. No reward loop before account + responsible-
  gambling controls.

**Outside-Ontario / free-game only (high risk in Ontario)**

- Zeigarnik open loops and streak pressure used as gambling inducements
  (Ontario restricts gambling inducements/bonuses in advertising).
- Habit-hijacking onboarding with no login gate before the first reward.
- Hidden pity timers: legal only if part of certified, disclosed math.

**Legal in Ontario when done honestly**

- Variable-ratio core RNG with certified, disclosed RTP/paytable.
- Naturally occurring near-miss display and honest skill feedback.
- Anticipation stretch only inside the >=2.5s spin floor (never as a reason
  to make the cycle faster elsewhere).
- Endowed progress / goal-gradient in loyalty or onboarding when the progress
  is real (earned by real actions) and the net position in CAD stays visible;
  fake pre-fill toward a prize, or progress that hides net loss, is misleading.
- A large, thumb-reachable Play button (Fitts's Law) provided it never
  obscures net position, limits, or responsible-gambling controls, and has no
  auto-play/turbo/slam-stop variant.

This section is a design guardrail summary, not legal advice or AGCO
certification. Verify current AGCO Registrar's Standards before shipping.

## Sources

Author-year citations in the mechanisms above: Skinner (1957) reinforcement
schedules; Fogg (2009) behavior model (a book/model, not a peer-reviewed
trial); Clark et al. (2009) and Reid (1986) near-miss; Dixon et al. (2010)
losses disguised as wins; Nunes & Dreze (2006) endowed progress; Hull (1932)
goal-gradient drive theory; Csikszentmihalyi on flow. Treat the set as
behavioral-psychology background, not uniformly peer-reviewed evidence, and
add full references/DOIs before citing externally.
