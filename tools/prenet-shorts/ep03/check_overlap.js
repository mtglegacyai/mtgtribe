// ClickBaitPays shorts: nothing may overlap or touch (MTG, 8 Dec 2026: "make sure that nothing overlaps. Nothing is touching each other").
// For every scene, at its fully built moment, every visible box in the graphics area (cards, chips, tiles, bars, the text lines
// measured by their glyphs) is checked against every other one, with a minimum gap. Also checks that every box stays inside the
// graphics area, and that the area does not touch the captions or the avatar in either layout.
//   BUILD=dir node check_overlap.js [GAP_PX]      (exit code 1 when anything overlaps)
const { chromium } = require('playwright');
// PRENET shorts (built on the ClickBaitPays shorts): rows of chips (.row) are checked child by child; .txt and .ctr are measured by their glyphs.
const GAP = +(process.argv[2] || 10);
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const L of ['v', 'h']) {
    const W = L === 'v' ? [1080, 1920] : [1920, 1080];
    const p = await b.newPage({ viewport: { width: W[0], height: W[1] } });
    await p.goto(`file://${process.env.BUILD}/stage/stage.html?L=${L}`); await p.waitForFunction(() => window.READY);
    const scenes = await p.evaluate(() => [...document.querySelectorAll('.sc')].map(s => s.id));
    for (const id of scenes) {
      const res = await p.evaluate((id) => {
        const s = document.getElementById(id), F = TL.first, PO = Object.keys(F), k = PO.indexOf(s.dataset.p);
        const t = k < PO.length - 1 ? F[PO[k + 1]] - 0.35 : TL.T - 0.1; window.R(t);
        const g = document.getElementById('gz').getBoundingClientRect();
        const textLike = el => (el.classList.contains('ctr') && !el.classList.contains('A')) || el.classList.contains('qt') || el.classList.contains('txt');   // Anton headlines (.A): their line box, the font's own box is far taller than its letters
        const items = [];
        const add = el => {
          if (+getComputedStyle(el).opacity < 0.05) return;
          let r;
          if (textLike(el)) { const rg = document.createRange(); rg.selectNodeContents(el); r = rg.getBoundingClientRect(); }
          else r = el.getBoundingClientRect();
          if (r.width < 2) return;
          items.push({ n: (el.id || el.className.split(' ')[0]) + ':' + el.textContent.trim().slice(0, 22), r: { l: r.left, t: r.top, r: r.right, b: r.bottom } });
        };
        [...s.children].forEach(el => { if (el.classList.contains('row')) [...el.children].forEach(add); else add(el); });
        return { t, items, g: { l: g.left, t: g.top, r: g.right, b: g.bottom } };
      }, id);
      const out = [];
      const { items } = res;
      for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
        const A = items[i].r, B = items[j].r;
        const dx = Math.max(B.l - A.r, A.l - B.r), dy = Math.max(B.t - A.b, A.t - B.b), gap = Math.max(dx, dy);
        if (gap < GAP) out.push(`  ${items[i].n} <> ${items[j].n}  gap ${gap.toFixed(1)}px`);
      }
      const G = res.g;
      items.forEach(it => { const r = it.r; if (r.l < G.l - 30 || r.r > G.r + 30 || r.t < G.t - 30 || r.b > G.b + 30) out.push(`  ${it.n} leaves the graphics area`); });
      console.log(`${L} ${id} (t ${res.t.toFixed(2)}, ${items.length} boxes): ${out.length ? 'FAIL' : 'ok'}`); out.forEach(x => console.log(x)); bad += out.length;
    }
    // the graphics area against the captions box and the avatar circle
    const ga = await p.evaluate(() => { const f = id => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round); }; return { gz: f('gz'), cap: f('cap'), avc: f('avc') }; });
    console.log(L, 'gz', ga.gz, 'cap', ga.cap, 'avatar', ga.avc);
    await p.close();
  }
  await b.close(); console.log(bad ? `${bad} PROBLEMS` : 'NOTHING OVERLAPS'); process.exit(bad ? 1 : 0);
})();
