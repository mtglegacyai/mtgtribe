// node frame.js <folder>: renders frame-9x16.html to frame-9x16.png (the vertical post's background; the video goes in the black band)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]); const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.goto('file://' + path.join(dir, 'frame-9x16.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); for (const f of ['400 100px Anton', '800 40px Manrope', '40px "Noto Color Emoji"']) await p.evaluate(f => document.fonts.load(f), f);
  await p.screenshot({ path: path.join(dir, 'frame-9x16.png') }); await b.close(); })();
