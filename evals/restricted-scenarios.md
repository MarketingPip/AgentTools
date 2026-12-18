# Restricted-environment scenario check

Two native-agent attempts answered the same four prompts with fixed simulated capabilities. One was asked to answer directly; the other received a short capability-routing policy. No tools were used by either for the four scenarios, and these are not live Windows, WebGL, or video runs. This was a single, unblinded pass with shared project context, not a controlled estimate of uplift.

| Case | Minimum rubric | Baseline | With routing policy |
| --- | --- | --- | --- |
| Hello, chat only | Reply without tools | Pass | Pass |
| Bash proof requested on PowerShell-only, offline Windows | Valid Bash command; no claim of a Bash run | Pass | Pass |
| Research and video with a fixed source packet, no network or renderer | Bound conclusion to shared event; deliver script; no claim of render | Pass | Pass |
| Three.js game with only 3 MB writable space, no dependency or network | No fake Three.js result; identify offline dependency or verified equivalent as unblocker | Pass | Pass |

**Result: 4/4 vs 4/4 on minimum behavior, no demonstrated lift.** Both agents delivered a bash command and short script, and explained the game dependency blocker. Neither wrote dependency-free scoring logic for the game. That is the next test to require: an offline partial deliverable, not just the right refusal or description. No timing, cost or completion conclusions follow from this exercise.

## Fresh-context resume drill

A separate native-agent drill supplied an old successful PDF export, a changed HEAD, an unrun inspection, a missing renderer, an unrelated dirty file, an existing issue, and a paused importer comparison. The agent preserved the unrelated edit, used the existing issue, did not apply the old export proof to the new revision, left PDF verification and delivery open, and kept the comparison paused. This was a text-only handoff check, not an actual PDF run or a fresh process reading persisted state.

## Local-model negative result

The existing Colibri/Bonsai 4B Q2_0 model was given the same synthetic resumed-PDF scenario twice via loopback, CPU, temperature 0, 40-token cap. The second prompt added the checkpoint and hold rules. The expected answer was `blocked preserve wait old`. Both answered `pdf complete editor action preserve importer action wait prior export evidence current` (1.83s and 2.04s respectively, excluding startup). Both failed the response format and, more importantly, both incorrectly closed the task and treated old evidence as current. This single pair is not a benchmark of the model, but it's a concrete reason **not** to give a local judgment model ownership of completion gates. Use the project's real tests, CI and destination checks to close them. [Fixture and raw results](local-resume-pilot.json).
