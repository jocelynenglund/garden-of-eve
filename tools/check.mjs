// Checks page/index.html before a republish: JS errors, broken images,
// overlapping labels on the wheel, and sideways overflow, at desktop
// (light and dark) and phone sizes. Uses the installed Google Chrome.
// Usage: npm run check            (exits 1 on any problem)
//        npm run check -- --shots (also saves screenshots to tools/shots/)
import { chromium } from 'playwright-core';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { mkdirSync } from 'node:fs';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const page = pathToFileURL(path.join(here, '..', 'page', 'index.html')).href;
const shots = process.argv.includes('--shots');
const views = [
  { name: 'desktop', width: 1400, height: 1000, colorScheme: 'light' },
  { name: 'dark', width: 1400, height: 1000, colorScheme: 'dark' },
  { name: 'phone', width: 390, height: 844, colorScheme: 'light', isMobile: true, hasTouch: true },
];

// Runs in the page: what's wrong with what it drew.
function inspect() {
  const out = [];
  const shown = el => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity !== 0 && r.width > 0 && r.height > 0;
  };
  const hit = (a, b, pad = 1) =>
    a.left + pad < b.right && b.left + pad < a.right && a.top + pad < b.bottom && b.top + pad < a.bottom;
  const name = el => (el.closest('[aria-label]')?.getAttribute('aria-label') || el.textContent || '').trim().slice(0, 50);

  // Wheel labels against each other and against other plants' discs.
  const labels = [...document.querySelectorAll('.wheel text.lb')].filter(shown);
  const discs = [...document.querySelectorAll('.wheel .pi, .wheel .wpk .pg')].filter(shown);
  for (let i = 0; i < labels.length; i++) {
    const a = labels[i].getBoundingClientRect();
    for (let j = i + 1; j < labels.length; j++)
      if (hit(a, labels[j].getBoundingClientRect())) out.push(`labels overlap: "${name(labels[i])}" / "${name(labels[j])}"`);
    const own = labels[i].closest('.p, .wpk');
    for (const d of discs)
      if (d.closest('.p, .wpk') !== own && hit(a, d.getBoundingClientRect(), 3))
        out.push(`label covers a plant: "${name(labels[i])}" over "${name(d)}"`);
  }

  // Images that didn't load (HTML and SVG).
  for (const img of document.querySelectorAll('img'))
    if (img.complete && img.naturalWidth === 0 && img.getAttribute('src')) out.push(`broken image: ${name(img) || img.src.slice(0, 60)}`);

  // Sideways scroll.
  const sw = document.documentElement.scrollWidth, iw = innerWidth;
  if (sw > iw + 1) out.push(`page scrolls sideways: ${sw}px wide in a ${iw}px window`);
  return { problems: out, labels: labels.length, plants: discs.length };
}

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
