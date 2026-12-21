/* MTG's Parity 2FA tutorial: every element is a pure function of time t (seconds), so any frame renders on its own.
   window.TL (paragraphs and spoken words with times), window.CH (caption chunks). window.R(t) draws frame t; window.SFX lists the sounds.
   Copied from tools/parity-proof/stage/proof.js (helpers, scenes, the signature ending); the phone shows Parity's own 2FA screens
   (scr/fNNNN.jpg, masked by screens.py), played shot by shot (SHOTS) so every tap lands on the word that names it. */
(function () {
'use strict';
const TL = window.TL, CH = window.CH, TOTAL = TL.total;
// NEUTRAL (MTG, 18 Dec 2026; the client cut of 20 Dec 2026, tools/parity-copies/client_cut.py): his voice, but not his name, music,
// signature, address or socials; the questions go to the person who shared Parity; We learn best, It pays and the pops stay
const N = !!window.NEUTRAL;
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
function popw(t, a, b, d = .42) { const p = pop(t, a, d); const out = t > b ? 1 - eo((t - b) / .3) : 1; return { o: p.o * out, s: p.s }; }
const $ = s => document.querySelector(s);
const SFX = window.SFX = [];
const snd = (name, t, gain = 1) => { if (t >= 0 && t <= TOTAL) SFX.push({ name, t: +t.toFixed(3), gain }); };
function ic(n, cls = 'ic') {
  const I = window.ICONS[n]; if (!I) throw new Error('icon ' + n);
  return I.t === 'b' ? `<svg class="${cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${I.d}"/></svg>`
    : `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I.d}</svg>`;
}
document.querySelectorAll('svg[data-i]').forEach(s => { s.outerHTML = ic(s.dataset.i, s.getAttribute('class') || 'ic'); });
const MARK = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z" fill="#1a3e66" stroke="rgba(255,255,255,.35)" stroke-width="1.5"/><path d="M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z" fill="#5e9ba9"/><path d="M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z" fill="#99b79d"/><path d="M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z" fill="#e9bd66"/></svg>';
document.querySelectorAll('.pdisc').forEach(d => d.innerHTML = MARK);
if (N) document.getElementById('hname').innerHTML = '<b class="gt">PARITY</b><small>Step By Step</small>';
const el = (parent, html, css) => { const d = document.createElement('div'); d.className = 'abs'; if (css) d.style.cssText = css; d.innerHTML = html; parent.appendChild(d); return d; };
function put(e, o) {
  if (!e) return; e.style.opacity = (o.o == null ? 1 : o.o).toFixed(3);
  e.style.transform = `translate(${(o.x || 0).toFixed(1)}px,${(o.y || 0).toFixed(1)}px) scale(${(o.s == null ? 1 : o.s).toFixed(4)}) rotate(${(o.r || 0).toFixed(2)}deg)`;
  e.style.visibility = (o.o == null || o.o > .002) ? 'visible' : 'hidden';
}
const rnd = seed => { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const disc = (size) => `<div class="disc" style="width:${size}px;height:${size}px">${MARK}</div>`;

// ------------------------------------------------------------------ times
const tIn = T('app', -.55), tOut = T('recap', -.25), tEnd = E('bye', .25);
// exact-word cue (cue() matches the start of a word: "confirm" would also find "confirmation")
function cueE(id, word, n = 1, d = 0) { let k = 0; for (const w of P[id].words) if (norm(w.w) === word) { if (++k === n) return w.t0 + d; } throw new Error('cueE ' + id + ' ' + word); }

// ------------------------------------------------------------------ full-screen scenes
const SC = $('#scenes'); const scenes = [];
function scene(name, a, b, build, update) { const root = el(SC, '', 'left:0;top:0;width:1080px;height:1920px'); root.className = 'sc'; const s = { name, a, b, root, ui: build(root) }; s.update = update; scenes.push(s); return s; }
const bigline = (root, html, y, cls = 'big', extra = '') => el(root, `<div class="${cls}" style="${extra}">${html}</div>`, `left:0;top:${y}px;width:1080px;text-align:center`);
const chipAt = (root, html, y, cls = '') => el(root, `<span class="chip ${cls}" style="font-size:34px;padding:18px 30px">${html}</span>`, `left:0;top:${y}px;width:1080px;display:flex;justify-content:center`);
function burst(root, x, y, n, seed, colors = ['#ffd98e', '#f2ad3c', '#fff4d8', '#7cc5d4']) {
  const r = rnd(seed), ps = [];
  for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, v = 260 + r() * 520, sz = 8 + r() * 14; const d = el(root, '', `left:${x}px;top:${y}px;width:${sz}px;height:${sz}px;border-radius:${r() < .5 ? '50%' : '3px'};background:${colors[i % colors.length]};box-shadow:0 0 12px rgba(242,173,60,.7)`); ps.push({ d, a, v, rot: r() * 720 - 360 }); }
  return (t, t0) => { const q = t - t0; for (const p of ps) { if (q < 0 || q > 1.2) { p.d.style.visibility = 'hidden'; continue; } const k = eo(q / 1.1); put(p.d, { x: Math.cos(p.a) * p.v * k, y: Math.sin(p.a) * p.v * k + 220 * q * q, o: 1 - cl((q - .55) / .6), r: p.rot * q }); } };
}

// greeting: frame 0 is the cover (the Parity disc and the hook)
scene('hi', 0, T('welcome', -.12), root => {
  const logo = el(root, disc(340), 'left:370px;top:360px');
  const hook = el(root, '<div class="big st" style="text-align:center">Turn on</div><div class="big gt" style="text-align:center;margin-top:6px;font-size:250px;line-height:.92">2FA</div>', 'left:0;top:790px;width:1080px');
  const hookc = chipAt(root, ic('shield-check') + 'Protect your Parity account', 1180);
  const name = el(root, '<div class="gt" style="font:400 190px/.9 var(--f-d);text-align:center">MTG</div><div class="mono" style="text-align:center;font-size:30px;color:var(--gold-hi);margin-top:22px">Your Digital Architect</div>', 'left:0;top:850px;width:1080px');
  const thx = chipAt(root, '❤️ Thank you for watching', 1190);
  return { logo, hook, hookc, name, thx };
}, (s, t) => {
  const u = s.ui, tn = (N || !P.hi) ? 1e9 : cue('hi', 'mtg', 1, -.15);
  put(u.logo, { o: 1, s: .96 + .04 * Math.sin(t * 1.6) });
  const ho = t < tn ? 1 : 1 - eo((t - tn) / .35);
  put(u.hook, { o: ho, y: (1 - ho) * -30 }); put(u.hookc, { o: ho });
  const pn = pop(t, tn + .1, .5); put(u.name, { o: pn.o, s: pn.s });
  const pt = P.hi ? pop(t, cue('hi', 'thank'), .45) : { o: 0, s: 1 }; put(u.thx, { o: pt.o, s: pt.s });
});
if (P.hi) { if (!N) snd('whoosh', cue('hi', 'mtg', 1, -.05)); snd('pop', cue('hi', 'thank'), .7); }

scene('welcome', T('welcome', -.18), T('lock', -.12), root => {
  const logo = el(root, disc(210), 'left:435px;top:380px');
  const l1 = bigline(root, 'Well done', 660, 'big gt', 'font-size:150px');
  const c1 = chipAt(root, ic('lock') + 'Before you add any funds', 860);
  const l2 = bigline(root, 'Turn on', 1010, 'mid st'); const l3 = bigline(root, '2FA', 1100, 'big gt', 'font-size:170px');
  const c2 = chipAt(root, 'Two-factor authentication', 1290);
  const b = burst(root, 540, 740, 34, 7);
  return { logo, l1, c1, l2, l3, c2, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('welcome', -.1), .5), w = pop(t, cue('welcome', 'well'), .5);
  put(u.logo, { o: a.o, s: a.s }); put(u.l1, { o: w.o, s: w.s }); u.b(t, cue('welcome', 'well'));
  const c = pop(t, cue('welcome', 'before', 1, -.1), .45); put(u.c1, { o: c.o, s: c.s });
  const p = pop(t, cue('welcome', 'protect'), .45); put(u.l2, { o: p.o, s: p.s }); put(u.l3, { o: p.o, s: p.s });
  const q = pop(t, cue('welcome', 'two', 2), .45); put(u.c2, { o: q.o, s: q.s });
});
snd('whoosh', T('welcome', -.15)); snd('pop', cue('welcome', 'well'), .9); snd('pop', cue('welcome', 'protect'), .7); snd('tick', cue('welcome', 'two', 2), .6);

// the second lock on the door: password plus the code from the phone
scene('lock', T('lock', -.16), T('outline', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">Think of it as</div><div class="mid gt" style="text-align:center;margin-top:16px">A second lock</div><div class="mid st" style="text-align:center">on your door</div>', 'left:0;top:420px;width:1080px');
  const lst = el(root, '', 'left:70px;top:760px;width:940px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const mk = (n, em, txt) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="n">${n}</span><span class="em">${em}</span><span>${txt}</span><span class="tk" style="background:var(--gold)">${ic('lock')}</span>`; lst.appendChild(d); return d; };
  const r1 = mk(1, '🔑', 'Your password'), r2 = mk(2, '📱', 'The code from your phone');
  const c = chipAt(root, ic('shield-check') + 'Someone needs both to get in', 1150, 'lime');
  return { k, r1, r2, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('lock', 'second', 1, -.15), .45); put(u.k, { o: a.o, s: a.s });
  [[u.r1, cue('lock', 'password')], [u.r2, cue('lock', 'code')]].forEach(([d, c]) => { const p = pop(t, c - .1, .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); const tk = d.querySelector('.tk'); const q = pop(t, c + .3, .35); tk.style.opacity = q.o; tk.style.transform = `scale(${q.s})`; });
  const z = pop(t, cue('lock', 'still'), .45); put(u.c, { o: z.o, s: z.s });
});
snd('whoosh', T('lock', -.12)); snd('tick', cue('lock', 'password', 1, -.1)); snd('tick', cue('lock', 'code', 1, -.1)); snd('pop', cue('lock', 'still'), .8);

const OUTLINE = [['📲', 'Connect Google Authenticator', ['outline', 'connect']], ['🔢', 'Enter your six-digit code', ['outline', 'enter']], ['🗝️', 'Save your backup codes', ['outline', 'save']]];
scene('outline', T('outline', -.16), tIn + .15, root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:16px">3 simple moves</div>', 'left:0;top:400px;width:1080px');
  const lst = el(root, '', 'left:70px;top:640px;width:940px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = OUTLINE.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="n">${i + 1}</span><span class="em">${r[0]}</span><span>${r[1]}</span>`; lst.appendChild(d); return d; });
  const pz = chipAt(root, ic('pause') + 'Pause any step and follow along', 1240);
  return { k, rows, pz };
}, (s, t) => {
  const u = s.ui; const a = pop(t, T('outline', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...OUTLINE[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const z = pop(t, cue('pause', 'pause'), .45); put(u.pz, { o: z.o, s: z.s });
});
snd('whoosh', T('outline', -.12)); OUTLINE.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('pause', 'pause'), .7);
// ------------------------------------------------------------------ the phone: Parity's own screens (scr/fNNNN.jpg, 30 per second of Parity's video)
// SHOTS: from time t the phone plays Parity's video from S (real speed) up to E, then holds E. Each tap in Parity's video lands on
// the word that names it: a shot starts as far before its cue as the tap sits after S.
const K = 624 / 680;                       // Parity's screen pixels to our screen pixels
const SHOTS = [
  [tIn - .3, 5.15, 8.95],                                            // Get Google Authenticator
  [T('login', -.2), 9.38, 9.75],                                     // Log in to Parity
  [cue('login', 'log', 1, -.35), 9.75, 10.92],                       // tap Log in
  [cue('login', 'when'), 10.92, 14.05],                              // the 2FA pop-up
  [cue('login', 'tap', 1, -.35), 14.05, 14.90],                      // tap Set up 2FA
  [T('email', -.25), 14.90, 17.25],                                  // Confirm your email
  [cue('email', 'open'), 17.28, 18.30],                              // the email
  [cueE('email', 'confirm', 1, -.4), 18.33, 19.36],                  // tap Confirm 2FA
  [T('scan', -.25), 19.38, 22.08],                                   // back on Parity: the QR code
  [cue('scan', 'open'), 22.10, 24.00],                               // Google Authenticator
  [cue('scan', 'plus', 1, -.42), 24.00, 24.75],                      // tap +
  [cue('scan', 'scan', 1, -.40), 24.75, 25.82],                      // Scan a QR code, the camera
  [T('key', -.3), 25.85, 27.30],                                     // the QR code again
  [cue('key', 'copy', 1, -.5), 27.57, 29.80],                        // tap Copy setup key
  [cue('key', 'then'), 29.82, 31.00],                                // Google Authenticator, +
  [cue('key', 'enter', 1, -.45), 31.00, 32.20],                      // tap Enter a setup key
  [cue('key', 'paste', 1, -.25), 32.20, 33.15],                      // paste the key
  [cue('key', 'add', 1, -.35), 33.02, 33.82],                        // tap Add
  [T('code', -.25), 33.85, 34.50],                                   // the six-digit code in the app
  [cue('code', 'type', 1, -.1), 34.55, 36.68],                       // typed into Parity, Code verified
  [T('backup', -.25), 36.68, 40.60],                                 // Save your backup codes
  [cue('finish', 'tick', 1, -.45), 41.15, 41.95],                    // tick I saved these codes
  [cue('finish', 'finish', 1, -.35), 41.98, 42.60],                  // tap Finish
  [T('done', -.3), 42.60, 45.25],                                    // 2FA is on
  [T('loginopt', -.2), 45.30, 46.60],                                // Two-factor authentication settings
  [cue('loginopt', 'log', 1, -.5), 47.40, 49.60],                    // the login switch
];
for (let i = 1; i < SHOTS.length; i++) if (SHOTS[i][0] < SHOTS[i - 1][0]) throw new Error('shots out of order at ' + i);
function srcAt(t) {
  let s = SHOTS[0]; if (t < s[0]) return s[1];
  for (const x of SHOTS) { if (x[0] > t) break; s = x; }
  return Math.min(s[2], s[1] + (t - s[0]));
}
// taps in Parity's video ([x, y] in Parity's screen pixels, the time of the press there), each mapped to our time
const TAPSRC = [[[340, 770], 10.53], [[340, 1272], 14.40], [[178, 736], 18.73], [[590, 1239], 24.42], [[440, 1013], 25.15],
  [[340, 1182], 28.07], [[440, 1106], 31.45], [[130, 331], 32.45], [[544, 663], 33.37], [[83, 1113], 41.60], [[341, 1200], 42.33], [[562, 632], 47.90]];
const TAPS = TAPSRC.map(([xy, ts]) => {
  for (let i = 0; i < SHOTS.length; i++) { const [t0, S, Ee] = SHOTS[i], nx = i + 1 < SHOTS.length ? SHOTS[i + 1][0] : 1e9;
    if (ts >= S && ts <= Ee) { const tt = t0 + (ts - S); if (tt < nx) return [xy, tt]; } }
  throw new Error('tap not shown ' + ts);
});
// rings on what to look at: [x0, y0, x1, y1] in Parity's screen pixels, from, to
const RINGS = [
  [[60, 660, 620, 862], cue('app', 'free'), E('app', .4)],
  [[92, 728, 588, 812], cue('login', 'log'), cue('login', 'log', 1, 1.2)],
  [[54, 1234, 626, 1310], cue('login', 'tap', 1, -.15), cue('login', 'tap', 1, .8)],
  [[56, 696, 300, 776], cueE('email', 'confirm', 1, -.25), cueE('email', 'confirm', 1, .8)],
  [[205, 690, 475, 960], cue('scan', 'q'), cue('scan', 'open', 1, -.1)],
  [[534, 1183, 647, 1295], cue('scan', 'plus', 1, -.25), cue('scan', 'plus', 1, .6)],
  [[249, 975, 637, 1051], cue('scan', 'scan', 1, -.25), cue('scan', 'scan', 1, .6)],
  [[70, 1150, 610, 1215], cue('key', 'copy', 1, -.25), cue('key', 'copy', 1, .8)],
  [[249, 1065, 637, 1147], cue('key', 'enter', 1, -.25), cue('key', 'enter', 1, .6)],
  [[37, 384, 643, 465], cue('key', 'paste', 1, -.1), cue('key', 'paste', 1, .9)],
  [[445, 622, 643, 704], cue('key', 'add', 1, -.25), cue('key', 'add', 1, .6)],
  [[56, 376, 384, 452], cue('code', 'six', 1, -.1), cue('code', 'changes', 1, -.1)],
  [[546, 332, 624, 408], cue('code', 'changes', 1, -.1), cue('code', 'type', 1, -.2)],
  [[65, 802, 610, 894], cue('code', 'type'), E('code', .3)],
  [[58, 626, 624, 994], cue('backup', 'save'), cue('backup', 'think', 1, -.1)],
  [[60, 1090, 106, 1136], cue('finish', 'tick', 1, -.25), cue('finish', 'tick', 1, .7)],
  [[72, 1160, 610, 1240], cue('finish', 'finish', 1, -.25), cue('finish', 'finish', 1, .6)],
  [[516, 604, 608, 660], cue('loginopt', 'log', 1, -.25), E('loginopt', .3)],
];
TAPS.forEach(tp => snd('click', tp[1], 1)); RINGS.forEach(r => snd('tick', r[1], .5));
const STEPS = [{ n: '1', title: 'Get the app', t: tIn + .2 }, { n: '2', title: 'Tap Set up 2FA', from: 'login' }, { n: '3', title: 'Confirm your email', from: 'email' },
  { n: '4', title: 'Scan the QR code', from: 'scan' }, { n: '5', title: 'Enter the code', from: 'code' }, { n: '6', title: 'Save backup codes', from: 'backup' },
  { n: '+', title: 'Login 2FA', key: 'Optional', from: 'loginopt', good: true }, { n: '!', title: 'Two smart habits', key: 'Good to know', from: 'habits', good: true }];
STEPS.forEach((s, i) => { if (i) { s.t = T(s.from, -.25); snd('whoosh', s.t, .8); } });
const dots = $('#dots'); for (let i = 0; i < 6; i++) dots.appendChild(document.createElement('i'));
const ov = $('#ov');
function drawOv(t) {
  let h = '';
  for (const [[x0, y0, x1, y1], a, b] of RINGS) {
    const o = win(t, a, b, .22, .25); if (o <= 0) continue;
    const r = { x: x0 * K, y: y0 * K, w: (x1 - x0) * K, h: (y1 - y0) * K };
    const pd = 9, dr = eo((t - a) / .45), L = 2 * (r.w + r.h + 4 * pd), pl = 1 + .03 * Math.sin((t - a) * 6);
    const cx = r.x + r.w / 2, cy = r.y + r.h / 2, W = (r.w + 2 * pd) * pl, H = (r.h + 2 * pd) * pl;
    h += `<rect x="${(cx - W / 2).toFixed(1)}" y="${(cy - H / 2).toFixed(1)}" width="${W.toFixed(1)}" height="${H.toFixed(1)}" rx="20" fill="rgba(201,255,77,.07)" stroke="#9be02a" stroke-width="5" opacity="${o.toFixed(3)}" stroke-dasharray="${(L * dr).toFixed(1)} ${L}" style="filter:drop-shadow(0 0 8px rgba(155,224,42,.8))"/>`;
  }
  for (const [[sx, sy], tt] of TAPS) {
    const q = t - tt; if (q < -.5 || q > .8) continue;
    const x = sx * K, y = sy * K;
    const pre = cl((q + .5) / .3), press = q < 0 ? 1 : q < .12 ? 1 - q / .12 * .25 : .75 + .25 * cl((q - .12) / .2), fade = q > .35 ? 1 - cl((q - .35) / .45) : 1;
    h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(24 * press).toFixed(2)}" fill="rgba(255,255,255,.85)" stroke="#9be02a" stroke-width="5" opacity="${(pre * fade).toFixed(3)}"/>`;
    if (q >= 0) h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(26 + 76 * eo(q / .6)).toFixed(2)}" fill="none" stroke="#9be02a" stroke-width="${(6 * (1 - cl(q / .7))).toFixed(2)}" opacity="${(1 - cl(q / .7)).toFixed(3)}"/>`;
  }
  ov.innerHTML = h;
}

// annotation chips and cards over the phone (stage coordinates; placed where Parity's screen is empty at that moment)
const ANN = $('#ann'); const notes = [];
function note(html, y, a, b, cls = 'chip', x = null) {
  const d = el(ANN, `<div class="${cls}" style="${cls === 'note' ? 'width:860px' : ''}">${html}</div>`, x == null ? `left:0;top:${y}px;width:1080px;display:flex;justify-content:center` : `left:${x}px;top:${y}px`);
  const n = { d, a, b, parts: [] }; notes.push(n); snd('pop', a, .6); return n;
}
note(ic('download') + 'Free on the App Store and Google Play', 1180, cue('app', 'free'), E('app', .6));
note(ic('mail') + 'Check your inbox', 1430, cue('email', 'parity'), cue('email', 'open', 1, .3));
note(ic('circle-check') + 'Email confirmed', 1430, cueE('email', 'confirm', 1, .35), E('email', .6), 'chip lime');
note(ic('eye-off') + 'Codes blurred here: never share yours', 452, cue('scan', 'q'), cue('scan', 'open', 1, -.1));
note(ic('scan-line') + 'Point your camera at the QR code', 1290, cue('scan', 'point', 1, -.1), E('scan', .6));
note(ic('smartphone') + 'Same phone? Copy setup key', 452, T('key', -.1), cue('key', 'then', 1, -.1));
note(ic('clipboard-paste') + 'Paste the key, then tap Add', 1150, cue('key', 'paste'), E('key', .6), 'chip lime');
note(`<div class="nk">Your six-digit code</div><div class="pills"><span class="pill g" data-t="${cue('code', 'thirty')}">${ic('timer')}New every 30 seconds</span><span class="pill" data-t="${cue('code', 'newest')}">${ic('check')}Use the newest one</span></div>`,
  990, cue('code', 'changes', 1, -.15), cue('code', 'type', 1, -.1), 'note');
note(ic('circle-check') + 'Checked after the 6th digit', 1440, cue('code', 'checked', 1, -.1), E('code', .6), 'chip lime');
note(`<div class="nk">Think of them as</div><div class="pills"><span class="pill g" data-t="${cue('backup', 'spare')}">${ic('key-round')}The spare key to your house</span></div>
  <div class="pills" style="margin-top:16px"><span class="pill" data-t="${cue('backup', 'each')}">${ic('refresh-cw')}Each code works only once</span></div>`, 282, cue('backup', 'think', 1, -.1), E('backup', .4), 'note');
note(ic('shield-check') + '2FA is on for withdrawals', 1300, cue('done', 'two'), E('done', .6), 'chip lime');
note(ic('lock') + 'Optional: turn it off any time', 1100, cue('loginopt', 'optional', 1, -.1), E('loginopt', .5));
note(ic('eye-off') + 'Never share your codes', 1150, cue('habits', 'never', 1, -.1), E('habits', .5), 'chip lime');
note(ic('key-round') + 'Backup codes away from your phone', 1280, cue('habits', 'keep', 1, -.1), E('habits', .5));
notes.forEach(n => n.parts = [...n.d.querySelectorAll('[data-t]')].map(e => ({ e, t: +e.dataset.t })));
notes.forEach(n => n.parts.forEach(p => snd('tick', p.t, .55)));
// a burst when 2FA is on
const okb = burst(ANN, 540, 760, 36, 31, ['#46e0a8', '#c9ff4d', '#ffd98e', '#fff']);
snd('pop', cue('done', 'done'), 1.1);
// ------------------------------------------------------------------ after the steps: recap, questions, sharing, the ending
const RECAP = [['📲', 'Connect Google Authenticator', ['recap', 'connect']], ['🔢', 'Enter your six-digit code', ['recap', 'enter']], ['🗝️', 'Save your backup codes', ['recap', 'save']]];
scene('recap', tOut - .15, T('cta', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:16px">You learned</div>', 'left:0;top:460px;width:1080px');
  const lst = el(root, '', 'left:70px;top:700px;width:940px'); lst.className = 'abs list'; lst.style.position = 'absolute';
  const rows = RECAP.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = `<span class="em">${r[0]}</span><span>${r[1]}</span><span class="tk">${ic('check')}</span>`; lst.appendChild(d); return d; });
  return { k, rows };
}, (s, t) => {
  const u = s.ui, a = pop(t, tOut, .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const c = cue(...RECAP[i][2]); const p = pop(t, Math.min(c - .6, tOut + .25 + i * .18), .4); put(d, { o: p.o, x: (1 - p.o) * 60 }); const tk = d.querySelector('.tk'); const q = pop(t, c, .35); tk.style.opacity = q.o; tk.style.transform = `scale(${q.s})`; });
});
snd('whoosh', tOut - .1); RECAP.forEach(r => snd('tick', cue(...r[2])));

if (!N) scene('cta', T('cta', -.16), T('share', -.12), root => {
  const q = bigline(root, 'Questions?', 470, 'big st');
  const wa = el(root, `<div style="width:220px;height:220px;border-radius:50%;display:grid;place-items:center;background:#25d366;box-shadow:0 0 0 10px rgba(37,211,102,.2),0 0 70px rgba(37,211,102,.55);color:#fff">${ic('whatsapp', 'ic" style="width:120px;height:120px')}</div>`, 'left:430px;top:660px');
  const m = bigline(root, 'Message me', 930, 'mid gt');
  const url = el(root, `<span style="display:inline-flex;align-items:center;gap:16px;padding:26px 46px;border-radius:999px;font:800 56px/1 var(--f-b);color:#1a1002;background:linear-gradient(180deg,#ffe3a3,#f2ad3c 60%,#c98a2a);box-shadow:0 0 50px rgba(242,173,60,.55)">${ic('arrow-right', 'ic" style="width:50px;height:50px')}mtgtribe.com/parity</span>`, 'left:0;top:1090px;width:1080px;display:flex;justify-content:center');
  const c = chipAt(root, '💬 Tap WhatsApp MTG, right on the page', 1260);
  const b = burst(root, 540, 1140, 34, 13);
  return { q, wa, m, url, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('cta', -.1), .45), w = pop(t, cue('cta', 'whatsapp'), .5), r = pop(t, cue('cta', 'mtg'), .5);
  put(u.q, { o: a.o, s: a.s }); put(u.wa, { o: w.o, s: w.s }); put(u.m, { o: w.o, s: w.s }); put(u.url, { o: r.o, s: r.s * (1 + .02 * Math.sin((t - T('cta')) * 4)) }); put(u.c, { o: r.o });
  u.b(t, cue('cta', 'mtg'));
});
if (!N) { snd('whoosh', T('cta', -.12)); snd('pop', cue('cta', 'whatsapp'), .9); snd('pop', cue('cta', 'mtg'), 1); }

// the client cut (MTG, 20 Dec 2026): questions go to the person who shared Parity, whose WhatsApp is on their own copy of the page
if (N) scene('cta', T('cta', -.16), T('share', -.12), root => {
  const q = bigline(root, 'Questions?', 440, 'big st');
  const wa = el(root, `<div style="width:220px;height:220px;border-radius:50%;display:grid;place-items:center;background:#25d366;box-shadow:0 0 0 10px rgba(37,211,102,.2),0 0 70px rgba(37,211,102,.55);color:#fff">${ic('whatsapp', 'ic" style="width:120px;height:120px')}</div>`, 'left:430px;top:620px');
  const m1 = bigline(root, 'Message the person', 900, 'mid st');
  const m2 = bigline(root, 'who shared Parity', 1000, 'mid gt', 'font-size:104px');
  const m3 = bigline(root, 'with you', 1120, 'mid st');
  const c = chipAt(root, '🤝 They\'ll help you, step by step', 1290);
  const b = burst(root, 540, 730, 34, 13);
  return { q, wa, m1, m2, m3, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('cta', -.1), .45), w = pop(t, cue('cta', 'message'), .5), p = pop(t, cue('cta', 'shared'), .5),
    y = pop(t, cue('cta', 'with'), .45), h = pop(t, cue('cta', 'help'), .45);
  put(u.q, { o: a.o, s: a.s }); put(u.wa, { o: w.o, s: w.s }); put(u.m1, { o: w.o, s: w.s });
  put(u.m2, { o: p.o, s: p.s * (1 + .02 * Math.sin((t - T('cta')) * 4)) }); put(u.m3, { o: y.o, s: y.s }); put(u.c, { o: h.o, s: h.s });
  u.b(t, cue('cta', 'whatsapp'));
});
if (N) { snd('whoosh', T('cta', -.12)); snd('pop', cue('cta', 'message'), .9); snd('pop', cue('cta', 'shared'), 1); snd('pop', cue('cta', 'help'), .8); }

scene('share', T('share', -.16), T('teach', -.12), root => {
  const l1 = bigline(root, 'This video is for', 560, 'mid st');
  const l2 = bigline(root, 'every team', 670, 'big gt', 'font-size:150px');
  const sh = el(root, `<div style="width:190px;height:190px;border-radius:50%;display:grid;place-items:center;color:#1a1002;background:linear-gradient(180deg,#ffe3a3,#f2ad3c);box-shadow:0 0 60px rgba(242,173,60,.6)">${ic('share-2', 'ic" style="width:96px;height:96px')}</div>`, 'left:445px;top:900px');
  const c = chipAt(root, '🔗 Feel free to share it', 1150);
  const b = burst(root, 540, 995, 30, 11);
  return { l1, l2, sh, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('share', -.1), .45), b = pop(t, cue('share', 'every'), .5), c = pop(t, cue('share', 'share'), .5);
  put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); put(u.sh, { o: c.o, s: c.s }); put(u.c, { o: c.o, s: c.s }); u.b(t, cue('share', 'share'));
});
snd('whoosh', T('share', -.12)); snd('pop', cue('share', 'every'), .8); snd('pop', cue('share', 'share'), 1);

scene('teach', T('teach', -.16), T('pays', -.1), root => {
  const l1 = bigline(root, 'We learn best', 600, 'big st');
  const l2 = bigline(root, 'when we teach', 730, 'big gt');
  const l3 = bigline(root, 'others', 860, 'big gt');
  const b = burst(root, 540, 960, 30, 17);
  return { l1, l2, l3, b };
}, (s, t) => {
  const u = s.ui; const a = pop(t, cue('teach', 'we'), .45), b = pop(t, cue('teach', 'teach'), .5);
  put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); put(u.l3, { o: b.o, s: b.s }); u.b(t, cue('teach', 'teach'));
});
{ snd('whoosh', T('teach', -.12)); snd('pop', cue('teach', 'teach'), 1); }

scene('pays', T('pays', -.12), T('nfa', -.1), root => {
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
{ snd('whoosh', T('pays', -.1)); snd('pop', cue('pays', 'action'), 1.1); }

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
  const see = chipAt(root, '🤝 See you in the next one', N ? 1060 : 1290);
  const hearts = []; const r = rnd(5); for (let i = 0; i < 16; i++) hearts.push({ d: el(root, '❤️', `left:${120 + r() * 840}px;top:1500px;font-size:${40 + r() * 40}px`), dl: r() * 1.2, sp: 300 + r() * 300, sw: r() * 60 - 30 });
  return { ty, best, sig, see, hearts };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('bye', -.1), .45);
  put(u.ty, { o: a.o, s: a.s });
  if (N) { const b = pop(t, cue('bye', 'you', 2), .5), d = pop(t, cue('bye', 'see'), .45); put(u.best, { o: b.o, s: b.s }); put(u.sig, { o: 0 }); put(u.see, { o: d.o, s: d.s }); }
  else { const b = pop(t, cue('bye', 'you', 2), .5), c = pop(t, cue('bye', "i'm"), .5), d = pop(t, cue('bye', 'see'), .45);
    put(u.best, { o: b.o, s: b.s }); put(u.sig, { o: c.o, y: (1 - c.o) * 40 }); put(u.see, { o: d.o, s: d.s }); }
  u.hearts.forEach(h => { const q = t - T('bye') - h.dl; put(h.d, { o: q < 0 ? 0 : Math.min(1, q * 3) * (1 - cl((q - 1.6) / .6)), y: -h.sp * q, x: Math.sin(q * 3) * h.sw }); });
});
snd('whoosh', T('bye', -.12)); snd('pop', cue('bye', 'you', 2), 1); snd('pop', cue('bye', 'see'), .7);

const BADGES = [['tiktok', '#000'], ['youtube', '#ff0033'], ['facebook', '#1877f2'], ['telegram', '#26a5e4'], ['whatsapp', '#25d366']];
if (N) scene('end', tEnd - .1, TOTAL + 1, root => {
  const ph = el(root, disc(300), 'left:390px;top:300px');
  const l1 = bigline(root, 'Your account', 690, 'mid st'); const l2 = bigline(root, 'Protected', 795, 'big gt');
  const row = el(root, ['🔐', '📲', '✅', '🎉', '💪'].map(e => `<span class="ej" style="display:inline-block;font-size:104px">${e}</span>`).join(''), 'left:0;top:1030px;width:1080px;display:flex;justify-content:center;gap:36px');
  const b = burst(root, 540, 1090, 46, 23);
  const q = el(root, '<div style="text-align:center;font:800 44px/1.3 var(--f-b);color:var(--gold-hi)">Questions? Ask the person<br>who shared Parity with you <span class="ej">🤝</span></div>', 'left:0;top:1250px;width:1080px');
  const risk = el(root, '<div style="text-align:center;font:600 26px/1.4 var(--f-b);color:var(--muted)">Education only, not financial advice. Always do your own research.</div>', 'left:90px;top:1760px;width:900px');
  return { ph, l1, l2, row, b, q, risk };
}, (s, t) => {
  const u = s.ui, a = pop(t, tEnd, .5), b = pop(t, tEnd + .25, .45), c = pop(t, tEnd + 1.7, .45);
  put(u.ph, { o: a.o, s: a.s * (1 + .02 * Math.sin((t - tEnd) * 3)) }); put(u.l1, { o: b.o, s: b.s }); put(u.l2, { o: b.o, s: b.s });
  [...u.row.children].forEach((e, i) => { const q = pop(t, tEnd + .6 + i * .2, .4); e.style.opacity = q.o; e.style.transform = `scale(${q.s}) translateY(${(10 * Math.sin((t - tEnd) * 3 + i)).toFixed(1)}px)`; });
  u.b(t, tEnd + .6); put(u.q, { o: c.o, s: c.s }); put(u.risk, { o: c.o });
});
if (N) { ['🔐', '📲', '✅', '🎉', '💪'].forEach((e, i) => snd('pop', tEnd + .6 + i * .2, .6)); snd('pop', tEnd + 1.7, .8); }
else scene('end', tEnd - .1, TOTAL + 1, root => {
  const ph = el(root, disc(340), 'left:370px;top:360px');
  const l = bigline(root, 'Let\'s Get This Crypto! <span class="ej">💪</span>', 790, 'mid gt', 'font-size:92px');
  const sig = el(root, '<div style="font:800 40px/1 var(--f-b);text-align:center">MTG 👑 | Your Digital Architect</div>', 'left:0;top:920px;width:1080px');
  const url = el(root, `<span style="display:inline-flex;align-items:center;gap:16px;padding:24px 44px;border-radius:999px;font:800 54px/1 var(--f-b);color:#1a1002;background:linear-gradient(180deg,#ffe3a3,#f2ad3c 60%,#c98a2a);box-shadow:0 0 50px rgba(242,173,60,.55)">${ic('arrow-right', 'ic" style="width:50px;height:50px')}mtgtribe.com/parity</span>`, 'left:0;top:1020px;width:1080px;display:flex;justify-content:center');
  const row = el(root, BADGES.map(b => `<span style="width:116px;height:116px;border-radius:30px;display:grid;place-items:center;color:#fff;background:${b[1]};${b[0] === 'tiktok' ? 'box-shadow:-4px -3px 0 #25f4ee,4px 3px 0 #fe2c55' : 'box-shadow:0 12px 30px ' + b[1] + '66'}">${ic(b[0], 'ic" style="width:64px;height:64px')}</span>`).join(''), 'left:0;top:1210px;width:1080px;display:flex;justify-content:center;gap:30px');
  const h = el(root, '<div class="mono" style="text-align:center;font-size:26px;color:var(--gold-hi);letter-spacing:.14em">@mtgtribe  ·  @musathegiant  ·  mtgtribe.com/group</div>', 'left:0;top:1360px;width:1080px');
  const risk = el(root, '<div style="text-align:center;font:600 26px/1.4 var(--f-b);color:var(--muted)">Education only, not financial advice. Always do your own research.</div>', 'left:90px;top:1760px;width:900px');
  return { ph, l, sig, url, row, h, risk };
}, (s, t) => {
  const u = s.ui, a = pop(t, tEnd, .5), b = pop(t, tEnd + .25, .45), c = pop(t, tEnd + .45, .45), d = pop(t, tEnd + .65, .45);
  put(u.ph, { o: a.o, s: a.s }); put(u.l, { o: b.o, s: b.s }); put(u.sig, { o: b.o }); put(u.url, { o: c.o, s: c.s * (1 + .02 * Math.sin((t - tEnd) * 4)) });
  put(u.row, { o: d.o, y: (1 - d.o) * 40 }); put(u.h, { o: d.o }); put(u.risk, { o: d.o });
});
snd('whoosh', tEnd - .05); snd('pop', tEnd + .45, 1);

// ------------------------------------------------------------------ emoji pops on key words
const EMO = [['welcome', 'well', 1, '👏', 'r'], ['lock', 'second', 1, '🔐', 'l'], ['app', 'download', 1, '📲', 'r'], ['scan', 'camera', 1, '📷', 'l'],
  ['backup', 'spare', 1, '🔑', 'r'], ['done', 'done', 1, '🎉', 'r'], ['habits', 'never', 1, '🤫', 'l'], ['cta', 'questions', 1, '💬', 'r']];
const emo = $('#emo');
const EM = EMO.map(e => { const t0 = cue(e[0], e[1], e[2]); const d = el(emo, e[3], ''); d.className = 'e'; snd('pop', t0, .55); return { t0, d, side: e[4] }; });

// ------------------------------------------------------------------ captions (key words in lime)
const KEY = /^(Google|Authenticator[.,]?|2FA[.,:]?|QR|Set|up|Confirm|Copy|setup|key|Enter|Add\.|Finish\.|plus|six-digit|backup|codes,?|Scan|Log|withdrawals\.)$/;
const capln = $('#capln'); let capIdx = -2;
function captions(t) {
  if (t > tEnd - .05) { put($('#cap'), { o: 0 }); return; }
  let k = -1; for (let i = 0; i < CH.length; i++) if (t >= CH[i].t0 - .08) k = i; else break;
  if (k < 0 || t > CH[k].t1 + .5) { put($('#cap'), { o: 0 }); return; }
  put($('#cap'), { o: 1 });
  if (k !== capIdx) {
    const inStep = t > tIn && t < tOut;
    capln.innerHTML = CH[k].ws.map(w => `<span class="w${inStep && KEY.test(w.w) ? ' k' : ''}">${w.w}</span>`).join(' '); capIdx = k;
  }
  const ws = capln.children, c = CH[k];
  for (let i = 0; i < ws.length; i++) { const on = t >= c.ws[i].t0 - .03 && (i === ws.length - 1 ? t <= c.t1 + .3 : t < c.ws[i + 1].t0 - .03); ws[i].classList.toggle('on', on); }
}

// ------------------------------------------------------------------ draw frame t
const scr = $('#scr'); let scrK = -1;
async function screenAt(t) {
  const k = Math.max(0, Math.min(1586, Math.round(srcAt(t) * 30)));
  if (k === scrK) return; scrK = k;
  scr.src = 'scr/f' + String(k).padStart(4, '0') + '.jpg';
  try { await scr.decode(); } catch (e) { console.error('screen', k, e && e.message); }
}
window.R = async function (t) {
  $('#prog').style.width = (cl(t / TOTAL) * 1080).toFixed(1) + 'px';
  $('#sweep').style.transform = `translateX(${((t * 90) % 2200).toFixed(1)}px) skewX(-18deg)`;
  put($('#hud'), { o: t > tEnd - .1 ? 1 - eo((t - tEnd + .1) / .4) : 1 });
  for (const s of scenes) { const o = win(t, s.a, s.b, s.a <= 0 ? 0 : .32, .32); s.root.style.opacity = o.toFixed(3); s.root.style.visibility = o > 0 ? 'visible' : 'hidden'; if (o > 0) s.update(s, t); }
  // the phone
  const po = win(t, tIn - .25, tOut + .1, .55, .45), inq = eo((t - tIn + .25) / .65), outq = eo((tOut + .1 - t) / .45);
  put($('#phone'), { o: po, y: (1 - Math.min(inq, outq)) * 160, s: .94 + .06 * Math.min(inq, outq) });
  put($('#step'), { o: win(t, tIn + .1, tOut - .1, .4, .3) });
  put(ANN, { o: po > .99 ? 1 : 0 });
  if (po > 0) {
    await screenAt(t);
    drawOv(t);
    // step band
    let st = STEPS[0]; STEPS.forEach(s => { if (t >= s.t) st = s; });
    const sp = pop(t, st.t, .4);
    $('#stepn').textContent = st.n; $('#stepn').style.transform = `scale(${sp.s.toFixed(3)})`; $('#stepn').style.background = st.good ? 'linear-gradient(180deg,#e8ffad,#c9ff4d)' : '';
    $('#stepk').textContent = st.good ? st.key : 'Step ' + st.n + ' of 6'; $('#stept').textContent = st.title;
    $('#stept').style.opacity = sp.o.toFixed(3); $('#stept').style.transform = `translateX(${((1 - sp.o) * 30).toFixed(1)}px)`;
    const num = st.good ? 7 : +st.n; [...dots.children].forEach((d, i) => d.className = i + 1 < num ? 'on' : i + 1 === num ? 'now' : '');
    // annotations
    for (const n of notes) { const p = popw(t, n.a, n.b); put(n.d, { o: p.o, s: .9 + .1 * p.s }); for (const q of n.parts) { const r = pop(t, q.t, .35); q.e.style.opacity = r.o.toFixed(3); q.e.style.transform = `scale(${r.s.toFixed(3)})`; } }
    okb(t, cue('done', 'done'));
  }
  // emoji
  for (const m of EM) {
    const q = t - m.t0; if (q < 0 || q > 2.1) { m.d.style.visibility = 'hidden'; continue; }
    const inPhone = t > tIn && t < tOut, x = inPhone ? (m.side === 'r' ? 952 : 22) : (m.side === 'r' ? 840 : 140), y = inPhone ? 1250 : 1320;
    const p = pop(t, m.t0, .4), out = 1 - cl((q - 1.6) / .5);
    m.d.style.left = x + 'px'; m.d.style.top = y + 'px'; put(m.d, { o: p.o * out, s: p.s * (inPhone ? .8 : 1), y: -60 * eo(q / 2), r: Math.sin(q * 5) * 6 });
  }
  captions(t);
};
window.READY = document.fonts.ready.then(() => true);
})();
