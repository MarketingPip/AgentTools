import { readFile } from 'node:fs/promises';
import { chromium } from '../../tools/device-qa-kit/browser/node_modules/playwright/index.mjs';
const [input, pdf] = process.argv.slice(2);
const browser = await chromium.launch({headless:true});
try {
  const context = await browser.newContext({ serviceWorkers:'block' });
  await context.route('**/*', route => route.abort());
  const page = await context.newPage();
  await page.setContent(await readFile(input, 'utf8'), {waitUntil:'load'});
  await page.addStyleTag({content:'@page { size: A4; margin: 24mm; } body { margin:0; max-width:none; }'});
  await page.pdf({path:pdf,format:'A4',preferCSSPageSize:true,printBackground:true});
} finally {
  await browser.close();
}
