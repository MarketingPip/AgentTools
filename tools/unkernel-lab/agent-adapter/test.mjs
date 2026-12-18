import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { dispatchTool, dispatchModelCall } from './dispatch.mjs';

test('offline guest returns a known digest through the tool-call adapter', async () => {
  const result = await dispatchModelCall({ name: 'guest_sha256', arguments: '{"text":"hello"}' });
  assert.deepEqual(result, {
    sha256: '2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824',
    execution: 'unkernel-guest',
  });
});
test('shell-like text is passed as data; byte-for-byte UTF-8 result', async () => {
  const text = "test; printf FAIL\n$HOME ; \u2603";
  const result = await dispatchTool('guest_sha256', { text });
  assert.equal(result.sha256, createHash('sha256').update(text).digest('hex'));
});
test('unknown operation and command overrides are rejected', async () => {
  await assert.rejects(dispatchTool('run_shell', { text: 'id' }), /UNSUPPORTED_TOOL/);
  await assert.rejects(dispatchTool('guest_sha256', { text: 'hello', command: 'id' }), /INVALID_ARGS/);
});
test('limits and malformed provider arguments are rejected', async () => {
  await assert.rejects(dispatchTool('guest_sha256', { text: 'π'.repeat(513) }), /INPUT_TOO_LARGE/);
  await assert.rejects(dispatchModelCall({ name: 'guest_sha256', arguments: '{bad' }), /INVALID_JSON/);
  await assert.rejects(dispatchModelCall({ name: 'guest_sha256', arguments: ' '.repeat(8193) }), /INVALID_TOOL_CALL/);
});
test('a single dispatcher rejects concurrent execution', async () => {
  const first = dispatchTool('guest_sha256', { text: 'single worker' });
  await assert.rejects(dispatchTool('guest_sha256', { text: 'second' }), /BUSY/);
  await first;
});
