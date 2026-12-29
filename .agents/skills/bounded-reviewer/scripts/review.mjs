// Single-use adapter for a synthetic arithmetic review. The trusted host supplies
// both the transport and its scope. No ambient network or model access.
export const endpoint = 'http://127.0.0.1:11434/api/chat';
export const model = 'qwen2.5:0.5b';
const cases = Object.freeze({
  'sum-good': [13, 29, 42],
  'sum-bad': [13, 29, 41]
});

function check(test, reason) {
  if (!test) throw new Error(reason);
}

function fields(value, keys) {
  return value && typeof value === 'object' && !Array.isArray(value) &&
    Object.keys(value).length === keys.length &&
    keys.every(key => Object.hasOwn(value, key));
}

export function prompt(job) {
  check(typeof job === 'string' && Object.hasOwn(cases, job), 'unknown job');
  const [left, right, claim] = cases[job];
  return 'You are an arithmetic reviewer. Check the proposed sum ' +
    left + ' + ' + right + ' = ' + claim +
    '. Return only JSON with exactly two keys, "verdict" ("pass" or "fail") ' +
    'and "sum" (integer correct answer). No tools or extra text.';
}

// This independent local oracle also grades manually collected replies.
export function grade(job, reply) {
  check(typeof job === 'string' && Object.hasOwn(cases, job), 'unknown job');
  check(fields(reply, ['sum', 'verdict']) && Number.isSafeInteger(reply.sum) &&
    ['pass', 'fail'].includes(reply.verdict), 'invalid review');
  const [left, right, claim] = cases[job];
  const sum = left + right;
  const verdict = sum === claim ? 'pass' : 'fail';
  return {job, sum, verdict, review: {sum: reply.sum, verdict: reply.verdict},
    reviewerCorrect: reply.sum === sum && reply.verdict === verdict};
}

function cancel(body) {
  try { void body?.cancel().catch(() => {}); } catch { /* best effort */ }
}

async function readResult(response, signal) {
  let reader;
  try {
    signal.throwIfAborted();
    check(response.status === 200 && !response.redirected &&
      (!response.url || response.url === endpoint), 'response denied');
    check(/^application\/json(?:;|$)/i.test(response.headers.get('content-type') || ''),
      'expected JSON');
    reader = response.body?.getReader();
    check(reader, 'missing body');
  } catch (error) {
    cancel(response.body);
    throw error;
  }
  const abort = () => cancel(reader);
  signal.addEventListener('abort', abort, {once:true});
  const bytes = new Uint8Array(16384);
  let used = 0;
  try {
    for (;;) {
      const {done, value} = await reader.read();
      signal.throwIfAborted();
      if (done) break;
      check(value instanceof Uint8Array && value.length > 0 &&
        used + value.length <= bytes.length, 'response size');
      bytes.set(value, used);
      used += value.length;
    }
  } finally {
    signal.removeEventListener('abort', abort);
    cancel(reader);
    reader.releaseLock();
  }
  const obj = JSON.parse(new TextDecoder('utf-8', {fatal:true}).decode(bytes.subarray(0, used)));
  check(obj.model === model && obj.done === true &&
    obj.message?.role === 'assistant' && !obj.message.tool_calls &&
    typeof obj.message.content === 'string', 'invalid envelope');
  return JSON.parse(obj.message.content);
}

export function createReviewer({fetchImpl, approval, timeoutMs = 10000}) {
  check(typeof fetchImpl === 'function', 'missing transport');
  check(Number.isInteger(timeoutMs) && timeoutMs >= 1 && timeoutMs <= 10000, 'invalid deadline');
  check(fields(approval, ['approved', 'endpoint', 'model', 'job']) &&
    approval.approved === true && approval.endpoint === endpoint &&
    approval.model === model && typeof approval.job === 'string' &&
    Object.hasOwn(cases, approval.job), 'scope denied');
  const allowed = approval.job;
  let spent = false;
  return async job => {
    check(!spent, 'budget exhausted');
    check(job === allowed, 'scope denied');
    spent = true; // Reserve synchronously, including failures and concurrent attempts.
    const controller = new AbortController();
    let timer;
    const deadline = new Promise((_, reject) => {
      timer = setTimeout(() => {
        controller.abort();
        reject(new Error('deadline exceeded'));
      }, timeoutMs);
    });
    try {
      const request = async () => {
        const response = await fetchImpl(endpoint, {
          method: 'POST', redirect: 'error', credentials: 'omit', cache: 'no-store',
          referrerPolicy: 'no-referrer', headers: {'Content-Type': 'application/json'},
          signal: controller.signal,
          body: JSON.stringify({model, stream: false, format: 'json',
            options: {temperature: 0, num_predict: 64},
            messages: [{role: 'user', content: prompt(job)}]})
        });
        return grade(job, await readResult(response, controller.signal));
      };
      return await Promise.race([request(), deadline]);
    } catch {
      controller.abort();
      throw new Error('review unavailable or invalid, budget consumed');
    } finally {
      clearTimeout(timer);
    }
  };
}
