// Runs in the page: what's wrong with what it drew.
export function inspect() {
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
