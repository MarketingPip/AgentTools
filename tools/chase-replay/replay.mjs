import {createRequire} from 'node:module';
import {mkdirSync} from 'node:fs';
const req=createRequire(process.env.AGENTTOOLS_BROWSER_PACKAGE || new URL('../device-qa-kit/browser/package.json',import.meta.url));
let chromium;
try{({chromium}=req('playwright'));}catch(e){if(e.code!=='MODULE_NOT_FOUND')throw e;({chromium}=req('playwright-core'));}
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {writeFileSync} from 'node:fs';
import {once} from 'node:events';
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';
const [input,out,...extra]=process.argv.slice(2);
if(!input||!out||extra.some(x=>x!=='--mp4'))throw new Error('Usage: node replay.mjs INPUT.html NEW_OUTPUT_DIR [--mp4]');
const output=resolve(out);mkdirSync(output);
const b=await chromium.launch({executablePath:process.env.AGENTTOOLS_CHROMIUM || undefined,args:['--disable-background-networking']});
try{
const page=await b.newPage();const network=[],errors=[];page.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});page.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
await page.route(/^https?:/,route=>route.abort());
await page.goto(pathToFileURL(resolve(input)).href);
await page.waitForFunction(()=>typeof window.chase?.drawFrame==="function",{},{timeout:6000});
const trace=await page.evaluate(()=>Array.from({length:chase.totalFrames},(_,i)=>chase.drawFrame(i)));
let maxSlip=0,minSupport=4,stretch=Object.create(null);
const drawFrame=async(i,noFade=false)=>Buffer.from(await page.evaluate(({i,noFade})=>{
 chase.drawFrame(i,{noFade});const canvas=document.querySelector('canvas'),d=document.createElement('canvas');d.width=836;d.height=470;
 const x=d.getContext('2d');x.drawImage(canvas,0,0,836,470);return d.toDataURL('image/png').split(',')[1];},{i,noFade}),'base64');
for(let i=0;i<trace.length;i++){
 const row=trace[i];minSupport=Math.min(minSupport,row.paws.filter(x=>x.planted).length);
 for(const [j,p] of row.paws.entries()){
  let v=stretch[p.key]??1;v=Math.max(v,Math.hypot(p.world[0]-p.knee[0],p.world[1]-p.knee[1])/p.nominal[1]);stretch[p.key]=v;
  if(i&&p.planted){const a=trace[i-1].paws[j];if(a.planted&&a.index===p.index)maxSlip=Math.max(maxSlip,Math.hypot(p.world[0]-a.world[0],p.world[1]-a.world[1]));}
 }
}
assert.equal(trace.length,173);
assert.ok(maxSlip<.02);assert.ok(minSupport>=2);assert.deepEqual(network,[]);assert.deepEqual(errors,[]);
const samples=[9,27,47,62,76,88,97,108,126,146];
for(const i of samples)writeFileSync(resolve(output,'sample-'+i+'.png'),await drawFrame(i,true));
if(extra.includes('--mp4')){
 const ff=spawn('ffmpeg',['-v','error','-framerate','25','-f','image2pipe','-c:v','png','-i','pipe:0','-vf','format=yuv420p','-threads','3','-c:v','libx264','-preset','fast','-crf','15','-movflags','+faststart','-n',resolve(output,'replay.mp4')],{stdio:['pipe','inherit','inherit']});
 const exit=once(ff,'exit');
 for(let i=0;i<trace.length;i++){if(!ff.stdin.write(await drawFrame(i)))await once(ff.stdin,'drain');}
 ff.stdin.end();assert.equal((await exit)[0],0);
}
const summary={minSupport,maxSlip,maxLowerLegScale:stretch,frames:trace.length,fps:25,samples,externalRequests:network,pageErrors:errors};
writeFileSync(resolve(output,'qa-metrics.json'),JSON.stringify(summary,null,2)+'\n');
console.log(summary);
}finally{await b.close();}
