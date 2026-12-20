import {test} from 'node:test';
import assert from 'node:assert/strict';
import {Agent, Swarm, createAgent, createSwarm} from './src/index.js';
import {replay, isolatedMap, csv} from './adapter.mjs';

test('archive regression controls for factories and concurrent agent reuse', async () => {
  assert.throws(() => createAgent({llm:{}}), ReferenceError);
  assert.throws(() => createSwarm(), ReferenceError);
  const swarm = new Swarm().register(new Agent({
    id:'worker', llm:{async complete(){return 'done';}}
  }));
  await assert.rejects(swarm.mapReduce(['a','b'],'worker'),/already running/);
});
test('isolated workers preserve order, cap concurrency and keep histories separate',async () => {
  let active = 0, peak = 0;
  const inputs = ['a','b','c','d','e'];
  const mapped = await isolatedMap(inputs, () => ({
    async complete(messages) {
      assert.equal(messages.filter(m => m.role === 'user').length,1);
      peak = Math.max(peak, ++active);
      await Promise.resolve();
      active--;
      return messages.at(-1).content;
    }
  }));
  assert.equal(peak,2);
  assert.deepEqual(mapped,inputs.map((result,index)=>({index,result})));
  await assert.rejects(isolatedMap(inputs,()=>{},0), /budget/);
});
test('positive route emits tool evidence and correct total without dumping data',async () => {
  const events = [];
  assert.deepEqual(await replay(csv,e=>events.push(e)), {status:'verified',total:10});
  assert.deepEqual(events.map(e=>e.event),['route','snapshot','complete','mapped','mapped','complete']);
  assert.equal(events[1].bytes,21);
  assert.equal(events[2].iterations,2);
  assert.equal(events.at(-1).agent,'reviewer');
  assert.doesNotMatch(JSON.stringify(events),/day,hits|Mon,3|Tue,7/);
});
test('tampered snapshot blocks map and reviewer after one failed tool call',async () => {
  const events = [];
  assert.deepEqual(await replay(csv.replace('7','8'),e=>events.push(e)),{status:'blocked'});
  assert.deepEqual(events.map(e=>e.event),['route','snapshot','complete','blocked']);
  assert.equal(events[1].ok,false);
  assert.equal(events[2].iterations,2);
});
