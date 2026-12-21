// Renders the stage (stage.html + game.js) frame by frame: FMT=916|45|23|11|169 node render.js STAGE_DIR OUT_DIR [WORKERS=6] [T0] [T1] [STEP]
// STAGE_DIR holds stage.html, data.js (from prep.py) and game.js.
// Writes OUT_DIR/fNNNNN.jpg at 30 fps (or only the times T0..T1 every STEP seconds, for checks) and OUT_DIR/sfx.json.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [, , DIR, OUT, W0, T0, T1, STEP] = process.argv;
const WORKERS = +(W0 || 6), FPS = 30, FMT = process.env.FMT || '916';
const SIZE = { 916: [1080, 1920], 45: [1080, 1350], 23: [1000, 1500], 11: [1080, 1080], 169: [1920, 1080] }[FMT];
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch(process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {});
  const open = async () => {
    const p = await b.newPage({ viewport: { width: SIZE[0], height: SIZE[1] }, deviceScaleFactor: 1 });
    p.on('pageerror', e => { console.error('pageerror', e.message); process.exit(1); });   // a broken stage never becomes a video
    await p.goto('file://' + path.resolve(DIR, 'stage.html') + '?f=' + FMT + (process.env.VARIANT ? '&v=' + process.env.VARIANT : ''));   // VARIANT=mtg: MTG's own cut
    await p.evaluate(() => window.READY); await p.waitForTimeout(400);
    return p;
  };
  const p0 = await open();
  const total = await p0.evaluate(() => window.TL.total);
  fs.writeFileSync(path.join(OUT, 'sfx.json'), JSON.stringify(await p0.evaluate(() => window.SFX)));
  let times;
  if (T0 && T0.includes(',')) times = T0.split(',').map(Number);
  else if (T0 != null && STEP) { times = []; for (let t = +T0; t <= +T1 + 1e-9; t += +STEP) times.push(+t.toFixed(3)); }
  else { times = []; const n = Math.round(total * FPS); for (let f = 0; f < n; f++) times.push(f / FPS); }
  const pages = [p0]; for (let i = 1; i < WORKERS; i++) pages.push(await open());
  let next = 0, done = 0;
  await Promise.all(pages.map(async p => {
    while (next < times.length) {
      const k = next++, t = times[k];
      await p.evaluate(t => window.R(t), t);
      const name = (STEP || (T0 && T0.includes(','))) ? `t${t.toFixed(2).padStart(7, '0')}.jpg` : `f${String(k).padStart(5, '0')}.jpg`;
      await p.screenshot({ path: path.join(OUT, name), type: 'jpeg', quality: 92 });
      if (++done % 300 === 0) console.log('rendered', done, '/', times.length);
    }
  }));
  console.log('done', times.length, 'frames, total', total); await b.close();
})();
