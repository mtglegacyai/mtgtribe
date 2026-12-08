// node shoot.js OUT_DIR SIZE... : the calculator tutorial's thumbnails (cbp-calculator-tutorial-thumbnail-WxH.jpg); "poster" writes the website's 9:16 pop-up cover
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const s of process.argv.slice(3)) { const poster = s === 'poster', sz = poster ? '1080x1920' : s; const [w, h] = sz.split('x').map(Number);
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.join(__dirname, 'thumb.html') + '?s=' + sz + (poster ? '&poster=1' : ''), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const over = await p.evaluate(() => [...document.querySelectorAll('#st > *')].filter(e => { const r = e.getBoundingClientRect(); return e.id !== 'ph' && (r.right > innerWidth + 2 || r.bottom > innerHeight + 2 || r.left < -2); }).map(e => e.id));
    const band = poster ? await p.evaluate(() => [...document.querySelectorAll('#st > *')].filter(e => { const r = e.getBoundingClientRect(); return r.bottom > 780 && r.top < 1140; }).map(e => e.id)) : [];
    const name = poster ? 'cbp-calculator-website-poster-9x16.jpg' : `cbp-calculator-tutorial-thumbnail-${s}.jpg`;
    await p.screenshot({ path: path.join(process.argv[2], name), type: 'jpeg', quality: 90 });
    console.log(s, 'outside the frame:', over.join(',') || 'none', poster ? 'in the play band: ' + (band.join(',') || 'none') : ''); await p.close(); }
  await b.close(); })();
