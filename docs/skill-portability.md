# Project skill portability inventory

The [machine-readable manifest](skill-portability.json) records the exact canonical and legacy package roster, tracked member Git objects, and declared relative Markdown references outside each package. It distinguishes full-checkout requirements from link-contained candidates, **not** from runtime-verified installations.

Current audited baseline: 30 canonical skills, six legacy reference guides; 15 canonical packages link outside their package (50 relative links to 29 distinct targets), and 15 are link-contained candidates. Neither label promises dynamic code closure, upstream availability, a native host's discovery behavior, or model performance.

Run from the complete Git checkout:

```bash
python3 scripts/skill-portability.py --check docs/skill-portability.json
python3 -B -m unittest discover -s tests -p test_skill_portability.py
# Generate a fresh file, inspect diff and replace the tracked manifest deliberately:
python3 scripts/skill-portability.py --output /tmp/agenttools-portability-new.json
```

The verifier reads tracked Markdown with exact Git blob identity, validates relative paths against Git's tree, and refuses missing, escaping, ambiguous case-folded, symlink/submodule or stale source cases. It does not execute or install a skill. Supported Markdown inline links and reference definitions are counted; code-path, HTML and dynamic dependencies are deliberately out of scope.

Use full checkout for packages with outside dependencies. Follow the [packaging contract](skill-packaging.md) and native host documentation. Native discovery, standalone install and runtime acceptance require separate evidence. In particular an independently materialized bounded-reviewer package passed four in-memory replay controls and matched its recorded trace, but this was not Vercel CLI/host installation or model inference. A pinned isolated native discovery/install experiment remains separate; no frozen-model uplift claim.
