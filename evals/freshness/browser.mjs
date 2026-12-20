// Intercept every request. Exercise the saved HTML against local npm packages.
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {snapshot} from './check.mjs';
const {chromium} = createRequire(new URL('../../tools/device-qa-kit/browser/package.json',import.meta.url))('playwright');
const lane = fileURLToPath(new URL('../../examples/bowling/',import.meta.url));
const modern = resolve(lane,'node_modules/three');
const old = resolve(process.argv[2],'node_modules/three');
const browser = await chromium.launch({args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});
try {
  for (const [name,version,root] of [
    ['scene-a.html','0.170.0',old],['scene-b.html',snapshot.version,modern],
    ['module.html',snapshot.version,modern],['missing',null,null]
  ]) {
    const game = name==='module.html' || name==='missing';
    const page = await browser.newPage({viewport:{width:720,height:560},serviceWorkers:'block'});
    page.setDefaultTimeout(15000);
    const errors = [];
    const loaded = [];
    page.on('pageerror',error=>errors.push(error.message));
    page.on('console',msg=>{if(msg.type()==='error' && version) errors.push(msg.text());});
    const origin = 'https://fixture.invalid/';
    const prefix = game ? origin+'node_modules/three/' : 'https://cdn.jsdelivr.net/npm/three@'+version+'/';
    const entry = game ? 'module.html' : name;
    const html = readFileSync(game ? resolve(lane,entry) : new URL(entry,import.meta.url));
    await page.route('**/*',route=>{
      const url = route.request().url();
      if (url===origin+entry) return route.fulfill({body:html,contentType:'text/html'});
      if (game && [origin+'game.mjs',origin+'rules.mjs'].includes(url))
        return route.fulfill({path:resolve(lane,url.slice(origin.length)),contentType:'text/javascript'});
      const path = url.slice(prefix.length);
      if (url.startsWith(prefix) && ['build/three.module.js','build/three.core.js',
          'examples/jsm/controls/OrbitControls.js'].includes(path)) {
        if (!version) return route.abort();
        loaded.push(path);
        return route.fulfill({path:resolve(root,path),contentType:'text/javascript',
          headers:{'Access-Control-Allow-Origin':'*'}});
      }
      errors.push(url);
      return route.abort();
    });
    await page.goto(origin+entry);
    const roll = page.locator('#roll'), reset = page.locator('#reset'), aim = page.locator('input');
    const state = text=>page.getByText(text,{exact:true}).waitFor();
    if (!version) {
      await state('Missing Three.js module · see README');
      assert.ok(await roll.isDisabled());
    } else {
      if (game) await state('Ready · 0/10');
      await page.locator('canvas').waitFor();
      assert.equal(await page.evaluate(async()=> (await import('three')).REVISION),version.split('.')[1]);
      // Count indexed WebGL draws after startup. This does not judge appearance.
      await page.evaluate(()=>{
        const proto = WebGL2RenderingContext.prototype;
        const original = proto.drawElements;
        proto.drawElements = function(...args) {
          const result = original.apply(this,args);
          window.draws=(window.draws||0)+1;
          return result;
        };
        window.dispatchEvent(new Event('resize'));
      });
      await page.waitForFunction(()=>window.draws>10);
      if (game) {
        for (const [key,count,result] of [['Home',0,'Strike · 10/10'],['Home',1,'Score · 0/10'],['ArrowRight',5,'Score · 6/10']]) {
          await reset.click();
          if(count===5) await page.setViewportSize({width:390,height:844});
          for(let n=0;n<count;n++) await aim.press(key);
          await roll.press('Enter');
          await state(result);
          assert.ok(await roll.isDisabled());
          assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        }
        await reset.click();
        await roll.click();
        await reset.click();
        await page.waitForTimeout(1800);
        await state('Ready · 0/10');
      } else {
        assert.ok(loaded.includes('examples/jsm/controls/OrbitControls.js'));
        const azimuth = () => page.evaluate(async()=>{
          const {OrbitControls} = await import('three/addons/controls/OrbitControls.js');
          if (!window.probe) {
            const update = OrbitControls.prototype.update;
            OrbitControls.prototype.update = function(...args) {
              const result = update.apply(this,args);
              window.angle = this.getAzimuthalAngle();
              return result;
            };
            window.probe = true;
          }
          return window.angle;
        });
        await azimuth();
        await page.waitForFunction(()=>Number.isFinite(window.angle));
        const before = await azimuth();
        await page.mouse.move(300,260);
        await page.mouse.down();
        await page.mouse.move(460,260,{steps:5});
        await page.mouse.up();
        await page.waitForFunction(initial=>Math.abs(window.angle-initial)>.01,before);
      }
    }
    assert.deepEqual(errors,[]);
    console.log(JSON.stringify({name,version,loaded,chromium:browser.version(),passed:true}));
    await page.close();
  }
} finally { await browser.close(); }
