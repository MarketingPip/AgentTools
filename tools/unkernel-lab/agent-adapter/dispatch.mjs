import { spawn } from 'node:child_process';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { tool, validate, MAX_MESSAGE_BYTES } from './policy.mjs';

const worker = fileURLToPath(new URL('./worker.mjs', import.meta.url));
const WALL_MS = 15_000;
const OUTPUT_BYTES = 4096;
let active = false;

function runWorker(cwd, request) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [worker], {
      cwd, env: { HOME: cwd, TMPDIR: cwd, LANG: 'C.UTF-8' },
      stdio: ['pipe', 'pipe', 'pipe'],
    });
    let bytes = 0;
    let error;
    const chunks = [];
    const stop = (reason) => {
      error ??= reason;
      child.kill('SIGKILL');
    };
    const timer = setTimeout(() => stop('GUEST_TIMEOUT'), WALL_MS);
    function collect(buf, keep) {
      bytes += buf.length;
      if (bytes > OUTPUT_BYTES) stop('OUTPUT_LIMIT');
      else if (keep) chunks.push(buf);
    }
    child.stdout.on('data', buf => collect(buf, true));
    child.stderr.on('data', buf => collect(buf, false));
    child.stdin.on('error', () => {});
    child.once('error', () => { error ??= 'WORKER_START_FAILED'; });
    child.once('close', code => {
      clearTimeout(timer);
      if (error || code !== 0) reject(new Error(error ?? 'GUEST_FAILED'));
      else resolve(Buffer.concat(chunks).toString('utf8'));
    });
    child.stdin.end(request);
  });
}

export async function dispatchTool(name, args) {
  const text = validate(name, args);
  if (active) throw new Error('BUSY');
  active = true;
  let cwd;
  try {
    cwd = await mkdtemp(join(tmpdir(), 'agenttools-guest-'));
    const raw = await runWorker(cwd, JSON.stringify({ name: tool, args: { text } }));
    const reply = JSON.parse(raw);
    const expected = createHash('sha256').update(text, 'utf8').digest('hex');
    if (reply?.sha256 !== expected) throw new Error('DIGEST_MISMATCH');
    return { sha256: expected, execution: 'unkernel-guest' };
  } finally {
    try { if (cwd) await rm(cwd, { recursive: true, force: true }); }
    finally { active = false; }
  }
}

export async function dispatchModelCall(call) {
  if (typeof call?.arguments !== 'string' ||
      Buffer.byteLength(call.arguments, 'utf8') > MAX_MESSAGE_BYTES)
    throw new Error('INVALID_TOOL_CALL');
  let args;
  try { args = JSON.parse(call.arguments); } catch { throw new Error('INVALID_JSON'); }
  return dispatchTool(call.name, args);
}
