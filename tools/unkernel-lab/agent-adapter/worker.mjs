import { createKernel } from 'unkernel';
import { validate, MAX_MESSAGE_BYTES } from './policy.mjs';

try {
  const chunks = [];
  let size = 0;
  for await (const buf of process.stdin) {
    size += buf.length;
    if (size > MAX_MESSAGE_BYTES) throw new Error('oversized worker request');
    chunks.push(buf);
  }
  const { name, args } = JSON.parse(Buffer.concat(chunks).toString('utf8'));
  const text = validate(name, args);
  // Bundled base image. No distro fetch, net setup, host mounts, persistence, or host callbacks.
  const vm = await createKernel({ memoryMiB: 128, log: () => {} });
  try {
    const { stdout, exitCode } = await vm.exec('sha256sum', [], { input: text });
    const match = /^([a-f0-9]{64})[ \t]+-\n?$/.exec(stdout);
    if (exitCode !== 0 || !match) throw new Error('unexpected guest digest result');
    process.stdout.write(JSON.stringify({ sha256: match[1] }));
  } finally {
    await vm.stop();
  }
} catch {
  process.exitCode = 1;
}
