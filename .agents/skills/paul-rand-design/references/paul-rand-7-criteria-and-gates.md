# Paul Rand 7 Criteria & Deterministic Backpressure Gates

Quick-reference sheet combining Rand's 1991 AIGA evaluation criteria (*Logos, Flags, and Escutcheons*) with the automated gates implemented in `scripts/rand_svg_pipeline.py`.

## Qualitative Rubric (0-10 Each, Total /70)

1. **Distinctiveness** — Stands apart from competitors and category clichés at a glance.
2. **Visibility** — Crisp and legible in high-contrast monochrome and at distance.
3. **Useability (Adaptability)** — Holds up across favicons, mobile headers, dark mode, print, merch, motion.
4. **Memorability** — Layperson recalls the core silhouette after a 3-second glance.
5. **Universality** — Communicates cleanly across regions, languages, and non-designers.
6. **Durability (Simplicity)** — Free of fussy details that break when scaled, compressed, or faxed.
7. **Timelessness** — Avoids fleeting stylistic trends.

## Automated Scalar Metric `M` (`[0, 100]`)

| Component | Weight |
| --- | --- |
| SVG Element Economy | 22% |
| One-Color & Reversed Fidelity | 20% |
| Enron Fax Channel-Loss | 20% |
| Micro-Scale Legibility (`16px` 45%, `24px` 35%, `32px` 20%) | 18% |
| Out-of-Focus Blur Survival (`sigma=4` 40%, `8` 40%, `14` 20%) | 12% |
| WCAG Contrast | 8% |
| Optical Center-of-Mass Penalty | `-0` to `-8` |

## Six Binary Backpressure Gates

- `one_color`: `mono_iou >= 0.72` AND `rev_iou >= 0.90`
- `fax_channel_loss`: `fax_iou >= 0.78`
- `micro_scale`: `micro_16_iou >= 0.58` AND `micro_24_iou >= 0.70`
- `blur_survival`: `blur_8_iou >= 0.60`
- `svg_economy`: `fx_or_gradients == 0` AND `primitives <= 14`
- `wcag_3_to_1`: `min_wcag_contrast >= 3.0`

## Verified Reference Benchmarks

| Brand | Primitives / FX | Scalar `M` | Fax IoU | 16px IoU | Blur-8 | Min WCAG |
| --- | --- | --- | --- | --- | --- | --- |
| KOVA (`v3`) | 4 / 0 | 89.81 | 0.979 | 0.604 | 0.826 | 5.74:1 |
| VGood (`v3`) | 3 / 0 | 89.11 | 0.973 | 0.611 | 0.819 | 5.18:1 |
| Kestrel (`v3`) | 6 / 0 | 90.82 | 0.967 | 0.632 | 0.807 | 6.70:1 |

> Ported 2026-12-31 from the user-built Paul Rand Design Suite (MIT, Jared / MarketingPip). Benchmark marks named in the original suite (Kestrel/KOVA/VGood) shipped without source SVGs and are illustrative, not verified; verified numbers live in [evals/paul-rand-logo](../../../../evals/paul-rand-logo/README.md).
