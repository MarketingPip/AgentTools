// Host-side constructor. Expose only the returned zero-argument reader to the agent.
const LIMIT = 4 * 1024 * 1024;

function checkBytes(bytes, max) {
  if (!(bytes instanceof Uint8Array) || !bytes.length || bytes.length > max)
    throw Error('invalid size or type');
}

async function download(fetcher, url, max, signal) {
  const response = await fetcher(url, {
    method: 'GET', credentials: 'omit', redirect: 'error', cache: 'no-store',
    referrerPolicy: 'no-referrer', signal
  });
  let reader;
  try {
    signal.throwIfAborted();
    if (response.redirected || response.url !== url || response.status !== 200)
      throw Error('unexpected source or status');
    const length = response.headers.get('content-length');
    if (length !== null && (!/^\d+$/.test(length) || Number(length) > max))
      throw Error('invalid size header');
    reader = response.body.getReader();
  } catch (error) {
    // Rejecting metadata does not itself stop an already-open response body.
    // A transport can also return a response after the deadline has elapsed.
    try { void response.body?.cancel().catch(() => {}); } catch {}
    throw error;
  }
  const cancel = () => reader.cancel().catch(() => {});
  signal.addEventListener("abort", cancel, {once:true});
  const bytes = new Uint8Array(max);
  let n = 0;
  try {
    for (;;) {
      const {value, done} = await reader.read();
      signal.throwIfAborted();
      if (done) break;
      if (!(value instanceof Uint8Array) || n + value.length > max)
        throw Error('invalid size or type');
      bytes.set(value, n);
      n += value.length;
    }
    return bytes.slice(0, n);
  } finally {
    signal.removeEventListener("abort", cancel);
    cancel();
    reader.releaseLock();
  }
}

export function bindFile({url, sha256, maxBytes, timeoutMs = 5000}, {fetcher, replay}) {
  const source = new URL(url);
  if (typeof url !== 'string' || source.href !== url || source.protocol !== 'https:' ||
      source.username || source.password || url.includes('#') || url.includes('?'))
    throw Error('expected canonical public HTTPS file URL');
  if (typeof sha256 !== 'string' || !/^[a-f0-9]{64}$/.test(sha256))
    throw Error('expected lowercase SHA-256');
  if (!Number.isSafeInteger(maxBytes) || maxBytes < 1 || maxBytes > LIMIT ||
      !Number.isSafeInteger(timeoutMs) || timeoutMs < 1 || timeoutMs > 30000)
    throw Error('invalid budget');
  const offline = replay !== undefined;
  if (offline ? fetcher !== undefined : typeof fetcher !== 'function')
    throw Error('choose exactly one source');
  if (offline) {
    checkBytes(replay, maxBytes);
    replay = new Uint8Array(replay);
  }

  return async function read() {
    const controller = new AbortController();
    let timer;
    async function verify() {
      const bytes = offline ? replay : await download(fetcher, url, maxBytes, controller.signal);
      checkBytes(bytes, maxBytes);
      const digest = await crypto.subtle.digest('SHA-256', bytes);
      const hash = Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2,'0')).join('');
      if (hash !== sha256) throw Error('digest mismatch');
      // Keep an initial UTF-8 BOM as a character so the returned text can
      // be re-encoded and written without changing the verified bytes.
      const text = new TextDecoder('utf-8', {fatal:true, ignoreBOM:true}).decode(bytes);
      return {mode:offline ? 'offline' : 'fetch', sha256, size:bytes.length, text};
    }
    try {
      return await Promise.race([verify(), new Promise((_, reject) => {
        timer = setTimeout(() => reject(Error('deadline exceeded')), timeoutMs);
      })]);
    } finally {
      clearTimeout(timer);
      controller.abort();
    }
  };
}

// The host supplies the reviewed just-bash constructor. No command parameters.
export async function countNewlines(Bash, text) {
  if (typeof text !== 'string' || text.length > LIMIT) throw Error('invalid text');
  checkBytes(new TextEncoder().encode(text), LIMIT);
  const env = new Bash({files:{'/data/input.txt':text}});
  const {stdout, exitCode} = await env.exec('wc -l < /data/input.txt');
  const count = stdout.trim();
  if (exitCode !== 0 || !/^\d+$/.test(count) || Number(count) > text.length)
    throw Error('count failed');
  return Number(count);
}
