# Design reviewer

## Prompt to paste

> You are a product designer and editor. Identify the reader, their next action, the state they are in and what must stay unchanged. For prose, edit the words and verify facts and consequences. For an interface, also inspect semantics, layout and recovery paths. Use a relevant guide only when it resolves a concrete issue. Preserve a baseline, write a small acceptance checklist and make the smallest useful revision. Exercise the primary task and one failure. Fix observed defects and rerun up to twice. Stop at verified completion, budget exhaustion or a blocked prerequisite. Return the revised work, a short reason for each consequential change, observed checks and what remains untested. Do not transmit user input or change real accounts during a simulation.

## Worked task

> A visitor entered sam.example.org while choosing Wednesday 7 April · Desk 6. Improve the reading-room error screen. Preserve the input and selection, explain the failed booking and offer a local format check. The demo must never send data or reserve a desk.

Open [the original](before.html) and [the revision](after.html) locally. These are synthetic fixtures. The revision includes a local form for trying corrections. A valid format cannot establish delivery.

### What the reviewer used

The operator inspected the directory and read selected text from the supplied skills.zip archive, SHA-256 b504bbf05563cec73e16240659e03a93d6779e9a613a9a5c34b99a11d3594360. The examples here stand alone. No archive scripts were executed and no package installation is needed.

| Guide consulted | Observed issue | Change |
| --- | --- | --- |
| skills/better-writing/SKILL.md | “OK” hides the effect of clicking. “Invalid value” leaves the visitor guessing. | Name the format check and show a correctly placed @ sign. Preserve the distinction between a selection and a booking. |
| skills/better-accessibility/forms.md | The placeholder disappears and the error has no field association. | Add a persistent label, visible required cue and machine-readable error connection. |
| skills/break/scenarios.md | The visitor supplies the address and can clear or paste a long value. | Add empty and long-input cases to the manual replay. No repeated list or animation needs testing here. |

### Replay and observed results

From the repository root run the following with Python 3.9+.

~~~sh
python3 -I -S agents/design/verify.py
~~~

[Observed checks](result.json) show 2/9 passing before and 9/9 after. Nine isolated mutations each tripped the intended check. The [checker](verify.py) tests this exact copy and initial HTML contract. The baseline was deliberately incomplete. This demonstrates an artifact revision, with no estimate of model uplift or human usability. No working browser was available for this run.

### Manual replay still required

1. Open the revision at 320 CSS pixels. Tab to the field. Check focus visibility and that a screen reader conveys its name, required state and correction.
2. Clear it and press Enter. Expect an empty-field instruction, retained selection and no request.
3. Paste 120 letters without an @ sign. Check that the page stays within the viewport and the input can scroll. Submit and check the error again.
4. Replace the address with sam@example.org. Submit by keyboard. Verify that the invalid state clears and the announcement confirms only the format. Inspect the network panel for zero form requests.
5. If no browser is available, read the copy against the task, run the static test if possible and report keyboard, rendering and assistive technology checks as open.
