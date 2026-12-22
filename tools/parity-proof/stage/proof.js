/* Parity proof of payment tutorial: every element is a pure function of time t (seconds), so any frame renders on its own.
   window.TL (paragraphs and spoken words with times), window.CH (caption chunks). window.R(t) draws frame t; window.SFX lists the sounds.
   Helpers, scenes and the signature ending come from tools/site-tour/stage/tour.js; the phone shows Parity's Funds page drawn in stage.html. */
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
const tIn = T('funds', -.55), tOut = T('recap', -.25), tEnd = E('bye', .25);
const tapF = cue('funds', 'funds', 1, .3), tSwitch = tapF + .3;
const tapW = cue('access', 'button', 1, .15), tUnlock = cue('access', 'unlocks', 1, -.05);
const tWal = T('hash', -.3), tBack = T('fill', -.35);
const tCopy = cue('hash', 'hash', 1, .15);
const tType = cue('fill', 'type'), tPaste = cue('fill', 'paste', 1, .35);
const tTapS = cue('submit', 'verification', 1, .1);
const mode = t => t < tSwitch ? 'dash' : t < tWal ? 'dep' : t < tBack ? 'wal' : 'dep';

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
  const hook = el(root, '<div class="big st" style="text-align:center">Submit your</div><div class="big gt" style="text-align:center;margin-top:10px;font-size:118px">proof of payment</div>', 'left:0;top:830px;width:1080px');
  const hookc = chipAt(root, ic('receipt') + 'Parity, step by step', 1150);
  const name = el(root, '<div class="gt" style="font:400 190px/.9 var(--f-d);text-align:center">MTG</div><div class="mono" style="text-align:center;font-size:30px;color:var(--gold-hi);margin-top:22px">Your Digital Architect</div>', 'left:0;top:850px;width:1080px');
  const thx = chipAt(root, '❤️ Thank you for watching', 1190);
  return { logo, hook, hookc, name, thx };
}, (s, t) => {
  const u = s.ui, tn = (N || !P.hi) ? 1e9 : cue('hi', 'mtg', 1, -.15);
  put(u.logo, { o: 1, s: .96 + .04 * Math.sin(t * 1.6) });
  const ho = t < tn ? 1 : 1 - eo((t - tn) / .35);
  put(u.hook, { o: ho, y: (1 - ho) * -30 }); put(u.hookc, { o: N && P.hi ? 1 - pop(t, cue('hi', 'thank', 1, -.2), .3).o : ho });
  const pn = pop(t, tn + .1, .5); put(u.name, { o: pn.o, s: pn.s });
  const pt = P.hi ? pop(t, cue('hi', 'thank'), .45) : { o: 0, s: 1 }; put(u.thx, { o: pt.o, s: pt.s });
});
if (P.hi) { if (!N) snd('whoosh', cue('hi', 'mtg', 1, -.05)); snd('pop', cue('hi', 'thank'), .7); }

scene('welcome', T('welcome', -.18), T('outline', -.12), root => {
  const logo = el(root, disc(210), 'left:435px;top:380px');
  const l1 = bigline(root, 'Well done', 660, 'big gt', 'font-size:150px');
  const c1 = chipAt(root, '☝️ One more step makes it count', 860);
  const l2 = bigline(root, 'Your proof', 1010, 'mid st'); const l3 = bigline(root, 'of payment', 1110, 'mid gt');
  const b = burst(root, 540, 740, 34, 7);
  return { logo, l1, c1, l2, l3, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('welcome', -.1), .5), w = pop(t, cue('welcome', 'well'), .5);
  put(u.logo, { o: a.o, s: a.s }); put(u.l1, { o: w.o, s: w.s }); u.b(t, cue('welcome', 'well'));
  const c = pop(t, cue('welcome', 'count', 1, -.4), .45); put(u.c1, { o: c.o, s: c.s });
  const p = pop(t, cue('welcome', 'proof'), .45); put(u.l2, { o: p.o, s: p.s }); put(u.l3, { o: p.o, s: p.s });
});
snd('whoosh', T('welcome', -.15)); snd('pop', cue('welcome', 'well'), .9); snd('pop', cue('welcome', 'proof'), .7);

const OUTLINE = [['💸', 'Send your deposit', ['outline', 'send']], ['#️⃣', 'Copy your transaction hash', ['outline', 'copy']], ['✅', 'Submit your proof of payment', ['outline', 'submit']]];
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

// ------------------------------------------------------------------ the phone: steps, address bar, scroll, rings, taps
const STEPS = [{ n: '1', title: 'Tap Funds', t: tIn + .2 }, { n: '2', title: 'Accept the conditions', from: 'access' }, { n: '3', title: 'Send the right token', from: 'token' },
  { n: '4', title: 'Copy your hash', from: 'hash' }, { n: '5', title: 'Fill in the form', from: 'fill' }, { n: '6', title: 'Submit', from: 'submit' },
  { n: '!', title: 'Two smart habits', from: 'habits', good: true }];
STEPS.forEach((s, i) => { if (i) { s.t = T(s.from, -.25); snd('whoosh', s.t, .8); } });
const dots = $('#dots'); for (let i = 0; i < 6; i++) dots.appendChild(document.createElement('i'));
const ADDR = [[tIn + .35, 2.2], [tSwitch, 1.6], [tWal, 1.8], [tBack, 1.6]]; ADDR.forEach(a => snd('tick', a[0], .6));
const URL0 = ic('lock') + '<span id="purl"><b>parity.club</b><span>/account</span></span>', URL1 = ic('lock') + '<span id="purl"><b>parity.club</b><span>/account#deposit</span></span>',
  URLW = ic('wallet') + '<span id="purl"><b>Your wallet or exchange</b><span> (example)</span></span>';
const pbar = $('#pbar'); let pbarK = '';

// rings: [element id, t0, t1]; taps: [element id, t]
const RINGS = [['navF', cue('funds', 'tap', 1, -.1), tapF + .35], ['wbtn', cue('access', 'wallet', 1, -.1), tapW + .4], ['rtok', cue('token', 'send'), E('gas', .2)],
  ['txrow', cue('hash', 'copy', 1, -.1), tCopy + .5], ['tx0', cue('find', 'zero', 1, -.05), cue('find', 'binance', 1, .2)],
  ['fA', cue('fill', 'type', 1, -.15), tPaste - .45], ['fH', cue('fill', 'paste', 1, -.15), tPaste + .9], ['pbtn', cue('submit', 'tap', 1, -.1), tTapS + .45],
  ['help', T('habits', -.1), E('habits', .3)]];
const TAPS = [['navF', tapF], ['wbtn', tapW], ['cpy', tCopy], ['fA', cue('fill', 'type', 1, -.25)], ['fH', tPaste - .3], ['pbtn', tTapS]];
TAPS.forEach(tp => snd('click', tp[1], 1)); RINGS.forEach(r => snd('tick', r[1], .5));
const pview = $('#pview'), ov = $('#ov');
function local(id) {
  const e = document.getElementById(id), r = e.getBoundingClientRect(), p = pview.getBoundingClientRect(), k = p.width / 760;
  return { x: (r.left - p.left) / k, y: (r.top - p.top) / k, w: r.width / k, h: r.height / k };
}
function drawOv(t) {
  let h = '';
  for (const [id, a, b] of RINGS) {
    const o = win(t, a, b, .22, .25); if (o <= 0) continue;
    const r = local(id), pd = id === 'tx0' ? 6 : 10, dr = eo((t - a) / .45), L = 2 * (r.w + r.h + 4 * pd), pl = 1 + .03 * Math.sin((t - a) * 6);
    const cx = r.x + r.w / 2, cy = r.y + r.h / 2, W = (r.w + 2 * pd) * pl, H = (r.h + 2 * pd) * pl;
    h += `<rect x="${(cx - W / 2).toFixed(1)}" y="${(cy - H / 2).toFixed(1)}" width="${W.toFixed(1)}" height="${H.toFixed(1)}" rx="22" fill="rgba(201,255,77,.07)" stroke="#9be02a" stroke-width="5" opacity="${o.toFixed(3)}" stroke-dasharray="${(L * dr).toFixed(1)} ${L}" style="filter:drop-shadow(0 0 8px rgba(155,224,42,.8))"/>`;
  }
  for (const [id, tt] of TAPS) {
    const q = t - tt; if (q < -.5 || q > .8) continue;
    const r = local(id), x = r.x + r.w * (id === 'cpy' ? .5 : id.startsWith('f') ? .3 : .5), y = r.y + r.h / 2;
    const pre = cl((q + .5) / .3), press = q < 0 ? 1 : q < .12 ? 1 - q / .12 * .25 : .75 + .25 * cl((q - .12) / .2), fade = q > .35 ? 1 - cl((q - .35) / .45) : 1;
    h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(26 * press).toFixed(2)}" fill="rgba(255,255,255,.85)" stroke="#9be02a" stroke-width="5" opacity="${(pre * fade).toFixed(3)}"/>`;
    if (q >= 0) h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(28 + 80 * eo(q / .6)).toFixed(2)}" fill="none" stroke="#9be02a" stroke-width="${(6 * (1 - cl(q / .7))).toFixed(2)}" opacity="${(1 - cl(q / .7)).toFixed(3)}"/>`;
  }
  ov.innerHTML = h;
}
// the Funds page scroll: [time, element id or 0, offset above it]
let SCR = null;
function scrollAt(t) {
  if (!SCR) {
    const off = id => document.getElementById(id).offsetTop;     // offsetParent is #depScroll (the cards are not positioned)
    SCR = [[0, 0], [T('token', -.3), off('rtok') - 260], [tBack, off('labA') - 120]];
  }
  let y = 0; for (const [tt, v] of SCR) { if (tt > t) break; y = y + (v - y) * eio((t - tt) / .8); }
  return y;
}

// annotation chips and cards over the phone (stage coordinates)
const ANN = $('#ann'); const notes = [];
function note(html, y, a, b, cls = 'chip', x = null) {
  const d = el(ANN, `<div class="${cls}" style="${cls === 'note' ? 'width:860px' : ''}">${html}</div>`, x == null ? `left:0;top:${y}px;width:1080px;display:flex;justify-content:center` : `left:${x}px;top:${y}px`);
  const n = { d, a, b, parts: [] }; notes.push(n); snd('pop', a, .6); return n;
}
const pillsOf = (arr) => arr.map(p => typeof p === 'string' ? `<span class="or">${p}</span>` : `<span class="pill ${p[1] || ''}" data-t="${p[2]}">${p[0]}</span>`).join('');
note(ic('wallet') + 'The wallet access button', 560, cue('access', 'wallet'), tapW + .6);
note(ic('unlock') + 'Conditions accepted: the form opens', 1480, tUnlock, E('access', .7), 'chip lime');
note(`<div class="nk">Send</div><div class="pills">${pillsOf([['USDT', 'g', cue('token', 'u', 1)], 'or', ['USDC', 'g', cue('token', 'u', 2)]])}</div>
  <div class="pills" style="margin-top:16px"><span class="or">on</span>${pillsOf([['ERC20', '', cue('token', 'e', 1)], 'or', ['BEP20', '', cue('token', 'b', 1)]])}</div>
  <div class="pills" style="margin-top:18px"><span class="pill" data-t="${cue('token', 'address')}">${ic('send')}To the deposit address Parity gives you</span></div>`, 1040, cue('token', 'send'), T('gas', -.2), 'note');
note(`<div class="nk">From your own wallet? Keep a little for gas</div><div class="pills">${pillsOf([['⛽ ETH <small>on ERC20</small>', 'g', cue('gas', 'e', 1)], 'or', ['⛽ BNB <small>on BEP20</small>', 'g', cue('gas', 'b', 1)]])}</div>
  <div class="pills" style="margin-top:18px"><span class="pill" data-t="${cue('gas', 'fee')}">${ic('fuel')}For the network fee</span></div>`, 1060, cue('gas', 'sending'), E('gas', .5), 'note');
note(`<div class="nk">Think of it as</div><div class="pills"><span class="pill g" data-t="${cue('hash', 'tracking')}">${ic('package')}The tracking number on a parcel</span></div>
  <div class="pills" style="margin-top:16px"><span class="pill" data-t="${cue('hash', 'proves')}">${ic('check')}Proves your payment was sent</span></div>
  <div class="pills" style="margin-top:16px"><span class="pill" data-t="${cue('hash', 'anyone')}">${ic('search')}Anyone can look it up</span></div>`, 1080, cue('hash', 'think'), E('hash', .4), 'note');
note(`<div class="nk">Your transaction hash</div><div class="pills"><span class="pill g" data-t="${cue('find', 'zero')}">Starts with 0x</span><span class="pill" data-t="${cue('find', 'binance')}">On Binance: TxID</span></div>`, 1120, cue('find', 'zero', 1, -.15), E('find', .6), 'note');
note(ic('shield-check') + 'Not a password: safe to share', 1180, cue('safe', 'password', 1, -.1), E('safe', .6), 'chip lime');
note(ic('pointer') + 'The exact amount you sent', 1480, tType, tPaste - .5);
note(ic('clipboard-paste') + 'Paste your hash', 1480, cue('fill', 'paste', 1, -.1), E('fill', .6), 'chip lime');
note(ic('circle-check') + 'Sent for verification', 1400, cue('submit', 'done'), cue('submit', 'checks', 1, -.1), 'chip lime');
note(ic('search') + 'Parity checks it, then credits it', 1480, cue('submit', 'checks'), E('submit', .5));
note(ic('receipt') + 'Keep your payment receipt', 1300, cue('habits', 'keep'), E('habits', .4));
note(ic('hourglass') + 'Pending? No second payment', 1420, cue('habits', 'pending'), E('habits', .4), 'chip lime');
notes.forEach(n => n.parts = [...n.d.querySelectorAll('[data-t]')].map(e => ({ e, t: +e.dataset.t })));
notes.forEach(n => n.parts.forEach(p => snd('tick', p.t, .55)));
// the big check when the payment is submitted
const okc = el(ANN, `<div style="width:260px;height:260px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 50% 35%,#8ff08f,#1f9d55);box-shadow:0 0 0 10px rgba(70,224,168,.25),0 0 80px rgba(70,224,168,.6);color:#fff">${ic('check', 'ic" style="width:150px;height:150px;stroke-width:3')}</div>`, 'left:410px;top:1080px');
const okb = burst(ANN, 540, 1210, 36, 31, ['#46e0a8', '#c9ff4d', '#ffd98e', '#fff']);
snd('pop', cue('submit', 'done'), 1.1);

// ------------------------------------------------------------------ after the steps: recap, questions, sharing, the ending
const RECAP = [['💸', 'Send your deposit', ['recap', 'send']], ['#️⃣', 'Copy your transaction hash', ['recap', 'copy']], ['✅', 'Submit your proof of payment', ['recap', 'submit']]];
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
  const l1 = bigline(root, 'Proof of payment', 690, 'mid st'); const l2 = bigline(root, 'Done right', 795, 'big gt');
  const row = el(root, ['🧾', '✅', '🎉', '💪', '🚀'].map(e => `<span class="ej" style="display:inline-block;font-size:104px">${e}</span>`).join(''), 'left:0;top:1030px;width:1080px;display:flex;justify-content:center;gap:36px');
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
if (N) { ['🧾', '✅', '🎉', '💪', '🚀'].forEach((e, i) => snd('pop', tEnd + .6 + i * .2, .6)); snd('pop', tEnd + 1.7, .8); }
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
const EMO = [['welcome', 'well', 1, '👏', 'r'], ['token', 'send', 1, '💸', 'r'], ['gas', 'fee', 1, '⛽', 'l'], ['hash', 'parcel', 1, '📦', 'r'], ['safe', 'password', 1, '🔐', 'l'],
  ['submit', 'done', 1, '🎉', 'r'], ['habits', 'receipt', 1, '🧾', 'l'], ['habits', 'pending', 1, '⏳', 'r']].concat([['cta', 'questions', 1, '💬', 'r']]);
const emo = $('#emo');
const EM = EMO.map(e => { const t0 = cue(e[0], e[1], e[2]); const d = el(emo, e[3], ''); d.className = 'e'; snd('pop', t0, .55); return { t0, d, side: e[4] }; });

// ------------------------------------------------------------------ captions (key words in lime)
const KEY = /^(Funds,?|Amount|sent,?|Transaction|hash\.?|hash,?|Submit|payment|verification\.|0x,|TxID\.|wallet|access|button,|USDT|USDC,?|ERC20|BEP20,?|ETH|BNB)$/;
const capln = $('#capln'); let capIdx = -2; const KEYPAR = new Set(['funds', 'access', 'token', 'gas', 'find', 'fill', 'submit']);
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
const sDash = $('#sDash'), sDep = $('#sDep'), sWal = $('#sWal'), depScroll = $('#depScroll'), navF = $('#navF');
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
    const m = mode(t);
    // screens crossfade
    const fd = (a) => cl((t - a) / .3);
    sDash.style.opacity = m === 'dash' ? 1 : 1 - fd(tSwitch);
    sDep.style.opacity = m === 'dep' ? (t < tWal ? fd(tSwitch) : fd(tBack)) : (m === 'wal' ? 1 - fd(tWal) : 0);
    sWal.style.opacity = m === 'wal' ? fd(tWal) : (t >= tBack ? 1 - fd(tBack) : 0);
    $('#nav').style.opacity = m === 'wal' ? 1 - fd(tWal) : (t >= tBack ? fd(tBack) : 1);
    navF.className = t >= tapF + .05 ? 'on' : '';
    const key = m === 'wal' ? 'w' : t >= tSwitch ? '1' : '0';
    if (key !== pbarK) { pbar.innerHTML = key === 'w' ? URLW : key === '1' ? URL1 : URL0; pbarK = key; }
    let ra = 0; for (const a of ADDR) ra = Math.max(ra, win(t, a[0], a[0] + a[1], .2, .35)); $('#addring').style.opacity = ra.toFixed(3);
    // the Funds page: scroll, unlock, typing, paste, submit
    depScroll.style.transform = `translateY(${(-scrollAt(t)).toFixed(1)}px)`;
    const un = cl((t - tUnlock) / .4);
    document.querySelectorAll('#sDep .lk').forEach(e => e.style.opacity = (1 - un).toFixed(3));
    $('#lockl').style.opacity = (1 - .75 * un).toFixed(3);
    $('#fA').classList.toggle('on', un > .5); $('#fH').classList.toggle('on', un > .5);
    const wq = t - tapW; $('#wbtn').style.transform = `scale(${wq > 0 && wq < .25 ? .94 : 1})`;
    const typed = '1000'.slice(0, Math.max(0, Math.min(4, Math.floor((t - tType - .15) / .16) + 1)));
    const focA = t > tType - .25 && t < tPaste - .45, focH = t > tPaste - .45 && t < tPaste + 1.2;
    $('#vA').innerHTML = (t > tType - .1 ? typed : '') + (focA && Math.floor(t * 2.4) % 2 === 0 ? '<i class="caret"></i>' : '');
    $('#fA').classList.toggle('focus', focA); $('#fH').classList.toggle('focus', focH);
    const pasted = t >= tPaste; $('#phH').style.display = pasted ? 'none' : ''; $('#vH').textContent = pasted ? '0x7a3f9c...e2c91e' : '';
    $('#pbtn').classList.toggle('on', t > tPaste + .3);
    const sq = t - tTapS; $('#pbtn').style.transform = `scale(${sq > 0 && sq < .25 ? .96 : 1})`;
    // the wallet example: copy toast
    put($('#toast'), { o: win(t, tCopy + .1, tCopy + 1.4, .15, .3), y: 0 }); $('#toast').style.transform += ' translateX(-50%)';
    drawOv(t);
    // step band
    let st = STEPS[0], si = 0; STEPS.forEach((s, i) => { if (t >= s.t) { st = s; si = i; } });
    const sp = pop(t, st.t, .4);
    $('#stepn').textContent = st.n; $('#stepn').style.transform = `scale(${sp.s.toFixed(3)})`; $('#stepn').style.background = st.good ? 'linear-gradient(180deg,#e8ffad,#c9ff4d)' : '';
    $('#stepk').textContent = st.good ? 'Good to know' : 'Step ' + st.n + ' of 6'; $('#stept').textContent = st.title;
    $('#stept').style.opacity = sp.o.toFixed(3); $('#stept').style.transform = `translateX(${((1 - sp.o) * 30).toFixed(1)}px)`;
    const num = st.good ? 7 : +st.n; [...dots.children].forEach((d, i) => d.className = i + 1 < num ? 'on' : i + 1 === num ? 'now' : '');
    // annotations
    for (const n of notes) { const p = popw(t, n.a, n.b); put(n.d, { o: p.o, s: .9 + .1 * p.s }); for (const q of n.parts) { const r = pop(t, q.t, .35); q.e.style.opacity = r.o.toFixed(3); q.e.style.transform = `scale(${r.s.toFixed(3)})`; } }
    const ok = popw(t, cue('submit', 'done', 1, -.05), cue('submit', 'checks', 1, .4), .5); put(okc, { o: ok.o, s: ok.s }); okb(t, cue('submit', 'done'));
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
