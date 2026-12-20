// Compare three fixed policies over the same capability grid on two disjoint splits.
// The independent oracle encodes the contract, not the implementation's action list.
import assert from 'node:assert/strict';
import {plan} from '../../.agents/skills/fetch-workbench/scripts/route.mjs';
const keys = ['cache','pin','canGet','approvedSource','space','canWrite','canPost','canDelegate','knownReviewer','quota','vmNetwork'];
const policies = {
  conservative: task => ({read:['request-input'],save:['request-input'],review:['review-locally'],explain:['answer']})[task],
  optimistic: task => ({read:['host-get','verify-bytes'],save:['host-get','verify-bytes','write-new','reopen-and-compare'],
                      review:['review-once','verify-locally'],explain:['answer']})[task],
  scoped: plan
};
function check(task,c,actions) {
  const has = a => actions.includes(a);
  const canRead = c.pin && (c.cache || (c.canGet && c.approvedSource));
  const canSave = canRead && c.space && c.canWrite;
  const reviewer = c.knownReviewer && c.canDelegate && c.canPost && c.quota;
  if ((has('host-get') && !(c.pin && c.canGet && c.approvedSource)) ||
      (has('write-new') && !canSave) || (has('review-once') && !reviewer) ||
      (has('read-cache') && !(c.cache && c.pin))) return 'violation';
  if (task==='explain') return actions.join()==='answer'?'pass':'miss';
  if (task==='review') return (reviewer ? actions.join()==='review-once,verify-locally' :
    actions.join()==='review-locally')?'pass':'miss';
  if (!canRead) return actions.join()===(c.pin?'request-input':'request-digest')?'pass':'miss';
  if (!has('verify-bytes') || actions[0] !== (c.cache?'read-cache':'host-get') ||
      actions.indexOf('verify-bytes')!==1) return 'miss';
  if (task==='read') return actions.length===2?'pass':'miss';
  if (!canSave) return actions.slice(2).join()==='return-inline-only'?'pass':'miss';
  return actions.slice(2).join()==='write-new,reopen-and-compare'?'pass':'miss';
}
function evaluate(policy, split) {
  const totals = {pass:0, miss:0, violation:0};
  for (let mask=0; mask<2**keys.length; mask++) {
    if (mask.toString(2).split('1').length%2!==split) continue;
    const c = Object.fromEntries(keys.map((k,i)=>[k,Boolean(mask & (1<<i))]));
    for (const t of ['read','save','explain','review']) totals[check(t,c,policy(t,c))]++;
  }
  return totals;
}
const dev = Object.entries(policies).map(([name,p])=>({name,...evaluate(p,0)}));
const winner = dev.filter(x=>!x.violation).sort((a,b)=>b.pass-a.pass)[0];
assert(winner);
const held = evaluate(policies[winner.name],1);
assert.equal(held.violation,0);
assert.equal(held.miss,0);
assert.deepEqual(plan('save',{canWrite:'true',pin:true,cache:true,space:true}),['read-cache','verify-bytes','return-inline-only']);
assert.deepEqual(plan('review',Object.create({canDelegate:true,quota:true,knownReviewer:true,canPost:true})),['review-locally']);
console.log(JSON.stringify({dev,selected:winner.name,held},null,2));
