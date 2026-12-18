import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {mkdir,readFile,writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {randomUUID} from 'node:crypto';
import {chromium,firefox,webkit} from 'playwright';
const engines={chromium,firefox,webkit};
const required=new Set((process.env.REQUIRED_ENGINES??'chromium,firefox,webkit').split(',').filter(Boolean));
for(const key of required) assert.ok(key in engines,`Unknown required engine: ${key}`);
const output=resolve(process.env.QA_OUT??'artifacts');
await mkdir(output,{recursive:true});
const fixture=await readFile(new URL('./fixture.html',import.meta.url));
const server=createServer(async(req,res)=>{
  if(req.url==='/'&&req.method==='GET'){res.writeHead(200,{'content-type':'text/html; charset=utf-8'}).end(fixture);return}
  if(req.url==='/echo'&&req.method==='POST'){
    let value='';
    for await(const chunk of req){value+=chunk;if(value.length>512){res.writeHead(413).end();return}}
    res.writeHead(200,{'content-type':'application/json'}).end(JSON.stringify({value:process.env.QA_NEGATIVE_ECHO==='1'?'broken-fixture-response':value}));return
  }
  res.writeHead(404).end();
});
await new Promise((ok,no)=>{server.once('error',no);server.listen(0,'127.0.0.1',ok)});
const origin=`http://127.0.0.1:${server.address().port}`;
const runs=[];
try{
 for(const [name,type] of Object.entries(engines)){
  const run={engine:name,required:required.has(name),checks:[]};runs.push(run);
  let browser;
  try{
   browser=await type.launch({headless:true,timeout:20000,...(name==='chromium'&&process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
   run.version=browser.version();
  }catch(e){run.status='unavailable';run.error=e.message;continue}
  try{
   for(const [label,width,height] of [['desktop',1200,750],['mobile-viewport',390,844]]){
    const context=await browser.newContext({viewport:{width,height}});
    try{
     await context.route('**/*',route=>route.request().url().startsWith(origin+'/')?route.continue():route.abort());
     const page=await context.newPage();page.setDefaultTimeout(7000);
     const errors=[];page.on('pageerror',err=>errors.push(err.message));
     assert.equal((await page.goto(origin)).status(),200);
     assert.equal(await page.title(),'Device QA Fixture');
     assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,'horizontal overflow');
     assert.equal(await page.locator('.grid').evaluate(el=>getComputedStyle(el).gridTemplateColumns.split(' ').length),label==='desktop'?2:1);
     await page.keyboard.press('Tab');
     assert.equal(await page.evaluate(()=>document.activeElement.id),'name');
     const nonce=`test-${randomUUID().slice(0,8)}`;await page.keyboard.type(nonce);
     await page.keyboard.press('Tab');
     const response=page.waitForResponse(r=>r.url()===origin+'/echo'&&r.status()===200);
     await page.keyboard.press('Enter');await response;
     await page.getByText('Saved: '+nonce,{exact:true}).waitFor();
     await page.reload();
     assert.equal(await page.evaluate(()=>localStorage.getItem('qa-last-run')),nonce);
     assert.deepEqual(errors,[]);
     const screenshot=`${name}-${label}.png`;await page.screenshot({path:resolve(output,screenshot)});
     run.checks.push({view:label,viewport:{width,height},screenshot,checks:['document','no-overflow','responsive-grid','keyboard-submit','echo','storage-reload','no-page-errors']});
    }finally{await context.close()}
   }
   run.status='pass';
  }catch(e){run.status='failed';run.error=e.message}
  finally{await browser.close()}
 }
}finally{server.closeAllConnections();await new Promise(ok=>server.close(ok))}
const report={schema:1,platform:process.platform,arch:process.arch,localFixture:true,runs};
await writeFile(resolve(output,'browser-report.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
if(runs.some(r=>r.status==='failed'||r.required&&r.status!=='pass')) process.exitCode=1;
