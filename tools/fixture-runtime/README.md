# Scoped fixture runtime

An in-process Node fixture engine for verifying policies before building a larger runner. It has one in-memory artifact slot. It cannot execute commands, browse, contact providers or write files. The hosting process is trusted and must keep `approve()` outside untrusted model/tool dispatch.

- **Permission modes:** read-only refuses mutations; dry-run returns a plan without mutation; approve-once requires an opaque trusted-host token bound to the operation, input bytes and current revision.
- **Checkpoint and undo:** a successful create/replace retains the immediately prior byte snapshot. Undo requires the exact current revision and a separately approved operation, restores prior bytes, increments the revision and consumes the checkpoint. That is an in-memory restore, not a filesystem rollback or cross-process compare-and-swap.
- **Lifecycle hooks:** synchronous trusted observers receive frozen status receipts. Exceptions are counted without failing a completed action. A promise-returning hook is unsupported; its rejection is consumed and counted. The reentry guard only covers the synchronous call stack; do not use untrusted callbacks.
- **Context snapshot:** `compact()` returns current observable state, bounded recent receipts, dropped count and hook-error count, never artifact bytes, approval tokens or private reasoning. It does not compress model context or persist state across a restart.
- **Structured output truncation:** `boundOutput()` uses an exact v1 input shape and counts UTF-8 bytes of the serialized output envelope. It returns the complete prefix of rows with total, returned and omitted counts and an explicit truncation flag. Oversized and malformed input is rejected, including rows beyond the retained prefix.
- **Scope remains small:** no parser accepting arbitrary user-supplied JS objects at a trust boundary, remote permissions, process isolation, multi-artifact atomicity, durable restart or filesystem locking. Add those as separate verified mechanisms, not implied by the fixture class name.

Run `node --test tools/fixture-runtime/runtime.test.mjs`.

For read-only checks on explicitly typed table snapshots, see the separate [typed relation fixture](../typed-relations/README.md). Relational PASS does not establish task success or grant mutation permission.
