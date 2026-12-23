// Smoke test of the Parity pages: no script errors, no failed requests, no sideways scroll, the menu, the Up and Down buttons, the reading line.
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765';
const PAGES = (process.env.PAGES || '/parity/,/parity/videos/,/parity/videos/parity-arbitrage-explained/,/parity/videos/how-to-deposit-on-parity-arbitrage/').split(',');
(async () => {
  const b = await chromium.launch(); let fails = 0;
  for (const p of PAGES) await Promise.all([[360, 700], [390, 844], [768, 1024], [1440, 790]].map(async ([w, h]) => {   // the sizes side by side
    const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 800 });
    const pg = await c.newPage(); const errs = [], bad = [];
    pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    pg.on('requestfailed', r => bad.push(r.url())); pg.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url()); });
    await pg.goto(BASE + p, { waitUntil: 'load' }); await pg.waitForTimeout(900);
    const r = await pg.evaluate(async () => {
      const o = {};
      o.hscroll = document.documentElement.scrollWidth > innerWidth;
      o.ud0 = [...document.querySelectorAll('.mtg-ud')].map(x => getComputedStyle(x).opacity).join('/');
      o.udoff0 = document.documentElement.classList.contains('ud-off');
      // does a visible Up or Down button lie on the hero's button or tiles?
      const act = document.querySelector('#top .act');
      const lies = () => { if (!act) return false; const a = act.getBoundingClientRect(); return [...document.querySelectorAll('.mtg-ud')].some(x => { const r = x.getBoundingClientRect(), s = getComputedStyle(x); return s.visibility !== 'hidden' && +s.opacity > .05 && r.width > 4 && r.left < a.right && r.right > a.left && r.top < a.bottom && r.bottom > a.top; }); };
      o.lies0 = lies();
      let worst = false;
      for (let y = 0; y <= 900; y += 60) { document.documentElement.style.scrollBehavior = 'auto'; scrollTo(0, y); await new Promise(r => setTimeout(r, 420)); if (lies()) worst = true; }
      o.liesScroll = worst;
      scrollTo(0, 1600); await new Promise(r => setTimeout(r, 500));
      o.udLater = [...document.querySelectorAll('.mtg-ud')].map(x => getComputedStyle(x).opacity).join('/');
      o.ld = document.querySelectorAll('script[type="application/ld+json"]').length;
      o.ldLast = await fetch(location.pathname).then(r => r.text()).then(t => /<script type="application\/ld\+json">[^<]*(?:<(?!\/script>)[^<]*)*<\/script>\s*<\/body>\s*<\/html>\s*$/.test(t));
      o.line = getComputedStyle(document.body, ':before').height;
      o.copy = !!document.querySelector('meta[name="robots"][content*="noindex"]');   // a client copy: hidden from search, no search data, on purpose
      return o;
    });
    const ok = !errs.length && !bad.length && !r.hscroll && !r.lies0 && !r.liesScroll && (r.copy ? r.ld === 0 : (r.ld === 1 && r.ldLast));
    if (!ok) fails++;
    console.log(`${p} ${w}x${h}: errors ${errs.length} ${errs.slice(0, 2).join(' | ')} failed ${bad.length} ${bad.slice(0, 2).join(' ')} sideways ${r.hscroll} | Up/Down at top ${r.ud0} (lies on hero ${r.lies0}, while scrolling ${r.liesScroll}), further down ${r.udLater} | ${r.copy ? 'a copy: no search data ' + (r.ld === 0) : 'search data last ' + r.ldLast} | line ${r.line} ${ok ? 'OK' : 'FAIL'}`);
    await c.close();
  }));
  await b.close(); process.exit(fails ? 1 : 0);
})();
