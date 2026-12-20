import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';

const require = createRequire(new URL('../../tools/device-qa-kit/browser/package.json', import.meta.url));
const {chromium} = require('playwright');
const directory = process.argv[2];
mkdirSync(directory);
const browser = await chromium.launch({headless:true});
try {
  for (const width of [1280, 375]) {
    const mobile = width === 375;
    const page = await browser.newPage({viewport:{width,height:812},hasTouch:mobile,offline:true});
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if(m.type()==='error')errors.push(m.text()); });
    page.setDefaultTimeout(5000);
    await page.goto(new URL('./index.html',import.meta.url).href);
    const button = name => page.getByRole('button',{name,exact:true});
    const act = name => mobile ? button(name).tap() : button(name).press('Enter');
    async function state(a,b) {
      assert.deepEqual(await page.locator('output').allTextContents(), [a+' / 3',b+' / 2']);
      assert.equal(await page.locator('b').innerText(),(a+b)+' of 5 spots filled');
    }
    assert.ok(await page.getByRole('heading',{name:'Saturday crew'}).isVisible());
    await state(0,0);
    assert.ok(await button('Remove Planting').isDisabled());
    for (const [name,n] of [['Planting',3],['Watering',2]]) {
      for(let i=0;i<n;i++)await act('Add '+name);
      assert.ok(await button('Add '+name).isDisabled());
    }
    await state(3,2);
    await act('Remove Planting');
    await state(2,2);
    assert.ok(await button('Add Planting').isEnabled());
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
    const image = await page.screenshot({path:join(directory,width+'.png'),fullPage:true});
    await act('Reset all');
    await state(0,0);
    assert.deepEqual(errors,[]);
    console.log(JSON.stringify({action:'browser_pass',chromium:browser.version(),width,
      input:mobile?'touch':'Enter',screenshot:createHash('sha256').update(image).digest('hex')}));
    await page.close();
  }
} finally {
  await browser.close();
}
