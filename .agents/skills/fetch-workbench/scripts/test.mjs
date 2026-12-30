import {test} from 'node:test';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {bindFile, countNewlines} from './workbench.mjs';

const manifest = {
  url:'https://example.org/hits.csv',
  sha256:'12c102036c8ac09758702582fcf43c92ea7a1444eeb4ffb2a495c839250b63a4',
  maxBytes:21
};
const csv = 'day,hits\nMon,3\nTue,7\n';
const encode = s => new TextEncoder().encode(s);
function reply(overrides = {}) {
  return {url:manifest.url, redirected:false, status:200, headers:new Headers(),
    body:new Response(csv).body, ...overrides};
}
test('offline snapshot is immutable and ignores caller arguments', async () => {
  const replay = encode(csv);
  const read = bindFile(manifest, {replay});
  replay.fill(0);
  const result = await read('https://invalid.example/');
  assert.equal(result.mode,'offline');
  assert.equal(result.text,csv);
});
test('UTF-8 text handoff preserves exact pinned bytes, including an initial BOM', async () => {
  const digest = bytes => createHash('sha256').update(bytes).digest('hex');
  for (const text of ['plain\r\n', '\uFEFFday,hits\r\n🌍,é\n', '\uFEFF', '\uFEFF\uFEFFx']) {
    const bytes = encode(text);
    const pin = {...manifest, maxBytes:bytes.length, sha256:digest(bytes)};
    const offline = await bindFile(pin, {replay:bytes})();
    const streamed = await bindFile(pin, {fetcher:()=>reply({
      body:new ReadableStream({
        start(controller) {
          for (const byte of bytes) controller.enqueue(Uint8Array.of(byte));
          controller.close();
        }
      })
    })})();
    for (const [result, mode] of [[offline,'offline'],[streamed,'fetch']]) {
      assert.equal(result.mode,mode);
      assert.equal(result.size,bytes.length);
      assert.equal(result.sha256,pin.sha256);
      assert.deepEqual(encode(result.text),bytes);
      assert.equal(digest(encode(result.text)),pin.sha256);
    }
  }
});
test('matching digest cannot make invalid UTF-8 transferable as text', async () => {
  const bytes = Uint8Array.of(0xef,0xbb,0xbf,0xc3,0x28);
  const pin = {...manifest, maxBytes:bytes.length,
    sha256:createHash('sha256').update(bytes).digest('hex')};
  await assert.rejects(bindFile(pin,{replay:bytes})(), /UTF-8|encoding/i);
  await assert.rejects(bindFile(pin,{fetcher:()=>reply({
    body:new ReadableStream({start(c){c.enqueue(bytes);c.close();}})
  })})(), /UTF-8|encoding/i);
});
test('fetch honors host destination and options', async () => {
  const read = bindFile(manifest, {fetcher: (url, opts) => {
    assert.equal(url,manifest.url);
    assert.equal(opts.redirect,'error');
    assert.equal(opts.credentials,'omit');
    assert.equal(opts.referrerPolicy,'no-referrer');
    assert.equal(opts.method,'GET');
    return reply();
  }});
  assert.equal((await read('other')).text,csv);
});
test('reject invalid configuration before I/O', () => {
  const replay = encode(csv);
  for (const patch of [{url:'http://example.org/'}, {url:'https://user@example.org/'},
    {url:'https://example.org/?secret'}, {sha256:'123'}, {maxBytes:Infinity}, {timeoutMs:0}])
    assert.throws(() => bindFile({...manifest,...patch},{replay}));
  assert.throws(() => bindFile(manifest,{replay,fetcher:fetch}));
  assert.throws(() => bindFile(manifest,{}));
});
test('reject tampering and oversized replay', async () => {
  await assert.rejects(bindFile(manifest,{replay:encode(csv.replace('7','8'))}),/digest mismatch/);
  assert.throws(() => bindFile(manifest,{replay:encode(csv+'x')}),/size/);
});
test('reject redirected, wrong URL and HTTP error', async () => {
  for (const delta of [{redirected:true},{url:'https://example.org/other'},{status:404}])
    await assert.rejects(bindFile(manifest,{fetcher:()=>reply(delta)}),/source or status/);
});
test('size budget enforced on header and streamed bytes', async () => {
  const headers = new Headers({'content-length':'22'});
  await assert.rejects(bindFile(manifest,{fetcher:()=>reply({headers})}),/size header/);
  let cancelled = false;
  const body = new ReadableStream({
    start(c) { c.enqueue(encode(csv)); c.enqueue(encode('x')); },
    cancel() { cancelled = true; }
  });
  await assert.rejects(bindFile(manifest,{fetcher:()=>reply({body})}),/size or type/);
  assert.ok(cancelled);
});
test('deadline bounds stalled fetch even without transport cooperation', async () => {
  let signal;
  const fetcher = (_,opts) => { signal = opts.signal; return new Promise(()=>{}); };
  await assert.rejects(bindFile({...manifest,timeoutMs:20},{fetcher}),/deadline/);
  assert.ok(signal.aborted);
});
test('adapter creates fresh instances, data never enters command', async () => {
  const inputs = [];
  class Fake {
    constructor(opts) { inputs.push(opts); }
    async exec(command) {
      assert.equal(command,'wc -l < /data/input.txt');
      return {exitCode:0, stdout:'1\n'};
    }
  }
  for (const s of ['$(echo hi)\n','two\n']) assert.equal(await countNewlines(Fake,s),1);
  assert.deepEqual(inputs,[{files:{'/data/input.txt':'$(echo hi)\n'}},{files:{'/data/input.txt':'two\n'}}]);
});
test('optional real just-bash', async t => {
  try { import.meta.resolve('just-bash'); }
  catch (e) {
    if (e.code === 'ERR_MODULE_NOT_FOUND') return t.skip('just-bash unavailable');
    throw e;
  }
  const {Bash} = await import('just-bash');
  assert.equal(await countNewlines(Bash,csv),3);
  assert.equal(await countNewlines(Bash,'$(echo hi)\n'),1);
});
test('deadline cancels a stalled body', async () => {
  let cancelled = false;
  const body = new ReadableStream({cancel() { cancelled = true; }});
  await assert.rejects(bindFile({...manifest,timeoutMs:20},{fetcher:()=>reply({body})}),/deadline/);
  assert.ok(cancelled);
});
test('rejecting response metadata cancels its unread body', async () => {
  for (const delta of [
    {redirected:true}, {url:'https://example.org/other'}, {status:404},
    {headers:new Headers({'content-length':'22'})},
    {headers:new Headers({'content-length':'not-a-number'})}
  ]) {
    let cancelled = 0;
    const body = new ReadableStream({
      cancel() { cancelled++; return new Promise(()=>{}); }
    });
    await assert.rejects(bindFile(manifest,{fetcher:()=>reply({...delta,body})}),
      /source or status|size header/);
    assert.equal(cancelled,1);
    assert.equal(body.locked,false);
  }
});
test('late response after deadline is cancelled even if transport ignored abort', async () => {
  let resolveFetch, cancelled = 0;
  const pending = new Promise(resolve => { resolveFetch = resolve; });
  const body = new ReadableStream({cancel() { cancelled++; }});
  const read = bindFile({...manifest,timeoutMs:20},{fetcher:()=>pending});
  await assert.rejects(read(),/deadline/);
  resolveFetch(reply({body}));
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(cancelled,1);
  assert.equal(body.locked,false);
});
test('rejected body cancellation preserves original validation error', async () => {
  const body = new ReadableStream({
    cancel() { return Promise.reject(Error('cancel unavailable')); }
  });
  await assert.rejects(bindFile(manifest,{fetcher:()=>reply({status:403,body})}),
    /source or status/);
  await new Promise(resolve => setImmediate(resolve));
});
