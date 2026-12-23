// The FAQ: opening one closes the previous, and the tapped question stays where it is.
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765';
const PAGE = process.env.PAGE || '/parity/';
(async () => {
  const b = await chromium.launch(); let fails = 0;
  for (const [w, h, rm] of [[390, 844, false], [360, 700, false], [1440, 790, false], [390, 844, true]]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: rm ? 'reduce' : 'no-preference', hasTouch: w < 800 });
    const pg = await c.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
    await pg.goto(BASE + PAGE, { waitUntil: 'load' }); await pg.waitForTimeout(500);
    await pg.evaluate(() => { const e = document.getElementById('faq'); document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 80); document.documentElement.style.scrollBehavior = ''; });
    await pg.waitForTimeout(700);
    const n = await pg.$$eval('#faq details', a => a.length);
    // the questions sit under topic chips (23 Dec 2026): show the topic a question is in, as a visitor would
    const topic = e => e.evaluate(x => { const p = x.closest('.qp'); if (p) document.getElementById('tq' + p.className.match(/qp(\d)/)[1]).click(); });
    let worst = 0, multi = 0;
    // open the questions in a mixed order: down the list, then jumping back up, the long answers too
    const order = [0, 1, 2, 5, 8, 9, 3, 12, 4, n - 1, n - 3, 0];
    for (const i of order) {
      if (i >= n) continue;
      const sm = (await pg.$$('#faq details > summary'))[i]; await topic(sm);
      await sm.evaluate((e, k) => { const h = document.documentElement; h.style.scrollBehavior = 'auto'; window.scrollBy(0, e.getBoundingClientRect().top - (110 + (k * 97) % Math.max(60, innerHeight - 330))); h.style.scrollBehavior = ''; }, i); await pg.waitForTimeout(250);
      // Playwright's own click scrolls the page first where it judges the question not clear to tap (about 100px, on the live page too, 21 Dec
      // 2026): a trial click lets it do that before the place is measured, so the check measures the page, not the tool. A finger never scrolls.
      await sm.click({ trial: true }); await pg.waitForTimeout(250);
      const y0 = await sm.evaluate(e => e.getBoundingClientRect().top);
      await sm.click();
      // watch the question's place through the whole movement
      let maxd = 0;
      for (let k = 0; k < 14; k++) { await pg.waitForTimeout(40); const y = await sm.evaluate(e => e.getBoundingClientRect().top); maxd = Math.max(maxd, Math.abs(y - y0)); }
      const st = await pg.evaluate(i => { const a = [...document.querySelectorAll('#faq details')]; return { open: a.filter(x => x.open).length, mine: a[i].open }; }, i);
      if (st.open !== 1 || !st.mine) multi++;
      worst = Math.max(worst, maxd);
    }
    // closing the open one by tapping it again leaves none open
    const last = (await pg.$$('#faq details[open] > summary'))[0]; await last.click(); await pg.waitForTimeout(500);
    const none = await pg.$$eval('#faq details[open]', a => a.length);
    // keyboard: Enter on a focused question opens it and closes the other
    const s1 = (await pg.$$('#faq details > summary'))[1], s2 = (await pg.$$('#faq details > summary'))[2];
    await topic(s1); await s1.focus(); await pg.keyboard.press('Enter'); await pg.waitForTimeout(300); await topic(s2); await s2.focus(); await pg.keyboard.press('Enter'); await pg.waitForTimeout(600);
    const kb = await pg.evaluate(() => [...document.querySelectorAll('#faq details')].map((x, i) => x.open ? i : -1).filter(i => i >= 0));
    const sb = await pg.evaluate(() => document.documentElement.style.scrollBehavior);
    const ok = !multi && worst <= 2 && none === 0 && kb.length === 1 && kb[0] === 2 && !errs.length && sb === '';
    if (!ok) fails++;
    console.log(`${w}x${h}${rm ? ' reduced motion' : ''}: ${n} questions, opened ${order.length} in mixed order: more than one open ${multi} times, the tapped question moved at most ${worst.toFixed(1)}px, tap again closes (${none} open), keyboard ${JSON.stringify(kb)}, scroll style "${sb}", errors ${errs.length} ${ok ? 'OK' : 'FAIL'}`);
    await c.close();
  }
  await b.close(); process.exit(fails ? 1 : 0);
})();
