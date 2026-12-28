// Finds an arrangement of the wheel where no label touches anything, and writes
// its START number into page/wheel.html. Run it after planting something, when
// `npm run check` says that labels overlap. Build the page first, and again after.
// Usage: npm run layout
import { chromium } from 'playwright-core';
import { fileURLToPath } from 'node:url';
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { inspect } from './inspect.mjs';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'page');
const html = readFileSync(path.join(root, 'index.html'), 'utf8');
const START = /const START=\d+;/;
if (!START.test(html)) throw new Error('No START in page/index.html: build the page first (python3 -I page/build.py).');

const browser = await chromium.launch({ channel: 'chrome', headless: true });
let next = 0, found = -1;
try {
  await Promise.all([...Array(4)].map(async () => {
    const ctx = await browser.newContext({ viewport: { width: 1400, height: 1000 }, reducedMotion: 'reduce' });
    const tab = await ctx.newPage();
    let body = '';
    await tab.route('http://garden.test/', r => r.fulfill({ contentType: 'text/html', body }));
    while (found < 0 && next < 1000) {
      const n = next++;
      body = html.replace(START, `const START=${n};`);
      await tab.goto('http://garden.test/', { waitUntil: 'load' });
      await tab.evaluate(() => document.fonts.ready);
      const { problems, plants } = await tab.evaluate(inspect);
      if (plants && !problems.length && (found < 0 || n < found)) found = n;
    }
  }));
} finally { await browser.close(); }

if (found < 0) { console.log('No clean arrangement in 1000 tries: the wheel needs more room.'); process.exit(1); }
const file = path.join(root, 'wheel.html');
writeFileSync(file, readFileSync(file, 'utf8').replace(START, `const START=${found};`));
console.log(`START=${found} is clean. Now build the page and run the check.`);
