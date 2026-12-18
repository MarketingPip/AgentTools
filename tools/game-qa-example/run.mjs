import {createRequire} from 'node:module';
import {resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';

const browserKit = resolve(process.env.BROWSER_KIT ?? fileURLToPath(new URL('../device-qa-kit/browser',import.meta.url)));
const require = createRequire(resolve(browserKit,'package.json'));
const pw = require('playwright');
const fixture=fileURLToPath(new URL('index.html',import.meta.url));
const selected=process.argv.slice(2);
async function play(page) {
  const status=page.getByRole('status');
  const expect=async (value)=>assert.equal(await status.textContent(),value);
  await expect('Tile 1 | Score 0 | Playing');
  await page.keyboard.press('ArrowRight');
  await expect('Tile 2 | Score 0 | Playing');
  await page.getByRole('button',{name:'Pause',exact:true}).click();
  await page.keyboard.press('ArrowRight');
  await expect('Tile 2 | Score 0 | Paused');
  await page.getByRole('button',{name:'Resume',exact:true}).click();
  await page.getByRole('button',{name:'Move right'}).click();
  await expect('Tile 3 | Score 1 | Won');
  await page.keyboard.press('ArrowRight');
  await expect('Tile 3 | Score 1 | Won');
  await page.getByRole('button',{name:'Reset'}).click();
  await expect('Tile 1 | Score 0 | Playing');
}
for(const engine of selected.length?selected:['chromium']) {
  if (!['chromium','firefox','webkit'].includes(engine)) throw Error('Unknown engine: '+engine);
  const b=await pw[engine].launch();
  try {
    const context=await b.newContext({offline:true});
    const page=await context.newPage();
    const requests=[],errors=[];
    context.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
    page.on('pageerror',error=>errors.push(error.message));
    await page.goto(pathToFileURL(fixture).href);
    await play(page);
    assert.deepEqual(errors,[]);
    const source=await readFile(fixture,'utf8');
    assert.match(source,/if\(state\.paused\|\|state\.score\)return/);
    const mutant=await context.newPage();
    mutant.on('pageerror',error=>errors.push(error.message));
    await mutant.setContent(source.replace('if(state.paused||state.score)return','if(state.score)return'));
    await assert.rejects(()=>play(mutant),{
      code:'ERR_ASSERTION',actual:'Tile 3 | Score 1 | Paused',expected:'Tile 2 | Score 0 | Paused'
    });
    assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
    console.log(JSON.stringify({engine,version:b.version(),offline:true,gameplay:'pass',pause:'pass',reset:'pass',mutatedPauseGate:'rejected'}));
    await context.close();
  } finally { await b.close(); }
}
