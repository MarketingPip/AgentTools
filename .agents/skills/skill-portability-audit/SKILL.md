---
name: skill-portability-audit
description: Audit Agent Skills packages for portable metadata, missing references, unsafe assumptions and reproducible positive/negative tests. Use before publishing, importing or updating reusable agent skills.
---

# Skill portability audit

1. Choose one complete skill directory (SKILL.md plus referenced assets). Read host instructions and [skill lifecycle](../../../workflows/skill-lifecycle.md).
2. Run `python3 scripts/audit-agent-skills.py --root .agents/skills` to check structural metadata and local Markdown links. Fail closed on path traversal, missing references and duplicate names.
3. Review operational behavior manually: are triggers specific, commands scoped, prerequisites stated, destructive actions gated, and native/API dependencies conditional?
4. Run a synthetic positive and a deliberate negative/boundary fixture using the actual intended runner. Record separately from the static audit. Do not execute downloaded scripts merely to audit them.
5. For importing upstream content, preserve license, attribution, repository, exact revision, and declared dependencies. Prefer linking to managed/first-party vendor skills rather than copying their host installation.
6. Report structural PASS/FAIL, tested runtime capability, remaining gaps and the exact revision. Static validity never proves safe or useful behavior.
