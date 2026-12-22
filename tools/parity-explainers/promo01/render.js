// Parity promo 1 renderer (from explainer 6): 1080x1920, or WIDE=1 for the 4:5 cut (1296x1620, scaled to 1080x1350 after). Papi's frames (stage/papi-frames, a link to WORK/pf) are decoded before each shot.
//   node render.js VARIANT test t1,t2,... OUT      a few frames to look at (and window.QA() for each)
//   node render.js VARIANT range FROM TO OUT       frames FROM..TO-1 as OUT/f00000.jpg (run several in parallel)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const [VAR, mode] = process.argv.slice(2);
const URL = 'file://' + path.join(__dirname, 'stage', 'stage.html') + '?v=' + VAR + (process.env.WIDE ? '&wide=1' : '');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: process.env.WIDE ? 1296 : 1080, height: 1920 }, deviceScaleFactor: 1 });
  let err = null; p.on('pageerror', e => { err = e; console.error('PAGEERR', e.message); });
  await p.goto(URL, { waitUntil: 'load' });
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 }).catch(() => {});
  if (err) process.exit(3);
  const ok = await p.evaluate(() => ['400 40px Anton', '800 40px Manrope', '40px "Noto Color Emoji"'].map(f => document.fonts.check(f)));
  if (ok.includes(false)) { console.error('FONTS MISSING', ok); process.exit(2); }
  const fps = await p.evaluate(() => window.TL.fps), T = await p.evaluate(() => window.TL.T);
  const shot = async (t, file, q) => { await p.evaluate(t => window.R(t), t); if (err) process.exit(3);
    await p.evaluate(() => Promise.all(['pcimg', 'psimg', 'bg', 'iA', 'iB', 'iA2', 'iB2'].map(id => { const i = document.getElementById(id);
      return i && i.getAttribute('src') ? i.decode().catch(() => {}) : null; })));   // Papi's frame is drawn before the shot
    await p.screenshot({ path: file, type: 'jpeg', quality: q, ...(process.env.WIDE ? { clip: { x: 0, y: 90, width: 1296, height: 1620 } } : {}) }); };
  if (mode === 'test') {
    const ts = process.argv[4].split(',').map(Number), out = process.argv[5]; fs.mkdirSync(out, { recursive: true });
    for (const t of ts) { await shot(t, path.join(out, `${VAR}-t${t.toFixed(2)}.jpg`), 86); const q = await p.evaluate(() => window.QA()); if (q.length) console.log('QA', t, JSON.stringify(q)); }
  } else {
    const from = +process.argv[4], to = Math.min(+process.argv[5], Math.round(T * fps)), out = process.argv[6]; fs.mkdirSync(out, { recursive: true });
    for (let f = from; f < to; f++) await shot(f / fps, path.join(out, `f${String(f).padStart(5, '0')}.jpg`), 93);
    console.log('done', VAR, from, to);
  }
  await b.close();
})();
