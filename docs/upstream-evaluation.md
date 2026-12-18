# Upstream choices and parity limits

| Job | Established options | Adopt or defer |
| --- | --- | --- |
| Browser automation | [Playwright](https://playwright.dev/docs/intro), [Playwright MCP](https://github.com/microsoft/playwright-mcp), [agent-browser](https://github.com/vercel-labs/agent-browser) | Keep Playwright for repeatable QA and agent browser tools for approved exploration. A mobile viewport is not native Safari/Android. |
| Browser-hosted Linux | [Unkernel](https://github.com/pithings/unkernel) and [Sidebyside](https://github.com/michidk/sidebyside) | Use a no-network guest for bounded tool work and Sidebyside for manual comparison. Don't grant host mounts or untrusted access by default. |
| Writing and PDF | [Pandoc](https://pandoc.org/) plus existing Chromium; native document editor when editable Word output matters | The exported one-page synthetic PDF is a checked example, not accessibility or arbitrary document parity. |
| Documented agent capabilities | [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) and [function calls](https://platform.openai.com/docs/guides/function-calling) | Port the requested workflow through a public interface and explicit authorization, not a hosted service's private internals. |
| Spec, design and editing | [GitHub Spec Kit](https://github.com/github/spec-kit), [Impeccable](https://github.com/pbakaus/impeccable), and [Remotion skills](https://github.com/remotion-dev/skills) | Use these when their scope matches. This kit didn't install them automatically or claim feature parity. |

A parity statement names the job, fixture, versions, host, permissions and criteria; it needs a positive case and a deliberately failing case. The local test says what this run proved, not what all agents or products can do. See [evaluation receipts](../evals/README.md).
