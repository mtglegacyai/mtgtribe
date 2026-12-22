// node v3/ov_nocredit.js (from fv/): the set without the credit line, for the hand-off to the ending
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('http://127.0.0.1:8796/v2/ov/assets.html'); await p.waitForFunction(() => window.READY === true);
  await p.evaluate(async () => { await document.fonts.load('700 40px Pop'); await document.fonts.load('40px "Noto Color Emoji"'); window.SHOW('frame'); document.querySelector('#frame .credit').style.visibility = 'hidden'; });
  await p.waitForTimeout(80); await p.screenshot({ path: 'v3/frame_nocredit.png', omitBackground: true }); await b.close(); console.log('ok'); })();
