// Graphics tool (run from fv/, server on :8796):
//   node v2/g/r.js <scene> test t1,t2,...        screenshots v2/g/test/<scene>_<t>.jpg
//   node v2/g/r.js <scene> check [step]          CHECK every step seconds (default 0.1) from t0 to t1; prints problems
//   node v2/g/r.js <scene> sheet [n]             a contact sheet of n moments (default 12) to v2/g/test/<scene>_sheet.jpg (for a quick look)
//   node v2/g/r.js <scene> frames <outdir> [w0 nw]   every frame at 30 fps from t0-0.3 to t1+0.3
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [id, mode] = process.argv.slice(2, 4);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 940, height: 1175 }, deviceScaleFactor: 1 });
  const errs = []; p.on('pageerror', e => { errs.push(e.message); console.error('PAGEERR', e.message); });
  await p.goto(`http://127.0.0.1:8796/v2/g/stage.html?s=${id}`); await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  const G = await p.evaluate(id => window.TL.gr.find(g => g.id === id), id);
  fs.mkdirSync('v2/g/test', { recursive: true });
  if (mode === 'test') { const ts = process.argv[4].split(',').map(Number);
    for (const t of ts) { await p.evaluate(t => window.R(t), t); await p.screenshot({ path: `v2/g/test/${id}_${t.toFixed(2)}.jpg`, type: 'jpeg', quality: 88 }); console.log(`v2/g/test/${id}_${t.toFixed(2)}.jpg`); } }
  else if (mode === 'check') { const step = +(process.argv[4] || 0.1); const tally = {};
    for (let t = G.t0; t <= G.t1 + 1e-6; t += step) { const r = await p.evaluate(t => window.CHECK(t), t); r.forEach(x => { const k = x.replace(/\s*[\[(][^\])]*[\])]/g, ''); (tally[k] = tally[k] || { ex: x, ts: [] }).ts.push(+t.toFixed(2)); }); }
    const keys = Object.keys(tally); if (!keys.length) console.log(`CHECK OK ${id}: no problems from ${G.t0} to ${G.t1}`);
    keys.forEach(k => { const v = tally[k]; console.log(`${v.ex}   at ${v.ts.length} moments, first ${v.ts[0]} last ${v.ts[v.ts.length - 1]}`); }); }
  else if (mode === 'sheet') { const n = +(process.argv[4] || 12); const shots = [];
    for (let i = 0; i < n; i++) { const t = G.t0 + 0.15 + (G.t1 - G.t0 - 0.2) * i / (n - 1); await p.evaluate(t => window.R(t), t); shots.push({ t, b: (await p.screenshot({ type: 'jpeg', quality: 80 })).toString('base64') }); }
    const cols = Math.min(6, n), rows = Math.ceil(n / cols), tw = 313, th = 391;
    const q = await b.newPage({ viewport: { width: cols * tw, height: rows * (th + 26) } });
    await q.setContent(`<body style="margin:0;background:#000;display:grid;grid-template-columns:repeat(${cols},${tw}px)">${shots.map(s => `<div style="position:relative"><img src="data:image/jpeg;base64,${s.b}" style="width:${tw}px;height:${th}px;display:block"><div style="color:#ff0;font:16px monospace;height:26px">${s.t.toFixed(2)}</div></div>`).join('')}</body>`);
    await q.screenshot({ path: `v2/g/test/${id}_sheet.jpg`, type: 'jpeg', quality: 85 }); console.log(`v2/g/test/${id}_sheet.jpg`); }
  else if (mode === 'frames') { const out = process.argv[4], w0 = +(process.argv[5] || 0), nw = +(process.argv[6] || 1); fs.mkdirSync(out, { recursive: true });
    const A = G.t0 - 0.3, n = Math.round((G.t1 + 0.3 - A) * 30); for (let f = w0; f < n; f += nw) { await p.evaluate(t => window.R(t), A + f / 30); await p.screenshot({ path: path.join(out, `f${String(f).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 93 }); }
    console.log('done', id, n); }
  if (errs.length) console.log('PAGE ERRORS:', errs.length);
  await b.close();
})();
