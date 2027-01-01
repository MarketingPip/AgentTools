# Rand SVG Logo Pipeline — Quick Reference

## Versioned Project Layout

```text
projects/<brand-slug>/
  v#/
    BRIEF.md
    CHANGELOG.md
    html/
    scripts/
    svg/
    png/
    pdf/
    gif/
    videos/
    data/
```

## Public Functions in `scripts/rand_svg_pipeline.py`

- `parse_hex_color(c: str)` -> `(r, g, b)` tuple or `None`
- `relative_luminance(rgb)` -> float in `[0.0, 1.0]`
- `wcag_contrast(rgb1, rgb2)` -> contrast ratio (`1.0` to `21.0`)
- `render_svg_to_png(svg_text, out_png, size=512, bg="#FFFFFF")` -> exact square PNG path
- `audit_svg_structure(svg_text)` -> primitive count, FX count, path commands, palette, `economy_score`
- `optical_balance_metrics(mask)` -> `fill_ratio`, `bbox_coverage`, `com_dx_pct`, `com_dy_pct`
- `run_paul_rand_gates(svg_text, svg_mono, bg_hex="#FFFFFF", tmp_dir=None)` -> `M`, `all_gates_pass`, `gates`, `metrics`, `images`
- `build_proof_sheet(iterations, out_path, brand_name="BRAND", tagline=...)` -> modernist audit PNG
- `render_logo_reveal_mp4(master_color_png, master_rev_png, out_mp4, brand_name="BRAND", subtitle=..., accent_rgb=(200, 30, 30))` -> 3.8s H.264 MP4

## Gotchas

- Always run 2-pass color inversion (`#000000 <-> #FFFFFF` via placeholder) for marks with negative-space slits.
- Avoid pale yellow or light cyan for load-bearing strokes (fails `fax_channel_loss` and `wcag_3_to_1`).
- Strip `__pycache__` and `*.pyc` before packaging or uploading skills.
