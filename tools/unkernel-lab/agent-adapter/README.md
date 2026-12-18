# An LLM-style tool call into Unkernel

From this directory run:

~~~sh
npm ci --ignore-scripts
npm test
npm run demo
~~~

Requires Node 24.20+. The checked lock pins Unkernel. The SDK runs a real fresh Linux guest from the package's bundled base image. It does not fetch a distro on each call. The example exposes only the fixed SHA-256 operation using stdin; it is not a shell.

Pass [the tool definition](tool-definition.json) to your provider through its documented function-schema format. Adapt the provider event to a name and JSON arguments, call dispatchModelCall from [dispatch.mjs](dispatch.mjs), and return the JSON result with the provider's call ID. The orchestrator, not the guest, holds provider credentials. See [function calling](https://platform.openai.com/docs/guides/function-calling) or [MCP](https://modelcontextprotocol.io/specification/2025-11-25/server/tools). The demo simulates the provider request locally; it does not call an LLM service.

Each job has a 1 KiB UTF-8 input cap, bounded response, one active job per dispatcher, and a host wall-clock deadline. Guest networking, external mounts, persistence, optional devices and host callbacks are not configured; the SDK uses its internal terminal transport. Guest RAM is 128 MiB by configuration, not a host process RSS cap. Raw environment credentials are not passed to the worker. It rejects arbitrary commands, flags and paths. Before expanding to untrusted code or multiple tenants, use separate OS/container isolation with hard process, memory, network and filesystem controls and a security review. A successful hash does not prove hostile-code isolation.
