/* The app shows the website's own sections: every element of them must look the same in both (type, colour, layout kind), so a style name used twice
   can never spoil one of them unseen. Local server first. node tools/parity/qa/app-same.js [base] */
const { chromium } = require('playwright'); const base = process.argv[2] || 'http://localhost:8765';
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce' }), s = await c.newPage(), a = await c.newPage();
  await Promise.all([s.goto(base + '/parity/'), a.goto(base + '/parity/app/')]);
  const read = (p, q) => p.evaluate(q => { const m = document.querySelector(q), scr = m.closest('.scr'); if (scr) { document.querySelectorAll('.scr').forEach(x => x.classList.toggle('on', x === scr)); }
    return [...m.querySelectorAll('*')].filter(e => !e.closest('svg,.hd,.gx,#gx-p,#gx-g')).map(e => { const t = getComputedStyle(e), f = [e.tagName + '.' + e.className, t.display, t.position, t.fontSize, t.fontWeight, t.color, t.textAlign, t.borderRadius, t.backgroundImage.slice(0, 60), t.marginLeft === 'auto' ? '' : t.paddingTop]; return f; }); }, q);
  let bad = 0, n = 0;
  for (const q of ['#how .new, #how', '#diff', '#now', '#terms', '#timing', '#plan', '#faq']) {
    const id = q.split(', ').pop(), [x, y] = await Promise.all([read(s, id), read(a, id)]), key = l => { const m = {}; l.forEach(f => { (m[f[0]] = m[f[0]] || new Set()).add(f.slice(1).join(' | ')); }); return m; }, X = key(x), Y = key(y);
    for (const k in Y) { n++; if (!X[k]) continue; for (const v of Y[k]) if (!X[k].has(v)) { bad++; console.log(id, k, '\n   site', [...X[k]].slice(0, 2).join('\n        '), '\n   app ', v); break; } }
  }
  console.log(n + ' kinds of element compared, ' + bad + ' different'); await b.close();
})();
