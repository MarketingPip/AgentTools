# Standalone smoke

From the skill folder:

```bash
cd scripts/browser
npm ci
export PLAYWRIGHT_BROWSERS_PATH="$PWD/.browsers"
npx playwright install chromium firefox webkit
export QA_OUT="$(mktemp -d)"
bash run-local.sh
# Run this even if the positive check fails, but do not count the negative
# as a pass unless the report records a fixture assertion failure.
QA_OUT="$(mktemp -d)" QA_NEGATIVE_ECHO=1 bash run-local.sh
```

A normal run should emit exit 0 and six screenshots plus `browser-report.json`. The negative run injects an incorrect response into the local fixture: it must emit a nonzero exit and mark a running engine `failed` on the expected Saved-text assertion, not merely `unavailable`. When intentionally opting out of unavailable lanes, set `REQUIRED_ENGINES` to a comma-separated predeclared subset; a failure on any engine that actually runs remains a failure. Missing requirements are environment findings, not product defects. Linux WebKit is not Safari.
