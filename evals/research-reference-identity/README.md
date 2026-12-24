# Research reference identity calibration (development only)

This is an offline, two-reference identity mechanism check for development task 46 from [DeepResearch Bench II](https://github.com/imlrz/DeepResearch-Bench-II/tree/ca2d511449646318535fd88c00790f4e85f18a7f). It is not a research-report evaluator or an official DRB-II score. The previously executed baseline/kit reports are not included or regraded; no improvement is claimed. No held-out task is included or accessed.

The first calibration (V1) had six authored unit tests pass in a local execution. V1.1 preserves those six test methods, corrects the nonstring URL rejection category, and adds four authored registry validation test methods. The exact frozen V1.1 source was executed locally: **10/10 synthetic unit-test methods passed (natural exit code 0)**. Independent review verified the local execution evidence against the frozen inputs and receipts; this is not a hosted CI result, model evaluation, prior-report regrade, or held-out benchmark. The local terminal evidence SHA-256 is `bd6a278fd2cf956763e70cf0f88204018c9fec634bc925332ed7e03cff838ce7`; stderr SHA-256 is `25210d27689f3bd1f31d921136c6d80aa86778ce78fb566e0d183312b42477dc`. These are receipt checksums, not publicly hosted artifacts.

## Run the offline controls

From repo root:

```sh
python3 -B -m unittest discover -s evals/research-reference-identity -p 'test_*.py'
```

Python standard library only; no model, network, or credentials are required. The registry is pinned by SHA-256, and loading checks one bounded byte snapshot before parsing. The loader checks the closed envelope and reference group structures, duplicate keys, canonical DOI syntax, and exact verified alias sets. An optional expected digest must come from a separately trusted operator, never the candidate registry. The default bundled digest is recommended. Alternative trusted metadata requires independent primary-source review, not just a structural check.

This is a cooperating loader/scorer interface: use `load_registry` to produce the registry passed to `score`. Returned dictionaries are mutable, not a sandbox or protection against arbitrary in-process code. Do not accept arbitrary registries or free-text reports as trusted input. Citation rows are evaluator-reviewed URL/title/ordered-surname metadata; the scorer rejects unknown identities, mismatches and duplicate canonical groups. Identity matching does not establish factual support, citation completeness, or correct independent provenance.

## Source identity provenance

The two reference identities are corroborated by the [University of Melbourne author-hosted publication](https://clouds.cis.unimelb.edu.au/~rbuyya/papers/Graph-AutoScaleTSE.pdf) and the [Institut Polytechnique de Paris publication record](https://researchportal.ip-paris.fr/en/publications/efficient-computation-of-optimal-thresholds-in-cloud-auto-scaling/). The original DRB-II task 46 is attributed to Ruizhe Li and DeepResearch Bench II contributors under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The registry contains derived bibliographic identifiers only, not the source task/rubric or article text. Both exact DOI links and one verified author/institutional URL per DOI are accepted; unverified aliases remain rejected.

The first paired pilot's known alias false negatives justify this mechanism calibration, not post-hoc replacement of its frozen scoring metric. Any future benchmark must independently pre-register its own task, rubric, sources, scorer, treatment and budgets before generating reports.
