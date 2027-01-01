# Paul Rand logo skills — paired frozen-model benchmark

[Evaluation log](../README.md) · [Briefs](briefs.md) · [Raw scores](scores.json) ·
[Scorer](score.py) · [Pipeline skill](../../.agents/skills/rand-svg-logo-pipeline/SKILL.md) ·
[Universal design framework](../../docs/universal-design-framework.md)

Same frozen model (Muse Spark subagents), 5 logo briefs (beacon, ember,
voltpath, storynest, aegis), color+mono SVG each. Arm A: brief only, no skill
access. Arm B: brief + `paul-rand-design`, `rand-svg-logo-pipeline`,
`design-laws-and-failure-modes`. Scored blind (renamed m01-m10, mapping sealed
until after) with the deterministic pipeline gates (scalar M/100 + 6 binary
gates). Arm SVGs and design notes: `armA/`, `armB/`, `armA2/`, `armB2/`.
Raw blind scores, mappings, and reproduction controls: [scores.json](scores.json).

## Round 1

| Brief | A M | A gates | B M | B gates | ΔM |
| --- | ---: | --- | ---: | --- | ---: |
| aegis | 76.44 | 3/6 | 91.78 | 6/6 | +15.34 |
| beacon | 70.05 | 5/6 | 87.66 | 5/6 (micro fail) | +17.61 |
| ember | 74.40 | 4/6 | 90.49 | 6/6 | +16.09 |
| storynest | 54.03 | 2/6 | 89.57 | 6/6 | +35.54 |
| voltpath | 79.55 | 5/6 | 85.77 | 5/6 (micro fail) | +6.22 |

Mean A 70.89 (0/5 all-gates), B 89.05 (3/5 all-gates), Δ +18.16, B ahead 5/5.
Arm A failures concentrated in WCAG (5/5 fail) — the baseline picks colors
too pale to survive contrast/fax checks.

## Round 2 (one revision each; A generic self-critique, B gate feedback)

| Brief | A2 M | B2 M | ΔM |
| --- | ---: | ---: | ---: |
| aegis | 85.85 | 91.23 | +5.38 |
| beacon | 73.69 | 89.28 | +15.59 |
| ember | 74.06 | 90.09 | +16.03 |
| storynest | 60.50 | 89.18 | +28.68 |
| voltpath | 80.49 | 88.57 | +8.08 |

Mean A2 74.92 (0/5 all-gates, WCAG still fails 5/5), B2 89.67 (5/5
all-gates), Δ +14.75. Iteration gain: A +4.03 mean M, B +0.62 mean M but
gates 3/5 -> 5/5 (ceiling effect on M; all-gates count is the stricter
headline).

## Reproduction controls (scorer sanity)

Independent strong/weak/negative-control fixtures, also shipped as pipeline
tests (`../../.agents/skills/rand-svg-logo-pipeline/tests/`): strong geometric
mark M=93.36, 6/6 gates; weak pastel/gradient baseline M=34.47, 1/6; three
negative controls each detected by their target gate (WCAG-only, micro-only,
and fax with mathematically coupled WCAG failure). M is compensatory —
gate-failing controls still scored M 79-89 — so keep/revert and benchmark
rules must require all 6 gates, not M alone.

## Honest limits (nulls and denominators)

- The scorer is the suite's own gate set: this proves the skills move a
  frozen model to gate-passing, production-robust marks. It does **not**
  prove independent aesthetic superiority — distinctiveness and memorability
  are unmeasured, and there was no human or model judge.
- n=5 briefs, one model, one sample per arm per brief; no variance estimate.
  5/5 ahead is a direction, not a performance estimate.
- Arm B had more input tokens (the skills) — that is the treatment.
- The audit behind M only reads `fill`/`stroke` attributes; style/CSS-class
  colors, `rgb()`/named colors, and path complexity can evade the
  economy/WCAG gates. No arm exploited this (checked in notes), but M is not
  yet trustworthy adversarially.
- Original brief text was not preserved; [briefs.md](briefs.md) reconstructs
  brand identities from design notes. Freeze verbatim briefs before a rerun.

## Rerun

```bash
python3 -m venv /tmp/rand-venv
/tmp/rand-venv/bin/pip install -r ../../.agents/skills/rand-svg-logo-pipeline/scripts/requirements.txt
/tmp/rand-venv/bin/python score.py armB   # any dir of <name>.svg + <name>-mono.svg pairs
```

`score.py` prints one JSON object to stdout; unpaired files land under
`_unpaired`, per-pair failures under `{"error": ...}` without aborting.
Requires `pdftoppm` (Poppler) on PATH. Only score self-authored/trusted SVG
— the renderer resolves external resources (see pipeline skill safety note).
