#!/usr/bin/env node
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {dirname,basename,resolve,relative,isAbsolute,sep} from 'node:path';
import {constants as fsConstants} from 'node:fs';
import {access,mkdir,readFile,copyFile,writeFile,realpath,stat} from 'node:fs/promises';
import {spawnSync} from 'node:child_process';
const here=dirname(fileURLToPath(import.meta.url));
const depRoot=process.env.BROWSER_QA_ROOT??resolve(here,'../device-qa-kit/browser');
const require=createRequire(resolve(depRoot,'package.json'));
const config=JSON.parse(await readFile(resolve(here,process.argv[2]??'shots.json'),'utf8'));
const output=resolve(process.argv[3]??'capture-results');
const safeName=n=>{assert.ok(typeof n==='string'&&n===basename(n)&&!['.','..',''].includes(n),'invalid artifact name');return n};
const names=[config.openingStill,config.evidenceStill,config.videoName,'capture-receipt.json'].map(safeName);
assert.equal(new Set(names).size,names.length,'artifact name reused');
const fixtureError='fixture must be an existing regular .html file inside the template directory';
const inside=(root,candidate)=>{
 const rel=relative(root,candidate);
 return !!rel&&!isAbsolute(rel)&&rel!=='..'&&!rel.startsWith('..'+sep);
};
assert.ok(typeof config.fixture==='string'&&config.fixture.length>0,fixtureError);
const requested=resolve(here,config.fixture);
assert.ok(inside(here,requested)&&requested.endsWith('.html'),fixtureError);
const template=await realpath(here);
const fixture=await realpath(requested).catch(()=>{throw Error(fixtureError)});
assert.ok(inside(template,fixture)&&fixture.endsWith('.html'),fixtureError);
const info=await stat(fixture).catch(()=>{throw Error(fixtureError)});
assert.ok(info.isFile(),fixtureError);
for(const n of [config.viewport.width,config.viewport.height])assert.ok(Number.isInteger(n)&&n>=320&&n<=1920);
for(const n of [config.openingHoldMs,config.scroll.durationMs,config.click.settleMs])assert.ok(Number.isInteger(n)&&n>=0&&n<=15000);
for(const key of ['target','evidenceRegion','expectedText']){
 assert.ok(typeof config.click[key]==='string'&&config.click[key].trim(),`click.${key} is required`);
}
const {chromium}=require('playwright');
for(const n of names){try{await access(resolve(output,n));throw Error('refusing to overwrite '+n)}catch(e){if(e.code!=='ENOENT')throw e}}
const localUrl=pathToFileURL(fixture).href;
const requests=[], pageErrors=[];
const b=await chromium.launch({headless:true});
try {
 await mkdir(output,{recursive:true});
 const context=await b.newContext({offline:true,viewport:config.viewport,recordVideo:{dir:output,size:config.viewport}});
 const page=await context.newPage();const video=page.video();
 page.on('pageerror',e=>pageErrors.push(e.message));
 await context.route('**/*',r=>{const u=r.request().url();if(u===localUrl||u.startsWith('data:'))return r.continue();requests.push(u.split(':')[0]);return r.abort()});
 try{
  await page.goto(localUrl,{waitUntil:'load'});assert.equal(page.url(),localUrl);
  await page.waitForTimeout(config.openingHoldMs);
  await page.screenshot({path:resolve(output,config.openingStill)});
  await page.locator(config.scroll.target).evaluate(async(el,ms)=>{
   const y0=scrollY;const m=parseFloat(getComputedStyle(el).scrollMarginTop)||0;
   const y1=Math.max(0,Math.min(document.documentElement.scrollHeight-innerHeight,el.getBoundingClientRect().top+y0-m));
   const t0=performance.now();
   await new Promise(done=>{const step=t=>{const x=ms?Math.min(1,(t-t0)/ms):1;window.scrollTo(0,y0+(y1-y0)*(x*x*(3-2*x)));if(x<1)requestAnimationFrame(step);else done()};requestAnimationFrame(step)});
  },config.scroll.durationMs);
  assert.ok(await page.evaluate(()=>scrollY)>0,'scroll must move');
  const button=page.locator(config.click.target);const box=await button.boundingBox();assert.ok(box,'click target missing');
  await page.mouse.move(box.x+box.width/2,box.y+box.height/2,{steps:18});
  const region=page.locator(config.click.evidenceRegion);
  assert.equal(await region.count(),1,'evidence region must identify one attached element before click');
  assert.equal(await region.isVisible(),false,'evidence region must be hidden before click');
  await button.click();
  await region.waitFor({state:'visible',timeout:5000});
  await region.getByText(config.click.expectedText,{exact:true}).waitFor({state:'visible',timeout:5000});
  await page.screenshot({path:resolve(output,config.evidenceStill)});
  await page.waitForTimeout(config.click.settleMs);
  assert.deepEqual(pageErrors,[]);assert.deepEqual(requests,[]);
 }finally{await context.close()}
 const tempVideo=await video.path();
 await copyFile(tempVideo,resolve(output,config.videoName),fsConstants.COPYFILE_EXCL);
 const ff=spawnSync('ffprobe',['-v','error','-show_entries','stream=codec_name,width,height:format=duration','-of','json',resolve(output,config.videoName)],{encoding:'utf8'});
 assert.equal(ff.status,0,'install ffprobe (FFmpeg) to verify the capture');
 const probe=JSON.parse(ff.stdout);const stream=probe.streams[0];
 assert.equal(stream.width,config.viewport.width);assert.equal(stream.height,config.viewport.height);
 assert.ok(Number(probe.format.duration)>=3&&Number(probe.format.duration)<=65,'capture duration unexpectedly short or long');
 const receipt={type:'actual Playwright recording of a synthetic local HTML fixture; not archival footage',browser:b.version(),viewport:config.viewport,opened:config.fixture,captured:[config.openingStill,config.evidenceStill,config.videoName],verified:{scrolled:true,clicked:true,evidenceRegion:config.click.evidenceRegion,hiddenBeforeClick:true,visibleAfterClick:true,visibleText:config.click.expectedText,externalRequestCount:requests.length,pageErrors,probe}};
 await writeFile(resolve(output,'capture-receipt.json'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
 console.log(JSON.stringify(receipt,null,2));
}finally{await b.close()}
