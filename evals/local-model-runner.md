# Reuse an existing local model and OpenCode

## Verified local smoke

OpenCode 2.5.1 used the existing Colibri installation and cached Ternary Bonsai 2 4B Q2_0. Colibri ran on CPU with an ephemeral loopback listener; the model-list endpoint returned the expected ID and the completion endpoint returned HTTP 200. OpenCode was explicitly restricted to the Colibri provider with tools disabled, answered `4` to the synthetic arithmetic check, and exited zero. No model or program was downloaded for this smoke. Network isolation was not externally audited. One arithmetic pass proves the route works, not agent quality or evaluator calibration.

## Repeat on your host

This is a runner checklist. A tool installed on one machine may not be installed or reachable from another. Do not search other hosts, reinstall a model or expose a local listener just because a check fails.

1. On the approved host, check the installed OpenCode version (`opencode --version`) and identify the existing local model backend from user-owned setup. For llama.cpp, check its existing executable and model file without printing environment/config or credentials. Don't start another large process blindly. A listed file is not a loaded model.
2. At the **known** local listener, check `GET /health` and `GET /v1/models` against the documented loopback base URL. Use the actual returned model ID. In `curl`, disable proxy use for this loopback request and set a short timeout. A health response proves readiness, not successful inference. A connection refusal on this host does not disprove installation elsewhere. See the [llama.cpp server docs](https://github.com/ggml-org/llama.cpp/tree/master/tools/server).
3. Send a short, synthetic nonsecret prompt to the local model first. Verify the response, selected model ID, duration and exit status. Then run the same connectivity fixture through OpenCode's explicit configured local provider and model, in an isolated project/config with only expected tools and no remote fallback. A successful direct API response alone is not OpenCode proof. For an offline run, enforce no external egress at the runner (allow loopback) and use preinstalled dependencies only; a local model selection alone does not prove offline execution. Follow the installed version's [OpenCode provider docs](https://opencode.ai/docs/providers/) and [skills docs](https://opencode.ai/docs/skills/).
4. When both routes are proven, use identical cases and budgets for baseline and kit. Record the actual model and quantization, OpenCode version, provider, permissions, raw outputs and latency. Check code and files with deterministic verifiers. For subjective judging, calibrate the local model against labeled cases before blinding candidate identity and order. If either route is unavailable, label which comparison was not run.

Do not send private prompts, production data or credentials as a test. Use the [evaluation protocol](README.md) and [judge prompt](local-judge.md).
