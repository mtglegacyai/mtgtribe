// On every Parity page, at phone sizes: while scrolling the whole page, does a visible Up or Down button ever lie on a gold Join button?
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765';
const PAGES = (process.env.PAGES || '/parity/,/parity/videos/,/parity/videos/founder-ceo-jd-osorio/,/parity/videos/what-is-a-prediction-market/,/parity/thandi/').split(',');
(async () => {
  const b = await chromium.launch(); let fails = 0;
  for (const p of PAGES) await Promise.all([[360, 700], [390, 844], [412, 915]].map(async ([w, h]) => {   // the sizes side by side
    const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: true });
    const pg = await c.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
    await pg.goto(BASE + p, { waitUntil: 'load' }); await pg.waitForTimeout(900);
    const r = await pg.evaluate(async () => {
      const lies = () => { const uds = [...document.querySelectorAll('.mtg-ud')].filter(x => { const s = getComputedStyle(x), r = x.getBoundingClientRect(); return s.visibility !== 'hidden' && +s.opacity > .05 && r.width > 6; });
        return [...document.querySelectorAll('.cta:not(.dgo), #top .act')].some(g => { const a = g.getBoundingClientRect(); if (!a.width) return false; return uds.some(x => { const r = x.getBoundingClientRect(); return r.left < a.right && r.right > a.left && r.top < a.bottom && r.bottom > a.top; }); }); };
      let bad = 0, seen = 0, shown = 0; const H = document.documentElement.scrollHeight;
      document.documentElement.style.scrollBehavior = 'auto';
      for (let y = 0; y <= H; y += 90) { scrollTo(0, y); await new Promise(r => setTimeout(r, 380)); seen++; if (lies()) bad++;
        if ([...document.querySelectorAll('.mtg-ud')].some(x => +getComputedStyle(x).opacity > .5 && x.getBoundingClientRect().width > 30)) shown++; }
      return { bad, seen, shown };
    });
    const ok = !r.bad && !errs.length && r.shown > r.seen * .3;
    if (!ok) fails++;
    console.log(`${p} ${w}x${h}: ${r.seen} scroll stops, a button on a gold Join button at ${r.bad}, Up or Down showing at ${r.shown}, errors ${errs.length} ${ok ? 'OK' : 'FAIL'}`);
    await c.close();
  }));
  await b.close(); process.exit(fails ? 1 : 0);
})();
