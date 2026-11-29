// mtgtribe.com/mint at MTG's own phone size (351 x 573 css px of page, as on his screenshot), in layers for a perfectly smooth scroll:
// content (the page without its fixed bars), the sticky header, and the fixed bottom bar with the Down button.
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { fs.mkdirSync('site', { recursive: true });
  const b = await chromium.launch();
  const open = async (h) => { const p = await b.newPage({ viewport: { width: 351, height: h }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    await p.goto('http://127.0.0.1:8792/mint/', { waitUntil: 'networkidle' }); await p.addStyleTag({ content: '#toast{display:none!important}.rv{opacity:1!important;transform:none!important}h1{max-width:300px}' });
    await p.waitForTimeout(700); return p; };
  // 1. what scroll offset puts the headline right under the header, as on MTG's screenshot
  let p = await open(573);
  const m = await p.evaluate(() => { const h1 = document.querySelector('h1').getBoundingClientRect(), top = document.querySelector('.top').getBoundingClientRect(); return { h1: h1.top, hdr: top.height }; });
  await p.screenshot({ path: 'site/bottom.png', omitBackground: true, fullPage: false, animations: 'disabled' }).catch(() => {});
  // bottom layer: only the fixed bottom bar and the Down button, on transparent
  await p.addStyleTag({ content: 'html,body{background:transparent!important}body *{visibility:hidden!important}.qbar,.qbar *,.ud,.ud *{visibility:visible!important}' });
  await p.waitForTimeout(300); await p.screenshot({ path: 'site/bottom.png', omitBackground: true }); await p.close();
  // 2. header layer on transparent
  p = await open(573);
  await p.addStyleTag({ content: 'html,body{background:transparent!important}body *{visibility:hidden!important}.top,.top *{visibility:visible!important}' });
  await p.waitForTimeout(300); const hb = await p.evaluate(() => { const r = document.querySelector('.top').getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height }; });
  await p.screenshot({ path: 'site/header.png', omitBackground: true, clip: hb }); await p.close();
  // 3. content: the page itself, tall enough for the scroll, with its fixed bars hidden (the header keeps its place)
  p = await open(900);
  await p.addStyleTag({ content: '.top{visibility:hidden!important}.qbar,.ud{display:none!important}' }); await p.waitForTimeout(300);
  await p.screenshot({ path: 'site/content.png' }); await p.close();
  fs.writeFileSync('site/measure.json', JSON.stringify(m)); console.log(m, hb); await b.close(); })();
