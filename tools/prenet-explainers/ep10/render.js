// PRENET explainer renderer. node render.js L test t1,t2,... OUT | node render.js L range FROM TO OUT   (L = v for 9:16, h for 16:9)
// The stage opens straight from the build folder (BUILD env): file://BUILD/stage/stage.html, no local server needed.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const L = process.argv[2], mode = process.argv[3];
const URL = `file://${process.env.BUILD}/stage/stage.html?L=${L}`;
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: L === 'v' ? { width: 1080, height: 1920 } : (L === 'f' ? { width: 1080, height: 1350 } : { width: 1920, height: 1080 }), deviceScaleFactor: 1 });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto(URL, { waitUntil: 'load' });
  await p.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  const ok = await p.evaluate(() => ['400 40px Anton', '800 40px Man', '900 40px Mont', '40px "Noto Color Emoji"'].map(f => document.fonts.check(f)));
  if (ok.includes(false)) { console.error('FONTS MISSING', ok); process.exit(2); }
  const fps = await p.evaluate(() => window.TL.fps), T = await p.evaluate(() => window.TL.T);
  // wait for each avatar frame to decode before the shot
  const shot = async (t, file, q) => {
    await p.evaluate(t => window.R(t), t);
    await p.evaluate(() => { const i = document.getElementById('av'); return i.complete ? i.decode().catch(() => {}) : new Promise(r => { i.onload = r; i.onerror = r; }); });
    await p.screenshot({ path: file, type: 'jpeg', quality: q });
  };
  if (mode === 'test') {
    const ts = process.argv[4].split(',').map(Number), out = process.argv[5];
    fs.mkdirSync(out, { recursive: true });
    for (const t of ts) await shot(t, path.join(out, `${L}-t${t.toFixed(2)}.jpg`), 88);
  } else {
    const from = +process.argv[4], to = Math.min(+process.argv[5], Math.round(T * fps)), out = process.argv[6];
    fs.mkdirSync(out, { recursive: true });
    for (let f = from; f < to; f++) await shot(f / fps, path.join(out, `f${String(f).padStart(5, '0')}.jpg`), 94);
    console.log('done', L, from, to);
  }
  await b.close();
})();
