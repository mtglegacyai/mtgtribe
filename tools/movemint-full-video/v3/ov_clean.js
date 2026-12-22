// node v3/ov_clean.js (from fv/): the set with nothing on it (no brand line, no credit, no glow round the card), for the hand-off to the ending
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('http://127.0.0.1:8796/v2/ov/assets.html'); await p.waitForFunction(() => window.READY === true);
  await p.evaluate(async () => { await document.fonts.load('700 40px Pop'); window.SHOW('frame'); for (const s of ['.credit', '.brand', '.halo']) document.querySelector('#frame ' + s).style.visibility = 'hidden'; });
  await p.waitForTimeout(80); await p.screenshot({ path: 'v3/frame_clean.png', omitBackground: true }); await b.close(); console.log('ok'); })();
