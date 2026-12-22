// node shoot_thumb.js OUT_DIR  writes thumb-site.png and thumb-yt.png (1920x1080) from thumb.html
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const OUT = process.argv[2]; fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const v of ['site', 'yt']) { await p.goto('file://' + path.resolve(__dirname, 'thumb.html') + '?v=' + v); await p.evaluate(() => window.READY); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(OUT, `thumb-${v}.png`) }); console.log(v); }
  await b.close(); })();
