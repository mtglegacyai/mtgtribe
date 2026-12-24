/* The Parity app (/parity/app/), used the way a visitor uses it. Local server first: npx -y http-server . -p 8765 -c-1 -s (repo root).
   node tools/parity/qa/app.js [base]     every check in about a minute; prints FAIL lines and a count (0 failures wanted) */
const { chromium } = require('playwright');
const base = process.argv[2] || 'http://localhost:8765', APP = base + '/parity/app/';
let bad = 0, good = 0; const ok = (c, t) => { if (c) good++; else { bad++; console.log('FAIL', t); } };
const SCR = ['home', 'watch', 'steps', 'answers', 'gap', 'diff', 'now', 'terms', 'timing', 'plan', 'install'];
const MIME = r => r.fulfill({ status: 200, contentType: 'video/mp4', body: '' });

async function sizes(b, w, h, scale) {          /* nothing wider than the phone, nothing cut, tap targets, every screen */
  const c = await b.newContext({ viewport: { width: w, height: h }, serviceWorkers: 'block', reducedMotion: 'reduce', isMobile: w < 800, hasTouch: w < 800 });
  const p = await c.newPage(), tag = `${w}x${h}${scale > 1 ? ' text ' + scale : ''}`; p.on('pageerror', e => ok(0, tag + ' ' + e.message));
  await p.goto(APP); if (scale > 1) await p.addStyleTag({ content: `html{font-size:${scale * 100}%!important}` });
  for (const k of SCR) {
    await p.evaluate(k => { location.hash = '#/' + k; }, k); await p.waitForTimeout(90);
    const r = await p.evaluate(() => {
      const W = document.documentElement.clientWidth, out = [], s = document.querySelector('.scr.on');
      if (document.documentElement.scrollWidth > W) out.push('page is ' + document.documentElement.scrollWidth + ' wide');
      s.querySelectorAll('*').forEach(e => {
        const b = e.getBoundingClientRect(); if (!b.width || !b.height || e.closest('.sr,svg,.pulse,.dc') || getComputedStyle(e).position === 'absolute') return;
        if (b.right > W + 1 || b.left < -1) out.push('outside: ' + (e.className || e.tagName) + ' ' + Math.round(b.left) + '..' + Math.round(b.right));
        if (e.children.length === 0 && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow === 'hidden') out.push('cut: ' + e.className + ' ' + e.textContent.slice(0, 30));
      });
      s.querySelectorAll('a,button,summary,input[type=range],label').forEach(e => { const b = e.getBoundingClientRect(); if (b.height && b.height < 40 && !e.closest('p,.foot,.vr,.sr') && !e.classList.contains('sr') && !e.closest('.gs label') && e.tagName !== 'LABEL') out.push('small tap: ' + (e.className || e.id || e.textContent.slice(0, 20)) + ' ' + Math.round(b.height)); });
      return [...new Set(out)].slice(0, 5);
    });
    ok(!r.length, `${tag} ${k}: ${r.join(' | ')}`);
  }
  if (scale === 1) {                            /* Home at first sight: the step, its button and the minimum above the bottom bar */
    await p.evaluate(() => { location.hash = '#/home'; }); await p.waitForTimeout(80); await p.evaluate(() => scrollTo(0, 0));
    const f = await p.evaluate(() => [document.querySelector('.jn.on .cta').getBoundingClientRect().bottom, document.querySelector('.tl-min').getBoundingClientRect().bottom, document.querySelector('.dock').getBoundingClientRect().top].map(Math.round));
    ok(f[0] < f[2] - 14, `${tag} home: the gold button ends at ${f[0]}, the bar starts at ${f[2]}`); if (f[1] > f[2]) console.log(`note ${tag} home: the $1,000 tile ends at ${f[1]}, the bar starts at ${f[2]}`);
  }
  await c.close();
}

async function use(b) {
  const c = await b.newContext({ viewport: { width: 390, height: 800 }, serviceWorkers: 'block', isMobile: true, hasTouch: true, timezoneId: 'Africa/Johannesburg' }), p = await c.newPage();
  p.on('pageerror', e => ok(0, 'use: ' + e.message)); await p.route('**/*.mp4*', MIME); await p.goto(APP);
  const on = () => p.evaluate(() => document.querySelector('.scr.on').id.slice(2)), txt = s => p.locator(s).first().innerText(), w = t => p.waitForTimeout(t || 120);
  /* moving around, Back, and coming back to the same place */
  await p.evaluate(() => scrollTo(0, 500)); await w(300); await p.locator('.grid a[href="#/timing"]').click(); await w();
  ok(await on() === 'timing' && await p.evaluate(() => scrollY) === 0, 'an Explore icon opens its screen at the top'); ok(await p.locator('#ttl').innerText() === 'Timing', 'the bar names the screen');
  await p.locator('#back').click(); await w(); ok(await on() === 'home', 'Back goes home'); ok(Math.abs(await p.evaluate(() => scrollY) - 500) < 160, 'Home is where it was left: ' + await p.evaluate(() => scrollY));
  await p.locator('.dock a[data-t=watch]').click(); await w(); ok(await on() === 'watch', 'Watch tab'); ok(await p.locator('.dock [aria-current=page]').innerText() === 'Watch', 'the bar shows Watch');
  await p.goBack(); await w(); ok(await on() === 'home', "the phone's Back button"); await p.goto(APP + '#/plan'); await w(); ok(await on() === 'plan', 'a link opens a screen directly');
  await p.reload(); await w(); await p.locator('#back').click(); await w(); ok(await on() === 'home', 'Back with nothing behind it goes home'); await p.goto(APP + '#/nothing'); await w(); ok(await on() === 'home', 'an unknown address opens Home');
  /* the path: five ticks, both screens the same, kept after closing */
  ok(await txt('.jn.on .jt') === 'See How Parity Works', 'step 1 first');
  for (const t of ['Create Your Free Account', 'Turn On 2FA', 'Add Funds', 'Submit Your Proof Of Payment', "You're All Set"]) { await p.locator('.jn.on [data-done]').click(); await w(); ok(await txt('.jn.on .jt') === t, 'next step: ' + t); }
  await p.reload(); ok(await txt('.jn.on .jt') === "You're All Set", 'ticks are kept'); await p.locator('.dock a[data-t=steps]').click(); await w();
  ok(await txt('#sn') === '5' && await p.locator('.road li.done').count() === 5, 'Steps shows 5 done'); await p.locator('.road li').nth(2).locator('.n').click(); await w(); ok(await txt('#sn') === '4', 'a tick can be taken off');
  await p.locator('#sreset').click(); await w(); ok(await txt('#sn') === '0', 'start over');
  /* The Gap */
  await p.goto(APP + '#/gap'); await w(); ok(await txt('#gx-g') === '4\u00a2' && await txt('#gx-p') === '96\u00a2', "opens on Parity's example");
  await p.evaluate(() => { const r = document.getElementById('gx-y'); r.value = 45; r.dispatchEvent(new Event('input')); }); await w(300); ok(await txt('#gx-p') === '$1.00' && /No gap/.test(await txt('#gx-s')) && await p.locator('.b3').isHidden(), 'no gap at $1.00');
  await p.locator('[data-step="n,-1"]').click(); await w(300); ok(await txt('#gx-g') === '1\u00a2' && /1 cent/.test(await txt('#gx-s')), 'one cent gap'); await p.locator('#gx-r').click(); await w(); ok(await txt('#gx-g') === '4\u00a2', "back to Parity's example");
  /* Answers */
  await p.goto(APP + '#/answers'); await w();
  for (const [q, a] of [['withdraw', 'withdrawal'], ['how do I withdraw?', 'withdrawal'], ['minimum', 'minimum'], ['2fa', 'protected'], ['scam', 'legit'], ['ceo', 'founder']]) { await p.fill('#q', q); await w(260); const h = await p.evaluate(() => [...document.querySelectorAll('.qa')].filter(x => !x.hidden).sort((x, y) => x.style.order - y.style.order).map(x => x.querySelector('summary').textContent)); ok(h.length && h[0].toLowerCase().includes(a.toLowerCase()), `search "${q}": ${h.length} answers, first ${h[0]}`); }
  await p.fill('#q', 'zebra'); await w(260); ok(await p.locator('.qa:visible').count() === 0 && /zebra/.test(await p.locator('#askwa').getAttribute('href')), 'no answer: the question goes to WhatsApp'); await p.locator('#qx').click(); await w(260); ok(await p.locator('.qa:visible').count() > 2, 'clearing the search');
  await p.locator('.qa:visible summary').nth(0).click(); await p.locator('.qa:visible summary').nth(1).click(); await w(500); ok(await p.locator('.qa[open]').count() === 1, 'one answer open at a time');
  /* every video opens the player and closes back to the same screen */
  for (const [k, sel] of [['watch', '#un-b'], ['watch', '.vr[data-k=game] button'], ['steps', '.road [data-play=deposit]'], ['now', '[data-play=whynow]'], ['answers', '.qa [data-play]']]) {
    await p.goto(APP + '#/' + k); await w(); if (k === 'answers') { await p.fill('#q', 'proof of payment'); await w(300); await p.evaluate(() => document.querySelectorAll('.qa').forEach(a => a.open = !!a.querySelector('[data-play]') && !a.hidden)); await w(); }
    await p.locator(sel + ':visible').first().click(); await w(400); ok(await p.locator('#player').isVisible() && await p.locator('#player video').count() === 1, `${k} ${sel}: the player opens`);
    await p.goBack(); await w(500); ok(await p.locator('#player').isHidden() && await on() === k, `${k} ${sel}: Back closes it on the same screen (${await on()})`);
  }
  /* watched: ticks, up next, step 1 done by itself */
  await p.evaluate(() => { localStorage.clear(); }); await p.goto(APP + '#/watch'); await p.reload(); await w(); await p.locator('#un-b').click(); await w(300);
  await p.evaluate(() => document.querySelector('#player video').dispatchEvent(new Event('ended', { bubbles: true }))); await w(700);
  ok(/1 of \d+/.test(await txt('#wcount')) && await txt('#un-k') === 'Up Next' && await p.evaluate(() => !!JSON.parse(localStorage['parity-app-steps']).learn), 'watched: 1 of all, Up Next, step 1 ticked');
  /* links */
  const l = await p.evaluate(() => [...document.querySelectorAll('a[href^="https://parity.club"]')].filter(a => a.target !== '_blank' || (/ref=/.test(a.href) && !/sponsored/.test(a.rel))).length); ok(l === 0, 'Join and Log In open in a new tab, marked sponsored');
  const dead = await p.evaluate(() => [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href')).filter(x => x.startsWith('#/') ? !document.getElementById('s-' + x.slice(2)) : !document.getElementById(x.slice(1)))); ok(!dead.length, 'links to nowhere: ' + dead);
  await c.close();
}

async function offline(b) {                     /* kept on the phone: opens with no internet, says so, videos ask for internet */
  const c = await b.newContext({ viewport: { width: 390, height: 800 } }), p = await c.newPage(); await p.goto(APP + '#/home');
  await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForFunction(async () => { const k = (await caches.keys()).filter(x => x.startsWith('parity-app-')); return k.length === 1 && (await (await caches.open(k[0])).keys()).length > 20; }, null, { timeout: 20000 });
  await c.setOffline(true); await p.goto(APP + '#/watch', { waitUntil: 'load' }); await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(500);
  ok(await p.locator('#off').isVisible() && await p.locator('#h-watch').isVisible(), 'opens offline and says so'); ok(await p.evaluate(() => { const i = document.getElementById('un-i'); return i.complete && i.naturalWidth > 0; }), 'its pictures are there offline');
  await p.locator('#un-b').click(); await p.waitForTimeout(200); ok(/need internet/.test(await p.locator('#toast').innerText()) && await p.locator('#player').isHidden(), 'offline: a video asks for internet');
  for (const k of SCR) { await p.evaluate(k => { location.hash = '#/' + k; }, k); await p.waitForTimeout(60); ok(await p.locator('#s-' + k).isVisible(), 'offline screen ' + k); }
  const other = await p.goto(base + '/parity/', { timeout: 5000 }).then(() => 1, () => 0); ok(!other, 'the service worker leaves the website itself alone'); await c.setOffline(false); await c.close();
}

async function install(b) {
  const c = await b.newContext({ viewport: { width: 390, height: 800 }, serviceWorkers: 'block' }), p = await c.newPage(); await p.goto(APP + '#/install');
  ok(await p.locator('[data-os=ios]').isVisible() && await p.locator('[data-os=and]').isVisible() && await p.locator('#inst').isHidden(), 'no button from the browser: both ways are written out');
  await p.evaluate(() => { const e = new Event('beforeinstallprompt'); e.prompt = () => { window.asked = 1; }; e.userChoice = Promise.resolve({ outcome: 'accepted' }); window.dispatchEvent(e); }); ok(await p.locator('#inst').isVisible(), 'Chrome offers: one Install button'); await p.locator('#inst').click(); ok(await p.evaluate(() => window.asked === 1), 'the button asks the phone to install');
  const m = await (await p.request.get(base + '/parity/manifest.webmanifest')).json(); ok(m.start_url === '/parity/app/' && m.id === '/parity/', 'the manifest opens the app');
  const c2 = await b.newContext({ viewport: { width: 390, height: 800 }, serviceWorkers: 'block', userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 Version/26.0 Mobile/15E148 Safari/604.1' }), q = await c2.newPage(); await q.goto(APP + '#/install');
  ok(await q.locator('[data-os=ios]').isVisible() && await q.locator('[data-os=and]').isHidden(), 'an iPhone sees only the iPhone steps'); await c.close(); await c2.close();
}
async function plain(b) { const c = await b.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 800 } }), p = await c.newPage(); await p.goto(APP); ok(await p.locator('#s-terms').isVisible() && await p.locator('#s-home .jt').first().isVisible(), 'without scripts every screen can be read'); await c.close(); }

(async () => {
  const b = await chromium.launch(), t = Date.now(), run = (n, f) => f.catch(e => ok(0, n + ' stopped: ' + e.message.split('\n').slice(0, 3).join(' ')));
  await Promise.all([run('use', use(b)), run('offline', offline(b)), run('install', install(b)), run('plain', plain(b))]);
  await Promise.all([[320, 568, 1], [360, 640, 1], [360, 740, 1], [390, 844, 1], [430, 932, 1]].map(s => run('sizes', sizes(b, ...s))));
  await Promise.all([[320, 640, 1.3], [390, 844, 1.3], [768, 1024, 1], [1024, 768, 1], [1366, 657, 1], [1440, 900, 1]].map(s => run('sizes', sizes(b, ...s))));
  console.log(`${good} checks passed, ${bad} failures, ${Math.round((Date.now() - t) / 1000)} s`); await b.close(); process.exit(bad ? 1 : 0);
})();
