import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
const {chromium} = createRequire(new URL('../../tools/device-qa-kit/browser/package.json',import.meta.url))('playwright');
const browser = await chromium.launch();
try {
  for (const width of [375,1280]) {
    const page = await browser.newPage({viewport:{width,height:800},offline:true});
    page.setDefaultTimeout(5000);
    const errors = [];
    page.on('pageerror', err => errors.push(err.message));
    page.on('request', request => {
      if (!request.url().startsWith('file:')) errors.push('Unexpected external request');
    });
    await page.goto(new URL('./after.html',import.meta.url).href);
    const field = page.locator('#address');
    const status = page.getByRole('status');
    await page.getByRole('button').click();
    assert.equal(await status.innerText(),'Please correct the email address.');
    assert.equal(await field.inputValue(),'sam.example.org');
    assert.ok(await field.evaluate(el=>document.activeElement===el));
    await field.fill('sam@example.org');
    await field.press('Enter');
    assert.equal(await status.innerText(),'The format looks right. No booking was made.');
    assert.equal(await field.getAttribute('aria-invalid'),null);
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    assert.deepEqual(errors,[]);
    console.log('Verified local correction at width',width);
    await page.close();
  }
} finally { await browser.close(); }
