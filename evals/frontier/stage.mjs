// A trusted host provides the HTTP implementation or a cache, never both.
import {bindFile} from '../../.agents/skills/fetch-workbench/scripts/workbench.mjs';
import {readFile, mkdir, writeFile} from 'node:fs/promises';
import {join} from 'node:path';
const [mode, location, destination] = process.argv.slice(2);
if (!['--cache','--download'].includes(mode) || !location ||
    (mode === '--cache' && !destination))
  throw Error('Use --cache SOURCE NEW_DEST or --download NEW_DEST');
const root = mode === '--cache' ? destination : location;
const pin = JSON.parse(await readFile(new URL('manifest.json', import.meta.url)));
if (pin.repo !== 'suzgunmirac/BIG-Bench-Hard' || !/^[a-f0-9]{40}$/.test(pin.commit)
    || Object.keys(pin.files).length !== 12) throw Error('unexpected manifest');
await mkdir(root);
for (const [name,sha256] of Object.entries(pin.files)) {
  if (!/^[a-z_]+\.json$/.test(name)) throw Error('unexpected filename');
  const url = 'https://raw.githubusercontent.com/'+pin.repo+'/'+pin.commit+'/bbh/'+name;
  const transport = mode === '--cache' ? {replay:await readFile(join(location,name))} : {fetcher:fetch};
  const receipt = await bindFile({url,sha256,maxBytes:500000,timeoutMs:15000},transport)();
  const {text,...metadata} = receipt;
  if (JSON.parse(text).examples.length !== 250) throw Error('unexpected row count');
  await writeFile(join(root,name),text,{flag:'wx',mode:0o600});
  console.log(JSON.stringify({name,...metadata}));
}
