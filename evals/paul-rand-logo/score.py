#!/usr/bin/env python3
"""Blind scorer for the Paul Rand SVG pipeline.

Usage:
    venv/bin/python score.py <directory>

Scans <directory> (non-recursive) for pairs  <name>.svg + <name>-mono.svg
and prints one JSON object to stdout:

    {"<name>": {"M": float, "all_gates_pass": bool,
                "gates": {"one_color": bool, "fax_channel_loss": bool,
                          "micro_scale": bool, "blur_survival": bool,
                          "svg_economy": bool, "wcag_3_to_1": bool},
                "metrics": {...}}, ...}

A pair that fails to render/score gets {"error": "..."} instead of aborting
the whole run. Files without a matching -mono partner are listed under
"_unpaired". Nothing but JSON goes to stdout (library warnings -> stderr).

If run under a python without cv2/weasyprint, it re-execs itself with the
sibling venv (./venv/bin/python) when that exists.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PIPELINE_DIR = os.path.normpath(os.path.join(
    HERE, "..", "..", ".agents", "skills", "rand-svg-logo-pipeline", "scripts"))


def _ensure_deps():
    try:
        import cv2  # noqa: F401
        import weasyprint  # noqa: F401
        return
    except ImportError:
        venv_py = os.environ.get("RAND_PIPELINE_PYTHON", "")
        if os.path.exists(venv_py) and not os.environ.get("_RAND_SCORE_REEXEC"):
            os.environ["_RAND_SCORE_REEXEC"] = "1"
            os.execv(venv_py, [venv_py, os.path.abspath(__file__)] + sys.argv[1:])
        raise


def score_directory(directory):
    _ensure_deps()
    sys.path.insert(0, PIPELINE_DIR)
    from rand_svg_pipeline import run_paul_rand_gates

    names = sorted(f[:-4] for f in os.listdir(directory)
                   if f.endswith(".svg") and not f.endswith("-mono.svg"))
    results = {}
    unpaired = []
    for name in names:
        color_path = os.path.join(directory, f"{name}.svg")
        mono_path = os.path.join(directory, f"{name}-mono.svg")
        if not os.path.exists(mono_path):
            unpaired.append(name)
            continue
        try:
            with open(color_path) as f:
                color_svg = f.read()
            with open(mono_path) as f:
                mono_svg = f.read()
            res = run_paul_rand_gates(color_svg, mono_svg)
            results[name] = {
                "M": res["M"],
                "all_gates_pass": res["all_gates_pass"],
                "gates": res["gates"],
                "metrics": res["metrics"],
            }
        except Exception as exc:  # keep blind runs alive; report per-pair
            results[name] = {"error": f"{type(exc).__name__}: {exc}"}
    if unpaired:
        results["_unpaired"] = unpaired
    return results


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__, file=sys.stderr)
        return 2
    directory = argv[1]
    if not os.path.isdir(directory):
        print(json.dumps({"error": f"not a directory: {directory}"}))
        return 1
    print(json.dumps(score_directory(directory), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
