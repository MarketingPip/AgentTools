# Use this repo for a task

Paste [the operator prompt](../.agents/skills/agent-operator/SKILL.md) with a request. Give a file-capable agent this checkout. Text-only agents can use the prompt on its own. A private GitHub URL alone grants no access.

| Request | Decision and handoff |
| --- | --- |
| Say hello | Hello! |
| Calculate 19 × 28 | 532. No external state is needed. |
| Show a Bash command | Give `printf '%s\\n' hello`. No installation needed. |
| Prove the command ran in Bash | Check for an allowed Bash executable. Use `bash --noprofile --norc -c 'echo "$BASH_VERSION" && printf "%s\\n" hello'`. Save the version, output and exit. |
| Only Windows is available | Check existing Git Bash or WSL first. A cached [WASM guest](../tools/unkernel-lab/README.md) must pass the same Bash probe. A shell emulator or BusyBox sh alone fails this requirement. Check download authority and unpacked space before considering another guest. |
| No execution tool | Check the advertised shell, browser and Python process capabilities. With none available, say “I can supply the command but cannot run Bash here. Run it in Bash or attach a shell-enabled workspace for verification.” |
| Find the latest release of a project | Use the authorized repository release endpoint or official release page. Record tag, date, prerelease policy and URL. With only a snapshot give its date and leave current status unknown. |
| Scrape a table and chart it | [Web table to chart](../.agents/skills/web-table-chart/SKILL.md) → [editable office charts](../.agents/skills/table-to-office/SKILL.md). Example below. |
| Write a brief and export to PDF | [Writing prompt](../prompts/writing-to-pdf.md) → [A4 exporter](../.agents/skills/document-export/SKILL.md). Verify the saved page and text. |
| Research who wrote the Web proposal and make a video | [Records dossier](../.agents/skills/dossier-video/assets/web.json) → [narrated cut](../.agents/skills/dossier-video/SKILL.md). Distinguish a joint byline from proof of who did which work. |
| Build Three.js bowling | [Playable example and checks](bowling/README.md) → [keyboard and recovery testing](../.agents/skills/browser-user-journeys/SKILL.md). |
| Fix a JavaScript or Python parser | [Engineering prompt](../prompts/engineering.md) → Gherkin reproduction → failing assertion → smallest fix → rerun and test malformed input. Use [upstream tools](../docs/upstream-skills.md) if available. |

## Reproduce the examples

Run from the root with fresh output names. Inspect events.jsonl as it grows. A denied or failed action gets its own event. These fixtures need no external model calls.

~~~sh
driver=.agents/skills/agent-operator/scripts/replay.py
python3 "$driver" chart run-chart
python3 .agents/skills/table-to-office/scripts/build.py run-chart/chart/series.csv run-office "Annual CPI change (%)" "BLS, November 2026. Unadjusted."
python3 "$driver" brief run-brief
python3 "$driver" video run-video
python3 "$driver" bowling run-rules
python3 "$driver" video run-limited --budget-mib 0
~~~

The last call should exit 2 before starting the renderer. The planning limit models low disk space, without enforcing an OS quota. The video requires FFmpeg with flite and Pillow. Office requires openpyxl and python-pptx. The PDF needs ReportLab and PyMuPDF. Bowling rules use Node. Chart extraction runs with site packages disabled.

The archived [source table](../tools/extract-to-chart/snapshot/table.html.txt) contains unadjusted annual changes. The [five-row chart](../.agents/skills/web-table-chart/example/chart.svg) shows energy at +13.9% and used cars and trucks at −4.9%. Compare the [CSV](../.agents/skills/web-table-chart/example/series.csv) to the source row IDs. This is an archived release. For fresh data follow the acquisition steps in the skill and update the period, recipe and review checks.

[Observed events](../evals/operator/traces) · [Results and task replay](../evals/operator/README.md) · [Build agents and teams](../prompts/agent-patterns.md)

## Take only what fits

[Download the four offline packages](outputs/portable-skills.zip) or build a smaller bundle from a reviewed, clean Git checkout with Python 3.9+ and Git. Include only the names you need. The packer reads current tracked files, omits untracked caches, refuses existing destinations and checks expanded payload bytes before writing. It does not include dependencies or reserve filesystem space. Allow room for extracted files, scratch space and output. Verify the archive against the trusted repository revision before running code.

~~~sh
python3 scripts/pack-offline.py tiny.zip web-table-chart --max-bytes 40000
python3 scripts/pack-offline.py all.zip web-table-chart document-export table-to-office dossier-video
~~~

On the destination host extract to an empty directory, read TASK.txt, then open the relevant .agents/skills folder including hidden files. With only Python, use the chart command from the package. Reopen the output before claiming success. The larger kit's monitoring driver uses the full repository.

## Inspect the generated outputs

- [A4 workshop brief](outputs/brief.pdf) from [editable text](../.agents/skills/document-export/assets/brief.md)
- [CPI workbook](outputs/series.xlsx) and [slide](outputs/brief.pptx) from the chart CSV
- [Narrated Web proposal preview](outputs/preview.mp4) from the dossier
