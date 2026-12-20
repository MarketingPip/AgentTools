# Start here: a handbook for agents doing real work

[Restricted host guide](docs/limited-hosts.md) · [Native capability inventory](.agents/skills/native-capability-map/SKILL.md) · [Evaluation suite](evals/frontier/README.md)

[Run a task](RUN-ANY-TASK.md) · [Find a skill](.agents/skills/skill-discovery/SKILL.md) · [20 worked decisions](.agents/skills/decision-lab/assets/methods.md) · [Discovery evaluation](evals/discovery/README.md) · [Offline bundle](examples/outputs/discovery-kit.zip)

If the job needs a capability the current agent lacks, search by the missing operation. The offline index covers 1,169 public SKILL.md paths in 13 repositories. Inspect a match before use. Already have a proven route? Use it directly.

~~~sh
python3 -I -S .agents/skills/skill-discovery/scripts/find.py "ticket triage" --limit 3
~~~

See [how the result changed a support decision](examples/discovery.md). The bundle contains six packages, their examples and the public path index. Upstream packages and runtime dependencies are separate.

[Worked tasks](examples/operator.md) · [Agent and swarm prompts](prompts/agent-patterns.md) · [Paired evaluations](evals/operator/README.md)

This handbook is for any agent, not just Codex or coding. Open the section matching the requested result. In Codex, this repository also exposes the packages under `.agents/skills/`. Other Agent Skills-compatible agents can load a whole package, and any agent can read its SKILL.md directly.

Use the [copy-ready agent prompt](RUN-ANY-TASK.md) when handing this kit to any agent. Check the [capability playbook](workflows/capability-routing.md) before assuming a shell, network, storage or permission. Start with [SETUP](SETUP.md) for downloads and permissions or copy a [role prompt](prompts/README.md). For arithmetic, a one-line rewrite, or another straightforward task, skip unnecessary skills and tools. A saved draft with no PDF means export is blocked, not complete.
1. **Define done.** State the deliverable, destination, boundaries, acceptance checks, and decisions that need explicit approval.
2. **Look first.** Inspect the current files, tools and prior work. Reuse maintained implementations and established workflows before building another one. Record the one or two facts that justify your choice.
3. **Plan only as far as needed.** Break work into checkable units. Do simple work directly; delegate independent units, with an owner, constraints and a test. Keep one coordinator responsible for final delivery.
4. **Drive the next safe step.** Run the check, record actual evidence, fix the smallest evidenced gap and repeat within explicit limits. Preserve usable work if something remains blocked. Stop at approval boundaries, do not route around them.
5. **Verify and deliver.** Reopen the real output in the intended location. Report the artifact, what passed, what did not, and what remains. Use a short decision summary and evidence links, not a private reasoning transcript.

| Job | Start here | What done looks like |
| --- | --- | --- |
| Video, motion and audio | [Studio](guides/studio.md) | Editable assets, a rendered clip, and visual/audio QC |
| Coding, Python, JavaScript, games, web data | [Build and test](guides/build-and-test.md) | Behavior spec, verified change, and rerun command |
| Extract public or saved web data and chart it | [Extract-to-Chart](.agents/skills/extract-to-chart/SKILL.md) | Source-linked data, checked units and chart, reproducible trace |
| Canadian product recall evidence | [Recall checker](.agents/skills/health-recall-evidence/SKILL.md) | Exact notice and lot status; unknown stays unknown, not a safety determination |
| Bank of Canada USD/CAD data | [Finance data evidence](.agents/skills/finance-data-evidence/SKILL.md) | Dated, source-linked official rate and correct units, not financial advice |
| Browser and device testing | [Device QA](.agents/skills/coding-agent-device-qa/SKILL.md) | A result on the right engine/OS, not just a screenshot |
| Writing, research and operations | [Writing and research](guides/writing-and-research.md) | The usable document/decision, its sources, and the right audience |
| Coordinating agents | [Delegation and loops](guides/orchestration.md) | Scoped tasks, integrated output, independent proof |
| Find an existing skill or handle an unfamiliar task | [Skill discovery and fallback](docs/find-skills.md) | First-party tool, safe fixture, or a direct answer |
