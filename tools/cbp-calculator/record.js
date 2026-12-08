// The phone screen of the ClickBaitPays calculator tutorial, recorded frame by frame from the real guide (copied from tools/cbp-tour).
// SCREEN.sets gives the calculator's answers at each moment (level, first campaign, campaigns, first click day); they are set on the
// real page, so every figure on screen is the calculator's own result.
//   node record.js SCREEN.json OUT_DIR [BASE=http://localhost:8767] [FROM_FRAME] [TO_FRAME] [DURATION_LABEL]
// BASE serves the clickbaitpaysus.com build (/home/user/clickbaitpays). On the dashboard, the tour's own card (still "Coming soon"
// while it is being made) is shown as it will be once live: its cover with the play button and the video's length.
// Deterministic: every frame sets the page to the state the shot list asks for at that time (scroll, the menu sliding in, the
// menu's own scroll, the page), so moves are smooth, land on MTG's words, and a re-take gives the same picture. The home page's
// background video is stepped to the frame's time. Writes OUT/fNNNNN.jpg (a still frame is a hard link to the one before) and
// OUT/overlay.json (where each ring and tap is on the screen, for the compositor).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [, , SJ, OUT, BASE0, F0, F1, DUR0] = process.argv;
const BASE = BASE0 || 'http://localhost:8767', DUR = DUR0 || '4:24';
const S = JSON.parse(fs.readFileSync(SJ)); const FPS = 30;
const VW = 390, VH = 644, DPR = 3;
const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;   // in-out cubic
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch({ args: ['--lang=en-ZA'], env: { ...process.env, LANG: 'en_ZA.UTF-8', LANGUAGE: 'en_ZA' } });   // the date box in South African order (11/01/2027), never US
  const ctx = await b.newContext({ viewport: { width: VW, height: VH }, deviceScaleFactor: DPR, isMobile: true, hasTouch: true, reducedMotion: 'reduce',
    locale: 'en-ZA', timezoneId: 'Africa/Johannesburg', userAgent: 'Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36' });
  await ctx.addInitScript(() => { try { sessionStorage.setItem('tribe-intro', '1'); localStorage.removeItem('mtg-side'); } catch (e) {} });
  const p = await ctx.newPage();
  const fa = Math.ceil(S.span[0] * FPS), fb = Math.floor(S.span[1] * FPS);
  const fFrom = F0 ? +F0 : fa, fTo = F1 ? +F1 : fb;
  let url = null, pageT = 0, y = 0, sideTop = 0, dp = 0, lastKey = null, lastFile = null;
  const actS = new Map(), actD = new Map(), actSide = new Map();
  const frames = [], taps = [];
  const setAt = t => { const o = {}; for (const s of (S.sets || [])) if (s.t <= t + 1e-6) Object.assign(o, s); delete o.t; return o; };
  let calcKey = '';
  const pageAt = t => { let u = null; for (const g of S.pages) if (g.t <= t + 1e-6) u = g; return u; };
  async function load(g) {
    await p.goto(BASE + g.url, { waitUntil: 'load' }); await p.waitForLoadState('networkidle', { timeout: 12000 }).catch(() => {});
    await p.addStyleTag({ content: '#toast{display:none!important}html{scroll-behavior:auto!important}*{scroll-behavior:auto!important}' +
      '.md-side,.md-scrim,.md-toggle{transition:none!important}.rv,.rv.pre{opacity:1!important;transform:none!important}' });
    await p.evaluate(dur => {
      const b = document.querySelector('button.vsoon'); if (!b) return;
      b.outerHTML = '<button type="button" class="vplay pulse"><span class="pbtn"><svg class="ic" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.86l11-6.8a1 1 0 0 0 0-1.72l-11-6.8A1 1 0 0 0 8 5.2z"/></svg></span></button>';
      document.querySelectorAll('.pl-tx').forEach(e => { if (e.textContent.trim() === 'Coming soon') e.textContent = dur; });
      document.querySelectorAll('.vcap small').forEach(e => { e.textContent = e.textContent.replace('Coming soon', dur); });
    }, DUR);
    // load every lazy picture first, so the page does not jump while it is filmed
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let yy = 0; yy < H; yy += 500) { await p.evaluate(v => scrollTo(0, v), yy); await p.waitForTimeout(25); }
    // the home page's live prices never let the network go quiet: wait up to 12 s, then go on
    await p.waitForLoadState('networkidle', { timeout: 12000 }).catch(() => {}); await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(1200);
    await p.evaluate(() => document.querySelectorAll('video').forEach(v => { v.muted = true; v.pause(); }));
    calcKey = '';
    url = g.url; pageT = g.t; y = 0; sideTop = 0; dp = 0; actS.clear(); actD.clear(); actSide.clear();
  }
  async function resolve(kf, side) {
    return p.evaluate(([kf, side]) => {
      const sb = document.querySelector('.md-side');
      const pick = (s, i) => document.querySelectorAll(s)[i || 0];
      if (!side) {
        const max = document.documentElement.scrollHeight - innerHeight;
        let v = kf.to;
        if (v === 'bottom') v = max;
        else if (typeof v === 'string') { const e = pick(v, kf.i); v = e ? e.getBoundingClientRect().top + scrollY - kf.off : scrollY; }
        else if (v && typeof v === 'object') { const e = pick(v.sel, v.i); v = e ? e.getBoundingClientRect().top + scrollY - kf.off : scrollY; }
        return Math.max(0, Math.min(max, v));
      }
      const max = sb.scrollHeight - sb.clientHeight; let v = kf.to;
      if (typeof v === 'string' || (v && typeof v === 'object')) {
        const e = typeof v === 'string' ? pick(v, kf.i) : pick(v.sel, v.i);
        v = e ? e.getBoundingClientRect().top - sb.getBoundingClientRect().top + sb.scrollTop - kf.off : sb.scrollTop;
      }
      return Math.max(0, Math.min(max, v));
    }, [kf, side]);
  }
  async function step(list, act, t, cur, side) {          // scroll keyframes: from the value at the moment a move starts
    let v = cur;
    for (let k = 0; k < list.length; k++) {
      const kf = list[k]; if (kf.t < pageT - 1e-6 || kf.t > t + 1e-6) continue;
      if (!act.has(k)) act.set(k, { from: v, to: await resolve(kf, side) });
      const a = act.get(k), q = kf.dur > 0 ? Math.min(1, (t - kf.t) / kf.dur) : 1;
      v = a.from + (a.to - a.from) * ease(q);
    }
    return v;
  }
  for (let f = fFrom; f <= fTo; f++) {
    const t = f / FPS, g = pageAt(t);
    if (!g || g.url !== url || g.t !== pageT) await load(g);
    if (url === '/calculator/') {
      const cs = setAt(t), k = JSON.stringify(cs);
      if (k !== calcKey) {
        await p.evaluate(cs => {
          const tool = document.querySelector('[data-calc]');
          if (cs.lvl) tool.querySelector(`[name="lvl"][value="${cs.lvl}"]`).checked = true;
          if (cs.first != null) tool.querySelector(`[name="first"][value="${cs.first}"]`).checked = true;
          if (cs.n) tool.querySelector('#c-n').value = cs.n;
          if (cs.date) tool.querySelector('#c-d').value = cs.date;
          tool.querySelector('#c-n').dispatchEvent(new Event('change', { bubbles: true }));
        }, cs);
        calcKey = k;
      }
    }
    y = await step(S.scroll, actS, t, 0, false);
    sideTop = await step(S.side, actSide, t, 0, true);
    let pv = 0;
    for (let k = 0; k < S.drawer.length; k++) {
      const kf = S.drawer[k]; if (kf.t < pageT - 1e-6 || kf.t > t + 1e-6) continue;
      if (!actD.has(k)) actD.set(k, { from: pv, to: kf.open ? 1 : 0 });
      const a = actD.get(k); pv = a.from + (a.to - a.from) * ease(Math.min(1, (t - kf.t) / kf.dur));
    }
    dp = pv;
    const vt = url === '/' ? +((t - pageT) % 1e9).toFixed(3) : 0;
    const state = await p.evaluate(async ([y, st, dp, vt, rings]) => {
      scrollTo(0, Math.round(y * 3) / 3);
      const side = document.querySelector('.md-side'), scrim = document.querySelector('.md-scrim'), tog = document.querySelector('.md-toggle');
      if (side) {
        side.classList.toggle('open', dp > 0.001);
        side.style.transform = `translateX(${(-104 * (1 - dp)).toFixed(3)}%)`;
        side.scrollTop = st;
        if (scrim) { scrim.classList.toggle('on', dp > 0.001); scrim.style.opacity = dp.toFixed(3); scrim.style.visibility = dp > 0.001 ? 'visible' : 'hidden'; }
        if (tog) { const w = side.getBoundingClientRect().width; tog.style.left = (dp * (w - 16)).toFixed(1) + 'px'; }
      }
      if (vt) {
        for (const v of document.querySelectorAll('video')) {
          const r = v.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight || !v.duration) continue;
          const want = vt % v.duration;
          if (Math.abs(v.currentTime - want) > 0.004) { await new Promise(res => { const done = () => { v.removeEventListener('seeked', done); res(); }; v.addEventListener('seeked', done); v.currentTime = want; setTimeout(done, 700); }); }
        }
      }
      const out = [];
      for (const rg of rings) { const e = document.querySelectorAll(rg.sel)[rg.i || 0]; if (!e) { out.push(null); continue; } const r = e.getBoundingClientRect(); out.push([+r.x.toFixed(1), +r.y.toFixed(1), +r.width.toFixed(1), +r.height.toFixed(1)]); }
      const hv = [...document.querySelectorAll('video')].some(v => { const r = v.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight && v.duration; });
      return { rings: out, hv };
    }, [y, sideTop, dp, vt, S.rings.filter(r => t >= r.t0 - 0.05 && t <= r.t1 + 0.05)]);
    const active = S.rings.map((r, i) => [r, i]).filter(([r]) => t >= r.t0 - 0.05 && t <= r.t1 + 0.05);
    const rr = active.map(([r, i], k) => state.rings[k] ? { i, box: state.rings[k] } : null).filter(Boolean);
    for (const tp of S.taps) if (Math.abs(tp.t - t) < 0.5 / FPS) {
      const c = await p.evaluate(tp => { const e = document.querySelectorAll(tp.sel)[tp.i || 0]; if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }, tp);
      if (c) taps.push({ t: tp.t, x: +c[0].toFixed(1), y: +c[1].toFixed(1) });
    }
    const key = [calcKey, url, Math.round(y * 3), dp.toFixed(3), Math.round(sideTop * 3), state.hv ? vt : 0].join('|');
    const file = path.join(OUT, `f${String(f).padStart(5, '0')}.jpg`);
    if (fs.existsSync(file)) fs.unlinkSync(file);
    if (key === lastKey && lastFile) fs.linkSync(lastFile, file);
    else { await p.screenshot({ path: file, type: 'jpeg', quality: 88 }); lastKey = key; lastFile = file; }
    frames.push({ f, url, rings: rr });
    if (f % 150 === 0) console.log('frame', f, 't', t.toFixed(2), url, 'y', Math.round(y));
  }
  fs.writeFileSync(path.join(OUT, `overlay_${fFrom}_${fTo}.json`), JSON.stringify({ fps: FPS, vw: VW, vh: VH, dpr: DPR, f0: fFrom, f1: fTo, frames, taps }));
  console.log('done', fFrom, fTo); await b.close();
})();
