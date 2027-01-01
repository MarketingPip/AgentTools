#!/usr/bin/env python3
"""
Paul Rand SVG Logo Engineering & Karpathy Loop QA Pipeline (v2).

Renders pure SVG logos at exact scales using WeasyPrint + pdftoppm,
runs deterministic Paul Rand backpressure gates:
  1. Element Economy & SVG Hygiene (primitive/path/color/filter audit)
  2. One-Color Fidelity (black-on-white & white-on-black)
  3. Micro-Scale Legibility (16px, 24px, 32px correlation & stroke survival)
  4. Out-of-Focus Blur Survival (A Designer's Art, 1985: progressive Gaussian blur)
  5. Enron Fax / Channel-Loss Test (color silhouette vs grayscale threshold silhouette)
  6. WCAG 2.1 Relative Luminance Contrast
Plus Optical Diagnostics:
  - Bounding-box coverage ratio & visual center-of-mass offset (dx, dy)
Computes a single scalar score M in [0, 100] for Karpathy-loop keep/revert hill-climbing.
Generates a modernist proof sheet PNG and an FFmpeg MP4 logo reveal for any brand.
"""

import os
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import weasyprint


# ---------------------------------------------------------------------------
# Color & WCAG helpers
# ---------------------------------------------------------------------------
def parse_hex_color(c: str):
    c = (c or "").strip().lower()
    if c in ("none", "transparent", ""):
        return None
    if c == "black":
        return (0, 0, 0)
    if c == "white":
        return (255, 255, 255)
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", c)
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    def chan(v):
        s = v / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def wcag_contrast(rgb1, rgb2):
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------------------
# SVG Renderer (deterministic vector -> PNG via WeasyPrint + pdftoppm)
# ---------------------------------------------------------------------------
def render_svg_to_png(svg_text: str, out_png: str, size: int = 512, bg: str = "#FFFFFF"):
    """Render SVG string to an exact square PNG at `size`x`size` pixels."""
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @page {{ size: {size}px {size}px; margin: 0; background: {bg}; }}
  html, body {{
    margin: 0; padding: 0;
    width: {size}px; height: {size}px;
    background: {bg};
    overflow: hidden;
    display: flex; align-items: center; justify-content: center;
  }}
  svg {{ width: {size}px; height: {size}px; display: block; }}
</style>
</head>
<body>{svg_text}</body>
</html>"""
    with tempfile.TemporaryDirectory() as td:
        pdf_path = os.path.join(td, "page.pdf")
        weasyprint.HTML(string=html).write_pdf(pdf_path)
        prefix = os.path.join(td, "render")
        subprocess.run(
            ["pdftoppm", "-png", "-r", "72", "-singlefile", pdf_path, prefix],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        img = Image.open(prefix + ".png").convert("RGB")
        if img.size != (size, size):
            img = img.resize((size, size), Image.Resampling.LANCZOS)
        img.save(out_png)
    return out_png


# ---------------------------------------------------------------------------
# SVG Static Hygiene & Element Economy Audit
# ---------------------------------------------------------------------------
def audit_svg_structure(svg_text: str):
    """Parse SVG XML and audit element economy, gradients, filters, and palette."""
    clean = re.sub(r'\sxmlns(:\w+)?="[^"]+"', "", svg_text)
    root = ET.fromstring(clean)

    shape_tags = {"path", "circle", "ellipse", "rect", "polygon", "polyline", "line", "text"}
    banned_fx = {"filter", "feGaussianBlur", "feDropShadow", "linearGradient", "radialGradient"}

    primitives = 0
    fx_count = 0
    text_count = 0
    colors = set()
    path_commands = 0

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag in shape_tags:
            primitives += 1
        if tag == "text":
            text_count += 1
        if tag in banned_fx:
            fx_count += 1
        if tag == "path":
            d = elem.attrib.get("d", "")
            path_commands += len(re.findall(r"[MLHVCSQTAZmlhvcsqtaz]", d))
        for attr in ("fill", "stroke"):
            val = elem.attrib.get(attr, "")
            rgb = parse_hex_color(val)
            if rgb is not None:
                colors.add("#%02X%02X%02X" % rgb)

    prim_score = max(0.0, 1.0 - max(0, primitives - 8) * 0.06)
    color_score = 1.0 if len(colors) <= 3 else max(0.0, 1.0 - (len(colors) - 3) * 0.18)
    fx_penalty = min(1.0, fx_count * 0.35)
    economy_score = max(0.0, (0.45 * prim_score + 0.35 * color_score + 0.20 * (1.0 - fx_penalty)))

    return {
        "primitives": primitives,
        "text_elements": text_count,
        "fx_or_gradients": fx_count,
        "path_commands": path_commands,
        "colors": sorted(colors),
        "color_count": len(colors),
        "economy_score": round(economy_score * 100, 1),
    }


# ---------------------------------------------------------------------------
# Raster Backpressure Gates & Optical Balance (NumPy + OpenCV)
# ---------------------------------------------------------------------------
def binarize_foreground(img_rgb: np.ndarray, bg_rgb=(255, 255, 255), thresh=22.0):
    diff = np.linalg.norm(img_rgb.astype(np.float32) - np.array(bg_rgb, dtype=np.float32), axis=2)
    return (diff > thresh).astype(np.uint8)


def mask_iou(m1: np.ndarray, m2: np.ndarray) -> float:
    inter = np.logical_and(m1 > 0, m2 > 0).sum()
    union = np.logical_or(m1 > 0, m2 > 0).sum()
    if union == 0:
        return 0.0
    return float(inter) / float(union)


def optical_balance_metrics(mask: np.ndarray):
    """Measure fill coverage ratio and visual center-of-mass offset from canvas center."""
    h, w = mask.shape
    ys, xs = np.where(mask > 0)
    if len(xs) == 0:
        return {"fill_ratio": 0.0, "com_dx_pct": 100.0, "com_dy_pct": 100.0, "bbox_coverage": 0.0}
    cx = float(xs.mean())
    cy = float(ys.mean())
    dx_pct = ((cx - (w / 2.0)) / w) * 100.0
    dy_pct = ((cy - (h / 2.0)) / h) * 100.0
    bw = int(xs.max() - xs.min() + 1)
    bh = int(ys.max() - ys.min() + 1)
    bbox_cov = max(bw / w, bh / h)
    fill_ratio = float(len(xs)) / float(w * h)
    return {
        "fill_ratio": round(fill_ratio, 3),
        "bbox_coverage": round(bbox_cov, 3),
        "com_dx_pct": round(dx_pct, 2),
        "com_dy_pct": round(dy_pct, 2),
    }


def run_paul_rand_gates(svg_text: str, svg_mono: str, bg_hex: str = "#FFFFFF", tmp_dir: str = None):
    """Run all deterministic Paul Rand backpressure tests and compute scalar M."""
    own_tmp = tmp_dir is None
    if own_tmp:
        tmp_obj = tempfile.TemporaryDirectory()
        tmp_dir = tmp_obj.name

    try:
        bg_rgb = parse_hex_color(bg_hex) or (255, 255, 255)
        color_png = os.path.join(tmp_dir, "color_512.png")
        mono_png = os.path.join(tmp_dir, "mono_512.png")
        rev_png = os.path.join(tmp_dir, "rev_512.png")

        render_svg_to_png(svg_text, color_png, 512, bg=bg_hex)
        render_svg_to_png(svg_mono, mono_png, 512, bg="#FFFFFF")

        # True 2-pass color inversion so white negative-space slits invert to black!
        svg_rev = re.sub(r'(#000000|#000\b|"black")', "__RAND_TMP_WHITE__", svg_mono, flags=re.I)
        svg_rev = re.sub(r'(#FFFFFF|#FFF\b|"white")', "#000000", svg_rev, flags=re.I)
        svg_rev = svg_rev.replace("__RAND_TMP_WHITE__", "#FFFFFF")
        render_svg_to_png(svg_rev, rev_png, 512, bg="#000000")

        img_color = np.array(Image.open(color_png).convert("RGB"))
        img_mono = np.array(Image.open(mono_png).convert("RGB"))
        img_rev = np.array(Image.open(rev_png).convert("RGB"))

        mask_color = binarize_foreground(img_color, bg_rgb=bg_rgb, thresh=18.0)
        mask_mono = binarize_foreground(img_mono, bg_rgb=(255, 255, 255), thresh=60.0)
        mask_rev = binarize_foreground(img_rev, bg_rgb=(0, 0, 0), thresh=60.0)

        # Optical balance diagnostics
        bal = optical_balance_metrics(mask_mono)

        # Gate 1: One-color & Reversed fidelity
        mono_iou = mask_iou(mask_color, mask_mono)
        rev_iou = mask_iou(mask_mono, mask_rev)
        one_color_score = round(100.0 * (0.5 * mono_iou + 0.5 * rev_iou), 1)
        one_color_pass = mono_iou >= 0.72 and rev_iou >= 0.90

        # Gate 2: Enron Fax / Channel-Loss Test
        gray = cv2.cvtColor(img_color, cv2.COLOR_RGB2GRAY)
        fax_sim = np.where(gray > 195, 255, np.where(gray < 110, 0, ((gray - 110) * (255.0 / 85.0)))).astype(np.uint8)
        fax_mask = (fax_sim < 160).astype(np.uint8)
        fax_iou = mask_iou(mask_color, fax_mask)
        fax_pass = fax_iou >= 0.78

        # Gate 3: Micro-scale legibility (16px, 24px, 32px)
        micro_scores = {}
        for s in (16, 24, 32):
            small = cv2.resize(img_mono, (s, s), interpolation=cv2.INTER_AREA)
            back = cv2.resize(small, (512, 512), interpolation=cv2.INTER_LINEAR)
            back_mask = binarize_foreground(back, bg_rgb=(255, 255, 255), thresh=45.0)
            micro_scores[s] = mask_iou(mask_mono, back_mask)
        micro_score = round(100.0 * (0.45 * micro_scores[16] + 0.35 * micro_scores[24] + 0.20 * micro_scores[32]), 1)
        micro_pass = micro_scores[16] >= 0.58 and micro_scores[24] >= 0.70

        # Gate 4: Out-of-Focus Blur Test (A Designer's Art, 1985)
        blur_scores = {}
        for sigma in (4, 8, 14):
            blurred = cv2.GaussianBlur(img_mono, (0, 0), sigmaX=sigma, sigmaY=sigma)
            bmask = binarize_foreground(blurred, bg_rgb=(255, 255, 255), thresh=80.0)
            blur_scores[sigma] = mask_iou(mask_mono, bmask)
        blur_score = round(100.0 * (0.4 * blur_scores[4] + 0.4 * blur_scores[8] + 0.2 * blur_scores[14]), 1)
        blur_pass = blur_scores[8] >= 0.60

        # Gate 5: SVG Element Economy
        struct = audit_svg_structure(svg_text)
        economy_pass = struct["fx_or_gradients"] == 0 and struct["primitives"] <= 14

        # Gate 6: WCAG Contrast (>= 3.0:1 for graphic marks)
        fg_contrasts = []
        for hx in struct["colors"]:
            rgb = parse_hex_color(hx)
            if rgb and rgb != bg_rgb:
                fg_contrasts.append(wcag_contrast(rgb, bg_rgb))
        min_contrast = min(fg_contrasts) if fg_contrasts else 1.0
        wcag_pass = min_contrast >= 3.0

        # Combined Karpathy Scalar Metric M (0 to 100)
        contrast_norm = min(1.0, (min_contrast - 1.0) / 6.0) * 100.0
        balance_penalty = min(8.0, (abs(bal["com_dx_pct"]) + abs(bal["com_dy_pct"])) * 0.4)
        M = round(
            max(
                0.0,
                0.22 * struct["economy_score"]
                + 0.20 * one_color_score
                + 0.20 * (fax_iou * 100.0)
                + 0.18 * micro_score
                + 0.12 * blur_score
                + 0.08 * contrast_norm
                - balance_penalty,
            ),
            2,
        )

        gates = {
            "one_color": one_color_pass,
            "fax_channel_loss": fax_pass,
            "micro_scale": micro_pass,
            "blur_survival": blur_pass,
            "svg_economy": economy_pass,
            "wcag_3_to_1": wcag_pass,
        }

        return {
            "M": M,
            "all_gates_pass": all(gates.values()),
            "gates": gates,
            "metrics": {
                "economy_score": struct["economy_score"],
                "primitives": struct["primitives"],
                "fx_or_gradients": struct["fx_or_gradients"],
                "color_count": struct["color_count"],
                "colors": struct["colors"],
                "one_color_iou": round(mono_iou, 3),
                "reversed_iou": round(rev_iou, 3),
                "fax_iou": round(fax_iou, 3),
                "micro_16_iou": round(micro_scores[16], 3),
                "micro_24_iou": round(micro_scores[24], 3),
                "micro_32_iou": round(micro_scores[32], 3),
                "blur_4_iou": round(blur_scores[4], 3),
                "blur_8_iou": round(blur_scores[8], 3),
                "blur_14_iou": round(blur_scores[14], 3),
                "min_wcag_contrast": round(min_contrast, 2),
                **bal,
            },
            "images": {
                "color": img_color,
                "mono": img_mono,
                "rev": img_rev,
                "fax": cv2.cvtColor(fax_sim, cv2.COLOR_GRAY2RGB),
                "blur8": cv2.GaussianBlur(img_mono, (0, 0), sigmaX=8, sigmaY=8),
                "small16": cv2.resize(
                    cv2.resize(img_mono, (16, 16), interpolation=cv2.INTER_AREA),
                    (128, 128),
                    interpolation=cv2.INTER_NEAREST,
                ),
            },
        }
    finally:
        if own_tmp:
            tmp_obj.cleanup()


def load_font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_proof_sheet(
    iterations: list,
    out_path: str,
    brand_name: str = "BRAND",
    tagline: str = "Deterministic vector rendering + Paul Rand backpressure gates (One-Color, Enron Fax, Blur, 16px, Economy, WCAG)",
):
    """Build a crisp modernist proof & Karpathy Loop audit sheet PNG."""
    cols = ["COLOR MASTER", "MONO B/W", "REVERSED", "FAX TEST", "BLUR (s=8)", "16PX PIXEL"]
    row_h = 248
    header_h = 112
    col_w = 190
    label_w = 435
    W = label_w + len(cols) * col_w + 40
    H = header_h + len(iterations) * row_h + 45

    canvas = Image.new("RGB", (W, H), (248, 248, 246))
    draw = ImageDraw.Draw(canvas)

    f_title = load_font(28, bold=True)
    f_sub = load_font(14, bold=False)
    f_col = load_font(12, bold=True)
    f_lbl = load_font(17, bold=True)
    f_stat = load_font(13, bold=False)
    f_badge = load_font(12, bold=True)

    draw.rectangle([0, 0, W, 6], fill=(17, 17, 17))
    draw.text((28, 22), f"{brand_name}  |  PAUL RAND SVG PIPELINE  &  KARPATHY LOOP AUDIT", fill=(17, 17, 17), font=f_title)
    draw.text((28, 58), tagline, fill=(90, 90, 88), font=f_sub)

    for i, c in enumerate(cols):
        cx = label_w + i * col_w + col_w // 2
        bbox = draw.textbbox((0, 0), c, font=f_col)
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw // 2, header_h - 24), c, fill=(85, 85, 82), font=f_col)
    draw.line([(28, header_h - 4), (W - 28, header_h - 4)], fill=(20, 20, 20), width=2)

    for r_idx, it in enumerate(iterations):
        y0 = header_h + r_idx * row_h
        res = it["result"]
        m = res["metrics"]
        g = res["gates"]

        if it.get("status") == "WINNER":
            draw.rectangle([16, y0 + 6, W - 16, y0 + row_h - 6], fill=(238, 244, 240), outline=(22, 118, 68), width=2)

        status = it["status"]
        badge_color = (22, 118, 68) if status in ("KEEP", "WINNER") else (188, 38, 34)
        draw.text((30, y0 + 22), it["name"], fill=(17, 17, 17), font=f_lbl)
        draw.rectangle([30, y0 + 50, 128, y0 + 72], fill=badge_color)
        draw.text((40, y0 + 54), status, fill=(255, 255, 255), font=f_badge)
        draw.text((140, y0 + 52), f"M = {res['M']:.2f}", fill=(17, 17, 17), font=f_lbl)

        stats = [
            it["change"],
            f"Primitives: {m['primitives']}  |  FX: {m['fx_or_gradients']}  |  Colors: {m['color_count']}",
            f"Fax IoU: {m['fax_iou']:.2f}  |  16px: {m['micro_16_iou']:.2f}  |  Blur8: {m['blur_8_iou']:.2f}",
            f"1-Color IoU: {m['one_color_iou']:.2f}  |  Min WCAG: {m['min_wcag_contrast']:.1f}:1",
            f"Optical COM offset: ({m['com_dx_pct']:+.1f}%, {m['com_dy_pct']:+.1f}%)  |  Fill: {m['fill_ratio']:.2f}",
            "Gates: " + " ".join([("OK" if v else "X") + ":" + k[:3].upper() for k, v in g.items()]),
        ]
        sy = y0 + 88
        for s_line in stats:
            draw.text((30, sy), s_line, fill=(65, 65, 62), font=f_stat)
            sy += 23

        imgs = [
            res["images"]["color"],
            res["images"]["mono"],
            res["images"]["rev"],
            res["images"]["fax"],
            res["images"]["blur8"],
            res["images"]["small16"],
        ]
        thumb_sz = 160
        for i, arr in enumerate(imgs):
            tx = label_w + i * col_w + (col_w - thumb_sz) // 2
            ty = y0 + (row_h - thumb_sz) // 2
            pil_t = Image.fromarray(arr).resize((thumb_sz, thumb_sz), Image.Resampling.NEAREST if i == 5 else Image.Resampling.LANCZOS)
            canvas.paste(pil_t, (tx, ty))
            draw.rectangle([tx - 1, ty - 1, tx + thumb_sz, ty + thumb_sz], outline=(200, 200, 196), width=1)

        if r_idx < len(iterations) - 1:
            draw.line([(28, y0 + row_h), (W - 28, y0 + row_h)], fill=(220, 220, 215), width=1)

    draw.text((28, H - 28), "Pipeline v2: SVG -> WeasyPrint/pdftoppm -> OpenCV/NumPy Gates + Optical Balance | Keep only when M increases AND all 6 gates pass.", fill=(110, 110, 106), font=f_stat)
    canvas.save(out_path)
    return out_path


# ---------------------------------------------------------------------------
# Local FFmpeg Logo Reveal Generator
# ---------------------------------------------------------------------------
def render_logo_reveal_mp4(
    master_color_png: str,
    master_rev_png: str,
    out_mp4: str,
    brand_name: str = "BRAND",
    subtitle: str = "PURE VECTOR  |  ONE-COLOR VERIFIED",
    accent_rgb=(200, 30, 30),
):
    """Create a crisp 3.8-second modernist identity sting MP4 using PIL frames + FFmpeg."""
    W, H, FPS = 960, 540, 30
    total_frames = int(3.8 * FPS)
    c_img = Image.open(master_color_png).convert("RGB").resize((300, 300), Image.Resampling.LANCZOS)
    r_img = Image.open(master_rev_png).convert("RGB").resize((300, 300), Image.Resampling.LANCZOS)
    f_word = load_font(44, bold=True)
    f_tag = load_font(15, bold=False)

    def ease_out_cubic(t):
        return 1.0 - (1.0 - t) ** 3

    with tempfile.TemporaryDirectory() as td:
        for i in range(total_frames):
            t = i / float(FPS)
            if t < 2.25:
                bg = (250, 250, 248)
                fg = (17, 17, 17)
                frame = Image.new("RGB", (W, H), bg)
                draw = ImageDraw.Draw(frame)

                p = ease_out_cubic(min(1.0, t / 0.85))
                mark_sz = int(185 + 95 * p)
                m_resized = c_img.resize((mark_sz, mark_sz), Image.Resampling.LANCZOS)
                mx = W // 2 - mark_sz // 2
                my = int(H // 2 - mark_sz // 2 - 30 + (1 - p) * 22)
                if t < 0.6:
                    alpha = ease_out_cubic(t / 0.6)
                    bg_tile = Image.new("RGB", (mark_sz, mark_sz), bg)
                    m_resized = Image.blend(bg_tile, m_resized, alpha)
                frame.paste(m_resized, (mx, my))

                if t >= 0.65:
                    rp = ease_out_cubic(min(1.0, (t - 0.65) / 0.45))
                    rw = int(190 * rp)
                    draw.rectangle([W // 2 - rw // 2, 408, W // 2 + rw // 2, 412], fill=accent_rgb)

                if t >= 0.85:
                    tp = ease_out_cubic(min(1.0, (t - 0.85) / 0.4))
                    col = tuple(int(bg[k] + (fg[k] - bg[k]) * tp) for k in range(3))
                    bb = draw.textbbox((0, 0), brand_name, font=f_word)
                    tw = bb[2] - bb[0]
                    draw.text((W // 2 - tw // 2, 424), brand_name, fill=col, font=f_word)
            else:
                bg = (14, 14, 14)
                fg = (255, 255, 255)
                frame = Image.new("RGB", (W, H), bg)
                draw = ImageDraw.Draw(frame)
                frame.paste(r_img, (W // 2 - 150, H // 2 - 175))
                draw.rectangle([W // 2 - 95, 408, W // 2 + 95, 412], fill=accent_rgb)
                bb = draw.textbbox((0, 0), brand_name, font=f_word)
                tw = bb[2] - bb[0]
                draw.text((W // 2 - tw // 2, 424), brand_name, fill=fg, font=f_word)
                sb = draw.textbbox((0, 0), subtitle, font=f_tag)
                draw.text((W // 2 - (sb[2] - sb[0]) // 2, 484), subtitle, fill=(165, 165, 160), font=f_tag)

            frame.save(os.path.join(td, f"f_{i:04d}.png"))

        subprocess.run(
            [
                "ffmpeg", "-y", "-framerate", str(FPS),
                "-i", os.path.join(td, "f_%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "18", "-movflags", "+faststart",
                out_mp4,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    return out_mp4
