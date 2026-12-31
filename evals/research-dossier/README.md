# Research dossier benchmark

This is a runnable artifact grader, not an LLM scoring its own answer. Six claims across two fictional records cases cover shared attendance, an allegation with a duplicate mirror, an invitation that did not establish attendance, and a documented agreement. The grader reads the actual JSON ledger, verifies claim coverage, evidence class, attribution, chronology, claim-specific locators and provenance. It confirms the companion dossier exists, but does not claim to score its editorial quality. It rejects six deliberately bad claim ledgers, fifteen malformed-structure controls (including objects masquerading as evidence arrays, duplicate/unknown cases, and duplicate JSON keys), and accepts its positive control.

| Agent condition | Fresh runs | Claim passes | Complete structured ledgers |
| --- | ---: | ---: | ---: |
| No kit | 2 | 10/12 | 0/2 |
| First research runbook | 2 | 10/12 | 0/2 |
| Revised runbook | 2 | 12/12 | 2/2 |

A baseline agent attached a real but irrelevant passage to a contract claim. The other baseline agent and both first-runbook agents used a **proposed meeting date** as the date of the invitation itself. The revised version explicitly separates proposed dates from occurrence dates and forbids irrelevant locators. Both fresh repeats with that guidance passed all checks.

The revision was made after seeing failures on this **same packet**. That is a useful regression fix, not held-out or broad performance proof. Six fresh native agents ran the two cases from local copies; the group was not blinded and OS-level network isolation was not audited. No agent had the grader. Raw Markdown and JSON outputs are in `runs/`. Next proof: use an unseen packet (including scanned/conflicting records) and a different runner with the same model/options, permissions, tool budgets and grader hidden from the candidate. Keep manual review for publication, privacy, and factual wording not covered by assertions.

## Run it

From repo root:
~~~sh
python3 evals/research-dossier/score.py \
  --baseline evals/research-dossier/runs/plain1/ledger.json evals/research-dossier/runs/plain2/ledger.json \
  --kit evals/research-dossier/runs/refined1/ledger.json evals/research-dossier/runs/refined2/ledger.json \
  --require-kit-all
~~~

To run new agents, provide [packet.json](packet.json) and [the task](task.txt) in separate workspaces. Give the kit arm [the actual skill](../../.agents/skills/source-research-workflow/SKILL.md) plus the [tool runbook](../../.agents/skills/source-research-workflow/references/runbook.md), and give the baseline no skill. Save each `ledger.json` next to `dossier.md`. Compare the same paths and review actual failures; don't grade only the assistant’s final message. For the unrefined group, supply `runs/kit1/ledger.json` and `runs/kit2/ledger.json` to the scorer **without** `--require-kit-all`. Use `--require-kit-all` in CI for saved positive runs; intentional negative controls are tested every invocation.
