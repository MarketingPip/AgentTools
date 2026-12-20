// Read-only. No install, edits, credentials, external redirects or arbitrary endpoints.
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';

const read = path => JSON.parse(readFileSync(new URL(path,import.meta.url),'utf8'));
export const snapshot = read('./registry.json');
export const lock = read('../../examples/bowling/package-lock.json').packages['node_modules/three'];
const pkg = read('../../examples/bowling/package.json');
const registry = 'https://registry.npmjs.org/three/latest';
const docs = 'https://threejs.org/docs/llms.txt';

export function check(record, target = lock) {
  assert.equal(record.name,'three');
  assert.equal(typeof record.version,'string');
  assert.match(record.version,/^0\.\d+\.\d+$/);
  assert.equal(target.version,record.version,'version mismatch');
  assert.equal(target.resolved,'https://registry.npmjs.org/three/-/three-'+record.version+'.tgz');
  assert.match(record.dist.integrity,/^sha512-[A-Za-z0-9+/]{86}==$/);
  assert.equal(target.integrity,record.dist.integrity,'integrity mismatch');
  return record.version;
}

async function get(url,request) {
  const response = await request(url,{redirect:'error',signal:AbortSignal.timeout(10000)});
  if (!response.ok) throw Error('lookup unavailable '+response.status);
  const chunks = [];
  let size = 0;
  for await (const chunk of response.body) {
    size += chunk.length;
    if (size > 500000) throw Error('response too large');
    chunks.push(chunk);
  }
  return Buffer.concat(chunks).toString('utf8');
}

export async function live(request=fetch) {
  const record = JSON.parse(await get(registry,request));
  const guide = await get(docs,request);
  const prefix = 'https://cdn.jsdelivr.net/npm/three@'+record.version;
  if (!guide.includes(prefix+'/build/three.module.js') ||
      !guide.includes(prefix+'/examples/jsm/') || !guide.includes('WebGLRenderer'))
    throw Error('guide changed or releases disagree. Inspect official sources manually.');
  console.log(JSON.stringify({registry,docs,observed:new Date().toISOString(),latest:record.version,locked:lock.version}));
  return check(record);
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  assert.equal(pkg.dependencies.three,lock.version);
  assert.equal(snapshot.source,registry);
  assert.equal(snapshot.guide,docs);
  const args = process.argv.slice(2);
  if (!args.length) console.log('Historical lock verified',check(snapshot),snapshot.observed);
  else if (args.length===1 && args[0]==='--live') await live();
  else throw Error('Usage: node check.mjs [--live]');
}
