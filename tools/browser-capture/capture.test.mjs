import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import {access,copyFile,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {test} from 'node:test';

const here=fileURLToPath(new URL('.',import.meta.url));
const depRoot=resolve(process.env.BROWSER_QA_ROOT??join(here,'../device-qa-kit/browser'));
const env={...process.env,BROWSER_QA_ROOT:depRoot};
const run=(file,args)=>spawnSync(file,args,{env,encoding:'utf8',timeout:30_000});
const log=result=>[result.error,result.stdout,result.stderr].filter(Boolean).join('\n');

test('capture requires click to reveal the scoped evidence in real Chromium',async t=>{
 const scratch=await mkdtemp(join(tmpdir(),'browser-capture-test-'));
 t.after(()=>rm(scratch,{recursive:true,force:true}));
 for(const file of ['capture.mjs','fixture.html','shots.json']){
  await copyFile(join(here,file),join(scratch,file));
 }

 await t.test('healthy fixture records a playable video and writes a receipt',async ()=>{
  const out=join(scratch,'healthy');
  const result=run(process.execPath,[join(scratch,'capture.mjs'),'shots.json',out]);
  assert.equal(result.status,0,log(result));
  const receipt=JSON.parse(await readFile(join(out,'capture-receipt.json'),'utf8'));
  assert.equal(receipt.verified.evidenceRegion,'#evidence');
  assert.equal(receipt.verified.hiddenBeforeClick,true);
  assert.equal(receipt.verified.visibleAfterClick,true);
  assert.equal(receipt.verified.visibleText,'SAMPLE-042');
  assert.equal(receipt.verified.externalRequestCount,0);
  assert.deepEqual(receipt.verified.pageErrors,[]);
  await access(join(out,'02-evidence.png'));
  const decode=run('ffmpeg',['-nostdin','-v','error','-xerror','-i',join(out,'local-browser-walkthrough.webm'),'-f','null','-']);
  assert.equal(decode.status,0,log(decode));
  const {width,height,codec_name:codec}=receipt.verified.probe.streams[0];
  t.diagnostic(`Chromium ${receipt.browser}, ${codec} ${width}×${height}, ${receipt.verified.probe.format.duration}s; full FFmpeg decode passed`);
 });

 await t.test('visible stale marker with no reveal fails without a receipt',async ()=>{
  const fixture=await readFile(join(scratch,'fixture.html'),'utf8');
  const stale=fixture
   .replace('<article id="evidence" hidden><p class="tag">SAMPLE-042</p>',
    '<p class="tag">SAMPLE-042</p><article id="evidence" hidden><p class="tag">WRONG-042</p>')
   .replace(/b\.onclick=\(\)=>\{[^}]+\}/,'b.onclick=()=>{}');
  assert.ok(stale.includes('b.onclick=()=>{}'));
  assert.ok(stale.includes('SAMPLE-042</p><article id="evidence" hidden>'));
  await writeFile(join(scratch,'stale-marker.html'),stale);
  const spec=JSON.parse(await readFile(join(scratch,'shots.json'),'utf8'));
  await writeFile(join(scratch,'stale.json'),JSON.stringify({...spec,fixture:'stale-marker.html'}));
  const out=join(scratch,'stale');
  const result=run(process.execPath,[join(scratch,'capture.mjs'),'stale.json',out]);
  assert.equal(result.status,1,log(result));
  assert.match(result.stderr,/waiting for locator\('#evidence'\) to be visible/);
  await assert.rejects(access(join(out,'capture-receipt.json')),{code:'ENOENT'});
 });

 await t.test('opening the card does not accept text that exists only outside it',async ()=>{
  const fixture=await readFile(join(scratch,'fixture.html'),'utf8');
  const wrong=fixture.replace('<article id="evidence" hidden><p class="tag">SAMPLE-042</p>',
   '<p class="tag">SAMPLE-042</p><article id="evidence" hidden><p class="tag">WRONG-042</p>');
  assert.notEqual(wrong,fixture);
  await writeFile(join(scratch,'wrong-card.html'),wrong);
  const spec=JSON.parse(await readFile(join(scratch,'shots.json'),'utf8'));
  await writeFile(join(scratch,'wrong-card.json'),JSON.stringify({...spec,fixture:'wrong-card.html'}));
  const out=join(scratch,'wrong-card');
  const result=run(process.execPath,[join(scratch,'capture.mjs'),'wrong-card.json',out]);
  assert.equal(result.status,1,log(result));
  assert.match(result.stderr,/waiting for locator\('#evidence'\)\.getByText\('SAMPLE-042', \{ exact: true \}\) to be visible/);
  await assert.rejects(access(join(out,'capture-receipt.json')),{code:'ENOENT'});
 });
});
