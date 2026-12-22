// 1. the squeezed player styles mean exactly what the written ones do; 2. a slow connection plays the light cut, a fast one the usual file
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = process.env.BASE || 'http://localhost:8765';
const REPO = '/home/user/mtgtribe';
(async () => {
  const b = await chromium.launch(); let fails = 0;
  // ---- 1
  const raw = fs.readFileSync(REPO + '/assets/tribe/mtg-player.css', 'utf8');
  const html = fs.readFileSync(REPO + '/parity/index.html', 'utf8');
  const min = /<style>([\s\S]*?)<\/style>/.exec(html)[1];
  const pg0 = await b.newPage();
  const ser = async css => pg0.evaluate(css => { const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s); const out = [...s.sheet.cssRules].map(r => r.cssText).join('\n'); s.remove(); return out; }, css);
  const A = await ser(raw), B = await ser(min);
  console.log(`player styles: written ${raw.length} bytes, in the page ${min.length} bytes, ${A.split('\n').length} rules, same meaning: ${A === B}`);
  if (A !== B) fails++;
  await pg0.close();
  // ---- 2
  for (const [label, conn] of [['slow (3g)', { effectiveType: '3g', saveData: false }], ['Save-Data', { effectiveType: '4g', saveData: true }], ['fast (4g)', { effectiveType: '4g', saveData: false }]]) {
    for (const p of ['/parity/', '/parity/videos/', '/parity/videos/how-to-deposit-on-parity-arbitrage/', '/parity/thandi/']) {
      const c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true });
      await c.addInitScript(conn => { Object.defineProperty(navigator, 'connection', { value: conn, configurable: true }); }, conn);
      const pg = await c.newPage(); const errs = []; pg.on('pageerror', e => errs.push(e.message));
      await pg.goto(BASE + p, { waitUntil: 'load' }); await pg.waitForTimeout(600);
      const st = await pg.evaluate(() => ({ lite: document.documentElement.classList.contains('lite'), hero: (document.querySelector('.vplay[data-src]') || { getAttribute() { return ''; } }).getAttribute('data-src'), hd: !!document.querySelector('.vplay[data-src-hd]'),
        pop: Object.values(window.MTGV || {}).map(v => v.s), all: Object.values(window.MTGV || {}).every(v => !v.l || v.l.length > 10) }));
      // play one video and see which file the player asks for, and that it starts
      const btn = await pg.$('.vplay'); await btn.scrollIntoViewIfNeeded(); await btn.click();
      let v = null; for (let i = 0; i < 60 && !v; i++) { await pg.waitForTimeout(250); v = await pg.evaluate(() => { const x = document.querySelector('video:not(.sky video)'); return x && x.readyState >= 2 ? { src: x.currentSrc, w: x.videoWidth, h: x.videoHeight, t: x.currentTime, paused: x.paused } : null; }); }
      const want = label.startsWith('fast') ? false : true;
      const played = v ? v.src.split('/').pop() : 'NO VIDEO';
      const isLite = /-lite\.mp4/.test(played);
      const srcOK = [st.hero].concat(st.pop).filter(Boolean).every(u => /-lite\.mp4/.test(u) === want);
      const ok = !errs.length && st.lite === want && srcOK && v && isLite === want && Math.min(v.w, v.h) === (want ? 480 : 720);
      if (!ok) fails++;
      console.log(`${label} ${p}: marked ${st.lite}, every source ${want ? 'light' : 'usual'}: ${srcOK}, played ${played} ${v ? v.w + 'x' + v.h : ''} ${ok ? 'OK' : 'FAIL ' + errs.join('|')}`);
      await c.close();
    }
  }
  await b.close(); process.exit(fails ? 1 : 0);
})();
