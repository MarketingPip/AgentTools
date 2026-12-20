// Loading the re-exported classes avoids the archive's unbound factory names.
import {Agent, Swarm, BaseTool} from './src/index.js';
import {bindFile} from './workbench.mjs';

export const csv = 'day,hits\nMon,3\nTue,7\n';
const manifest = {
  url:'https://example.org/hits.csv',
  sha256:'12c102036c8ac09758702582fcf43c92ea7a1444eeb4ffb2a495c839250b63a4',
  maxBytes:128
};

// Each task gets its own agent, memory and provider. Never run one agent twice
// concurrently. Index the combined result instead of numbering each batch.
export async function isolatedMap(inputs, makeProvider, concurrency = 2) {
  if (!Array.isArray(inputs) || inputs.length > 64 || !Number.isInteger(concurrency) ||
      concurrency < 1 || concurrency > 8) throw Error('invalid batch budget');
  const mapped = [];
  for (let start = 0; start < inputs.length; start += concurrency) {
    const chunk = inputs.slice(start, start + concurrency);
    const results = await Promise.all(chunk.map(async (input, offset) => {
      const index = start + offset;
      const id = 'worker-' + index;
      const swarm = new Swarm().register(new Agent({
        id, llm:makeProvider(index), maxIterations:1, systemPrompt:'Return the supplied record.'
      }));
      const {response} = await swarm.handoff(id, input);
      return {index, result:response};
    }));
    mapped.push(...results);
  }
  return mapped;
}

export async function replay(text = csv, emit = () => {}) {
  const read = bindFile(manifest, {replay:new TextEncoder().encode(text)});
  const swarm = new Swarm({router: () => 'reader'});
  const observe = (agent, fields = {}) => emit({provider:'mock', agent, ...fields});
  swarm.on('route:selected', ({agentId}) => observe(agentId, {
    event:'route', skill:'fetch-workbench', reason:'Pinned offline input required'
  }));
  swarm.on('agent:complete', ({agentId,iterations}) =>
    observe(agentId,{event:'complete', iterations}));
  let verified = false;
  class Snapshot extends BaseTool {
    async _execute() {
      const {text, size} = await read();
      verified = true;
      return {text, size};
    }
  }
  const reader = new Agent({
    id:'reader', maxIterations:2, systemPrompt:'Read one verified snapshot or return blocked.',
    llm:{async complete(messages) {
      const tool = messages.find(m => m.role === 'tool');
      if (!tool) return '<tool>{"name":"snapshot","arguments":{}}</tool>';
      const observation = JSON.parse(tool.content);
      return verified && observation?.success ? JSON.stringify(observation.data.text) : 'blocked';
    }}
  });
  reader.on('tool:executed', ({result}) => observe('reader',{
    event:'snapshot', ok:result.success, bytes:result.data?.size
  }));
  reader.on('tool:error', () => observe('reader',{event:'snapshot',ok:false}));
  reader.addTool(new Snapshot({name:'snapshot', description:'Verify the approved local CSV'}));
  swarm.register(reader);
  const {response} = await swarm.route('Total hits from the supplied CSV');
  if (!verified || response !== JSON.stringify(csv)) {
    observe('reader',{event:'blocked',reason:'Input verification failed'});
    return {status:'blocked'};
  }

  const rows = JSON.parse(response).trim().split('\n').slice(1);
  const mapped = await isolatedMap(rows, () => ({
    async complete(messages) { return messages.at(-1).content.split(',')[1]; }
  }));
  for (const {index} of mapped) observe('worker-'+index,{event:'mapped',index});
  const total = mapped.reduce((sum, item) => sum + Number(item.result), 0);
  swarm.register(new Agent({
    id:'reviewer', maxIterations:1, systemPrompt:'Check against the fixture total.',
    llm:{async complete(messages) {
      return messages.at(-1).content === '10' ? 'accepted' : 'rejected';
    }}
  }));
  const verdict = await swarm.handoff('reviewer',String(total),{from:'reader'});
  if (verdict.response !== 'accepted' || total !== 10) throw Error('incorrect total');
  return {status:'verified',total};
}
