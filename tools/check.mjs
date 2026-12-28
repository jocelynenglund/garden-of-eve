// Checks page/index.html before a republish: JS errors, broken images,
// overlapping labels on the wheel, and sideways overflow, at desktop
// (light and dark) and phone sizes. Uses the installed Google Chrome.
// Usage: npm run check            (exits 1 on any problem)
//        npm run check -- --shots (also saves screenshots to tools/shots/)
import { chromium } from 'playwright-core';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { mkdirSync } from 'node:fs';
import path from 'node:path';
import { inspect } from './inspect.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const page = pathToFileURL(path.join(here, '..', 'page', 'index.html')).href;
const shots = process.argv.includes('--shots');
const views = [
  { name: 'desktop', width: 1400, height: 1000, colorScheme: 'light' },
  { name: 'dark', width: 1400, height: 1000, colorScheme: 'dark' },
  { name: 'phone', width: 390, height: 844, colorScheme: 'light', isMobile: true, hasTouch: true },
];

const browser = await chromium.launch({ channel: 'chrome', headless: true });
let failed = 0;
try {
  if (shots) mkdirSync(path.join(here, 'shots'), { recursive: true });
  for (const v of views) {
    const { name, ...opts } = v;
    const ctx = await browser.newContext({ viewport: { width: v.width, height: v.height }, reducedMotion: 'reduce', ...opts });
    const tab = await ctx.newPage();
    const errors = [];
    tab.on('pageerror', e => errors.push(`JS error: ${e.message}`));
    tab.on('console', m => m.type() === 'error' && errors.push(`console error: ${m.text()}`));
    await tab.goto(page, { waitUntil: 'load' });
    await tab.waitForTimeout(800);
    const r = await tab.evaluate(inspect);
    const problems = [...errors, ...r.problems];
    if (!r.plants) problems.push('no plants drawn on the wheel');
    if (shots) await tab.screenshot({ path: path.join(here, 'shots', `${name}.png`), fullPage: true });
    console.log(`${problems.length ? '✗' : '✓'} ${name}: ${r.plants} plants, ${r.labels} labels shown, ${problems.length} problem(s)`);
    for (const p of problems) console.log(`    ${p}`);
    failed += problems.length;
    await ctx.close();
  }
} finally {
  await browser.close();
}
process.exit(failed ? 1 : 0);
