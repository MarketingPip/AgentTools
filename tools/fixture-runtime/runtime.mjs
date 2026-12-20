// Scoped fixture engine: one in-memory artifact, never shell, filesystem, or network.
import { createHash } from "node:crypto";

const MAX_BYTES = 65_536;
const MAX_EVENTS = 32;
const MAX_ROWS = 1024;
const MAX_ROW_BYTES = 1024;
const wireBytes = (value) => Buffer.byteLength(JSON.stringify(value), "utf8");

function plain(value) {
  return value !== null && typeof value === "object" && Object.getPrototypeOf(value) === Object.prototype;
}
function exactKeys(value, expected) {
  return plain(value) && Reflect.ownKeys(value).length === expected.length &&
    expected.every((key) => Object.hasOwn(value, key));
}

export function boundOutput(input, { rows = 32, bytes = 2048 } = {}) {
  if (!exactKeys(input, ["version", "rows"]) || input.version !== 1 ||
      !Array.isArray(input.rows) || input.rows.length > MAX_ROWS ||
      !Number.isInteger(rows) || rows < 0 || rows > MAX_ROWS ||
      !Number.isInteger(bytes) || bytes < 128 || bytes > MAX_BYTES) {
    throw new TypeError("invalid structured-output envelope or budget");
  }
  const copy = Array.from(input.rows);
  if (copy.some((text) => typeof text !== "string" || Buffer.byteLength(text, "utf8") > MAX_ROW_BYTES)) {
    throw new TypeError("invalid output row");
  }
  const make = (kept) => ({
    version: 1, rows: kept, total: copy.length, returned: kept.length,
    omitted: copy.length - kept.length, truncated: kept.length !== copy.length,
  });
  const selected = [];
  for (const row of copy.slice(0, rows)) {
    if (wireBytes(make([...selected, row])) > bytes) break;
    selected.push(row);
  }
  return Object.freeze(make(Object.freeze(selected)));
}

function normalize(spec) {
  if (!plain(spec) || !["create", "replace", "undo"].includes(spec.operation)) {
    throw new TypeError("invalid operation");
  }
  const base = ["version", "operation", "expectedRevision"];
  const undo = spec.operation === "undo";
  if (!exactKeys(spec, undo ? base : [...base, "bytes"]) || spec.version !== 1 ||
      !Number.isSafeInteger(spec.expectedRevision) || spec.expectedRevision < 0 ||
      (!undo && (!(spec.bytes instanceof Uint8Array) || spec.bytes.byteLength > MAX_BYTES))) {
    throw new TypeError("invalid request shape or byte limit");
  }
  return { operation: spec.operation, expectedRevision: spec.expectedRevision,
    bytes: undo ? null : new Uint8Array(spec.bytes) };
}

function binding(req) {
  const hash = createHash("sha256").update(JSON.stringify([req.operation, req.expectedRevision]));
  if (req.bytes !== null) hash.update(req.bytes);
  return hash.digest("hex");
}

export class FixtureRuntime {
  #mode; #slot = null; #revision = 0; #checkpoint = null; #gate = null;
  #events = []; #dropped = 0; #hook; #inHook = false; #hookErrors = 0;

  constructor({ mode = "read-only", onReceipt } = {}) {
    if (!["read-only", "dry-run", "approve-once"].includes(mode) ||
        (onReceipt !== undefined && typeof onReceipt !== "function")) throw new TypeError("invalid runtime policy");
    this.#mode = mode;
    this.#hook = onReceipt;
  }

  // Trusted host only. A string supplied by a model cannot be this opaque token.
  approve(spec) {
    if (this.#inHook) throw new Error("receipt hooks cannot authorize or apply actions");
    if (this.#mode !== "approve-once") throw new Error("approval unavailable in this mode");
    const request = normalize(spec);
    const issue = this.#precondition(request);
    if (issue) throw new Error(issue);
    const token = Symbol("one approved request");
    this.#gate = { token, digest: binding(request) };
    return token;
  }

  snapshot() {
    return { revision: this.#revision, bytes: this.#slot === null ? null : new Uint8Array(this.#slot) };
  }

  compact() {
    return Object.freeze({
      version: 1, mode: this.#mode, revision: this.#revision,
      artifactBytes: this.#slot?.length ?? 0, artifactPresent: this.#slot !== null,
      undoAvailable: this.#checkpoint?.revision === this.#revision, droppedReceipts: this.#dropped,
      hookErrors: this.#hookErrors, receipts: Object.freeze([...this.#events]),
    });
  }

  #precondition(req) {
    if (req.expectedRevision !== this.#revision) return "stale-revision";
    if (this.#revision >= Number.MAX_SAFE_INTEGER) return "revision-exhausted";
    if (req.operation === "create" && this.#slot !== null) return "artifact-exists";
    if (req.operation === "replace" && this.#slot === null) return "artifact-missing";
    if (req.operation === "undo" && this.#checkpoint?.revision !== this.#revision) return "no-current-checkpoint";
    return null;
  }

  #receipt(operation, status, reason) {
    const row = Object.freeze({ version: 1, operation, status, reason, revision: this.#revision });
    if (this.#events.length === MAX_EVENTS) { this.#events.shift(); this.#dropped++; }
    this.#events.push(row);
    if (this.#hook) {
      this.#inHook = true;
      try {
        const result = this.#hook(row);
        // These are synchronous observers. Count unsupported async observers once;
        // consume their rejection to protect the caller from an unhandled promise.
        if (result !== null && result !== undefined && typeof result.then === "function") {
          this.#hookErrors++;
          void Promise.resolve(result).catch(() => undefined);
        }
      } catch {
        this.#hookErrors++;
      } finally {
        this.#inHook = false;
      }
    }
    return row;
  }

  apply(spec, token) {
    if (this.#inHook) throw new Error("receipt hooks cannot authorize or apply actions");
    const req = normalize(spec);
    if (this.#mode === "read-only") return this.#receipt(req.operation, "refused", "read-only");
    const issue = this.#precondition(req);
    if (issue) return this.#receipt(req.operation, "refused", issue);
    if (this.#mode === "dry-run") return this.#receipt(req.operation, "planned", "dry-run");
    if (!this.#gate || token !== this.#gate.token || binding(req) !== this.#gate.digest) {
      return this.#receipt(req.operation, "refused", "exact-approval-required");
    }
    this.#gate = null;
    const before = this.#slot;
    const prior = this.#checkpoint?.prior ?? null;
    this.#revision++;
    if (req.operation === "undo") {
      this.#slot = prior;
      this.#checkpoint = null;
    } else {
      this.#slot = req.bytes;
      this.#checkpoint = { prior: before, revision: this.#revision };
    }
    return this.#receipt(req.operation, "applied", req.operation === "undo" ? "checkpoint-restored" : "artifact-written");
  }
}
