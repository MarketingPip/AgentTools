#!/usr/bin/env python3
"""Gate-outcome tests for rand_svg_pipeline, from the 2026-12-31 reproduction.

Fixtures (tests/fixtures/): one strong mark, one weak baseline, and three
negative controls each aimed at a target gate. Expected outcomes are the
measured reproduction results, asserted as gate booleans + M bands (not exact
floats, so renderer patch versions do not flake the suite).

Run:  python3 -m pytest tests/            (or plain: python3 tests/test_rand_svg_pipeline.py)
Deps: scripts/requirements.txt + pdftoppm. Skips cleanly when deps are missing.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
FIXTURES = HERE / "fixtures"

try:
    import cv2  # noqa: F401
    import weasyprint  # noqa: F401
    from rand_svg_pipeline import run_paul_rand_gates, wcag_contrast, parse_hex_color
    HAVE_DEPS = True
except Exception as exc:  # missing deps -> skip, never fake a pass
    HAVE_DEPS = False
    SKIP_REASON = f"pipeline deps unavailable: {exc}"


def score(name):
    color = (FIXTURES / f"{name}.svg").read_text()
    mono = (FIXTURES / f"{name}-mono.svg").read_text()
    return run_paul_rand_gates(color, mono)


def check(name, expect_gates, m_lo, m_hi):
    res = score(name)
    assert res["gates"] == expect_gates, f"{name}: gates {res['gates']} != {expect_gates}"
    assert res["all_gates_pass"] == all(expect_gates.values()), name
    assert m_lo <= res["M"] <= m_hi, f"{name}: M={res['M']} outside [{m_lo}, {m_hi}]"
    return res


ALL_PASS = dict(one_color=True, fax_channel_loss=True, micro_scale=True,
                blur_survival=True, svg_economy=True, wcag_3_to_1=True)


def test_strong_beacon_passes_all_gates():
    # Reproduction: M=93.36, 6/6.
    check("strong-beacon", ALL_PASS, 88, 98)


def test_weak_baseline_fails_five_gates():
    # Reproduction: M=34.47, 1/6 (only one_color passes; pastels vanish in fax).
    check("weak-baseline", dict(ALL_PASS, fax_channel_loss=False, micro_scale=False,
                                blur_survival=False, svg_economy=False,
                                wcag_3_to_1=False), 25, 45)


def test_negative_control_wcag_only():
    # Pale gray geometry: M=88.96 yet wcag fails alone (2.68:1) — M is
    # compensatory, so the keep rule must require all gates, not M alone.
    check("neg-wcag-pale", dict(ALL_PASS, wcag_3_to_1=False), 80, 95)


def test_negative_control_micro_only():
    # Thin spokes: M=83.42, micro_scale fails alone (16px IoU 0.358).
    check("neg-micro-thin", dict(ALL_PASS, micro_scale=False), 75, 92)


def test_negative_control_fax_and_coupled_wcag():
    # Pale-yellow half vanishes in fax (IoU 0.496); WCAG failure is forced:
    # any plain fill light enough to vanish in fax is <3:1 on white.
    check("neg-fax-color", dict(ALL_PASS, fax_channel_loss=False,
                                wcag_3_to_1=False), 70, 88)


def test_wcag_math():
    assert abs(wcag_contrast((0, 0, 0), (255, 255, 255)) - 21.0) < 0.01
    assert parse_hex_color("#14213D") == (20, 33, 61)
    assert parse_hex_color("black") == (0, 0, 0)


if __name__ == "__main__":
    if not HAVE_DEPS:
        print(f"SKIP: {SKIP_REASON}")
        sys.exit(0)
    tests = [(n, f) for n, f in sorted(globals().items())
             if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"PASS {name}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL {name}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
else:
    # pytest collection: skip module cleanly without deps.
    try:
        import pytest
        if not HAVE_DEPS:
            pytestmark = pytest.mark.skip(reason=SKIP_REASON)
    except ImportError:
        pass
