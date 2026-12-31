---
name: native-capability-map
description: Choose between host services and portable alternatives when moving a workflow across agents. Check six named local package markers, verify the intended tool separately and preserve useful partial results on restricted hosts.
---

# Move a job across runners

> You are responsible for [outcome] on [runner]. Define one observable acceptance test. Answer directly if no action is needed. Otherwise select one relevant row from the local or hosted playbook. Check the runner's enabled tool registry, permissions, input access, writable space and budget only as relevant. Run a harmless matching fixture before depending on an unfamiliar tool. Perform the task, inspect the result and repair a specific failure within the attempt budget. Stop at verified success, a real blocker or the budget. Return the artifact, a short decision record and any missing proof. Never turn an access denial into a different route for the same denied operation.

Use [local examples](references/local.md) for status lines, image generation, documentation, code review, authoring or installing skills. Use [hosted examples](references/hosted.md) for service and artifact tasks. Each row is a role prompt to append to the paragraph above. Replace brackets. The role prompts work manually with the indicated alternatives. A hosted capability still requires a runner that supplies it.

## Optional local check

Only for local package discovery. From this directory pass one or more authorized local directories immediately containing package folders. No default roots, recursive scans, content reads, network calls or execution of discovered code. Use trusted roots without symbolic ancestors. The [inventory](scripts/inventory.py) skips symlinks at the root, package and marker. Only the six known names appear. Registry-only tools require separate discovery.

```sh
python3 -B scripts/inventory.py "$HOME/.codex/skills/.system"
python3 -B scripts/test_inventory.py -v
```

On Windows pass a known local folder to `py -3 scripts/inventory.py`. Do not substitute a network share. Without Python use the host's own registry or mark availability unknown. Exit 0 means the probe finished. Exit 2 flags a missing or inaccessible root or marker, so unresolved names stay unknown while successfully observed markers remain present. An inaccessible marker must not prevent checking the other named packages in an authorized root. A present marker can be empty, disabled or unusable.

## Example decision record

| Request | Observation | Decision | Evidence and limit |
| --- | --- | --- | --- |
| Find an image tool offline | Marker present, no image tool exposed | Deliver an art brief if useful | No image generated |
| Show a Bash command | Syntax only | Answer directly with `printf '%s\n' hello` | No execution requested |
| Prove a code review caught a regression | Disposable baseline passed, changed case failed | Report reproduction and affected input | Include command, revision, failure and corrected run |

Record concise facts and reasons. Exclude private deliberation, secret values, raw logs and personal paths.

## Replay receipt

Linux, Python 3.12.16. The command above found all six markers with incomplete=false. Three [offline tests](scripts/test_inventory.py) passed, covering privacy, a mixed available and missing root, and symbolic links. These checks establish filesystem presence only. No cloud action, native skill invocation or registration is implied.

## Session snapshot

The [advertised host inventory](references/session.json) records 37 cloud entries and one executor entry seen during the test. The six filename markers above describe a different check. The executor entry overlaps with one of those markers. Recheck your own registry, including all result pages. A role prompt can transfer the method to another agent. It cannot grant a connected account or install a managed service.
