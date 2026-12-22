// node render.js <post> test 0,2,5   -> <post>/out/test-<t>.png
// node render.js <post> all [workers] -> <post>/frames/f00000.jpg ... (then ffmpeg)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [post, mode, arg, wk] = process.argv.slice(2); const BASE = process.env.BASE || 'http://127.0.0.1:8811';
const VW = +(process.env.VW || 1080), VH = +(process.env.VH || 1920), Q = process.env.Q || '', FR = process.env.FR || 'frames';   // p03: Q='?v=45' VH=1350 FR=frames45
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = async () => { const p = await b.newPage({ viewport: { width: VW, height: VH } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(`${BASE}/${post}/stage/index.html${Q}`, { waitUntil: 'networkidle' }); await p.evaluate(() => window.ready); if (errs.length) console.log('ERR', errs); return p; };
  if (mode === 'test') {
    fs.mkdirSync(path.join(post, 'out'), { recursive: true }); const p = await page();
    for (const t of arg.split(',').map(Number)) { await p.evaluate(t => window.seek(t), t); await p.screenshot({ path: path.join(post, 'out', `test${Q ? '45' : ''}-${t}.png`) }); }
  } else {
    const dir = path.join(post, FR); fs.mkdirSync(dir, { recursive: true });
    const p0 = await page(); const T = await p0.evaluate(() => window.T), FPS = await p0.evaluate(() => window.FPS); const N = Math.round(T * FPS); await p0.close();
    const W = +(arg || 4); let next = 0;
    await Promise.all(Array.from({ length: W }, async () => { const p = await page();
      while (next < N) { const i = next++; await p.evaluate(t => window.seek(t), i / FPS); await p.screenshot({ path: path.join(dir, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 95 }); } }));
    const cues = await (await page()).evaluate(() => Object.assign({ T: window.T }, window.CUES)); fs.mkdirSync(path.join(post, 'out'), { recursive: true });
    fs.writeFileSync(path.join(post, 'out', 'cues.json'), JSON.stringify(cues)); console.log('frames', N);
  }
  await b.close();
})();
