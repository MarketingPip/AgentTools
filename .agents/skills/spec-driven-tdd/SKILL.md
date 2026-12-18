---
name: spec-driven-tdd
description: Turn agreed behavior into a runnable acceptance scenario and implement it with verified red-green-refactor. Use for features, regressions, and behavior changes needing reproducible evidence.
---

# Spec-driven TDD

1. Identify the user-visible behavior, supported entry point, and boundary. Give each essential criterion a stable ID, including a meaningful failure case. Start with the [Gherkin example](assets/restore-project.feature) when readable acceptance scenarios help. Reuse the existing test runner; do not adopt a new runner just to use Gherkin syntax.
2. **Red:** Run the unchanged code against the new assertion and record the actual reason it failed. A missing dependency, wrong locator, app crash unrelated to the criterion, or pre-existing unrelated failure is not a valid red. If the scenario already passes, record that it needed no change.
3. **Green:** Make the smallest scoped correction and rerun the same check. Do not weaken assertions or substitute a mock for the behavior that needs verification.
4. **Refactor:** Simplify after green; rerun the focused and relevant broader checks. If the feature is user-facing, run the representative flow through the real supported entry point.
5. Report criterion → test → observed result. Distinguish pass, fail, blocked and not run. Include the command and evidence path.

Reference: [Cucumber's Gherkin specification](https://cucumber.io/docs/gherkin/reference/).

For playable games, hand off from model/rules tests to [Game Studio QA](../game-studio-qa/SKILL.md) for real input, replay and negative controls.
