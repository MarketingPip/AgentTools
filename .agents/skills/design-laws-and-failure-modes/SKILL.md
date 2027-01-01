---
name: design-laws-and-failure-modes
description: Audit game UI/UX, app flows, funnels, and arcade systems with classic design heuristics (Three-Click vs task time, Hick, Fitts, Jakob, Tesler) and failure laws (Murphy, Campbell, Little). Use when reviewing UX bottlenecks, onboarding/checkout flows, or where engagement mechanics break under edge cases.
---

# Design Laws and Failure Modes

A practical toolkit of classic UI/UX laws and operational failure laws for auditing interfaces, game/app loops, sales funnels, and physical/arcade cabinets before and after adding engagement mechanics.

## When to Use

- Auditing navigation depth, onboarding friction, button sizing/placement, or checkout/return flows.
- Stress-testing interactive or arcade systems against Murphy's Law (what fails when users tap fast, disconnect, run on slow hardware, or jam a slot).
- Checking where a metric or rule gets gamed (Campbell's Law) or where throughput hits a queue bottleneck (Little's Law).
- Pairing with `karpathy-ralph-casino-ux` so high-engagement loops remain fast, clear, and failure-resilient instead of cluttered or brittle.

## Classic UI/UX Laws (Myth vs. Mechanism)

### 1. Three-Click Rule (Heuristic, Not a Hard Law)
- **How It Works:** A traditional rule of thumb claiming users abandon a site or task if it takes more than three clicks. Modern UX research shows click count matters less than **task completion time, clarity of scent, and perceived progress**.
- **When It Helps vs. Hurts:** Cutting dead-end navigation clicks helps, but cramming five steps onto one crowded screen to hit "three clicks" spikes cognitive load and errors.
- **Actionable Rule:** Measure **time-to-first-action** and **step clarity**, not raw click count. If a multi-step flow takes four clicks, make each click obvious and show progress.

### 2. Hick's Law (Choice Overload)
- **How It Works:** Decision time increases logarithmically with the number and complexity of choices. Too many buttons, upgrades, or tiers freeze action.
- **Actionable Rule:** Cap primary choices at 3 to 5 per screen, highlight a sensible default, and hide advanced options behind secondary tabs or "More" controls.

### 3. Fitts's Law (Target Size and Distance)
- **How It Works:** Moving to and hitting a target takes longer when the target is small or far from the current cursor/thumb position.
- **Actionable Rule:** Make primary actions (like **Play Again**, **Claim**, or **Next**) large, high-contrast, and close to where the user's thumb or cursor already rests at the end of an action.

### 4. Jakob's Law (Familiar Mental Models)
- **How It Works:** Users spend most of their time on other products and expect similar conventions in yours. Novel layouts or weird controls slow people down unless novelty itself is the core puzzle.
- **Actionable Rule:** Use familiar navigation patterns, icons, and gestures for standard actions (back, mute, settings, checkout, swipe) and save custom mechanics for the core loop.

### 5. Tesler's Law (Conservation of Complexity)
- **How It Works:** Every system has an irreducible core of complexity that cannot be removed—only shifted between the system and the user.
- **Actionable Rule:** Absorb complexity inside code, smart defaults, and clear state machines rather than dumping raw config or edge-case rules onto the player or buyer.

## Operational & Failure Laws

### 6. Murphy's Law (Anything That Can Go Wrong Will Go Wrong)
- **How It Works:** Under real-world conditions—double-taps, dropped network/storage calls, slow devices, stalled queues, or physical jams—edge cases happen eventually.
- **Actionable Rule:** Design idempotent actions (double-clicking "Claim" or "Pay" does not double-charge or corrupt state), graceful fallbacks when assets/network fail, and safe recovery states for physical or timed loops.

### 7. Campbell's Law (Metric Corruption)
- **How It Works:** The more any quantitative indicator is used for social or operational decision-making, the more subject it is to corruption pressures and distortion of the process it intends to monitor.
- **Actionable Rule:** Pair any target metric with a qualitative check and an audit of how users or operators can game it.

### 8. Little's Law (Queues and Throughput)
- **How It Works:** Average items in a system equals average arrival rate times average time spent in the system (`L = lambda * W`). Slowing down a step or holding users in long animations increases queue buildup or abandonment.
- **Actionable Rule:** Keep animations brisk during high-traffic or fast-replay loops so suspense never turns into waiting fatigue.

## Audit Workflow

1. **Trace the Happy and Unhappy Paths:** Map the core flow from first frame/entry to completion and repeat, then list what happens on rapid taps, interruptions, or missing data.
2. **Apply the Laws:** Check choice count (Hick's), target reach/size (Fitts's), familiarity (Jakob's), complexity placement (Tesler's), and failure handling (Murphy's).
3. **Fix One Bottleneck Per Pass:** Apply targeted fixes, verify that the core task still completes cleanly, and log any trade-offs.

## Gotchas

- **Treating rules of thumb as rigid laws:** Chasing a low click count at the expense of legibility hurts conversion and usability.
- **Adding "juice" without failure guards:** Extra animations, timers, or reward rolls create more state transitions where Murphy's Law can strike if state updates are not atomic.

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

## Gambling-context footnote

"Keep animations brisk" and suspense advice in this skill do **not** override
Ontario real-money floors: >=2.5s per spin, no auto-play/turbo/slam-stop, no
celebration on returns <= wager, no engineered near-misses. See the AGCO
section in [karpathy-ralph-casino-ux](../karpathy-ralph-casino-ux/SKILL.md)
before applying any timing or juice heuristic to a gambling surface.
