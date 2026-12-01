// node make.js OUT_DIR [kinds]  writes OUT_DIR/<kind>.png for every cover shape in cover.html
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const OUT = process.argv[2]; const KINDS = (process.argv[3] || 'wide,poster,thumb916,square,portrait,link').split(',');
const SZ = { wide: [1920, 1080], poster: [1080, 1920], thumb916: [1080, 1920], square: [1080, 1080], portrait: [1080, 1350], link: [1200, 628] };
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const k of KINDS) {
    const [w, h] = SZ[k]; const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.resolve(__dirname, 'cover.html') + '?k=' + k); await p.evaluate(() => window.READY); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(OUT, k + '.png') }); await p.close(); console.log(k);
  }
  await b.close();
})();
