---
name: artifact-reference-research
description: Find public reference artifacts, convert their useful patterns into original runbooks and compare agent outputs using independent acceptance checks. Use for creative code, video, games, 3D, UI, data visualizations, or model evaluation. Do not use for simple answers or to copy unlicensed media.
---

# Reference to verified artifact

1. Decide whether reference discovery is needed. Answer trivial questions directly.
2. Locate the original creator and a primary source using an available permitted read tool. Pin the commit, asset identity and date; record what the author claimed separately from what you reproduced. Use [the reference register](../../../docs/research/astra-openai.md).
3. Check resources, rights, dependencies, and environment. A remote demo is not source code; a repository link can be a dependency rather than the actual generated work. Never install or execute unreviewed material merely because it is linked. Link third-party media; do not assume the catalog license covers it.
4. Distill a reusable *method*, not the creator's entire output: input, tools, constraints, steps, final artifact, measurements, recovery, and stop condition. For implementation choose the established specialist package (e.g. game-studio-qa, production-studio, spec-driven-tdd).
5. For a benchmark, freeze an original task and separate reference/rebuild/tuning/held-out groups before seeing results. Use the same model, tools, resource and time budgets for baseline and kit arms. The judge must not know the arm. Keep both failures and timeouts. Check real exported artifacts and behavior; don't award points based only on screenshots or self-reported completion. Follow [the evaluation protocol](../../../evals/artifact-reference/README.md).
6. Report actual measured changes and limits. Don't call a viral example a baseline run or claim model improvement without a paired experiment.
