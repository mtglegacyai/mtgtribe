// node rcut.js <scene> test t1,t2,..  |  node rcut.js <scene> frames <outdir> [w0 nw]   (frames of the scene at 30 fps, worker w0 of nw)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [id, mode] = process.argv.slice(2, 4);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 832, height: 1480 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto(`http://127.0.0.1:8796/cut/cut.html?s=${id}`); await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  const G = await p.evaluate(id => window.TL.gr.find(g => g.id === id), id);
  if (mode === 'test') { const ts = process.argv[4].split(',').map(Number); fs.mkdirSync('cut/test', { recursive: true });
    for (const t of ts) { await p.evaluate(t => window.R(t), t); await p.screenshot({ path: `cut/test/${id}_${t.toFixed(2)}.jpg`, type: 'jpeg', quality: 88 }); } }
  else { const out = process.argv[4], w0 = +(process.argv[5] || 0), nw = +(process.argv[6] || 1); fs.mkdirSync(out, { recursive: true });
    const n = Math.round((G.t1 - G.t0) * 30); for (let f = w0; f < n; f += nw) { await p.evaluate(t => window.R(t), G.t0 + f / 30); await p.screenshot({ path: path.join(out, `f${String(f).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 93 }); }
    console.log('done', id, n); }
  await b.close();
})();
