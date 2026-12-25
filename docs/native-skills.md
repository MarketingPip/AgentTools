# VM skill inventory and Codex discovery

[Restricted host guide](../docs/limited-hosts.md) · [Native capability inventory](../.agents/skills/native-capability-map/SKILL.md) · [Evaluation suite](../evals/frontier/README.md)

Verified on 2026-12-18 with Codex CLI 0.172.0-alpha.2. In an isolated writable Codex home using a checkout whose 12 skill files hash-matched [AgentTools main](https://github.com/MarketingPip/AgentTools/commit/ea908ff648c47e7e7a14d22dd92853c0075eb220), native app-server `skills/list` returned all 12 project skills enabled (scope `repo`) and six system skills enabled, with zero skill errors. Discovery did not invoke a model or install any global packages.

| What | Status on the inspected VM |
| --- | --- |
| AgentTools project skills | 12 actual package entry points, listed in [the project catalog](../.agents/README.md). Open the AgentTools checkout as the Codex project. |
| Codex system skills | `create-statusline`, `imagegen`, `openai-docs`, `review-agent`, `skill-creator`, `skill-installer`. All six returned by native discovery. The platform owns these installations; this repo inventories the names without copying private or managed host files. |
| Other host-bundled document capabilities | Documents, PDF, presentations and spreadsheets were present on the VM. The native app-server skill list did not return them; do not count them as six system or 12 project skills. |
| User-installed Codex skill roots | No registration found in the standard user and remote-skill roots inspected. That does not rule out a package inside another project, home, VM, or plugin. |
| Wakaru | A local source checkout includes `skills/wakaru/SKILL.md`; [Apache-2.0 upstream, pinned revision](https://github.com/pionxzh/wakaru/tree/98f54d9032c33712dacbbc23383fe92a2b0811a6/skills/wakaru). Not confirmed as globally installed in Codex. |
| LeanREA | An earlier receipt recorded a project-only OpenCode installation. Its original project directory was not found in the paths checked on this turn. The prior inventory records the [MIT upstream revision](https://github.com/aicodeking/leanrea/tree/09ba4aa0217f82cd880f855a60b877f59f39b22b). This is not a current Codex installation. |

A browser view of GitHub does not install a skill. Follow the [official skill guide](https://developers.openai.com/codex/skills/) or use the runner's supported project-level discovery. Preserve public upstream links, exact revisions and license notices where appropriate; don't copy managed host configuration, internal instructions, credentials or private state. Check [delivery status](delivery-ledger.md) separately from skill discovery.

## Portable implementations

The counts above describe a historical host. Run the [inventory](../.agents/skills/capability-inventory/SKILL.md) for this checkout. See [worked tasks](../examples/operator.md) for independent local implementations of charting, document export, slide and workbook generation, and video production. The operator and monitoring driver need the complete checkout. The four artifact packages can be copied individually with their scripts and assets. Managed services and credentials stay with the host.

## December 25 current project discovery

The newer [metadata-only native discovery receipt](native-discovery/native-discovery.md) verifies all 30 canonical project skills enabled using an exact public package fixture, not a full checkout. It does not replace the historical 12-package result or establish detached runtime or Vercel CLI installation.
