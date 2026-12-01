/* The MTG TRIBE site tour: every element is a pure function of time t (seconds), so any frame renders on its own.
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
scene('hi', 0, T('welcome', -.12), root => {
  const logo = el(root, '<div class="disc" style="width:360px;height:360px"><img src="logo-512.png" alt=""></div>', 'left:360px;top:390px');
  const hook = el(root, '', 'left:0;top:870px;width:1080px');
  hook.innerHTML = '<div class="big st" style="text-align:center">Find anything</div><div class="big gt" style="text-align:center;margin-top:10px">in seconds</div>';
  const hookc = chipAt(root, ic('mouse-pointer-click') + 'Your tap by tap tour of mtgtribe.com', 1190);
  const name = el(root, '<div class="gt" style="font:400 190px/.9 var(--f-d);text-align:center">MTG</div><div class="mono" style="text-align:center;font-size:30px;color:var(--gold-hi);margin-top:22px">Your Digital Architect</div>', 'left:0;top:890px;width:1080px');
  const thx = chipAt(root, '❤️ Thank you for watching', 1220);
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

scene('welcome', T('welcome', -.18), T('outline', -.12), root => {
  const logo = el(root, '<div class="disc" style="width:230px;height:230px"><img src="logo-512.png" alt=""></div>', 'left:425px;top:420px');
  const l1 = bigline(root, 'Welcome to the', 740, 'mid st');
  const l2 = bigline(root, 'MTG TRIBE', 850, 'big gt', 'font-size:170px');
  const c = chipAt(root, '👏 Well done for taking this first step', 1110);
  const b = burst(root, 540, 960, 34, 7);
  return { logo, l1, l2, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('welcome', -.1), .5), b2 = pop(t, cue('welcome', 'mtg'), .55);
  put(u.logo, { o: a.o, s: a.s }); put(u.l1, { o: a.o, y: (1 - a.o) * 30 }); put(u.l2, { o: b2.o, s: b2.s });
  const c = pop(t, cue('welcome', 'well'), .45); put(u.c, { o: c.o, s: c.s }); u.b(t, cue('welcome', 'well'));
});
snd('whoosh', T('welcome', -.15)); snd('pop', cue('welcome', 'mtg'), .8); snd('pop', cue('welcome', 'well'), .9);

const OUTLINE = [['🏠', 'The home page', ['outline', 'home']], ['☰', 'The menu', ['outline', 'menu']], ['📊', 'The dashboard, top to bottom', ['outline', 'dashboard']], ['🔎', 'Find anything in seconds', ['outline', 'find']]];
scene('outline', T('outline', -.16), tIn + .15, root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:16px">Your tour</div>', 'left:0;top:340px;width:1080px');
  const lst = el(root, '', 'left:90px;top:580px;width:900px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = OUTLINE.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="n">${i + 1}</span><span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const pz = chipAt(root, ic('pause') + 'Pause any step and follow along', 1330);
  return { k, rows, pz };
}, (s, t) => {
  const u = s.ui; const a = pop(t, T('outline', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...OUTLINE[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const z = pop(t, cue('pause', 'pause'), .45); put(u.pz, { o: z.o, s: z.s });
});
snd('whoosh', T('outline', -.12)); OUTLINE.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('pause', 'pause'), .7);

// ------------------------------------------------------------------ the phone, the steps, the address bar
const STEPS = [
  { n: '1', title: 'The home page', from: 'start' }, { n: '2', title: 'The bottom bar', from: 'bar' }, { n: '3', title: 'Scroll down', from: 'scroll' },
  { n: '4', title: 'Up and down', from: 'updown' }, { n: '5', title: 'The dashboard', from: 'dash' }, { n: '6', title: 'The menu', from: 'menu' },
  { n: '7', title: 'Your income streams', from: 'streams' }, { n: '!', k: 'Good to know', title: 'Streams can change', from: 'change', good: true },
  { n: '8', title: 'Top to bottom', from: 'down1' }, { n: '9', title: 'Go home', from: 'home' }];
STEPS.forEach((s, i) => { s.t = i === 0 ? tIn + .2 : T(s.from, -.25); if (i) snd('whoosh', s.t, .8); });
const dots = $('#dots'); for (let i = 0; i < 9; i++) dots.appendChild(document.createElement('i'));
const PAGES = SCR.pages.map(g => ({ t: g.t, url: g.url === '/' ? '<b>mtgtribe.com</b>' : '<b>mtgtribe.com</b><span>' + g.url.replace(/\/$/, '') + '</span>' }));
const ADDR = [[cue('start', 'mtg'), 2.6]].concat(SCR.pages.slice(1).map(g => [g.t, 1.8]));
ADDR.forEach(a => snd('tick', a[0], .6));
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

// ------------------------------------------------------------------ after the tour: recap, next step, the ending
const RECAP = [['🏠', 'The home page and its 5 buttons', ['recap', 'home']], ['↕️', 'Up and down, on the right', ['recap', 'up']], ['🗺️', 'The menu, your map', ['recap', 'menu']], ['📊', 'The dashboard, top to bottom', ['recap', 'dashboard']]];
scene('recap', tOut - .15, T('next', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:16px">You learned</div>', 'left:0;top:460px;width:1080px');
  const lst = el(root, '', 'left:70px;top:700px;width:940px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = RECAP.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="em">${r[0]}</span><span>${r[1]}</span><span class="tk">${ic('check')}</span>`; lst.appendChild(d); return d; });
  return { k, rows };
}, (s, t) => {
  const u = s.ui, a = pop(t, tOut, .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const c = cue(...RECAP[i][2]); const p = pop(t, Math.min(c - .6, tOut + .25 + i * .18), .4); put(d, { o: p.o, x: (1 - p.o) * 60 }); const tk = d.querySelector('.tk'); const q = pop(t, c, .35); tk.style.opacity = q.o; tk.style.transform = `scale(${q.s})`; });
});
snd('whoosh', tOut - .1); RECAP.forEach(r => snd('tick', cue(...r[2])));

const NEXT = [['☰', 'Open the menu', ['next', 'open']], ['🏆', 'Tap income stream #1', ['next', 'tap']], ['📖', 'Read its guide', ['next', 'read']]];
scene('next', T('next', -.16), T('teach', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">Your next step</div><div class="mid gt" style="text-align:center;margin-top:16px">Start with #1</div>', 'left:0;top:380px;width:1080px');
  const lst = el(root, '', 'left:130px;top:640px;width:820px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = NEXT.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="n">${i + 1}</span><span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const c = chipAt(root, '🐢 One stream at a time', 1240);
  return { k, rows, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('next', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...NEXT[i][2]), .42); put(d, { o: p.o, y: (1 - p.o) * 40 }); });
  const c = pop(t, cue('next', 'one', 2), .45); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('next', -.12)); NEXT.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('next', 'one', 2), .7);

scene('teach', T('teach', -.16), T('pays', -.1), root => {
  const l1 = bigline(root, 'We learn best', 530, 'big st');
  const l2 = bigline(root, 'when we teach', 660, 'big gt');
  const l3 = bigline(root, 'others', 790, 'big gt');
  const sh = el(root, `<div style="width:190px;height:190px;border-radius:50%;display:grid;place-items:center;color:#1a1002;background:linear-gradient(180deg,#ffe3a3,#f2ad3c);box-shadow:0 0 60px rgba(242,173,60,.6)">${ic('share-2', 'ic" style="width:96px;height:96px')}</div>`, 'left:445px;top:1000px');
  const c = chipAt(root, '🔗 Share this website with someone ready to grow', 1250);
  const b = burst(root, 540, 1095, 30, 11);
  return { l1, l2, l3, sh, c, b };
}, (s, t) => {
  const u = s.ui; const a = pop(t, cue('teach', 'we'), .45), b = pop(t, cue('teach', 'teach'), .5);
  put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); put(u.l3, { o: b.o, s: b.s });
  const sp = pop(t, cue('teach', 'share'), .5); put(u.sh, { o: sp.o, s: sp.s }); u.b(t, cue('teach', 'share'));
  const c = pop(t, cue('teach', 'share', 1, .25), .45); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('teach', -.12)); snd('pop', cue('teach', 'share'), 1);

scene('pays', T('pays', -.12), T('hope', -.1), root => {
  const l1 = bigline(root, 'It pays to', 580, 'mid st');
  const l2 = bigline(root, 'Pay attention', 700, 'big gt');
  const l3 = bigline(root, '& take', 860, 'mid st');
  const l4 = bigline(root, 'ACTION', 960, 'big gt', 'font-size:230px');
  const b = burst(root, 540, 1070, 40, 19);
  return { l1, l2, l3, l4, b };
}, (s, t) => {
  const u = s.ui; const q = [pop(t, cue('pays', 'it')), pop(t, cue('pays', 'pay', 2)), pop(t, cue('pays', 'take')), pop(t, cue('pays', 'action'), .5)];
  [u.l1, u.l2, u.l3, u.l4].forEach((e, i) => put(e, { o: q[i].o, s: q[i].s })); u.b(t, cue('pays', 'action'));
});
snd('whoosh', T('pays', -.1)); snd('pop', cue('pays', 'action'), 1.1);

scene('hope', T('hope', -.16), T('socials', -.12), root => {
  const L = [bigline(root, 'You didn\'t land here', 440, 'mid st'), bigline(root, 'by accident', 540, 'mid gt'),
    chipAt(root, '✨ You look for a better way', 700), bigline(root, 'You\'re not alone', 860, 'mid st'),
    bigline(root, 'You\'ve got', 1010, 'big st'), bigline(root, 'a tribe <span class="ej">🤝</span>', 1140, 'big gt')];
  const b = burst(root, 540, 1230, 36, 23);
  return { L, b };
}, (s, t) => {
  const u = s.ui, cs = [cue('hope', 'land'), cue('hope', 'accident'), cue('hope', 'better'), cue('hope', 'alone'), cue('hope', 'got'), cue('hope', 'tribe')];
  u.L.forEach((e, i) => { const p = pop(t, cs[i], .45); put(e, { o: p.o, s: p.s }); }); u.b(t, cs[5]);
});
snd('whoosh', T('hope', -.12)); snd('pop', cue('hope', 'better'), .6); snd('pop', cue('hope', 'tribe'), 1.1);

const SOCIAL = [['tiktok', 'TikTok', '@joinmtgtribe', '#000', 'tiktok'], ['youtube', 'YouTube', '@mtgtribe', '#ff0033', 'youtube'], ['facebook', 'Facebook', 'facebook.com/mtgtribe', '#1877f2', 'facebook'],
  ['telegram', 'Telegram', 't.me/mtgtribe', '#26a5e4', 'telegram'], ['whatsapp', 'WhatsApp group', 'mtgtribe.com/group', '#25d366', 'whatsapp']];
scene('socials', T('socials', -.16), T('nfa', -.12), root => {
  const k = el(root, '<div class="mid st" style="text-align:center">Let\'s stay</div><div class="big gt" style="text-align:center;margin-top:6px">connected</div>', 'left:0;top:250px;width:1080px');
  const cards = SOCIAL.map((r, i) => el(root, `<div class="soc"><span class="lg" style="background:${r[3]};${r[0] === 'tiktok' ? 'box-shadow:-4px -3px 0 #25f4ee,4px 3px 0 #fe2c55' : 'box-shadow:0 10px 30px ' + r[3] + '66'};color:#fff">${ic(r[0], '')}</span><span><b>${r[1]}</b><small>${r[2]}</small></span></div>`, `left:150px;top:${520 + i * 186}px;width:780px`));
  const c = chipAt(root, '📍 Every link: bottom of the home page and the menu', 1470);
  return { k, cards, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('socials', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.cards.forEach((d, i) => { const p = pop(t, cue('socials', SOCIAL[i][4]), .42); put(d, { o: p.o, x: (1 - p.o) * (i % 2 ? 80 : -80), s: .9 + .1 * p.s }); });
  const c = pop(t, cue('socials', 'every'), .45); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('socials', -.12)); SOCIAL.forEach(r => snd('pop', cue('socials', r[4]), .85));

scene('nfa', T('nfa', -.16), T('bye', -.12), root => {
  const sh = el(root, `<div style="width:230px;height:230px;border-radius:50%;display:grid;place-items:center;color:#1a1002;background:linear-gradient(180deg,#ffe3a3,#f2ad3c);box-shadow:0 0 60px rgba(242,173,60,.5)">${ic('shield-check', 'ic" style="width:120px;height:120px')}</div>`, 'left:425px;top:580px');
  const l1 = bigline(root, 'Education,', 880, 'mid st'); const l2 = bigline(root, 'not financial advice', 980, 'mid gt');
  const c = chipAt(root, ic('search') + 'Always do your own research', 1150);
  return { sh, l1, l2, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('nfa', -.1), .45), b = pop(t, cue('nfa', 'not'), .45), c = pop(t, cue('nfa', 'always'), .45);
  put(u.sh, { o: a.o, s: a.s }); put(u.l1, { o: a.o }); put(u.l2, { o: b.o, s: b.s }); put(u.c, { o: c.o, s: c.s });
});
snd('whoosh', T('nfa', -.12));

scene('bye', T('bye', -.16), tEnd, root => {
  const ty = bigline(root, 'Thank you <span class="ej">❤️</span>', 420, 'big st');
  const best = el(root, '<div class="big gt" style="text-align:center;font-size:150px">You are</div><div class="big gt" style="text-align:center;font-size:150px">the best <span class="ej">✨</span></div>', 'left:0;top:620px;width:1080px');
  const sig = el(root, '<div style="font:400 92px/1 var(--f-s);color:var(--gold-hi);text-align:center">Crypto-Regards,</div><div style="font:400 72px/1 var(--f-d);letter-spacing:.06em;text-align:center;margin-top:18px">MTG 👑</div><div class="mono" style="text-align:center;font-size:26px;color:var(--gold-hi);margin-top:14px">Your Digital Architect</div>', 'left:0;top:960px;width:1080px');
  const see = chipAt(root, '🤝 See you inside the tribe', 1290);
  const hearts = []; const r = rnd(5); for (let i = 0; i < 16; i++) hearts.push({ d: el(root, '❤️', `left:${120 + r() * 840}px;top:1500px;font-size:${40 + r() * 40}px`), dl: r() * 1.2, sp: 300 + r() * 300, sw: r() * 60 - 30 });
  return { ty, best, sig, see, hearts };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('bye', -.1), .45), b = pop(t, cue('bye', 'you'), .5), c = pop(t, cue('bye', "i'm"), .5), d = pop(t, cue('bye', 'see'), .45);
  put(u.ty, { o: a.o, s: a.s }); put(u.best, { o: b.o, s: b.s }); put(u.sig, { o: c.o, y: (1 - c.o) * 40 }); put(u.see, { o: d.o, s: d.s });
  u.hearts.forEach(h => { const q = t - T('bye') - h.dl; put(h.d, { o: q < 0 ? 0 : Math.min(1, q * 3) * (1 - cl((q - 1.6) / .6)), y: -h.sp * q, x: Math.sin(q * 3) * h.sw }); });
});
snd('whoosh', T('bye', -.12)); snd('pop', cue('bye', 'you'), 1); snd('pop', cue('bye', 'see'), .7);

const BADGES = [['tiktok', '#000'], ['youtube', '#ff0033'], ['facebook', '#1877f2'], ['telegram', '#26a5e4'], ['whatsapp', '#25d366']];
scene('end', tEnd - .1, TOTAL + 1, root => {
  const ph = el(root, '<div class="disc" style="width:380px;height:380px"><img src="mtg-photo.webp" alt=""></div>', 'left:350px;top:360px');
  const l = bigline(root, 'Let\'s Get This Crypto! <span class="ej">💪</span>', 830, 'mid gt', 'font-size:92px');
  const sig = el(root, '<div style="font:800 40px/1 var(--f-b);text-align:center">MTG 👑 | Your Digital Architect</div>', 'left:0;top:960px;width:1080px');
  const url = el(root, `<span style="display:inline-flex;align-items:center;gap:16px;padding:24px 44px;border-radius:999px;font:800 52px/1 var(--f-b);color:#1a1002;background:linear-gradient(180deg,#ffe3a3,#f2ad3c 60%,#c98a2a);box-shadow:0 0 50px rgba(242,173,60,.55)">${ic('layout-dashboard', 'ic" style="width:50px;height:50px')}mtgtribe.com/dashboard</span>`, 'left:0;top:1060px;width:1080px;display:flex;justify-content:center');
  const row = el(root, BADGES.map(b => `<span style="width:116px;height:116px;border-radius:30px;display:grid;place-items:center;color:#fff;background:${b[1]};${b[0] === 'tiktok' ? 'box-shadow:-4px -3px 0 #25f4ee,4px 3px 0 #fe2c55' : 'box-shadow:0 12px 30px ' + b[1] + '66'}">${ic(b[0], 'ic" style="width:64px;height:64px')}</span>`).join(''), 'left:0;top:1250px;width:1080px;display:flex;justify-content:center;gap:30px');
  const h = el(root, '<div class="mono" style="text-align:center;font-size:26px;color:var(--gold-hi);letter-spacing:.14em">@mtgtribe  ·  @joinmtgtribe  ·  mtgtribe.com/group</div>', 'left:0;top:1400px;width:1080px');
  const risk = el(root, '<div style="text-align:center;font:600 26px/1.4 var(--f-b);color:var(--muted)">Education only, not financial advice. Always do your own research.</div>', 'left:90px;top:1760px;width:900px');
  return { ph, l, sig, url, row, h, risk };
}, (s, t) => {
  const u = s.ui, a = pop(t, tEnd, .5), b = pop(t, tEnd + .25, .45), c = pop(t, tEnd + .45, .45), d = pop(t, tEnd + .65, .45);
  put(u.ph, { o: a.o, s: a.s }); put(u.l, { o: b.o, s: b.s }); put(u.sig, { o: b.o }); put(u.url, { o: c.o, s: c.s * (1 + .02 * Math.sin((t - tEnd) * 4)) });
  put(u.row, { o: d.o, y: (1 - d.o) * 40 }); put(u.h, { o: d.o }); put(u.risk, { o: d.o });
});
snd('whoosh', tEnd - .05); snd('pop', tEnd + .45, 1);

// ------------------------------------------------------------------ emoji pops on key words (2 s each, beside the phone or high in a scene)
const EMO = [['hero', 'whatsapp', 1, '💬', 'r'], ['bar', 'five', 1, '🖐️', 'l'], ['scroll', 'engine', 1, '⚙️', 'r'], ['scroll', 'price', 1, '📈', 'l'], ['scroll', 'me', 1, '👋', 'r'],
  ['updown', 'down', 1, '⬇️', 'l'], ['updown', 'up', 1, '⬆️', 'l'], ['dash', 'command', 1, '🧭', 'r'], ['menu', 'important', 1, '⭐', 'r'], ['map', 'mall', 1, '🗺️', 'r'], ['map', 'shop', 1, '🛍️', 'l'],
  ['groups', 'socials', 1, '📱', 'r'], ['tap', 'try', 1, '👆', 'r'], ['streams', 'ranked', 1, '🏆', 'l'], ['change', 'change', 1, '🔄', 'r'], ['change2', 'new', 1, '🆕', 'l'], ['change2', 'works', 1, '✅', 'r'],
  ['down1', 'portfolio', 1, '💼', 'l'], ['down2', 'path', 1, '🎯', 'r'], ['down2', 'calculator', 1, '🧮', 'l'], ['ask', 'voice', 1, '🎙️', 'r'], ['home', 'know', 1, '🎉', 'l']];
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
    $('#stepk').textContent = st.good ? 'Good to know' : 'Step ' + st.n + ' of 9'; $('#stept').textContent = st.title;
    $('#stept').style.opacity = sp.o.toFixed(3); $('#stept').style.transform = `translateX(${((1 - sp.o) * 30).toFixed(1)}px)`;
    const num = st.good ? 7 : +st.n; [...dots.children].forEach((d, i) => d.className = i + 1 < num ? 'on' : i + 1 === num ? 'now' : '');
  }
  // emoji
  for (const m of EM) {
    const q = t - m.t0; if (q < 0 || q > 2.1) { m.d.style.visibility = 'hidden'; continue; }
    const inPhone = t > tIn && t < tOut, x = inPhone ? (m.side === 'r' ? 952 : 22) : (m.side === 'r' ? 840 : 140), y = inPhone ? 1250 : 1300;
    const p = pop(t, m.t0, .4), out = 1 - cl((q - 1.6) / .5);
    m.d.style.left = x + 'px'; m.d.style.top = y + 'px'; put(m.d, { o: p.o * out, s: p.s * (inPhone ? .8 : 1), y: -60 * eo(q / 2), r: Math.sin(q * 5) * 6 });
  }
  captions(t);
};
window.READY = document.fonts.ready.then(() => true);
})();
