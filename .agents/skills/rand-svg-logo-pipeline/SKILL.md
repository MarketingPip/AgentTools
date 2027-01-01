---
name: rand-svg-logo-pipeline
description: Engineer SVG logos locally with deterministic Paul Rand backpressure gates (one-color, fax channel loss, blur, 16px micro-scale, element economy, WCAG contrast), scalar M, proof sheets, and Karpathy keep-or-revert iteration. Use when creating, refining, auditing, or packaging a logo or vector mark instead of raster image generation.
---

# Rand SVG Logo Pipeline

Build crisp, infinitely scalable pure SVG logos, integrated wordmark/tagline lockups, and standalone production assets locally instead of relying on raster image generation, verified by automated Paul Rand backpressure gates, quantitative evaluation rubrics, and a Karpathy Loop hill-climb.

## When to Use

- Designing or redesigning a logo, monogram, app icon, geometric brand mark, wordmark lockup, or brand tagline from scratch.
- Converting a real-world photo, animal, or organic silhouette into a clean vector logo via Boolean Shape-Builder geometry.
- Running a quantitative Karpathy Loop to simplify and harden a vector mark across iterations.
- Auditing an existing SVG for 16px favicon legibility, grayscale/fax channel loss, dark-mode parity, optical balance, and WCAG contrast.
- Exporting a full versioned brand handoff package with standalone business cards, signage, decals, print PDFs, GIFs, MP4 logo reveals, client brief, changelog, and literal source code.

## Mandatory Rule 1: Start With `BRIEF.md`

Before writing SVG geometry, write a concise `BRIEF.md` inside the versioned project folder covering:

- **Client Overview**: Client/brand name, industry, version (`v#`), and date.
- **Positioning & Visual Strategy**: Core communication idea, why literal clipart is rejected, tagline copy and meaning, and typographic contrast pairing.
- **Color & Accessibility System**: Token names, hex codes, roles, and verified WCAG luminance ratios against the background.
- **Project Constraints & Backpressure Gates**: Hard limits for 1-color reproduction, fax survival, micro-scale, element economy, and required standalone applications.

## Mandatory Rule 2: Versioned Folder & File-Type Layout

Always structure every brand project inside a versioned directory (`v1`, `v2`, etc.) grouped strictly by file type, with `_v#` suffixes on filenames:

```
projects/<brand-slug>/
  v#/
    BRIEF.md              # Client overview, problem, positioning, tagline rationale, constraints
    CHANGELOG.md          # Summary of changes, Karpathy winner metrics, added exports
    html/                 # Standalone HTML/CSS/SVG source of every rendered sheet/mockup
    scripts/              # Literal Python scripts that reproduce every asset & video
    svg/                  # Master marks, lockups, construction grids, standalone app SVGs
    png/                  # Raster marks, 16/32/512 favicons, lockups, mockups, audit sheets
    pdf/                  # Print-ready vector PDFs (e.g. 3.5x2 in business cards, signs, decals)
    gif/                  # Looping animated GIF logo reveals (ffmpeg palettegen/paletteuse)
    videos/               # Local H.264 MP4 identity stings
    data/                 # brand_tokens.json, karpathy_log.json
```

Also package the completed version folder as a single downloadable archive (`<brand-slug>_v#_package.zip`).

## Mandatory Rule 3: Standalone Application Exports

Never leave a business card, truck decal, fence sign, or field-case decal trapped only inside a composite overview sheet. Export every showcased application as its own standalone production file:

- Business Card: front and back in `svg/`, `png/` (1050x600+), and 2-page print-ready 3.5" x 2" `pdf/`.
- Signage / Vehicle / Hardware Decals (as applicable to the client): standalone `svg/`, `png/`, and `pdf/`.
- Favicons & Icons: `16x16`, `32x32`, and `512x512` PNGs in `png/`.
- Motion: Both `.mp4` in `videos/` and looping palette-optimized `.gif` in `gif/`.

## Mandatory Rule 4: Include Reproducible Source Code (`scripts/` & `html/`)

Every versioned project folder and downloadable ZIP must include:

- `scripts/`: the literal Python/code scripts used to generate the mark, lockup sheet, proof sheet, standalone applications, GIF, MP4, and package (excluding `__pycache__` and `.pyc` files).
- `html/`: the exact standalone HTML/CSS/inline-SVG source for any rendered presentation or lockup sheet so it can be opened or edited directly in a browser without running Python.

Never ship visual assets without the exact code that reproduces them.

## Photo-to-Logo Geometric Construction (Boolean Shape-Builder Method)

When building a logo from a real-world photo, animal, or organic silhouette (instead of pure typographic geometry), follow this 5-step construction workflow before running the Karpathy Loop:

1. **Circle and Ellipse Primitive Decomposition**: Overlay pure circles, concentric rings (for tails, eyes, curls), and rotated ellipses onto the subject's primary masses. Never freehand-trace noisy organic contours.
2. **Ground Datum and Tangent Struts**: Lock standing or moving subjects onto one flat horizontal baseline datum (`y = const`). Connect primitive arcs using crisp straight tangent struts (back slope, legs, ear planes) for clean structural tension.
3. **Boolean Union, Subtract, and Negative-Space Slits**: Merge overlapping shapes into one cohesive silhouette and subtract internal intersections. Carve deliberate negative-space slits between overlapping planes (for example, ear from head, wing from body, far legs from near legs) so the mark stays legible in **pure one-color monochrome** without relying on outlines.
4. **Two-Tone Plane Separation (Optional)**: Differentiate far limbs or secondary planes with a single flat secondary value in the full-color/gray version, while keeping the slit-separated **one-color master** as the source of truth passing `one_color`, `fax_channel_loss`, and `micro_scale`.
5. **Export Construction-Grid Proof**: Save a visible construction overlay (thin circles, ellipses, and baseline datum over the final silhouette) into `svg/` and `png/` alongside the clean master SVG to document the geometry behind the mark.

## True Evaluation & Quantitative Rubrics

### 1. Deterministic Scalar Metric (`M` in `[0, 100]`)

Computed automatically in `scripts/rand_svg_pipeline.py` (keep a candidate ONLY when `M` increases AND all 6 binary gates pass):

| Component | Weight | What It Measures |
| --- | --- | --- |
| SVG Element Economy | `22%` | Rewards <= 8 primitives, <= 3 colors, 0 gradients/blur/drop-shadow filters |
| One-Color & Reversed Fidelity | `20%` | Mean IoU of color-to-mono AND 2-pass inverted mono-to-reversed masks |
| Enron Fax Channel-Loss | `20%` | IoU of color silhouette vs. Rec.709 grayscale threshold-crushed fax simulation |
| Micro-Scale Legibility | `18%` | Weighted IoU at `16px` (45%), `24px` (35%), and `32px` (20%) |
| Out-of-Focus Blur Survival | `12%` | Weighted IoU under Gaussian blur `sigma = 4` (40%), `8` (40%), `14` (20%) |
| WCAG Contrast | `8%` | Normalized minimum relative luminance contrast of foreground hues vs. background |
| Optical Center-of-Mass Penalty | `-0 to -8` | `min(8.0, (abs(com_dx_pct) + abs(com_dy_pct)) * 0.4)` |

### 2. Six Hard Binary Backpressure Gates

| Gate Key | Pass Threshold | Real-World Failure Prevented |
| --- | --- | --- |
| `one_color` | `mono_iou >= 0.72` and `rev_iou >= 0.90` | Marks that rely on color or drop out when inverted on dark grounds |
| `fax_channel_loss` | `fax_iou >= 0.78` | Enron fax bug (pale yellow vanishing in B/W print or low-contrast compression) |
| `micro_scale` | `micro_16_iou >= 0.58` and `micro_24_iou >= 0.70` | Hairline details turning to unreadable mush at favicon/app-icon size |
| `blur_survival` | `blur_8_iou >= 0.60` | Weak, noisy silhouettes failing Paul Rand's out-of-focus recognition test |
| `svg_economy` | `fx_or_gradients == 0` and `primitives <= 14` | Bloated SVG paths, diffusion-style clutter, fake drop shadows |
| `wcag_3_to_1` | `min_wcag_contrast >= 3.0` | Low-contrast pastel strokes failing digital accessibility |

### 3. Qualitative Paul Rand 7-Criteria Rubric (0 to 10 Each, Total `/70`)

Score every final candidate alongside the automated pipeline gates using Rand's actual 1991 AIGA criteria (*Logos, Flags, and Escutcheons*):

- **Distinctiveness (0-10)**: Stands apart from category clichés at a glance.
- **Visibility (0-10)**: Crisp and noticeable in monochrome and from distance.
- **Useability / Adaptability (0-10)**: Holds up across favicon, dark mode, print, vehicle, and signage.
- **Memorability (0-10)**: Core silhouette recalled after a 3-second glance.
- **Universality (0-10)**: Communicates cleanly across regions and non-designers.
- **Durability / Simplicity (0-10)**: Zero fussy details that break under low-res compression.
- **Timelessness (0-10)**: Avoids fleeting stylistic trends.

## Verified Reference Benchmarks (Worked Case Studies)

Use these verified winners as baseline calibration targets when evaluating new brands:

| Brand | Domain & Method | Primitives / FX | Scalar `M` | Fax IoU | `16px` IoU | `Blur-8` | Min WCAG | Optical COM `(dx, dy)` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **KOVA** (`v3`) | Acoustic / architectural studio (pure geometry) | `4 / 0` | `89.81` | `0.979` | `0.604` | `0.826` | `5.74:1` | centered |
| **VGood** (`v3`) | Contracting (fused `[V-Check]Good`, *Built to Stand.*) | `3 / 0` | `89.11` | `0.973` | `0.611` | `0.819` | `5.18:1` | `(-0.0%, -0.1%)` |
| **Kestrel** (`v3`) | Aerial optics (Boolean Shape-Builder falcon, *Clear From Above.*) | `6 / 0` | `90.82` | `0.967` | `0.632` | `0.807` | `6.70:1` | `(-0.2%, -0.2%)` |

All three winners pass `6/6` binary gates. Target `M >= 88.0`, `Fax IoU >= 0.90`, `16px IoU >= 0.60`, and `abs(COM) <= 1.0%` on production logos.

## Pipeline Workflow

1. **Write `BRIEF.md`**: Anchor client context, audience, tagline, and constraints before drawing.
2. **Import `scripts/rand_svg_pipeline.py`**: Uses locally pre-installed WeasyPrint, `pdftoppm`, OpenCV, NumPy, PIL, and FFmpeg. Note: inverted monochrome testing performs a **2-pass color swap** (`#000000 <-> #FFFFFF` via placeholder) so white negative-space slits stay crisp black when reversed.
3. **Design 3 to 4 isolated iterations (Karpathy Loop)**: Lock one editable surface per round, run the 6 gates, keep only improvements that raise `M` AND pass all gates, otherwise revert.
4. **Design Actual Integrated Lockups & Taglines (Visual-Verbal Integration)**: Never slap default text under a mark. Pair contrasting typography (e.g., geometric grotesque display `DM Sans Bold` + editorial italic serif tagline `Bitstream Charter Bold Italic` punctuated in spot color). Avoid double-letter stuttering (fuse `[V-Check] + Good` when the mark is the first letter).
5. **Export Standalone Applications + Construction Proof + Versioned Package**: Generate every mark, lockup, business card, sign, decal, print PDF, PNG, looping GIF, MP4 reveal, construction overlay (when organic/photo-derived), `CHANGELOG.md`, `html/`, `scripts/`, and JSON logs into `projects/<brand-slug>/v#/`.
6. **Pre-Ship Visual Audit & ZIP**: Open every proof sheet and key standalone card/sign PNG via `view_file` to catch clipped text, overflowed flex panels, or inline CSS issues before zipping `<brand-slug>_v#_package.zip`.

## Gotchas

- **Never rely on pale yellow or light cyan for load-bearing strokes**: They fail both `wcag_3_to_1` and `fax_channel_loss` (as seen in `KOVA v1`, `VGood v1`, and `Kestrel v1`).
- **Always use 2-pass color inversion for slit marks**: A naive single-pass `#000000 -> #FFFFFF` replace erases negative-space slits on dark grounds.
- **Check `micro_24_iou` rounding and inline HTML layout**: Set explicit `@page` heights large enough to hold all rows so `pdftoppm -singlefile` never drops the bottom application row, and scope `.spec-item > strong:first-child` so inline `<strong>` tags do not break lines.
- **Strip `__pycache__` before updating/packaging skills**: Bytecode `.pyc` files cause skill upload validation failures.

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

## Running the pipeline in this repo

- Script: [scripts/rand_svg_pipeline.py](scripts/rand_svg_pipeline.py);
  pinned deps: [scripts/requirements.txt](scripts/requirements.txt)
  (`opencv-python-headless`, `numpy`, `pillow`, `weasyprint`) plus system
  `pdftoppm` (Poppler) and `ffmpeg` for the MP4 reveal. Nothing is
  "pre-installed" by default — create a venv and install the pins.
- Tests: `tests/test_rand_svg_pipeline.py` with strong/weak/negative-control
  fixtures in `tests/fixtures/`; they skip cleanly if deps are missing.
- Keep rule, confirmed necessary by reproduction: keep a candidate only if
  M increases **and** all 6 gates pass. M is compensatory — gate-failing
  negative controls still scored M 79-89.
- Verified evidence: [evals/paul-rand-logo](../../../evals/paul-rand-logo/README.md)
  (paired frozen-model benchmark + reproduction controls). Reference marks
  named in the original suite (Kestrel M=90.82, KOVA 89.81, VGood 89.11)
  shipped without source SVGs; treat them as illustrative targets, not proof.
- Promised-but-not-implemented in the script: GIF export, business-card /
  signage / decal generation, and zip packaging are prose workflow only.
  Implemented: gates/M, proof sheet PNG, MP4 reveal.

## Safety and audit limits (known, tracked)

- **Only run the renderer on self-authored / trusted SVG.** Rendering goes
  through WeasyPrint HTML, which resolves external resources; an untrusted
  SVG can reference local files or URLs. Do not audit third-party marks with
  this script until a sanitizer / `url_fetcher` lockdown lands (backlog in
  the [universal design framework](../../../docs/universal-design-framework.md)).
- `audit_svg_structure` only reads `fill`/`stroke` attributes on shape tags:
  `style=`/CSS-class colors, `rgb()`/named/alpha colors, `<use>`, `<image>`,
  and path-command complexity are invisible to the economy/WCAG gates. Check
  submissions for these evasions before trusting M adversarially.
- The caller supplies the mono SVG; nothing derives or validates it against
  the color mark. Micro/blur/balance are measured on mono only.
