// The gold buttons with Android's larger text (every font 1.3 times bigger): do the words still fit on one line inside the button?
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765';
const PAGE = process.env.PAGE || '/parity/';
const SC = +(process.env.SC || 1.3);
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const w of [320, 340, 360, 375, 384, 390, 412, 430, 768, 1440]) {
    const c = await b.newContext({ viewport: { width: w, height: 800 }, reducedMotion: 'reduce' });
    const pg = await c.newPage();
    await pg.goto(BASE + PAGE, { waitUntil: 'load' }); await pg.waitForTimeout(300);
    await pg.evaluate(sc => { const els = [...document.querySelectorAll('body, body *')]; const fs = els.map(e => parseFloat(getComputedStyle(e).fontSize)); els.forEach((e, i) => { if (fs[i]) e.style.setProperty('font-size', (fs[i] * sc) + 'px', 'important'); }); }, SC);
    await pg.waitForTimeout(200);
    const r = await pg.evaluate(() => [...document.querySelectorAll('.cta')].map(e => {
      const cs = getComputedStyle(e), box = e.getBoundingClientRect(), inner = box.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      let tw = 0; for (const n of e.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const rg = document.createRange(); rg.selectNode(n); tw = rg.getBoundingClientRect().width; }
      const sv = e.querySelector('svg'); const sw = sv ? sv.getBoundingClientRect().width : 0;
      let cut = false; for (const n of e.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const rg = document.createRange(); rg.selectNode(n); for (const q of rg.getClientRects()) if (q.left < box.left + parseFloat(cs.paddingLeft) - 1 || q.right > box.right - 1 || q.top < box.top - 1 || q.bottom > box.bottom + 1) cut = true; }
      return { t: e.textContent.replace(/\(opens.*?\)/, '').trim().slice(0, 22), spare: cut ? -1 : 9, cut, w: Math.round(box.width), h: Math.round(box.height) };
    }));
    r.forEach(x => { if (x.spare < 2) bad++; });
    console.log(w, r.map(x => `${x.t} ${x.w}x${x.h}${x.cut ? ' CUT' : ''}`).join(' | '));
    await c.close();
  }
  console.log(bad ? 'WORDS CUT: ' + bad : 'no words cut');
  await b.close();
})();
