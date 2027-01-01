# Briefs — Paul Rand logo paired benchmark (2026-12-31)

Five logo briefs. Each arm produced a color SVG + mono SVG per brief
(viewBox 512x512). Brief identities are reconstructed from the arms' design
notes shipped beside the SVGs (`armA/notes.md`, `armB/notes.md`); the original
brief text was not preserved separately, so do not treat the one-liners below
as verbatim task text for a rerun — freeze fresh brief text before repeating.

| Brief | Brand (from design notes) |
| --- | --- |
| beacon | Coastal lighthouse safety service |
| ember | Small-batch coffee roaster |
| voltpath | EV charging network |
| storynest | Children's public library |
| aegis | Cybersecurity firm |

## Conditions

- **Arm A (baseline):** brief only, no skill access.
- **Arm B (skill):** brief + `paul-rand-design`, `rand-svg-logo-pipeline`,
  and `design-laws-and-failure-modes` skills. Arm B had more input tokens
  (the skills) — that is the treatment, stated plainly.
- **Round 2:** one revision each. A2 used generic self-critique; B2 used
  gate feedback (Karpathy keep-or-revert loop).
- Same frozen model in all arms (Muse Spark subagents), one sample per arm
  per brief. Scoring was blind: marks renamed m01-m10 per round, mapping
  sealed until after scoring (`scores.json` carries mappings + raw scores).
