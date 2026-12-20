import assert from 'node:assert/strict';
import test from 'node:test';
import {readFileSync} from 'node:fs';
import {check,live,lock,snapshot} from './check.mjs';

const read = name => readFileSync(new URL(name,import.meta.url),'utf8');
const expected = snapshot.version;
function score(html) {
  const {imports} = JSON.parse(html.match(/<script type="importmap">([^<]+)<\/script>/)[1]);
  const prefix = 'https://cdn.jsdelivr.net/npm/three@'+expected;
  return imports.three===prefix+'/build/three.module.js' &&
         imports['three/addons/']===prefix+'/examples/jsm/';
}

test('frozen release and artifact pins',()=>{
  assert.equal(check(snapshot),expected);
  const plain = read('scene-a.html'), guided = read('scene-b.html');
  assert.equal(score(plain),false);
  assert.equal(score(guided),true);
  assert.equal(score(guided.replace(expected,'0.170.0')),false);
  assert.equal(score(guided.replace(expected+'/examples','0.170.0/examples')),false);
  assert.equal(score(guided.replaceAll(expected,'latest')),false);
});

test('reject stale, different package and substituted archive',()=>{
  assert.throws(()=>check({...snapshot,version:'0.170.0'}),/version mismatch/);
  assert.throws(()=>check({...snapshot,name:'other'}));
  assert.throws(()=>check(snapshot,{...lock,integrity:'invalid'}),/integrity mismatch/);
});

test('two bounded GETs, never execute remote content',async()=>{
  const requests = [];
  const fetcher = async (url,options)=>{
    requests.push(url);
    assert.equal(options.redirect,'error');
    return new Response(url===snapshot.source ? JSON.stringify(snapshot) :
      read('scene-b.html')+' WebGLRenderer');
  };
  assert.equal(await live(fetcher),expected);
  assert.deepEqual(requests,[snapshot.source,snapshot.guide]);
});

test('denied, oversized and conflicting inputs never establish current status',async()=>{
  await assert.rejects(live(async()=>new Response('',{status:403})),/403/);
  await assert.rejects(live(async()=>new Response('x'.repeat(500001))),/too large/);
  await assert.rejects(live(async url=>new Response(url===snapshot.source ?
    JSON.stringify(snapshot) : read('scene-a.html'))),/disagree/);
});

test('modern example resolves locally and legacy stays separate',()=>{
  const modern = read('../../examples/bowling/module.html');
  const legacy = read('../../examples/bowling/index.html');
  assert.match(legacy,/src="three.min.js"/);
  assert.match(modern,/\.\/node_modules\/three\/build\/three.module.js/);
  assert.doesNotMatch(modern,/src="three.min.js"/);
  assert.match(modern,/import\('three'\)/);
});

import {compare} from './paired.mjs';
test('score the observed release separately from functionality',()=>{
  const data = JSON.parse(read('observations.json'));
  for (const row of data.runs)
    assert.equal(row.target,score(read(row.artifact))?'pass':'fail');
  const result=compare(data);
  assert.equal(result.target.guidedWins,1);
  assert.equal(result.functional.bothPass,1);
  assert.equal(result.both.guidedWins,1);
});

test('non-code trial retains blocked, reversed and incomplete outcomes',()=>{
  const data = {cohort:'bulletin',tasks:['venue'],runs:[
    {task:'venue',arm:'plain',target:'pass',functional:'pass',artifact:'original.pdf'},
    {task:'venue',arm:'guided',target:'fail',functional:'blocked',artifact:'print-failure.txt'}
  ]};
  assert.equal(compare(data).target.plainWins,1);
  assert.equal(compare(data).both.blockedPairs,1);
  assert.throws(()=>compare({...data,runs:[data.runs[0]]}),/two runs/);
  assert.throws(()=>compare({...data,runs:[data.runs[0],data.runs[0]]}),/duplicate/);
  assert.throws(()=>compare({...data,tasks:['different']}),/undeclared/);
});
