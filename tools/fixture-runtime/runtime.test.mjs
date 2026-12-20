import { test } from "node:test";
import assert from "node:assert/strict";
import { FixtureRuntime, boundOutput } from "./runtime.mjs";

const req = (operation, expectedRevision, letters = [1]) => ({
  version: 1, operation, expectedRevision,
  ...(operation === "undo" ? {} : { bytes: Uint8Array.from(letters) }),
});
const setup = (runtime, request) => runtime.apply(request, runtime.approve(request));

test("bounds entire UTF-8 JSON envelope and exposes dropped rows", () => {
  const rows = Array.from({ length: 30 }, () => "🍁".repeat(12));
  const result = boundOutput({ version: 1, rows }, { rows: 20, bytes: 300 });
  assert.equal(result.total, 30);
  assert.ok(result.returned < 20 && result.returned > 0);
  assert.equal(result.omitted, result.total - result.returned);
  assert.equal(result.truncated, true);
  assert.ok(Buffer.byteLength(JSON.stringify(result), "utf8") <= 300);
  assert.deepEqual(result.rows, rows.slice(0, result.returned));
  assert.throws(() => boundOutput({ version: 1, rows: ["ok", 123] }, { rows: 1 }), /invalid output row/);
  assert.throws(() => boundOutput({ version: 1, rows: Array(1025).fill("") }), /envelope/);
});

test("read-only and dry-run do not write or mint approval", () => {
  for (const [mode, status] of [["read-only", "refused"], ["dry-run", "planned"]]) {
    const r = new FixtureRuntime({ mode });
    assert.equal(r.apply(req("create", 0)).status, status);
    assert.deepEqual(r.snapshot(), { revision: 0, bytes: null });
    assert.throws(() => r.approve(req("create", 0)), /unavailable/);
  }
});

test("approval binds exact action, bytes and generation; stale and collision refused", () => {
  const r = new FixtureRuntime({ mode: "approve-once" });
  const a = req("create", 0, [35]), token = r.approve(a);
  assert.equal(r.apply(req("create", 0, [36]), token).reason, "exact-approval-required");
  assert.equal(r.apply(a, Symbol("one approved request")).status, "refused");
  assert.equal(r.apply(a, token).status, "applied");
  assert.equal(r.apply(a, token).reason, "stale-revision");
  assert.throws(() => r.approve(req("create", 1)), /artifact-exists/);
  assert.throws(() => r.apply({ ...req("replace", 1), extra: true }), /shape/);
  assert.throws(() => r.apply(req("replace", 1, Array(65537).fill(0))), /byte limit/);
  assert.deepEqual(r.snapshot(), { revision: 1, bytes: Uint8Array.of(35) });
});

test("undo restores exact bytes and cannot be replayed after a newer revision", () => {
  const r = new FixtureRuntime({ mode: "approve-once" });
  setup(r, req("create", 0, [7, 255, 0]));
  const early = r.approve(req("undo", 1));
  setup(r, req("replace", 1, [17, 4]));
  assert.equal(r.apply(req("undo", 1), early).reason, "stale-revision");
  assert.equal(setup(r, req("undo", 2)).reason, "checkpoint-restored");
  assert.deepEqual(r.snapshot(), { revision: 3, bytes: Uint8Array.of(7, 255, 0) });
  assert.equal(r.apply(req("undo", 3)).reason, "no-current-checkpoint");
  const copy = r.snapshot().bytes;
  copy[0] = 25;
  assert.equal(r.snapshot().bytes[0], 7);
});

test("receipt hooks cannot mutate/reenter; compact keeps observable history only", () => {
  let runner, count = 0;
  runner = new FixtureRuntime({ onReceipt(row) {
    count++;
    assert.equal(Object.isFrozen(row), true);
    assert.throws(() => runner.apply(req("create", 0)), /cannot authorize/);
    throw new Error("observer failure isolated");
  }});
  for (let i = 0; i < 40; i++) runner.apply(req("create", 0));
  const state = runner.compact();
  assert.equal(count, 40);
  assert.equal(state.hookErrors, 40);
  assert.equal(state.revision, 0);
  assert.equal(state.droppedReceipts, 8);
  assert.equal(state.receipts.length, 32);
  assert.ok(state.receipts.every((row) => !Object.hasOwn(row, "bytes")));
});


test("rejected async observers are counted and cannot fail the dispatched operation", async () => {
  const r = new FixtureRuntime({ mode: "approve-once", onReceipt: async () => { throw Error("observer"); } });
  assert.equal(setup(r, req("create", 0, [3, 5])).status, "applied");
  await new Promise((resolve) => setImmediate(resolve));
  assert.equal(r.compact().hookErrors, 1);
  assert.deepEqual(r.snapshot(), { revision: 1, bytes: Uint8Array.of(3, 5) });
});
