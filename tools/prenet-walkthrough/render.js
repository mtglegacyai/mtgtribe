// Walkthrough renderer: node render.js test t1,t2,... OUT | node render.js range FROM TO OUT   (BUILD env: the build folder)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const mode = process.argv[2], URL = `file://${process.env.BUILD}/stage/stage.html`;
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto(URL, { waitUntil: 'load' });
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  await p.evaluate(() => document.fonts.ready);
  const ok = await p.evaluate(() => ['400 40px Anton', '800 40px Man', '900 40px Mont'].map(f => document.fonts.check(f)));
  if (ok.includes(false)) { console.error('FONTS MISSING', ok); process.exit(2); }
  const fps = await p.evaluate(() => window.TL.fps), T = await p.evaluate(() => window.TL.T);
  const shot = async (t, file, q) => {
    await p.evaluate(t => window.R(t), t);
    await p.evaluate(() => { const i = document.getElementById('sc'); return i.complete ? i.decode().catch(() => {}) : new Promise(r => { i.onload = r; i.onerror = r; }); });
    await p.screenshot({ path: file, type: 'jpeg', quality: q });
  };
  if (mode === 'test') {
    const ts = process.argv[3].split(',').map(Number), out = process.argv[4]; fs.mkdirSync(out, { recursive: true });
    for (const t of ts) await shot(t, path.join(out, `t${t.toFixed(2)}.jpg`), 85);
  } else {
    const from = +process.argv[3], to = Math.min(+process.argv[4], Math.round(T * fps)), out = process.argv[5]; fs.mkdirSync(out, { recursive: true });
    for (let f = from; f < to; f++) await shot(f / fps, path.join(out, `f${String(f).padStart(5, '0')}.jpg`), 93);
    console.log('done', from, to);
  }
  await b.close();
})();
