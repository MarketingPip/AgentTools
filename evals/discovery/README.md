# Can an agent find the right skill?

The test asks whether the original repository and path appear among five results. A matching name from a different publisher does not count. The descriptions are public and often include the skill name. This measures retrieval, not completion, safety, prompt quality or a change in model weights.

| Sample | Scored / fetched | Original top 1 | Revised top 1 | Original top 5 | Revised top 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Development](development.json) | 62 / 75 | 8 | 26 | 9 | 37 |
| [Held out by path](holdout.json) | 80 / 91 | 7 | 31 | 8 | 51 |

The original ranker rejected a candidate unless it matched at least one third of query terms. Many reasonable descriptions include more context than the folder name. We removed that threshold, weighted rare tokens more heavily than common ones, normalized some plurals and gave less weight to folder context. On the second set 43 paths entered the top five and none left. **29 of 80 still missed.** Publishers overlap across sets. This is a small convenience sample with no relevance judgments for alternative correct results. More permissive results may increase irrelevant matches. Always read the candidate.

For a concrete example inspect the [actual result](example.json) and [support case](../../examples/discovery.md). The offline index was generated through GitHub repository trees. Each tree was checked for truncation and the returned revision was checked against the main branch at collection time. Pinned names may go stale.

## Reproduce

Run `python3 -B evals/discovery/check.py`. This tests 20 development queries, exact lookup of 1,127 distinct parent names, output constraints, missing credentials, mocked HTTP contracts, missing permission, a decision crossover and invalid probabilities. It does not fetch the Internet. The skills.sh authenticated endpoint was not exercised on this host.

For a retrieval replay use the paths in the desired results file and the revisions in [sources.json](../../.agents/skills/skill-discovery/assets/sources.json). With authorized access fetch lines 1–25 of each pinned public file as UTF-8. Supply a JSON array of triples, each containing the repository string, relative path and header text. Run `python3 -B evals/discovery/probe.py < headers.json > results.json`. Compare the hashes before comparing ranks. The probe uses up to twelve initial alphanumeric words of the first description line and skips lines with fewer than four. Both methods see identical text. Raw external instructions are excluded from the results.

The first sample took up to six evenly spaced paths per source. The second took up to eight from the reversed remainder after freezing the new ranker. Both omitted legacy, system, automation, security and bio-research paths. Future improvements need a fresh split, irrelevant-query controls and paired end tasks with a verified artifact.

## What we took from REA and LeanREA

[REA](https://github.com/morluto/rea/tree/98f8f53e9b9a20c7bcd8e9fc84c619982c37b3d0) links an explanation to evidence. [LeanREA's benchmark](https://github.com/aicodeking/leanrea/blob/09ba4aa0217f82cd880f855a60b877f59f39b22b/bench/BENCHMARK.md) compares three conditions on the same work. Those projects specialize in reverse engineering. Neither is a general reasoning benchmark. We applied their evidence and cost questions to general tasks without installing either project.

For the next end-to-end experiment, freeze the tool budget, model, inputs and scoring before workers start. Compare unaided, short operator prompt, and operator with discovery plus a selected package. Separate retrieval time, inspection time and execution cost. For each attempt inspect the artifact independently, record unnecessary actions and count a false success as a failure. Use [paired evaluation](../operator/README.md) for the existing two-arm baseline. No three-arm model experiment is claimed here.

## Optional named-skill typo companion (DEV)

The packaged finder and its offline ZIPs are unchanged. In a full checkout, the
separate stdlib companion can make a narrow, unique pinned suggestion when the
lexical finder returns zero candidates for a misspelled two- or three-word skill
name. It does not fuzzy-match task descriptions, output formats, publisher hints,
or ambiguous names and never installs or executes a skill. This companion is
not yet bundled in the offline kits.

~~~sh
python3 -I -S tools/skill-typo-discovery.py "jupytar notebok" --typo-suggestions
python3 -B -m unittest discover -s evals/discovery -p 'test_typo_suggestions.py'
~~~

Without the flag, ordinary query/limit output is the existing offline lexical
result. With the flag, nonempty lexical results are preserved exactly. A
fallback is explicitly labeled `named-typo-suggestion` and must point to a unique
pinned source/path; inspect that package before relying on it. No model or
end-task performance improvement is claimed; these are authored DEV controls,
not a held-out score.
