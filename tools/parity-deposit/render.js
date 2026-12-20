// Renders the stage frame by frame (copied from tools/parity-proof): node render.js STAGE_DIR OUT_DIR [WORKERS=6] [T0] [T1] [STEP]
// STAGE_DIR holds stage.html, icons.js, icons-extra.js, data.js, twofa.js and scr/ (Parity's masked screens, screens.py).
// FRAMES=a:b renders only frames a to b-1 (a long render in parts), SKIP=1 keeps frames already there; PUPPETEER and CHROME use puppeteer-core and a Chrome elsewhere.
// Writes OUT_DIR/fNNNNN.jpg at 30 fps (or only the times T0..T1 every STEP seconds, for checks) and OUT_DIR/sfx.json.
const fs = require('fs'); const path = require('path');
// playwright by default; PUPPETEER=<path to puppeteer-core> uses puppeteer instead (HeyGen's sandbox has it, with its own Chrome)
const PP = process.env.PUPPETEER ? require(process.env.PUPPETEER) : null, { chromium } = PP ? {} : require(process.env.PW || 'playwright');
const [, , DIR, OUT, W0, T0, T1, STEP] = process.argv;
const WORKERS = +(W0 || 6), FPS = 30;
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const o = process.env.HTTPS_PROXY && !PP ? { proxy: { server: process.env.HTTPS_PROXY } } : {}; if (process.env.CHROME) o.executablePath = process.env.CHROME;
  const b = PP ? await PP.launch({ ...o, headless: true, args: ['--no-sandbox', '--allow-file-access-from-files'] }) : await chromium.launch(o);
  const open = async () => {
    const p = PP ? await b.newPage() : await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    if (PP) { await p.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 }); p.waitForTimeout = ms => new Promise(r => setTimeout(r, ms)); }
    p.on('pageerror', e => console.error('pageerror', e.message));
    await p.goto('file://' + path.resolve(DIR, 'stage.html'));
    await p.evaluate(() => window.READY); await p.waitForTimeout(400);
    return p;
  };
  const p0 = await open();
  const total = await p0.evaluate(() => window.TL.total);
  fs.writeFileSync(path.join(OUT, 'sfx.json'), JSON.stringify(await p0.evaluate(() => window.SFX)));
  let times;
  if (T0 && T0.includes(',')) times = T0.split(',').map(Number);
  else if (T0 != null && STEP) { times = []; for (let t = +T0; t <= +T1 + 1e-9; t += +STEP) times.push(+t.toFixed(3)); }
  else { times = []; const n = Math.round(total * FPS); const [fa, fb] = (process.env.FRAMES || `0:${n}`).split(':').map(Number);
    for (let f = fa; f < Math.min(fb, n); f++) times.push(f / FPS); }
  const pages = [p0]; for (let i = 1; i < WORKERS; i++) pages.push(await open());
  let next = 0, done = 0;
  await Promise.all(pages.map(async p => {
    while (next < times.length) {
      const k = next++, t = times[k];
      const name = (STEP || (T0 && T0.includes(','))) ? `t${t.toFixed(2).padStart(7, '0')}.jpg` : `f${String(Math.round(t * FPS)).padStart(5, '0')}.jpg`;
      if (process.env.SKIP && fs.existsSync(path.join(OUT, name)) && fs.statSync(path.join(OUT, name)).size > 20000) continue;   // resume a cut-off part
      await p.evaluate(t => window.R(t), t);
      await p.screenshot({ path: path.join(OUT, name), type: 'jpeg', quality: 92 });
      if (++done % 300 === 0) console.log('rendered', done, '/', times.length);
    }
  }));
  console.log('done', times.length, 'frames, total', total); await b.close();
})();
