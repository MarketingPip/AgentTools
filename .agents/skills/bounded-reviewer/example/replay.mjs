import {createReviewer, endpoint, model} from '../scripts/review.mjs';

const job = 'sum-bad';
const approval = {approved:true, endpoint, model, job}; // mock only
const events = [{event:'selected', skill:'bounded-reviewer',
  reason:'Test a reviewer against a known incorrect sum before relying on it.'}];
const fetchImpl = async (url, init) => {
  events.push({event:'request', transport:'in-memory', url, method:init.method,
    model:JSON.parse(init.body).model, job});
  // Deliberately incorrect judgment to check the independent scorer.
  return Response.json({model, done:true,
    message:{role:'assistant', content:'{"verdict":"pass","sum":41}'}});
};
const run = createReviewer({fetchImpl, approval});
events.push({event:'graded', ...await run(job)});
events.push({event:'stop', reason:'One job consumed. Retain oracle verdict.'});
for (const event of events) console.log(JSON.stringify(event));
