# Build and test

| Job | Reuse first | Acceptance |
| --- | --- | --- |
| Small behavior change | [Spec-driven TDD](../.agents/skills/spec-driven-tdd/SKILL.md) with the current runner | Baseline fails for the expected reason, scoped change passes, regressions still pass |
| Multi-feature or contested spec | [GitHub Spec Kit](https://github.com/github/spec-kit); use [Gherkin](https://cucumber.io/docs/gherkin/reference/) for concrete examples | Agreed scope, linked scenarios, implementation and proof |
| Python utilities and automation | Existing project commands; [unittest](https://docs.python.org/3/library/unittest.html) or existing pytest setup | Clean run, fixture cases, negative cases, no ambient credentials |
| JavaScript tools and UI | Existing Node/browser entry point and [Playwright](https://playwright.dev/docs/intro) for experience-level checks | Correct data/state, actual browser flow, explicit engine/viewport |
| Game code, sprites and scenes | Existing game engine when possible; [Tibia Tools](https://github.com/MarketingPip/tibia-tools) for the existing editor, replay, map and sprite work | Repeatable game/scene state, frame pacing, input, assets and replay |
| Public/authorized web data extraction | Prefer official API or exports; use an allowed crawler/browser only when needed for the requested data | Schema, representative samples, bounds, rate handling and provenance; stop rather than bypass a denial |
| UI and UX | [Browser journeys](../.agents/skills/browser-user-journeys/SKILL.md), [Impeccable](https://github.com/pbakaus/impeccable) for design review | Task completion with authentic input and failure recovery; design feedback separate from measured behavior |

Do not choose a runtime by fashion. Measure the real bottleneck before replacing a working stack. Keep desktop engine, Android guest and Safari results separate.
