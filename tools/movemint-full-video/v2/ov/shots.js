// node v2/ov/shots.js  (run from fv/): the v2 overlay pictures
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const TL = JSON.parse(fs.readFileSync('tl.json', 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('http://127.0.0.1:8796/v2/ov/assets.html'); await p.waitForFunction(() => window.READY === true);
  await p.evaluate(async () => { await document.fonts.load('400 40px Anton'); await document.fonts.load('700 40px Pop'); await document.fonts.load('40px "Noto Color Emoji"'); });
  const shot = async (what, d, file, clip) => { await p.evaluate(([w, d]) => window.SHOW(w, d), [what, d]); await p.waitForTimeout(60); await p.screenshot({ path: file, omitBackground: true, clip }); };
  await shot('frame', null, 'v2/ov/frame.png'); await shot('rim', null, 'v2/ov/rim.png'); await shot('hole', null, 'v2/ov/hole.png');
  await shot('pill', null, 'v2/ov/pill.png', { x: 0, y: 1620, width: 1080, height: 172 });
  await shot('pmask', null, 'v2/ov/pmask.png', { x: 0, y: 1620, width: 1080, height: 172 });
  await shot('hand', null, 'v2/ov/hand.png', { x: 0, y: 0, width: 100, height: 100 });
  await shot('t', { hook: 1, l1: 'How MoveMint Drops Stocks', l2: 'Into Your Wallet', e: '📈' }, 'v2/ov/hook.png', { x: 0, y: 62, width: 1080, height: 232 });
  for (let i = 0; i < TL.titles.length; i++) await shot('t', TL.titles[i][1], `v2/ov/t${String(i).padStart(2, '0')}.png`, { x: 0, y: 62, width: 1080, height: 232 });
  const w = await p.evaluate(() => { window.SHOW('pill'); const r = document.querySelector('#pill .p').getBoundingClientRect(); return { left: r.left, right: r.right, top: r.top, bottom: r.bottom }; });
  fs.writeFileSync('v2/ov/pill.json', JSON.stringify(w)); await b.close(); console.log('shots done', TL.titles.length, JSON.stringify(w));
})();
