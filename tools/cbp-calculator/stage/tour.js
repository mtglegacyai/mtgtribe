/* The ClickBaitPays calculator tutorial (copied from tools/cbp-tour): every element is a pure function of time t (seconds), so any frame renders on its own.
   window.TL (timeline: paragraphs and words), window.SCR (shot list), window.OV (rings and taps measured by record.js),
   window.CH (caption chunks), window.REC (recorded frame range). window.R(t) draws frame t; window.SFX lists the sounds. */
(function () {
'use strict';
const TL = window.TL, SCR = window.SCR, OV = window.OV, CH = window.CH, REC = window.REC;
const FPS = 30, K = 760 / 390, TOTAL = TL.total;
const P = {}; TL.paras.forEach(p => P[p.id] = p);
const norm = w => w.toLowerCase().replace(/[^\w']/g, '');
function cue(id, word, n = 1, d = 0) { let k = 0; for (const w of P[id].words) if (norm(w.w).startsWith(word)) { if (++k === n) return w.t0 + d; } throw new Error('cue ' + id + ' ' + word); }
const T = (id, d = 0) => P[id].t0 + d, E = (id, d = 0) => P[id].t1 + d;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eb = x => { x = cl(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
function win(t, a, b, fi = .35, fo = .35) { if (t < a || t > b) return 0; return Math.min(fi > 0 ? eo((t - a) / fi) : 1, fo > 0 ? eo((b - t) / fo) : 1); }
function pop(t, t0, d = .45) { const q = (t - t0) / d; if (q < 0) return { o: 0, s: .55 }; return { o: eo(q * 1.7), s: .55 + .45 * eb(q) }; }
const $ = s => document.querySelector(s);
const SFX = window.SFX = [];
const snd = (name, t, gain = 1) => { if (t >= 0 && t <= TOTAL) SFX.push({ name, t: +t.toFixed(3), gain }); };
function ic(n, cls = 'ic') {
  const I = window.ICONS[n]; if (!I) return '';
  return I.t === 'b' ? `<svg class="${cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${I.d}"/></svg>`
    : `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I.d}</svg>`;
}
document.querySelectorAll('svg[data-i]').forEach(s => { s.outerHTML = ic(s.dataset.i, s.getAttribute('class') || 'ic'); });
const el = (parent, html, css) => { const d = document.createElement('div'); d.className = 'abs'; if (css) d.style.cssText = css; d.innerHTML = html; parent.appendChild(d); return d; };
function put(e, o) {          // x, y translate; s scale; o opacity; r rotate
  if (!e) return; e.style.opacity = (o.o == null ? 1 : o.o).toFixed(3);
  e.style.transform = `translate(${(o.x || 0).toFixed(1)}px,${(o.y || 0).toFixed(1)}px) scale(${(o.s == null ? 1 : o.s).toFixed(4)}) rotate(${(o.r || 0).toFixed(2)}deg)`;
  e.style.visibility = (o.o == null || o.o > .002) ? 'visible' : 'hidden';
}
const rnd = seed => { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };

// ------------------------------------------------------------------ the big windows
const tIn = SCR.span[0], tOut = SCR.span[1], tEnd = E('bye', .25);
const SC = $('#scenes');
const scenes = [];
function scene(name, a, b, build, update) { const root = el(SC, '', 'left:0;top:0;width:1080px;height:1920px'); root.className = 'sc'; const s = { name, a, b, root, ui: build(root) }; s.update = update; scenes.push(s); return s; }
const bigline = (root, html, y, cls = 'big', extra = '') => el(root, `<div class="${cls}" style="${extra}">${html}</div>`, `left:0;top:${y}px;width:1080px;text-align:center`);
const chipAt = (root, html, y) => el(root, `<span class="chip" style="font-size:34px;padding:18px 30px">${html}</span>`, `left:0;top:${y}px;width:1080px;display:flex;justify-content:center`);

// burst of gold particles (deterministic)
function burst(root, x, y, n, seed, colors = ['#ffd98e', '#f2ad3c', '#fff4d8', '#c9ff4d']) {
  const r = rnd(seed), ps = [];
  for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, v = 260 + r() * 520, sz = 8 + r() * 14; const d = el(root, '', `left:${x}px;top:${y}px;width:${sz}px;height:${sz}px;border-radius:${r() < .5 ? '50%' : '3px'};background:${colors[i % colors.length]};box-shadow:0 0 12px rgba(242,173,60,.7)`); ps.push({ d, a, v, rot: r() * 720 - 360 }); }
  return (t, t0) => { const q = t - t0; for (const p of ps) { if (q < 0 || q > 1.2) { p.d.style.visibility = 'hidden'; continue; } const k = eo(q / 1.1); put(p.d, { x: Math.cos(p.a) * p.v * k, y: Math.sin(p.a) * p.v * k + 220 * q * q, o: 1 - cl((q - .55) / .6), r: p.rot * q }); } };
}

// greeting (frame 0 reads as the cover: the hook, the logo, the address)
// greeting (frame 0 reads as the cover: the hook, the logo, the calculator)
scene('hi', 0, T('welcome', -.12), root => {
  const logo = el(root, '<div class="disc" style="width:330px;height:330px"><img src="cbp-logo.png" alt=""></div>', 'left:375px;top:360px');
  const hook = el(root, '', 'left:0;top:800px;width:1080px');
  hook.innerHTML = '<div class="big st" style="text-align:center;font-size:92px">Level 1 to</div><div class="big gt" style="text-align:center;margin-top:14px;font-size:132px">Level 7</div>';
  const hookc = chipAt(root, ic('calculator') + 'The ClickBaitPays calculator, step by step', 1150);
  const name = el(root, '<div class="gd" style="font:900 170px/.9 var(--f-d);text-align:center">MTG</div><div class="mono" style="text-align:center;font-size:30px;color:var(--sig);margin-top:26px">Your Digital Architect</div>', 'left:0;top:840px;width:1080px');
  const thx = chipAt(root, '❤️ Thank you for watching', 1170);
  return { logo, hook, hookc, name, thx };
}, (s, t) => {
  const u = s.ui, tn = cue('hi', 'mtg', 1, -.15);
  put(u.logo, { o: 1, s: .96 + .04 * Math.sin(t * 1.6) });
  const ho = t < tn ? 1 : 1 - eo((t - tn) / .35);
  put(u.hook, { o: ho, y: (1 - ho) * -30 }); put(u.hookc, { o: ho });
  const pn = pop(t, tn + .1, .5); put(u.name, { o: pn.o, s: pn.s });
  const pt = pop(t, cue('hi', 'thank'), .45); put(u.thx, { o: pt.o, s: pt.s });
});
snd('whoosh', cue('hi', 'mtg', 1, -.05)); snd('pop', cue('hi', 'thank'), .7);

scene('welcome', T('welcome', -.18), T('what', -.12), root => {
  const logo = el(root, '<div class="disc" style="width:230px;height:230px"><img src="cbp-logo.png" alt=""></div>', 'left:425px;top:400px');
  const l1 = bigline(root, 'Welcome <span class="ej">🤝</span>', 720, 'mid st');
  const l2 = bigline(root, 'Plan before', 840, 'big gt', 'font-size:96px');
  const l3 = bigline(root, 'you spend', 960, 'big gt', 'font-size:96px');
  const c = chipAt(root, '👏 Exactly what smart members do', 1130);
  const b = burst(root, 540, 960, 34, 7, ['#7df4ff', '#00e5ff', '#ff4dd8', '#ffffff']);
  return { logo, l1, l2, l3, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('welcome', -.1), .5), b2 = pop(t, cue('welcome', 'plan'), .5), b3 = pop(t, cue('welcome', 'spend'), .5);
  put(u.logo, { o: a.o, s: a.s }); put(u.l1, { o: a.o, y: (1 - a.o) * 30 }); put(u.l2, { o: b2.o, s: b2.s }); put(u.l3, { o: b3.o, s: b3.s });
  const c = pop(t, cue('welcome', 'smart'), .45); put(u.c, { o: c.o, s: c.s }); u.b(t, cue('welcome', 'smart'));
});
snd('whoosh', T('welcome', -.15)); snd('pop', cue('welcome', 'plan'), .8); snd('pop', cue('welcome', 'smart'), .9);

// what ClickBaitPays is, then the punchline
const WHAT = [['🔗', 'Promote any link', ['what', 'promote']], ['👀', 'Real people see it', ['what', 'real']], ['💵', 'Get paid in USDT to view ads', ['what', 'paid']]];
scene('what', T('what', -.16), T('outline', -.12), root => {
  const k = chipAt(root, ic('sparkles') + 'What is ClickBaitPays?', 330);
  const lst = el(root, '', 'left:90px;top:520px;width:900px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = WHAT.map(r => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const p1 = bigline(root, 'Got a link?', 1060, 'big st');
  const p2 = bigline(root, 'Get it seen.', 1190, 'big gt');
  const b = burst(root, 540, 1250, 40, 31, ['#7df4ff', '#00e5ff', '#ff4dd8', '#ffffff']);
  return { k, rows, p1, p2, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('what', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...WHAT[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const g = pop(t, cue('what', 'got'), .45), e = pop(t, cue('what', 'get', 2), .5);
  put(u.p1, { o: g.o, s: g.s }); put(u.p2, { o: e.o, s: e.s }); u.b(t, cue('what', 'seen'));
});
snd('whoosh', T('what', -.12)); WHAT.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('what', 'got'), .8); snd('pop', cue('what', 'seen'), 1.1);

const OUTLINE = [['🔎', 'Where to find it', ['outline', 'where']], ['❓', 'Its 4 questions', ['outline', 'four']], ['📊', 'What every result means', ['outline', 'result']],
  ['🪜', 'Level 1 to Level 7', ['outline', 'level']], ['📅', 'Campaigns a week apart', ['outline', 'week']]];
scene('outline', T('outline', -.16), T('map', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:18px">Step by step</div>', 'left:0;top:300px;width:1080px');
  const lst = el(root, '', 'left:90px;top:520px;width:900px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = OUTLINE.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.style.fontSize = '46px'; d.innerHTML = `<span class="n">${i + 1}</span><span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const pz = chipAt(root, ic('pause') + 'Pause any step and follow along', 1360);
  return { k, rows, pz };
}, (s, t) => {
  const u = s.ui; const a = pop(t, T('outline', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...OUTLINE[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const z = pop(t, cue('pause', 'pause'), .45); put(u.pz, { o: z.o, s: z.s });
});
snd('whoosh', T('outline', -.12)); OUTLINE.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('pause', 'pause'), .7);

// the everyday picture: a map app (the route and the arrival time, before you leave); where it stops
const MAPR = [['💵', "What you'll pay", ['map', 'pay']], ['👆', "How many ads you'll click", ['map', 'click']], ['📅', 'The day it reaches your balance', ['map', 'day']]];
scene('map', T('map', -.16), tIn + .15, root => {
  const card = el(root, `<div class="glass" style="width:860px;height:330px;position:relative;overflow:hidden">
    <svg viewBox="0 0 860 330" width="860" height="330" style="position:absolute;inset:0">
      <defs><pattern id="mg" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="rgba(125,244,255,.08)" stroke-width="2"/></pattern></defs>
      <rect width="860" height="330" fill="url(#mg)"/>
      <path d="M130 40v250M330 0v330M560 40v290M0 120h860M0 250h860" stroke="rgba(255,255,255,.07)" stroke-width="18"/>
      <path id="mroute" d="M120 250 C 220 250, 240 120, 340 120 S 520 250, 600 200 S 700 90, 740 90" fill="none" stroke="#00e5ff" stroke-width="12" stroke-linecap="round" style="filter:drop-shadow(0 0 10px rgba(0,229,255,.8))"/>
      <circle cx="120" cy="250" r="20" fill="#c9ff4d"/><circle cx="120" cy="250" r="8" fill="#0d1400"/>
    </svg>
    <div class="mpin" style="position:absolute;left:712px;top:22px;font-size:64px">📍</div>
    <div class="meta chip" style="position:absolute;left:28px;top:24px;font-size:30px">🕒 Arrive 08:42</div></div>`, 'left:110px;top:300px');
  const l = bigline(root, 'Like a map app', 690, 'mid gt');
  const lst = el(root, '', 'left:110px;top:810px;width:860px'); lst.className = 'abs list'; lst.style.position = 'absolute'; lst.style.gap = '18px';
  const rows = MAPR.map(r => { const d = document.createElement('div'); d.className = 'row'; d.style.cssText = 'font-size:42px;padding:24px 30px'; d.innerHTML = `<span class="em" style="font-size:46px">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const stop = el(root, `<div class="glass" style="padding:26px 34px;border-radius:28px;box-shadow:inset 0 0 0 2px rgba(255,216,102,.55),0 20px 50px rgba(0,0,0,.5)">
    <div class="mono" style="font-size:22px;color:var(--gold)">Where the picture stops</div>
    <div class="s1" style="font:800 40px/1.2 var(--f-b);margin-top:14px">🚗 A map can't drive for you</div>
    <div class="s2" style="font:800 40px/1.2 var(--f-b);margin-top:10px">🖱️ The calculator can't click for you</div></div>`, 'left:110px;top:1270px;width:860px');
  return { card, l, rows, stop, route: card.querySelector('#mroute'), pin: card.querySelector('.mpin'), meta: card.querySelector('.meta'), s1: stop.querySelector('.s1'), s2: stop.querySelector('.s2') };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('map', -.1), .5); put(u.card, { o: a.o, s: a.s });
  const L = 900, q = eo((t - cue('map', 'route')) / 1.2); u.route.setAttribute('stroke-dasharray', `${(L * cl(q)).toFixed(1)} ${L}`);
  const pp = pop(t, cue('map', 'arrive'), .45); u.pin.style.opacity = pp.o; u.pin.style.transform = `scale(${pp.s}) translateY(${(1 - pp.o) * -30}px)`;
  u.meta.style.opacity = pp.o;
  const b = pop(t, cue('map', 'calculator', 2), .45); put(u.l, { o: b.o, s: b.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...MAPR[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const w = pop(t, cue('map', 'where'), .45); put(u.stop, { o: w.o, s: w.s });
  u.s1.style.opacity = pop(t, cue('map', 'drive', 1, -.4), .4).o; u.s2.style.opacity = pop(t, cue('map', 'calculator', 3, -.2), .4).o;
});
snd('whoosh', T('map', -.12)); snd('tick', cue('map', 'arrive')); MAPR.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('map', 'where'), .7);

// ------------------------------------------------------------------ the phone, the steps, the address bar
const STEPS = [
  { n: '1', title: 'Find the calculator', from: 'find' }, { n: '2', title: 'Choose a level', from: 'lvl' }, { n: '3', title: 'First at this level?', from: 'first' },
  { n: '4', title: 'How many campaigns', from: 'count' }, { n: '5', title: 'First click day', from: 'date' }, { n: '6', title: 'Your results', from: 'res' },
  { n: '?', k: 'Did you know?', title: 'Once per level', from: 'dyk1', good: true }, { n: '7', title: 'Level 1 to Level 7', from: 'levels' },
  { n: 'i', k: 'How to read it', title: "Platform figures", from: 'honest', good: true }, { n: '8', title: 'Staggering', from: 'stag' },
  { n: '9', title: 'Get started', from: 'streams' }];
STEPS.forEach((s, i) => { s.t = i === 0 ? tIn + .2 : T(s.from, -.25); s.at = s.good ? +STEPS[i - 1].n : +s.n; if (i) snd('whoosh', s.t, .8); });
const NSTEP = 9;
const dots = $('#dots'); for (let i = 0; i < NSTEP; i++) dots.appendChild(document.createElement('i'));
const PAGES = SCR.pages.map(g => ({ t: g.t, url: '<b>clickbaitpaysus.com</b><span>' + g.url.replace(/\/$/, '') + '</span>' }));
const ADDR = [[cue('find', 'clickbait'), 2.4]].concat(SCR.pages.slice(1).map(g => [g.t, 2.2]));
ADDR.forEach(a => snd('tick', a[0], .6));
const HIDE = SCR.hide || [];

const ovf = OV.frames, taps = OV.taps || [];
taps.forEach(tp => snd('click', tp.t, 1));
const svg = $('#ov');
function ringsAt(t, f) {
  let h = '';
  const fr = ovf[f] || ovf[Math.max(REC.f0, Math.min(REC.f1, f))] || [];
  for (const r of fr) {
    const m = SCR.rings[r.i]; const a = win(t, m.t0, m.t1, .22, .25); if (a <= 0) continue;
    const [x, y, w, hh] = r.box, p = m.pad || 6, dr = eo((t - m.t0) / .45), L = 2 * (w + hh + 4 * p);
    const pl = 1 + .035 * Math.sin((t - m.t0) * 6);
    const cx = x + w / 2, cy = y + hh / 2, W2 = (w + 2 * p) * pl, H2 = (hh + 2 * p) * pl;
    h += `<rect x="${(cx - W2 / 2).toFixed(1)}" y="${(cy - H2 / 2).toFixed(1)}" width="${W2.toFixed(1)}" height="${H2.toFixed(1)}" rx="12" fill="rgba(201,255,77,.07)" stroke="#c9ff4d" stroke-width="2.4" opacity="${a.toFixed(3)}" stroke-dasharray="${(L * dr).toFixed(1)} ${L}" style="filter:drop-shadow(0 0 6px rgba(201,255,77,.85))"/>`;
  }
  for (const tp of taps) {
    const q = t - tp.t; if (q < -.5 || q > .8) continue;
    const pre = cl((q + .5) / .3), press = q < 0 ? 1 : q < .12 ? 1 - q / .12 * .25 : .75 + .25 * cl((q - .12) / .2), fade = q > .35 ? 1 - cl((q - .35) / .45) : 1;
    h += `<circle cx="${tp.x}" cy="${tp.y}" r="${(13 * press).toFixed(2)}" fill="rgba(255,255,255,.82)" stroke="#c9ff4d" stroke-width="2.5" opacity="${(pre * fade).toFixed(3)}"/>`;
    if (q >= 0) h += `<circle cx="${tp.x}" cy="${tp.y}" r="${(14 + 40 * eo(q / .6)).toFixed(2)}" fill="none" stroke="#c9ff4d" stroke-width="${(3 * (1 - cl(q / .7))).toFixed(2)}" opacity="${(1 - cl(q / .7)).toFixed(3)}"/>`;
  }
  svg.innerHTML = h;
}
function zoomAt(t) {
  let s = 1, x = 195, y = 322;
  for (const z of SCR.zoom) { if (z.t > t) break; const q = z.dur > 0 ? eio((t - z.t) / z.dur) : 1; s = s + (z.s - s) * q; x = x + (z.x - x) * q; y = y + (z.y - y) * q; }
  return { s, x, y };
}



// ------------------------------------------------------------------ full-screen scenes in the middle of the phone part (they cover the phone: SCR.hide)
const MID = $('#mid');
function mscene(name, a, b, build, update) { const s = scene(name, a, b, build, update); MID.appendChild(s.root); s.root.classList.add('mid-sc'); return s; }
const CB0 = ['#7df4ff', '#00e5ff', '#ff4dd8', '#ffffff'];

// Did you know? More clicks a day at every level (the platform's own figures, LEVELS in build.py)
const CLK = [3, 3, 3, 5, 6, 10, 20];
mscene('dyk2', T('dyk2', -.15), T('honest', -.15), root => {
  const k = chipAt(root, '💡 Did you know?', 300);
  const h1 = bigline(root, 'More clicks', 440, 'big st', 'font-size:90px'); const h2 = bigline(root, 'a day, too', 550, 'big gt', 'font-size:90px');
  const base = 1260, maxH = 520, bw = 96, gap = 34, x0 = (1080 - (7 * bw + 6 * gap)) / 2;
  const bars = CLK.map((c, i) => {
    const d = el(root, `<div class="bv" style="position:absolute;left:0;bottom:0;width:${bw}px;height:${Math.round(maxH * c / 20)}px;border-radius:18px 18px 8px 8px;background:linear-gradient(180deg,#b8faff,#00e5ff 55%,#7a2bd6);box-shadow:0 0 26px rgba(0,229,255,.35);transform-origin:50% 100%"></div>
      <div class="bn" style="position:absolute;left:0;width:${bw}px;bottom:${Math.round(maxH * c / 20) + 14}px;text-align:center;font:900 44px/1 var(--f-d)">${c}</div>
      <div style="position:absolute;left:0;width:${bw}px;top:18px;text-align:center;font:800 26px/1.1 var(--f-b);color:var(--muted)">L${i + 1}</div>`, `left:${x0 + i * (bw + gap)}px;top:${base}px;width:${bw}px;height:0`);
    return d;
  });
  const ax = el(root, '<div class="mono" style="text-align:center;font-size:22px;color:var(--gold-hi)">Clicks a day, Level 1 to Level 7</div>', 'left:0;top:1330px;width:1080px');
  const c = chipAt(root, '👀 Your ad is seen by advertisers at your level', 1420);
  const b = burst(root, x0 + 6 * (bw + gap) + bw / 2, base - maxH, 30, 77, CB0);
  return { k, h1, h2, bars, ax, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('dyk2', -.1), .45); put(u.k, { o: a.o, s: a.s });
  const h = pop(t, cue('dyk2', 'more', 2), .45); put(u.h1, { o: h.o, s: h.s }); put(u.h2, { o: h.o, s: h.s });
  const t0 = cue('dyk2', 'more', 2) + .2;
  u.bars.forEach((d, i) => {
    const q = eb(cl((t - t0 - i * .12) / .5)), on = (i === 0 && t >= cue('dyk2', '3')) || (i === 6 && t >= cue('dyk2', '20'));
    d.querySelector('.bv').style.transform = `scaleY(${(t < t0 + i * .12 ? 0 : q).toFixed(3)})`;
    d.querySelector('.bn').style.opacity = cl((t - t0 - i * .12 - .3) / .3).toFixed(3);
    d.querySelector('.bv').style.background = on ? 'linear-gradient(180deg,#fff6cc,#ffd866 55%,#e2a843)' : '';
    d.style.visibility = t >= t0 + i * .12 - .02 ? 'visible' : 'hidden';
  });
  put(u.ax, { o: cl((t - t0) / .4) });
  const c = pop(t, cue('dyk2', 'seen'), .45); put(u.c, { o: c.o, s: c.s }); u.b(t, cue('dyk2', '20'));
});
snd('whoosh', T('dyk2', -.12)); snd('pop', cue('dyk2', 'did'), .7);
CLK.forEach((c, i) => snd('tick', cue('dyk2', 'more', 2) + .2 + i * .12, .7)); snd('pop', cue('dyk2', '20'), 1); snd('pop', cue('dyk2', 'seen'), .7);

// the week grid: three campaigns a week apart (days 1, 8, 15; 12 click days, then 7 days rest; Available Balance on days 19, 26, 33)
function weekGrid(root, x, y, w, rows, label) {
  const D = 33, dx = w / D, rowH = 96, items = [];
  const g = el(root, '', `left:${x}px;top:${y}px;width:${w}px;height:${rows.length * rowH + 70}px`);
  for (let d = 1; d <= D; d += 7) { const m = document.createElement('div'); m.style.cssText = `position:absolute;left:${(d - 1) * dx}px;top:${rows.length * rowH + 14}px;font:800 24px/1 var(--f-m);color:var(--muted);white-space:nowrap`; m.textContent = 'Day ' + d; g.appendChild(m);
    const ln = document.createElement('div'); ln.style.cssText = `position:absolute;left:${(d - 1) * dx}px;top:0;width:2px;height:${rows.length * rowH}px;background:rgba(125,244,255,.12)`; g.appendChild(ln); }
  rows.forEach((r, i) => {
    const row = document.createElement('div'); row.style.cssText = `position:absolute;left:0;top:${i * rowH}px;width:${w}px;height:${rowH}px`; g.appendChild(row);
    const click = document.createElement('div'); click.style.cssText = `position:absolute;left:${(r.s - 1) * dx}px;top:18px;width:${12 * dx}px;height:58px;border-radius:14px;background:linear-gradient(90deg,#00e5ff,#7df4ff);box-shadow:0 0 18px rgba(0,229,255,.45);transform-origin:0 50%;display:flex;align-items:center;padding-left:16px;font:900 26px/1 var(--f-b);color:#05000e;white-space:nowrap`; click.textContent = r.n;
    const rest = document.createElement('div'); rest.style.cssText = `position:absolute;left:${(r.s + 11) * dx}px;top:18px;width:${7 * dx}px;height:58px;border-radius:14px;background:repeating-linear-gradient(135deg,rgba(255,0,255,.28) 0 10px,rgba(255,0,255,.14) 10px 20px);box-shadow:inset 0 0 0 2px rgba(255,77,216,.5);transform-origin:0 50%`;
    const pin = document.createElement('div'); pin.style.cssText = `position:absolute;left:${(r.s + 18) * dx - 26}px;top:10px;width:74px;height:74px;border-radius:50%;display:grid;place-items:center;font:900 26px/1 var(--f-d);color:#1a1000;background:linear-gradient(180deg,#fff6cc,#ffd866 55%,#e2a843);box-shadow:0 0 24px rgba(255,216,102,.7)`; pin.textContent = r.s + 18;
    row.appendChild(click); row.appendChild(rest); row.appendChild(pin); items.push({ click, rest, pin });
  });
  const lg = el(root, `<span style="display:inline-flex;gap:26px;font:700 24px/1 var(--f-b);color:var(--muted)"><span><i style="display:inline-block;width:26px;height:16px;border-radius:5px;background:#00e5ff;margin-right:10px"></i>12 click days</span><span><i style="display:inline-block;width:26px;height:16px;border-radius:5px;background:rgba(255,0,255,.4);margin-right:10px"></i>7 day rest</span><span><i style="display:inline-block;width:16px;height:16px;border-radius:50%;background:#ffd866;margin-right:10px"></i>${label}</span></span>`, `left:${x}px;top:${y + rows.length * rowH + 60}px;width:${w}px;display:flex;justify-content:center`);
  return { g, items, lg };
}
function growRow(it, t, t0) {
  const a = eo((t - t0) / .55), b = eo((t - t0 - .45) / .4), c = pop(t, t0 + .8, .4);
  it.click.style.transform = `scaleX(${cl(a).toFixed(3)})`; it.click.style.opacity = t < t0 ? 0 : 1;
  it.rest.style.transform = `scaleX(${cl(b).toFixed(3)})`; it.rest.style.opacity = t < t0 + .45 ? 0 : 1;
  it.pin.style.opacity = c.o; it.pin.style.transform = `scale(${c.s})`;
}
const STAG = [{ s: 1, n: 'Campaign 1' }, { s: 8, n: 'Campaign 2' }, { s: 15, n: 'Campaign 3' }];
mscene('sres', T('sres', -.15), T('sall', -.15), root => {
  const k = chipAt(root, '📅 Your plan: a week apart', 290);
  const wg = weekGrid(root, 70, 440, 940, STAG, 'Reaches your balance');
  const al = chipAt(root, '✅ One is always running', 940);
  const ch = el(root, '<span class="chip">💸 Withdraw</span><span class="chip">🤝 Pay It Forward</span><span class="chip">🔁 Next campaign</span>', 'left:0;top:1080px;width:1080px;display:flex;justify-content:center;gap:18px');
  const nd = chipAt(root, '💳 From your Available Balance: no new deposit', 1210);
  return { k, wg, al, ch, nd, cs: [...ch.children] };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('sres', -.1), .45); put(u.k, { o: a.o, s: a.s });
  const tw = [T('sres', -.05), cue('sres', 'campaign'), cue('sres', 'every')];
  u.wg.items.forEach((it, i) => growRow(it, t, tw[i])); put(u.wg.lg, { o: cl((t - T('sres')) / .5) });
  const al = pop(t, cue('sres', 'always'), .45); put(u.al, { o: al.o, s: al.s });
  put(u.ch, { o: 1 }); [cue('sres', 'withdraw'), cue('sres', 'pay'), cue('sres', 'start')].forEach((c, i) => { const p = pop(t, c, .4); u.cs[i].style.opacity = p.o; u.cs[i].style.transform = `scale(${p.s})`; });
  const nd = pop(t, cue('sres', 'deposit', 1, -.5), .45); put(u.nd, { o: nd.o, s: nd.s });
});
snd('whoosh', T('sres', -.12)); [T('sres', -.05), cue('sres', 'campaign'), cue('sres', 'every')].forEach(c => snd('tick', c + .8, .8));
snd('pop', cue('sres', 'always'), .9); ['withdraw', 'pay', 'start'].forEach(w => snd('tick', cue('sres', w)));

// the same three campaigns, two ways
mscene('sbest', T('sbest', -.15), T('good', -.15), root => {
  const h = bigline(root, 'Same 3 campaigns', 280, 'mid st');
  const p1 = el(root, '<div class="mono" style="font-size:24px;color:var(--muted)">All on one day</div>', 'left:70px;top:420px;width:940px');
  const w1 = weekGrid(root, 70, 470, 940, [{ s: 1, n: 'Campaign 1' }, { s: 1, n: 'Campaign 2' }, { s: 1, n: 'Campaign 3' }], 'Balance');
  const n1 = el(root, '<span class="chip" style="box-shadow:inset 0 0 0 1.5px rgba(255,77,216,.6)">😴 Then nothing running</span>', 'left:700px;top:572px');
  const p2 = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi)">Staggered, a week apart</div>', 'left:70px;top:920px;width:940px');
  const w2 = weekGrid(root, 70, 970, 940, STAG, 'Balance');
  const c = chipAt(root, '🎵 A steady rhythm, one week at a time', 1420);
  const v = chipAt(root, '🎬 My staggering video: the Compensation Plan page', 1520);
  return { h, p1, w1, n1, p2, w2, c, v };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('sbest', -.1), .45); put(u.h, { o: a.o, s: a.s }); put(u.p1, { o: a.o });
  u.w1.items.forEach((it, i) => growRow(it, t, T('sbest') + i * .1)); put(u.w1.lg, { o: 0 });
  const n = pop(t, T('sbest', .9), .4); put(u.n1, { o: n.o, s: n.s });
  const b = pop(t, cue('sbest', 'staggered', 1, -.2), .45); put(u.p2, { o: b.o });
  u.w2.items.forEach((it, i) => growRow(it, t, cue('sbest', 'staggered', 1, -.2) + i * .35)); put(u.w2.lg, { o: b.o });
  const c = pop(t, cue('sbest', 'steady'), .45); put(u.c, { o: c.o, s: c.s });
  const v = pop(t, cue('sbest', 'video'), .45); put(u.v, { o: v.o, s: v.s });
});
snd('whoosh', T('sbest', -.12)); snd('pop', cue('sbest', 'steady'), .8); snd('pop', cue('sbest', 'video'), .7);

const GOOD = [['🪜', 'Start on any level', ['good', 'any']], ['🔀', 'Any mix of levels', ['good', 'mix']], ['➕', 'One level at a time, then add them up', ['good', 'add']]];
mscene('good', T('good', -.15), T('tips', -.12), root => {
  const k = chipAt(root, '💡 Good to know', 380);
  const lst = el(root, '', 'left:90px;top:560px;width:900px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = GOOD.map(r => { const d = document.createElement('div'); d.className = 'row'; d.style.fontSize = '46px'; d.innerHTML = `<span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  return { k, rows };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('good', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...GOOD[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
});
snd('whoosh', T('good', -.12)); GOOD.forEach(r => snd('tick', cue(...r[2])));

const TIPS = [['📸', 'Screenshot your plan', ['tips', 'screenshot']], ['⏰', 'A reminder on your phone', ['tips', 'reminder']]];
mscene('tips', T('tips', -.12), T('all', -.12), root => {
  const k = bigline(root, '2 smart tips', 420, 'mid gt');
  const lst = el(root, '', 'left:90px;top:600px;width:900px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = TIPS.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="n">${i + 1}</span><span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const c = chipAt(root, '📅 Never miss a click day', 1000);
  return { k, rows, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('tips', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...TIPS[i][2]), .42); put(d, { o: p.o, y: (1 - p.o) * 40 }); });
  const c = pop(t, cue('tips', 'never'), .45); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('tips', -.12)); TIPS.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('tips', 'never'), .7);

const ALL = [['🏗️', 'Builders', ['all', 'builders']], ['🙅', 'Never recruit', ['all', 'recruit']], ['📱', 'Post every day', ['all', 'post']], ['🤫', 'Never post', ['all', 'post', 2]]];
mscene('all', T('all', -.12), T('streams', -.15), root => {
  const k = bigline(root, 'For everyone', 420, 'big gt', 'font-size:96px');
  const g = el(root, '', 'left:110px;top:620px;width:860px;display:grid;grid-template-columns:1fr 1fr;gap:24px');
  const cs = ALL.map(r => { const d = document.createElement('div'); d.className = 'row'; d.style.cssText = 'font-size:42px;flex-direction:column;gap:14px;padding:34px 20px;text-align:center'; d.innerHTML = `<span style="font-size:74px">${r[0]}</span><span>${r[1]}</span>`; g.appendChild(d); return d; });
  return { k, cs };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('all', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.cs.forEach((d, i) => { const p = pop(t, cue(...ALL[i][2]), .4); d.style.opacity = p.o; d.style.transform = `scale(${p.s})`; });
});
snd('whoosh', T('all', -.12)); ALL.forEach(r => snd('tick', cue(...r[2])));


// ------------------------------------------------------------------ after the calculator: recap, next video, the ClickBaitPays series ending
const CB = ['#7df4ff', '#00e5ff', '#ff4dd8', '#ffffff'];
const RECAP = [['🔎', 'Where to find the calculator', ['recap', 'where']], ['❓', 'Its 4 questions', ['recap', 'four']], ['📊', 'What every result means', ['recap', 'result']],
  ['🪜', 'Level 1 to Level 7', ['recap', 'level']], ['📅', '3 campaigns, a week apart', ['recap', 'three']]];
scene('recap', tOut - .15, T('next', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:18px">You learned</div>', 'left:0;top:380px;width:1080px');
  const lst = el(root, '', 'left:70px;top:600px;width:940px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = RECAP.map(r => { const d = document.createElement('div'); d.className = 'row'; d.style.fontSize = '44px'; d.innerHTML = `<span class="em">${r[0]}</span><span>${r[1]}</span><span class="tk">${ic('check')}</span>`; lst.appendChild(d); return d; });
  return { k, rows };
}, (s, t) => {
  const u = s.ui, a = pop(t, tOut, .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const c = cue(...RECAP[i][2]); const p = pop(t, Math.min(c - .6, tOut + .25 + i * .18), .4); put(d, { o: p.o, x: (1 - p.o) * 60 }); const tk = d.querySelector('.tk'); const q = pop(t, c, .35); tk.style.opacity = q.o; tk.style.transform = `scale(${q.s})`; });
});
snd('whoosh', tOut - .1); RECAP.forEach(r => snd('tick', cue(...r[2])));

const NEXT = [['🛒', 'Buy your first campaign', ['next', 'buy']], ['⚡', 'Activate the level', ['next', 'activate']], ['👣', 'Step by step', ['next', 'step']]];
scene('next', T('next', -.16), T('save', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In the next video</div><div class="mid gt" style="text-align:center;margin-top:18px">Your first campaign</div>', 'left:0;top:400px;width:1080px');
  const lst = el(root, '', 'left:110px;top:660px;width:860px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = NEXT.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="n">${i + 1}</span><span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const c = chipAt(root, ic('book-open') + 'Tutorials: Your First Campaign', 1240);
  return { k, rows, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('next', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...NEXT[i][2]), .42); put(d, { o: p.o, y: (1 - p.o) * 40 }); });
  const c = pop(t, cue('next', 'step', 1, .3), .45); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('next', -.12)); NEXT.forEach(r => snd('tick', cue(...r[2])));

scene('save', T('save', -.16), T('teach', -.1), root => {
  const sh = el(root, `<div style="width:200px;height:200px;border-radius:50%;display:grid;place-items:center;color:#05000e;background:linear-gradient(180deg,#b8faff,#00e5ff);box-shadow:0 0 60px rgba(0,229,255,.6)">${ic('bookmark', 'ic" style="width:100px;height:100px')}</div>`, 'left:440px;top:470px');
  const l1 = bigline(root, 'Save this video', 780, 'big st', 'font-size:84px');
  const l2 = bigline(root, '& share it', 900, 'big gt', 'font-size:84px');
  const c = chipAt(root, ic('share-2') + 'With someone who\'s ready to start', 1080);
  return { sh, l1, l2, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('save', 'save'), .45), b = pop(t, cue('save', 'share'), .45), c = pop(t, cue('save', 'someone'), .45);
  put(u.sh, { o: a.o, s: a.s }); put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('save', -.12)); snd('pop', cue('save', 'save'), .8); snd('pop', cue('save', 'share'), .8);

scene('teach', T('teach', -.12), T('pays', -.1), root => {
  const l1 = bigline(root, 'We learn best', 640, 'big st', 'font-size:88px');
  const l2 = bigline(root, 'when we teach', 770, 'big gt', 'font-size:88px');
  const l3 = bigline(root, 'others', 900, 'big gt', 'font-size:120px');
  const b = burst(root, 540, 960, 34, 11, CB);
  return { l1, l2, l3, b };
}, (s, t) => {
  const u = s.ui; const a = pop(t, cue('teach', 'we'), .45), b = pop(t, cue('teach', 'teach'), .5), c = pop(t, cue('teach', 'others'), .5);
  put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); put(u.l3, { o: c.o, s: c.s }); u.b(t, cue('teach', 'others'));
});
snd('whoosh', T('teach', -.1)); snd('pop', cue('teach', 'others'), 1);

scene('pays', T('pays', -.12), T('quote', -.1), root => {
  const l1 = bigline(root, 'It pays to', 590, 'mid st');
  const l2 = bigline(root, 'Pay attention', 700, 'big gt', 'font-size:96px');
  const l3 = bigline(root, '& take', 860, 'mid st');
  const l4 = bigline(root, 'ACTION', 960, 'big gt', 'font-size:190px');
  const b = burst(root, 540, 1070, 40, 19, CB);
  return { l1, l2, l3, l4, b };
}, (s, t) => {
  const u = s.ui; const q = [pop(t, cue('pays', 'it')), pop(t, cue('pays', 'pay', 2)), pop(t, cue('pays', 'take')), pop(t, cue('pays', 'action'), .5)];
  [u.l1, u.l2, u.l3, u.l4].forEach((e, i) => put(e, { o: q[i].o, s: q[i].s })); u.b(t, cue('pays', 'action'));
});
snd('whoosh', T('pays', -.1)); snd('pop', cue('pays', 'action'), 1.1);

// the ClickBaitPays series quote, word for word (tools/cbp/VIDEOS.md, SERIES_QUOTE)
scene('quote', T('quote', -.12), T('nfa', -.1), root => {
  const q1 = bigline(root, 'One ad.', 600, 'big st', 'font-size:120px');
  const q2 = bigline(root, 'The right person.', 760, 'big gt', 'font-size:84px');
  const q3 = bigline(root, 'The right time.', 890, 'big gt', 'font-size:84px');
  const b = burst(root, 540, 940, 36, 41, CB);
  return { q1, q2, q3, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('quote', 'one'), .45), b = pop(t, cue('quote', 'person'), .45), c = pop(t, cue('quote', 'time'), .45);
  put(u.q1, { o: a.o, s: a.s }); put(u.q2, { o: b.o, s: b.s }); put(u.q3, { o: c.o, s: c.s }); u.b(t, cue('quote', 'time'));
});
snd('whoosh', T('quote', -.1)); snd('pop', cue('quote', 'one'), .7); snd('pop', cue('quote', 'person'), .7); snd('pop', cue('quote', 'time'), 1);

scene('nfa', T('nfa', -.16), T('thanks', -.12), root => {
  const sh = el(root, `<div style="width:230px;height:230px;border-radius:50%;display:grid;place-items:center;color:#05000e;background:linear-gradient(180deg,#b8faff,#00e5ff);box-shadow:0 0 60px rgba(0,229,255,.5)">${ic('shield-check', 'ic" style="width:120px;height:120px')}</div>`, 'left:425px;top:560px');
  const l1 = bigline(root, 'None of this is', 880, 'mid st'); const l2 = bigline(root, 'financial advice', 980, 'mid gt');
  const c = chipAt(root, ic('search') + 'Always do your own research', 1150);
  return { sh, l1, l2, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('nfa', -.1), .45), b = pop(t, cue('nfa', 'financial'), .45), c = pop(t, cue('nfa', 'always'), .45);
  put(u.sh, { o: a.o, s: a.s }); put(u.l1, { o: a.o }); put(u.l2, { o: b.o, s: b.s }); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('nfa', -.12));

scene('thanks', T('thanks', -.16), T('best', -.1), root => {
  const ty = bigline(root, 'Thank you <span class="ej">❤️</span>', 470, 'big st', 'font-size:96px');
  const ch = el(root, '<span class="chip" style="font-size:34px;padding:18px 30px">👍 Like</span><span class="chip" style="font-size:34px;padding:18px 30px">🔁 Share</span><span class="chip" style="font-size:34px;padding:18px 30px">💬 Comment</span>', 'left:0;top:640px;width:1080px;display:flex;justify-content:center;gap:22px');
  const m1 = bigline(root, 'Massive action', 880, 'big gt', 'font-size:88px');
  const m2 = bigline(root, 'today <span class="ej">💪</span>', 1000, 'big gt', 'font-size:88px');
  const c = chipAt(root, '✨ To change your future', 1170);
  const b = burst(root, 540, 1000, 36, 53, CB);
  return { ty, ch, m1, m2, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('thanks', 'thank'), .45), b = pop(t, cue('thanks', 'like'), .45), m = pop(t, cue('thanks', 'massive'), .5), c = pop(t, cue('thanks', 'change'), .45);
  put(u.ty, { o: a.o, s: a.s }); put(u.ch, { o: b.o, s: b.s }); put(u.m1, { o: m.o, s: m.s }); put(u.m2, { o: m.o, s: m.s }); put(u.c, { o: c.o, s: c.s }); u.b(t, cue('thanks', 'massive'));
});
snd('whoosh', T('thanks', -.12)); snd('pop', cue('thanks', 'like'), .7); snd('pop', cue('thanks', 'massive'), 1);

scene('best', T('best', -.12), T('bye', -.1), root => {
  const l1 = bigline(root, 'I wish you nothing', 560, 'mid st'); const l2 = bigline(root, 'but the best', 650, 'mid st');
  const best = el(root, '<div class="big gt" style="text-align:center;font-size:120px">You are</div><div class="big gt" style="text-align:center;font-size:120px;margin-top:8px">the best <span class="ej">✨</span></div>', 'left:0;top:820px;width:1080px');
  const b = burst(root, 540, 960, 40, 61, CB);
  return { l1, l2, best, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('best', 'wish'), .45), b = pop(t, cue('best', 'you', 2), .5);
  put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: a.o, s: a.s }); put(u.best, { o: b.o, s: b.s }); u.b(t, cue('best', 'you', 2));
});
snd('whoosh', T('best', -.1)); snd('pop', cue('best', 'you', 2), 1);

scene('bye', T('bye', -.12), tEnd, root => {
  const sig = el(root, '<div style="font:400 104px/1 var(--f-s);color:var(--sig);text-align:center">Crypto-Regards,</div><div class="gd" style="font:900 80px/1 var(--f-d);letter-spacing:.04em;text-align:center;margin-top:26px">MTG 👑</div><div class="mono" style="text-align:center;font-size:28px;color:var(--sig);margin-top:20px">Your Digital Architect</div>', 'left:0;top:640px;width:1080px');
  const see = chipAt(root, '👋 See you on the next one', 1080);
  const hearts = []; const r = rnd(5); for (let i = 0; i < 16; i++) hearts.push({ d: el(root, '❤️', `left:${120 + r() * 840}px;top:1500px;font-size:${40 + r() * 40}px`), dl: r() * 1.2, sp: 300 + r() * 300, sw: r() * 60 - 30 });
  return { sig, see, hearts };
}, (s, t) => {
  const u = s.ui, c = pop(t, T('bye', -.1), .5), d = pop(t, cue('bye', 'see'), .45);
  put(u.sig, { o: c.o, y: (1 - c.o) * 40 }); put(u.see, { o: d.o, s: d.s });
  u.hearts.forEach(h => { const q = t - T('bye') - h.dl; put(h.d, { o: q < 0 ? 0 : Math.min(1, q * 3) * (1 - cl((q - 1.6) / .6)), y: -h.sp * q, x: Math.sin(q * 3) * h.sw }); });
});
snd('whoosh', T('bye', -.12)); snd('pop', cue('bye', 'see'), .7);

const BADGES = [['tiktok', '#000'], ['youtube', '#ff0033'], ['facebook', '#1877f2'], ['telegram', '#26a5e4'], ['whatsapp', '#25d366']];
scene('end', tEnd - .1, TOTAL + 1, root => {
  const ph = el(root, '<div class="disc mtg" style="width:380px;height:380px"><img src="mtg-photo.webp" alt=""></div>', 'left:350px;top:340px');
  const l = bigline(root, 'Let\'s Get This Crypto! <span class="ej">💪</span>', 820, 'mid gd', 'font-size:62px');
  const sig = el(root, '<div style="font:800 40px/1 var(--f-b);text-align:center">MTG 👑 | Your Digital Architect</div>', 'left:0;top:940px;width:1080px');
  const url = el(root, `<span style="display:inline-flex;align-items:center;gap:16px;padding:24px 40px;border-radius:999px;font:800 46px/1 var(--f-b);color:#05000e;background:linear-gradient(180deg,#b8faff,#00e5ff 60%,#00a9c4);box-shadow:0 0 50px rgba(0,229,255,.55)">${ic('calculator', 'ic" style="width:46px;height:46px')}clickbaitpaysus.com/calculator</span>`, 'left:0;top:1050px;width:1080px;display:flex;justify-content:center');
  const row = el(root, BADGES.map(b => `<span style="width:116px;height:116px;border-radius:30px;display:grid;place-items:center;color:#fff;background:${b[1]};${b[0] === 'tiktok' ? 'box-shadow:-4px -3px 0 #25f4ee,4px 3px 0 #fe2c55' : 'box-shadow:0 12px 30px ' + b[1] + '66'}">${ic(b[0], 'ic" style="width:64px;height:64px')}</span>`).join(''), 'left:0;top:1250px;width:1080px;display:flex;justify-content:center;gap:30px');
  const h = el(root, '<div class="mono" style="text-align:center;font-size:26px;color:var(--gold-hi);letter-spacing:.14em">@mtgtribe  ·  @joinmtgtribe  ·  mtgtribe.com/group</div>', 'left:0;top:1400px;width:1080px');
  const risk = el(root, '<div style="text-align:center;font:600 26px/1.4 var(--f-b);color:var(--muted)">ClickBaitPays is an advertising platform, not an investment. Not financial advice.</div>', 'left:90px;top:1760px;width:900px');
  return { ph, l, sig, url, row, h, risk };
}, (s, t) => {
  const u = s.ui, a = pop(t, tEnd, .5), b = pop(t, tEnd + .25, .45), c = pop(t, tEnd + .45, .45), d = pop(t, tEnd + .65, .45);
  put(u.ph, { o: a.o, s: a.s }); put(u.l, { o: b.o, s: b.s }); put(u.sig, { o: b.o }); put(u.url, { o: c.o, s: c.s * (1 + .02 * Math.sin((t - tEnd) * 4)) });
  put(u.row, { o: d.o, y: (1 - d.o) * 40 }); put(u.h, { o: d.o }); put(u.risk, { o: d.o });
});
snd('whoosh', tEnd - .05); snd('pop', tEnd + .45, 1);


// ------------------------------------------------------------------ emoji pops on key words (2 s each, beside the phone or high in a scene); each fits its word
const EMO = [['here', 'free', 1, '🆓', 'r'], ['lvl', 'seven', 1, '7️⃣', 'l'], ['first', 'activation', 1, '🎟️', 'r'], ['count', '3', 2, '3️⃣', 'l'], ['date', 'day', 1, '📅', 'r'],
  ['res', 'exciting', 1, '🤩', 'r'], ['clicks', 'minutes', 1, '⏱️', 'l'], ['net', 'fee', 1, '🧾', 'l'], ['dyk1', 'once', 1, '☝️', 'r'], ['levels', 'watch', 1, '👀', 'l'],
  ['l7', 'top', 1, '🏆', 'r'], ['stag', 'power', 1, '⚡', 'r'], ['s1', 'monday', 1, '📅', 'l'], ['s2', 'no', 1, '✅', 'r'], ['sall', 'compare', 1, '⚖️', 'l'],
  ['streams', 'promote', 1, '📣', 'r'], ['copy', 'name', 1, '🌐', 'l'], ['copy', 'free', 1, '✏️', 'r'], ['join', 'free', 2, '🆓', 'l']];
const emo = $('#emo');
const EM = EMO.map(e => { const t0 = cue(e[0], e[1], e[2]); const d = el(emo, e[3], ''); d.className = 'e'; snd('pop', t0, .55); return { t0, d, side: e[4] }; });

// ------------------------------------------------------------------ captions
const capln = $('#capln'), capbox = $('#capbox');
let capIdx = -2;
function captions(t) {
  if (t > tEnd - .05) { put($('#cap'), { o: 0 }); return; }
  let k = -1; for (let i = 0; i < CH.length; i++) if (t >= CH[i].t0 - .08) k = i; else break;
  if (k < 0 || t > CH[k].t1 + .5) { put($('#cap'), { o: 0 }); return; }
  put($('#cap'), { o: 1 });
  if (k !== capIdx) { capln.innerHTML = CH[k].ws.map(w => `<span class="w">${w.w}</span>`).join(' '); capIdx = k; }
  const ws = capln.children, c = CH[k];
  for (let i = 0; i < ws.length; i++) { const on = t >= c.ws[i].t0 - .03 && (i === ws.length - 1 ? t <= c.t1 + .3 : t < c.ws[i + 1].t0 - .03); ws[i].className = 'w' + (on ? ' on' : ''); }
}

// ------------------------------------------------------------------ draw frame t
const shot = $('#shot'), zoomer = $('#zoomer');
window.R = async function (t) {
  $('#prog').style.width = (cl(t / TOTAL) * 1080).toFixed(1) + 'px';
  $('#sweep').style.transform = `translateX(${((t * 90) % 2200).toFixed(1)}px) skewX(-18deg)`;
  put($('#hud'), { o: 1 - eo((t - tEnd + .1) / .4) * (t > tEnd - .1 ? 1 : 0) });
  for (const s of scenes) { const o = win(t, s.a, s.b, s.a <= 0 ? 0 : .32, .32); s.root.style.opacity = o.toFixed(3); s.root.style.visibility = o > 0 ? 'visible' : 'hidden'; if (o > 0) s.update(s, t); }
  // the phone
  const po = win(t, tIn - .25, tOut + .1, .55, .45), inq = eo((t - tIn + .25) / .65), outq = eo((tOut + .1 - t) / .45);
  put($('#phone'), { o: po, y: (1 - Math.min(inq, outq)) * 160, s: .94 + .06 * Math.min(inq, outq) });
  put($('#step'), { o: win(t, tIn + .1, tOut - .1, .4, .3) });
  if (po > 0) {
    const f = Math.max(REC.f0, Math.min(REC.f1, Math.round(t * FPS)));
    const src = 'rec/f' + String(f).padStart(5, '0') + '.jpg';
    if (shot.getAttribute('src') !== src) { shot.src = src; try { await shot.decode(); } catch (e) { } }
    const z = zoomAt(t);
    zoomer.style.transform = `translate(${(z.x * K * (1 - z.s)).toFixed(2)}px,${(z.y * K * (1 - z.s)).toFixed(2)}px) scale(${(K * z.s).toFixed(4)})`;
    ringsAt(t, f);
    let g = PAGES[0]; for (const p of PAGES) if (p.t <= t) g = p; $('#purl').innerHTML = g.url;
    let ra = 0; for (const a of ADDR) ra = Math.max(ra, win(t, a[0], a[0] + a[1], .2, .35)); $('#addring').style.opacity = ra.toFixed(3);
    let st = STEPS[0], si = 0; STEPS.forEach((s, i) => { if (t >= s.t) { st = s; si = i; } });
    const sp = pop(t, st.t, .4);
    $('#stepn').textContent = st.n; $('#stepn').className = st.good ? 'good' : '';
    $('#stepn').style.transform = `scale(${sp.s.toFixed(3)})`; $('#stepn').style.background = st.good ? 'linear-gradient(180deg,#e8ffad,#c9ff4d)' : '';
    $('#stepk').textContent = st.good ? st.k : 'Step ' + st.n + ' of ' + NSTEP; $('#stept').textContent = st.title;
    $('#stept').style.opacity = sp.o.toFixed(3); $('#stept').style.transform = `translateX(${((1 - sp.o) * 30).toFixed(1)}px)`;
    const num = st.at; [...dots.children].forEach((d, i) => d.className = i + 1 < num ? 'on' : i + 1 === num ? 'now' : '');
  }
  // emoji
  for (const m of EM) {
    const q = t - m.t0; if (q < 0 || q > 2.1) { m.d.style.visibility = 'hidden'; continue; }
    const inPhone = t > tIn && t < tOut && !HIDE.some(h => t > h[0] && t < h[1]), x = inPhone ? (m.side === 'r' ? 952 : 22) : (m.side === 'r' ? 840 : 140), y = inPhone ? 1250 : 1300;
    const p = pop(t, m.t0, .4), out = 1 - cl((q - 1.6) / .5);
    m.d.style.left = x + 'px'; m.d.style.top = y + 'px'; put(m.d, { o: p.o * out, s: p.s * (inPhone ? .8 : 1), y: -60 * eo(q / 2), r: Math.sin(q * 5) * 6 });
  }
  captions(t);
};
window.READY = document.fonts.ready.then(() => true);
})();
