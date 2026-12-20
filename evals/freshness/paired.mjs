// One independent pair per declared task. No retries or missing arms silently dropped.
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';

export function compare({cohort,tasks,runs}) {
  assert.ok(typeof cohort==='string' && cohort.trim());
  assert.ok(Array.isArray(tasks) && tasks.length && new Set(tasks).size===tasks.length);
  assert.ok(tasks.every(t=>typeof t==='string' && t.trim()));
  assert.ok(Array.isArray(runs) && runs.length===tasks.length*2,'expected two runs per task');
  const groups = new Map(tasks.map(task=>[task,new Map()]));
  for (const run of runs) {
    const pair = groups.get(run.task);
    assert.ok(pair && ['plain','guided'].includes(run.arm),'undeclared task or arm');
    assert.ok(!pair.has(run.arm),'duplicate arm');
    for (const key of ['target','functional'])
      assert.ok(['pass','fail','blocked'].includes(run[key]),'invalid outcome');
    assert.ok(typeof run.artifact==='string' && run.artifact.trim(),'supply an artifact or blocker record');
    pair.set(run.arm,run);
  }
  const report = {cohort,pairs:tasks.length};
  for (const key of ['target','functional','both']) {
    const scores = {guidedWins:0,plainWins:0,bothPass:0,bothFail:0,blockedPairs:0};
    for (const pair of groups.values()) {
      const result = arm => {
        const row = pair.get(arm);
        if(key!=='both') return row[key];
        const outcomes = [row.target,row.functional];
        return outcomes.includes('blocked') ? 'blocked' : outcomes.includes('fail') ? 'fail' : 'pass';
      };
      const a=result('plain'), b=result('guided');
      if([a,b].includes('blocked')) scores.blockedPairs++;
      else if(a===b) scores[a==='pass'?'bothPass':'bothFail']++;
      else scores[b==='pass'?'guidedWins':'plainWins']++;
    }
    report[key]=scores;
  }
  return report;
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  const file=process.argv[2] || new URL('observations.json',import.meta.url);
  console.log(JSON.stringify(compare(JSON.parse(readFileSync(file,'utf8'))),null,2));
}
