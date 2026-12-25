# Current project skill discovery in Codex
Measured December 25, 2026 on installed Codex CLI 0.172.0-alpha.2. Exact public AgentTools source [570cb2f43d30f5a23bf085285baa2f76e1840500](https://github.com/MarketingPip/AgentTools/commit/570cb2f43d30f5a23bf085285baa2f76e1840500), tree c87ec4a53b38889e8adfa19d0c09085807d6b473. Metadata-only native project discovery passed twice, including the portable receipt driver:
- 113 exact canonical and legacy package member files plus three public index/guidance files (116 files, 322,381 bytes). Every Git blob, size and executable mode verified. The fixture uses an isolated Git marker; it is not a full repository or full-checkout dependency closure.
- All 30 canonical packages returned under native repo scope and enabled, zero legacy repo-scope results, zero native errors. Names, relative paths and Git hashes in the [public metadata receipt](native-discovery-20261225.json).
- App-server used only initialize, initialized and skills/list with explicit cwd and forceReload=true; no model/thread/turn calls, global installs or package execution. Nonproject metadata counted without names, paths or bodies. All 116 fixture files stayed unchanged and no extra non-Git files appeared; process natural exit0.
- The installed CLI generated its app-server JSON Schema; [official protocol definitions](https://github.com/openai/codex/blob/main/codex-rs/app-server-protocol/src/protocol/v2/plugin.rs) describe the native operation. Historical 12-package Codex discovery remains a valid older result, not the current roster.

## Reproduce from the exact public source
Linux/POSIX, Python3, Git and an existing Codex CLI. Do not substitute downloaded or managed/private skills for the public package files, and do not open or copy an existing Codex home. These commands assume an existing authorized checkout of AgentTools and the three adjacent public evidence files. The fixture is a subset extracted from exact Git source, not a clone or a claim of complete repository execution.

~~~sh
set -eu
repo="/path/to/authorized/AgentTools"
pin=570cb2f43d30f5a23bf085285baa2f76e1840500
evidence="/path/to/these/evidence/files"
work="$(mktemp -d)"
mkdir -p "$work/project" "$work/git-home"
test "$(git -C "$repo" rev-parse "$pin^{tree}")" = c87ec4a53b38889e8adfa19d0c09085807d6b473
git -C "$repo" archive "$pin" .agents/skills skills .agents/README.md AGENTS.md | tar -x -C "$work/project"
HOME="$work/git-home" GIT_CONFIG_NOSYSTEM=1 git -C "$work/project" init -q
codex --version
python3 -B "$evidence/native-discovery-probe.py" \
  --project "$work/project" \
  --roster "$evidence/native-fixture-roster.json" \
  --isolation-root "$work/isolated-native" \
  --receipt "$work/native-project-receipt.json" \
  --codex "$(command -v codex)"
~~~

The driver refuses modified or missing roster content, verifies exact public source before and after, creates isolated temporary homes with a minimal subprocess environment, limits protocol methods and timeout, does not respond to server-initiated requests, stores only repo metadata with relative paths and nonproject counts, and fails unless all expected 30 are reported and the process closes naturally with zero exit. Inspect the new receipt. Different Codex versions or current source trees require a new independently verified roster and result; do not describe a different runtime as this receipt.
Evidence SHA256: public fixture roster 09c798233e275f5bd6716c59ca3d15b494024263ceff335e6e24c2a1131aa374; portable probe 3b2f34a0757055d84dcff28117f526b36101e11197100ba58e25acb4bd69d807; actual receipt 980566b8aeeeee54acc9754ccd96a8d484a18250dc6ec67309646eb067063bba.

## Other agents: Vercel skills CLI — runtime HOLD
A separate metadata/provenance inspection checked skills@1.12.2. Registry tarball https://registry.npmjs.org/skills/-/skills-1.12.2.tgz, integrity sha512-pXKuBx29GnNqtZcXRmb8tyHhk+IrV62UCLWG0ADeKcsEmlybkWjyy5LG9Lk+JOHBj8g8DmJDj/pKhh/tNoRbeQ==, registry SHA1 2d6159dcd2ce30924d05afefa1eeb4ed230c074a. NPMScan exact-version vulnerability lookup completed, no known vulnerabilities; no flagged maintainer change; structural published provenance reports GitHub hosted builder and matching source [dbf465561a72fb70cb8e7d6ee3013e322eda05c4](https://github.com/vercel-labs/skills/tree/dbf465561a72fb70cb8e7d6ee3013e322eda05c4), no added lifecycle scripts/dependencies against attested source. Published prepare=husky static heuristic returned no findings. These are time-bounded metadata/heuristic checks, not independent cryptographic attestation validation or a guarantee of runtime safety.

One normal lock-only npm resolution in sanitized temporary home/cache with scripts disabled and official registry failed EAI_AGAIN resolving registry.npmjs.org. No dependency lock, package acquisition, install or Vercel CLI execution occurred; no retry. The local network namespace and syscall tracing capability probes were unavailable; no claim of OS network isolation. No bypass attempted.
The [published-source CLI reference](https://github.com/vercel-labs/skills/blob/dbf465561a72fb70cb8e7d6ee3013e322eda05c4/docs/commands.md) documents add --list; discovery checks conventional and agent skill directories. A future reviewed spike may use the pinned acquired CLI against an exact public local fixture and compare the actual roster to the 30 canonical and six legacy entries. Preserve audit checks; no global configuration/install, provider credentials, managed/private skill copying, or live model execution. Separate runtime-positive, deliberate-negative and manifest checks for any actual project install. Neither an npm metadata receipt nor the native Codex discovery proves Vercel CLI install portability, full-checkout requirements, or frozen-weight model improvement.
