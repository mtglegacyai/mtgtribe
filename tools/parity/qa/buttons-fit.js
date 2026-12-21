const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765';
const PAGE = process.env.PAGE || '/parity/';
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const w of [320, 330, 339, 340, 350, 360, 375, 389, 390, 393, 412, 430, 600, 1440]) {
    const c = await b.newContext({ viewport: { width: w, height: 800 }, reducedMotion: 'reduce' });
    const pg = await c.newPage();
    await pg.goto(BASE + PAGE, { waitUntil: 'load' }); await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => [...document.querySelectorAll('.cta')].map(e => {
      const cs = getComputedStyle(e), inner = e.getBoundingClientRect().width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      let tw = 0; for (const n of e.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const rg = document.createRange(); rg.selectNode(n); tw = rg.getBoundingClientRect().width; }
      const sv = e.querySelector('svg'); const sw = sv ? sv.getBoundingClientRect().width : 0;
      const need = tw + (sv ? parseFloat(cs.columnGap) + sw : 0);
      return { t: e.textContent.replace(/\(opens.*?\)/, '').trim().slice(0, 24), spare: Math.round(inner - need), h: Math.round(e.getBoundingClientRect().height), w: Math.round(e.getBoundingClientRect().width) };
    }));
    r.forEach(x => { if (x.spare < 8) bad++; });
    console.log(w, r.map(x => `${x.t} ${x.w}x${x.h} spare ${x.spare}`).join(' | '));
    await c.close();
  }
  console.log(bad ? 'TIGHT OR OVER: ' + bad : 'all fit with 8px or more to spare');
  await b.close();
})();
