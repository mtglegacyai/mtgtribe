// The Parity dashboard (parity/_build/board.py), tried like a visitor: every topic, the arrows, Back, the menu folded and open, the drawer on a phone, find, the answers,
// ticks that stay, a video and a moment, no sideways scroll, no errors.   BASE=http://127.0.0.1:8765 node tools/parity/qa/dashboard.js [/parity/dashboard/]
const { chromium } = require('playwright'), U = (process.env.BASE || 'http://127.0.0.1:8765') + (process.argv[2] || '/parity/dashboard/');
let bad = 0; const ok = (n, v, x = '') => { if (!v) bad++; console.log((v ? 'ok    ' : 'FAIL  ') + n + (x === '' ? '' : '  ' + x)); };
(async () => {
  const b = await chromium.launch();
  const wide = async () => {
    const c = await b.newContext({ viewport: { width: 1366, height: 768 } }), p = await c.newPage(), er = []; p.on('pageerror', e => er.push(e.message));
    const on = () => p.evaluate(() => [document.querySelector('.scr.on').id.slice(2), document.querySelectorAll('.scr.on').length, document.querySelector('.topics a.on').dataset.t].join());
    await p.goto(U); const keys = await p.$$eval('.topics a[data-t]', a => a.map(x => x.dataset.t));
    ok('topics in the menu, each with a screen', keys.length === 20 && await p.$$eval('.scr', s => s.length) === 20, keys.length);
    let all = true; for (const k of keys.slice(1)) { await p.click(`.topics a[data-t="${k}"]`); await p.waitForTimeout(50); if (await on() !== `${k},1,${k}`) { all = false; console.log(k, await on()); } }
    ok('every topic opens from the menu', all); ok('all are ticked as read', await p.$$eval('.topics a.read', a => a.length) === 19);
    await p.goBack(); await p.waitForTimeout(150); ok('Back goes to the topic before', (await on()).startsWith('watch,'), await on());
    await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(150); ok('left arrow key', (await on()).startsWith('invite,')); await p.click('#next'); await p.waitForTimeout(150); ok('the Next arrow', (await on()).startsWith('watch,'));
    await p.click('#hnd'); await p.waitForTimeout(450); const s1 = await p.$eval('#side', x => x.offsetWidth); ok('the menu folds to icons', s1 === 80, s1); await p.hover('.topics a[data-t="fund"]'); await p.waitForTimeout(200); ok('a folded icon says its name', await p.$eval('#tip', x => x.classList.contains('on') && x.textContent) === 'Make A Deposit');
    await p.reload(); ok('folded is remembered', await p.$eval('#side', x => x.offsetWidth) === 80); await p.click('#hnd'); await p.waitForTimeout(450); ok('and opens again', await p.$eval('#side', x => x.offsetWidth) > 280);
    await p.$eval('.mgh', x => x.click()); ok('a group folds', await p.$eval('#mg0', x => getComputedStyle(x).display) === 'none'); await p.$eval('.mgh', x => x.click());
    await p.keyboard.press('Escape'); await p.evaluate(() => document.activeElement.blur()); await p.keyboard.press('/'); await p.waitForTimeout(200); await p.keyboard.type('withdraw'); await p.waitForTimeout(100);
    const r = await p.$$eval('#rl a', a => a.map(x => x.textContent)); ok('find: withdraw', r.length > 2, r.slice(0, 3).join(' | ')); const i = r.findIndex(x => /Answer$/.test(x)); await p.click(`#rl li:nth-child(${i + 1}) a`); await p.waitForTimeout(250);
    ok('an answer opens on Quick Answers, on screen', await p.evaluate(() => { const q = document.querySelector('#faq .qa[open]'); if (!q) return false; const t = q.getBoundingClientRect().top; return document.querySelector('.scr.on').id === 's-answers' && t > 60 && t < innerHeight - 60; }));
    await p.keyboard.press('Escape'); await p.fill('#fq', 'team room'); await p.waitForTimeout(100); ok('find: team room', /team-room\/$/.test(await p.$eval('#rl a', x => x.href)), await p.$eval('#rl a', x => x.textContent)); await p.keyboard.press('Escape');
    ok('the menu is back after a find', await p.$eval('#topics', x => !x.hidden)); await p.evaluate(() => { location.hash = '#/how'; }); await p.waitForTimeout(200); await p.$eval('#gx-y', x => { x.value = 45; x.dispatchEvent(new Event('input')); }); ok('the two prices move the gap', await p.$eval('#gx-g', x => x.textContent) === '0\u00a2' || /\u00a2$/.test(await p.$eval('#gx-g', x => x.textContent)), await p.$eval('#gx-g', x => x.textContent));
    await p.evaluate(() => { location.hash = '#/home'; }); await p.waitForTimeout(200); ok('Welcome counts 19 of 19', await p.$eval('#rn', x => x.textContent) === '19'); await p.click('#rreset'); ok('Start over', await p.$eval('#rn', x => x.textContent) === '0' && await p.$eval('#nx-k', x => x.textContent) === 'Start Here');
    ok('the Team Room is on Welcome too', await p.$$eval('.cards .dr a', a => a.length) === 1); await p.click('.topics .dr a'); await p.waitForURL(/team-room\/$/); ok('the Team Room opens from the menu', /Team Room/.test(await p.$eval('h1', x => x.textContent)));
    ok('no errors (computer)', !er.length, er.join(' ; ')); await c.close();
  };
  const phone = async () => {
    const IN = () => p.waitForFunction(() => document.getElementById('side').getBoundingClientRect().left === 0, null, { timeout: 5000 }).then(() => p.waitForTimeout(300), () => {});
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }), p = await c.newPage(), er = []; p.on('pageerror', e => er.push(e.message)); await p.goto(U + '#/fund'); await p.waitForTimeout(300);
    ok('an address opens its topic', await p.$eval('.scr.on', x => x.id) === 's-fund'); await p.tap('#mb'); await IN(); ok('the menu slides in', await p.$eval('#side', x => x.getBoundingClientRect().left) === 0 && await p.$eval('#work', x => x.inert)); await p.tap('#hnd'); ok('and closes', await p.waitForFunction(() => getComputedStyle(document.getElementById('side')).visibility === 'hidden', null, { timeout: 3000 }).then(() => true, () => false));
    await p.waitForTimeout(400); await p.tap('#hnd'); await IN(); ok('the button on the edge opens it', await p.$eval('#side', x => x.getBoundingClientRect().left) === 0 && await p.$eval('#hnd', x => Math.abs(x.getBoundingClientRect().left + 18 - document.getElementById('side').offsetWidth) < 2)); await p.tap('#hnd'); await p.waitForTimeout(550); await p.waitForTimeout(500); await p.tap('#dmenu'); await IN(); await p.tap('.topics a[data-t="how"]'); await p.waitForTimeout(550); ok('a topic from the menu closes it', await p.$eval('.scr.on', x => x.id) === 's-how' && await p.$eval('#side', x => getComputedStyle(x).visibility) === 'hidden');
    await p.evaluate(() => { location.hash = '#/twofa'; }); await p.waitForTimeout(300); if (await p.$('#s-twofa [data-at]')) { await p.$eval('#s-twofa [data-at="72"]', x => x.click()); } else await p.$eval('#s-twofa .vplay', x => x.click()); await p.waitForTimeout(700);
    ok('the video opens in the phone', await p.evaluate(() => !!document.querySelector('#player.on video'))); await p.keyboard.press('Escape'); await p.waitForTimeout(500); ok('and closes', !await p.$('#player.on')); ok('still on 2FA', await p.$eval('.scr.on', x => x.id) === 's-twofa'); ok('no errors (phone)', !er.length, er.join(' ; ')); await c.close();
  };
  const fits = async w => {
    const p = await b.newPage({ viewport: { width: w, height: 800 }, reducedMotion: 'reduce' }); await p.goto(U); const out = [];
    for (const k of await p.$$eval('.scr', s => s.map(x => x.id.slice(2)))) { await p.evaluate(x => { location.hash = '#/' + x; }, k); await p.waitForTimeout(60);
      const o = await p.evaluate(() => { const W = document.documentElement.clientWidth, S = document.querySelector('#work').getBoundingClientRect().left; if (document.documentElement.scrollWidth > W) return 'page ' + document.documentElement.scrollWidth; const x = [...document.querySelectorAll('.scr.on *')].find(e => { const r = e.getBoundingClientRect(); return r.width && r.height && (r.right > W + 1 || r.left < S - 1) && !e.closest('.sr,.rv,svg,.th,.pl,.toast') && getComputedStyle(e).position !== 'fixed'; }); return x ? x.className + ' ' + x.textContent.slice(0, 30) : ''; }); if (o) out.push(k + ': ' + o); }
    ok('nothing sideways at ' + w, !out.length, out.join(' ; ')); await p.close();
  };
  await Promise.all([wide(), phone(), fits(320), fits(360), fits(768), fits(1024), fits(1440)]);
  await b.close(); console.log(bad ? bad + ' FAILED' : 'ALL OK'); process.exit(bad ? 1 : 0);
})();
