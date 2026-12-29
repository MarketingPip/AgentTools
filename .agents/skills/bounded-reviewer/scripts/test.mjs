import {test} from 'node:test';
import assert from 'node:assert/strict';
import {createReviewer, endpoint, model, grade, prompt} from './review.mjs';

const approval = {approved:true, job:'sum-good', endpoint, model};
const ok = {sum:42, verdict:'pass'};
const envelope = {model, done:true, message:{role:'assistant', content:JSON.stringify(ok)}};

test('exact job, model and recipient required before dispatch', async () => {
  let calls = 0;
  const fetchImpl = async () => { calls++; };
  for (const overrides of [{approved:false}, {job:'__proto__'}, {model:'other'},
    {endpoint:endpoint+'?x'}, {prompt:'unknown'}]) {
    assert.throws(() => createReviewer({approval:{...approval,...overrides}, fetchImpl}), /scope/);
  }
  const run = createReviewer({approval, fetchImpl});
  await assert.rejects(run('sum-bad'), /scope/);
  assert.equal(calls, 0);
});

test('one fixed POST even under concurrent calls', async () => {
  let calls = 0;
  const run = createReviewer({approval, fetchImpl:async (url, init) => {
    calls++;
    assert.equal(url, endpoint);
    assert.equal(init.method, 'POST');
    assert.equal(init.credentials, 'omit');
    assert.equal(init.redirect, 'error');
    assert.deepEqual(JSON.parse(init.body).messages, [{role:'user', content:prompt(approval.job)}]);
    return Response.json(envelope);
  }});
  const first = run(approval.job);
  await assert.rejects(run(approval.job), /budget/);
  assert.equal((await first).reviewerCorrect, true);
  assert.equal(calls, 1);
});

test('oracle catches plausible but wrong responses', () => {
  assert.equal(grade('sum-bad', ok).reviewerCorrect, false);
  assert.equal(grade('sum-bad', {sum:42, verdict:'fail'}).reviewerCorrect, true);
  for (const bad of [null, {...ok, tool:'run'}, {...ok, sum:'42'}, {...ok, verdict:'maybe'}])
    assert.throws(() => grade('sum-good', bad), /invalid/);
});

test('no retries on HTTP, schema, size, redirect or timeout failure', async () => {
  for (const fetchImpl of [
    async () => Response.json({}, {status:403}),
    async () => Response.redirect('https://example.org'),
    async () => Response.json({...envelope, model:'other'}),
    async () => Response.json({...envelope, message:{...envelope.message, tool_calls:[{}]}}),
    async () => Response.json({...envelope, extra:'x'.repeat(16384)}),
    async () => Response.json({...envelope, message:{role:'assistant',content:'bad'}}),
    async () => new Promise(() => {})
  ]) {
    const run = createReviewer({approval, fetchImpl, timeoutMs:50});
    await assert.rejects(run(approval.job), /unavailable/);
    await assert.rejects(run(approval.job), /budget/);
  }
});

test('completed response releases its stream lock', async () => {
  const response = Response.json(envelope);
  const run = createReviewer({approval, fetchImpl:async()=>response});
  assert.equal((await run(approval.job)).reviewerCorrect,true);
  assert.equal(response.body.locked,false);
});
test('deadline retires an active stalled reader even if cancellation never settles', async () => {
  let cancelled = 0, calls = 0, signal;
  const body = new ReadableStream({
    cancel() { cancelled++; return new Promise(()=>{}); }
  });
  const run = createReviewer({approval, timeoutMs:20, fetchImpl:async (_,opts)=>{
    calls++; signal=opts.signal;
    return new Response(body,{headers:{'content-type':'application/json'}});
  }});
  await assert.rejects(run(approval.job), /unavailable.*budget consumed/);
  await assert.rejects(run(approval.job), /budget exhausted/);
  await new Promise(resolve=>setImmediate(resolve));
  assert.equal(calls,1);
  assert.ok(signal.aborted);
  assert.equal(cancelled,1);
  assert.equal(body.locked,false);
});
test('late reviewer body cannot be read or graded after budget expires', async () => {
  let resolveFetch, cancelled = 0, calls = 0, reads = 0;
  const pending = new Promise(resolve=>{resolveFetch=resolve;});
  const response = new Response(new ReadableStream({
    pull(c) { reads++; c.enqueue(new TextEncoder().encode(JSON.stringify(envelope))); c.close(); },
    cancel() { cancelled++; },
  }, {highWaterMark:0}),{headers:{'content-type':'application/json'}});
  const run = createReviewer({approval, timeoutMs:20, fetchImpl:async()=>{calls++;return pending;}});
  await assert.rejects(run(approval.job), /unavailable.*budget consumed/);
  resolveFetch(response);
  await new Promise(resolve=>setImmediate(resolve));
  assert.equal(reads,0);
  assert.equal(cancelled,1);
  assert.equal(response.body.locked,false);
  await assert.rejects(run(approval.job), /budget exhausted/);
  assert.equal(calls,1);
});
test('rejected response status releases unread body without replacing budget error', async () => {
  let cancelled = 0;
  const body = new ReadableStream({cancel(){cancelled++;return Promise.reject(Error('cancel failed'));}});
  const run = createReviewer({approval,fetchImpl:async()=>new Response(body,{status:403})});
  await assert.rejects(run(approval.job), /unavailable.*budget consumed/);
  await assert.rejects(run(approval.job), /budget exhausted/);
  assert.equal(cancelled,1);
  assert.equal(body.locked,false);
});
