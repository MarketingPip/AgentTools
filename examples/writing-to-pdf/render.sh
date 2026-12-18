#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
out=${1:?Usage: ./render.sh /path/to/new-sample.pdf}
[[ ! -e "$out" ]] || { echo 'Choose a new output path' >&2; exit 2; }
mkdir -p "$(dirname "$out")"
scratch=$(mktemp -d "${TMPDIR:-/tmp}/agenttools-pdf.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-"$here/../../tools/device-qa-kit/browser/.browsers"}
pandoc "$here/sample.md" --from=markdown-raw_html-raw_tex --to=html5 --standalone -o "$scratch/sample.html"
node "$here/print.mjs" "$scratch/sample.html" "$scratch/sample.pdf"
LC_ALL=C pdfinfo "$scratch/sample.pdf" > "$scratch/pdfinfo"
grep -qE '^Pages:[[:space:]]+1$' "$scratch/pdfinfo"
grep -qE '^Page size:.*\(A4\)' "$scratch/pdfinfo"
pdftotext "$scratch/sample.pdf" "$scratch/text"
grep -Fq 'Studio receipt AT-01.' "$scratch/text"
cp --no-clobber "$scratch/sample.pdf" "$out"
grep -E '^(Pages|Page size|PDF version):' "$scratch/pdfinfo"
echo 'Expected text found in exported PDF.'
