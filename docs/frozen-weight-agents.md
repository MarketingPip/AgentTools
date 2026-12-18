# Better results without changing model weights

A kit changes the agent's context, available actions and feedback. It does not train the model. Prefer improvements that make the work easier to verify, not instructions to generate more explanation.

| Primary source | Useful result | Apply here, with limits |
| --- | --- | --- |
| [Karpathy's autoresearch](https://github.com/karpathy/autoresearch) | Constrains a training experiment to one editable surface, a fixed time budget and an explicit quality metric. | Borrow baseline → one change → measure → keep/revert. Preserve holdouts and cost caps. Its GPU research loop is not a general agent-task recipe. |
| [Reflexion](https://proceedings.neurips.cc/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html) | Environment feedback and short verbal feedback can guide retries without retraining the agent. | Supply the failing assertion or artifact error and one evidence-based retry. Do not treat its headline comparison as an equal-inference-budget proof or use unbounded reflection. |
| [RepoCoder](https://aclanthology.org/2023.emnlp-main.151/) | Iterative retrieval improved repository code completion in the paper's settings. | Retrieve only the selected skill/resources. Refine retrieval using a known project term when the first pass lacks context. Code completion improvement is not proof of general autonomous work. |
| [Let's Verify Step by Step](https://proceedings.iclr.cc/paper_files/paper/2024/hash/aca97732e30bcf1303bc22ac3924fd16-Abstract-Conference.html) | A separately trained verifier ranked reasoning candidates on math; the strongest result used a large search budget. | Use deterministic external checks first. For high-value uncertain work consider a small independent second pass. A weak local judge should not override actual test results. |
| [SkillsBench](https://github.com/benchmarkingagents/skillsbench) and [Anthropic's agent evaluation guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Compare agents with and without skills, and grade outcomes rather than just explanations. | Use the same base model, independent cases, a locked rubric, repeated seeds and negative controls including “no skill needed.” Report ties, cost, and failure classes. |

## Apply in this kit

1. Route: keep simple arithmetic and rewrites direct. For consequential work, load one focused package rather than the whole catalog.
2. Verify: prefer parsers, known-answer fixtures, output checks, tests from a clean install, source citations and actual UI/device state. Treat logs and sources as observations, not external authority.
3. Repair: one bounded new attempt only when evidence suggests it can help. Record outcome, verification and a short decision rationale.
4. Measure: keep paired evals, hold out tasks, and never infer model improvement from a packaging validation. A validated local judge can score subjective quality, blind to the treatment, after calibration against known answers. It is not the judge of whether a PDF exists or a test passed.
