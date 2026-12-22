/* MTG's Parity deposit tutorial: every element is a pure function of time t (seconds), so any frame renders on its own.
   window.TL (paragraphs and spoken words with times), window.CH (caption chunks). window.R(t) draws frame t; window.SFX lists the sounds.
   Helpers, scenes and the signature ending from tools/parity-2fa/stage/twofa.js. The phone shows MTG's own deposit (20 Dec 2026): masked
   stills of his recording and his two screenshots (screens.py, scr/<id>.jpg, 590 x 1280), shot by shot (SHOTS), each still in a camera
   layer that zooms to what the voice names, with rings, taps and chips on the words that name them (coordinates in the still's pixels). */
(function () {
'use strict';
const TL = window.TL, CH = window.CH, TOTAL = TL.total;
// NEUTRAL: the client cut (tools/parity-copies/client_cut.py): his voice, but not his name, music, signature, address or socials
const N = !!window.NEUTRAL;
const P = {}; TL.paras.forEach(p => P[p.id] = p);
const norm = w => w.toLowerCase().replace(/[^\w']/g, '');
function cue(id, word, n = 1, d = 0) { let k = 0; for (const w of P[id].words) if (norm(w.w).startsWith(word)) { if (++k === n) return w.t0 + d; } throw new Error('cue ' + id + ' ' + word); }
function cueE(id, word, n = 1, d = 0) { let k = 0; for (const w of P[id].words) if (norm(w.w) === word) { if (++k === n) return w.t0 + d; } throw new Error('cueE ' + id + ' ' + word); }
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
const rowsList = (root, top, items, tick) => {
  const lst = el(root, '', `left:70px;top:${top}px;width:940px`); lst.className = 'abs list'; lst.style.position = 'absolute';
  return items.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = (tick ? '' : `<span class="n">${i + 1}</span>`) + `<span class="em">${r[0]}</span><span>${r[1]}</span>` + (tick ? `<span class="tk">${ic('check')}</span>` : ''); lst.appendChild(d); return d; });
};

// greeting: frame 0 is the cover (the Parity disc and the hook)
scene('hi', 0, T('welcome', -.12), root => {
  const logo = el(root, disc(300), 'left:390px;top:330px');
  const hook = el(root, '<div class="mid st" style="text-align:center">How to</div><div class="big gt" style="text-align:center;margin-top:4px;font-size:200px;line-height:.92">Deposit</div><div class="mid st" style="text-align:center;margin-top:8px">on Parity</div>', 'left:0;top:700px;width:1080px');
  const hookc = chipAt(root, '💵 My real $1,000 deposit, step by step', 1180);
  const name = el(root, '<div class="gt" style="font:400 190px/.9 var(--f-d);text-align:center">MTG</div><div class="mono" style="text-align:center;font-size:30px;color:var(--gold-hi);margin-top:22px">Your Digital Architect</div>', 'left:0;top:820px;width:1080px');
  const thx = chipAt(root, '❤️ Thank you for watching', 1180);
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

scene('welcome', T('welcome', -.18), T('careful', -.12), root => {
  const logo = el(root, disc(210), 'left:435px;top:380px');
  const l1 = bigline(root, 'Well done', 660, 'big gt', 'font-size:150px');
  const c1 = chipAt(root, ic('circle-check') + 'Your Parity account is open', 860);
  const l2 = bigline(root, 'Now let\'s', 1010, 'mid st'); const l3 = bigline(root, 'Fund it', 1100, 'big gt', 'font-size:170px');
  const c2 = chipAt(root, '🤝 Together, step by step', 1300);
  const b = burst(root, 540, 740, 34, 7);
  return { logo, l1, c1, l2, l3, c2, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('welcome', -.1), .5), w = pop(t, cue('welcome', 'well'), .5);
  put(u.logo, { o: a.o, s: a.s }); put(u.l1, { o: w.o, s: w.s }); u.b(t, cue('welcome', 'well'));
  const c = pop(t, cue('welcome', 'opening', 1, -.1), .45); put(u.c1, { o: c.o, s: c.s });
  const p = pop(t, cue('welcome', 'fund'), .45); put(u.l2, { o: p.o, s: p.s }); put(u.l3, { o: p.o, s: p.s });
  const q = pop(t, cue('welcome', 'together'), .45); put(u.c2, { o: q.o, s: q.s });
});
snd('whoosh', T('welcome', -.15)); snd('pop', cue('welcome', 'well'), .9); snd('pop', cue('welcome', 'fund'), .7); snd('tick', cue('welcome', 'together'), .6);

// a letter with no return address: once it's posted, it can't be called back
scene('careful', T('careful', -.16), T('outline', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">Sending crypto is like</div><div class="mid st" style="text-align:center;margin-top:16px">Posting a letter</div>', 'left:0;top:380px;width:1080px');
  const box = el(root, '<span class="ej" style="font-size:230px;line-height:1">📮</span>', 'left:700px;top:640px');
  const env = el(root, '<div style="width:300px;height:200px;border-radius:18px;background:linear-gradient(180deg,#fff8e6,#f3e2b8);box-shadow:0 30px 60px rgba(0,0,0,.55);position:relative;overflow:hidden"><svg viewBox="0 0 300 200" style="position:absolute;inset:0"><path d="M0 0 L150 110 L300 0" fill="none" stroke="#c9a45a" stroke-width="6"/></svg><div style="position:absolute;right:14px;top:14px;width:52px;height:62px;border-radius:6px;background:#f2ad3c;box-shadow:inset 0 0 0 4px #fff3d0"></div></div>', 'left:170px;top:660px');
  const stamp = el(root, '<div style="padding:14px 22px;border-radius:14px;font:400 44px/1 var(--f-d);letter-spacing:.04em;color:#ffb4a0;box-shadow:inset 0 0 0 5px #ff8a6e;transform:rotate(-8deg);background:rgba(40,10,6,.55)">NO RETURN ADDRESS</div>', 'left:110px;top:900px');
  const back = el(root, '<div class="mid st" style="text-align:center">Once it\'s sent,</div><div class="mid gt" style="text-align:center">it can\'t be called back</div>', 'left:0;top:1060px;width:1080px');
  const c = chipAt(root, '✔️ So we check everything twice', 1300, 'lime');
  return { k, box, env, stamp, back, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('careful', 'posting', 1, -.15), .45); put(u.k, { o: a.o, s: a.s });
  const e0 = cue('careful', 'letter', 1, -.1), b = pop(t, e0, .45); put(u.box, { o: b.o, s: b.s });
  const fly = eio((t - cue('careful', 'once', 1, -.1)) / .7);
  put(u.env, { o: b.o * (1 - cl((fly - .85) / .15)), s: b.s * (1 - .55 * fly), x: 520 * fly, y: -40 * Math.sin(fly * Math.PI) + 40 * fly, r: 10 * fly });
  const st = pop(t, cue('careful', 'return', 1, -.05), .35); put(u.stamp, { o: st.o * (1 - fly), s: 1.4 - .4 * eo((t - cue('careful', 'return', 1, -.05)) / .3) });
  const bk = pop(t, cue('careful', 'once', 1, -.1), .45); put(u.back, { o: bk.o, s: bk.s });
  const z = pop(t, cue('careful', 'check', 1, -.1), .45); put(u.c, { o: z.o, s: z.s });
});
snd('whoosh', T('careful', -.12)); snd('pop', cue('careful', 'letter', 1, -.1), .7); snd('click', cue('careful', 'return', 1, -.05), .8);
snd('whoosh', cue('careful', 'once', 1, -.1), .7); snd('pop', cue('careful', 'check', 1, -.1), .9);

const OUTLINE = [['🔐', 'Get your deposit address', ['outline', 'get']], ['💸', 'Send your USDT from Binance', ['outline', 'send']], ['🧾', 'Submit your proof of payment', ['outline', 'submit']]];
scene('outline', T('outline', -.16), tIn + .15, root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:16px">3 simple moves</div>', 'left:0;top:400px;width:1080px');
  const rows = rowsList(root, 640, OUTLINE, false);
  const pz = chipAt(root, ic('pause') + 'Pause any step and follow along', 1240);
  return { k, rows, pz };
}, (s, t) => {
  const u = s.ui; const a = pop(t, T('outline', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...OUTLINE[i][2]), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const z = pop(t, cue('pause', 'pause'), .45); put(u.pz, { o: z.o, s: z.s });
});
snd('whoosh', T('outline', -.12)); OUTLINE.forEach(r => snd('tick', cue(...r[2]))); snd('pop', cue('pause', 'pause'), .7);

// ------------------------------------------------------------------ the phone: MTG's own screens
// SHOTS: from time t the phone shows still id at zoom z centred on (fx, fy) (still pixels). The same still again: the camera glides there
// in d seconds. A new still: it fades in over the last one (0.28 s), already framed.
const K = 618 / 590, VW = 618, VH = 1341;
const S = (t, id, z = 1, fx = 295, fy = 640, d = .7) => ({ t, id, z, fx, fy, d });
const SHOTS = [
  S(tIn - .3, 'dash'),                                                     // the dashboard: Add funds, Funds
  S(cue('funds', 'funds', 2, .55), 'funds'),                               // the Funds page
  S(T('review', -.1), 'funds', 1.12, 300, 640),                            // allow up to 24 hours
  S(T('coin', -.2), 'funds', 1, 295, 640),
  S(cue('coin', 'choose', 1, .55), 'drop'),                                // the coin and network list
  S(cue('coin', 'smart', 1, .5), 'selected', 1.12, 300, 470),              // Selected: USDT BNB Smart Chain (BEP-20)
  S(T('rule', -.25), 'info', 1.12, 300, 760),                               // send only the selected token
  S(T('gas', -.1), 'info', 1.12, 300, 860),                                 // network gas
  S(T('open', -.25), 'info', 1.15, 295, 560),                              // Click here to deposit and view QR
  S(cue('open', 'take', 1, -.15), 'conditions', 1, 295, 640),              // the deposit conditions
  S(cue('open', 'take', 1, .5), 'conditions', 1.12, 295, 520, 3.2),
  S(T('intend', -.2), 'amount0', 1.2, 295, 760),                           // Intended deposit amount
  S(cue('intend', 'tick', 1, -.35), 'amount', 1.2, 295, 760),              // 1000, the box, Accept & Continue
  S(T('qr', -.2), 'qr', 1.1, 295, 740),                                    // the QR code and the address
  S(T('check', -.1), 'qr', 1.25, 292, 863),                                 // first and last characters
  S(cue('check', 'never', 1, -.1), 'qr', 1.2, 295, 780),
  S(T('binance', -.3), 'bnover'),                                          // Binance
  S(cueE('binance', 'send', 1, .45), 'method'),                            // Select Withdraw Method
  S(T('paste', -.3), 'addr0'),                                             // Enter address: Paste
  S(cue('paste', 'paste', 1, .55), 'addr', 1, 295, 640),                 // the pasted address
  S(cue('network', 'network', 1, .45), 'network'),                         // Choose Network: BSC
  S(cue('network', 'then', 1, -.3), 'addrbsc'),                            // BSC, Next
  S(T('fee', -.25), 'amt1000'),                            // 1000: fee, receive 999.99
  S(cue('fee', 'that', 1, -.2), 'amt1001'),                // 1001: receive 1,000.99
  S(cue('withdraw', 'answer', 1, -.25), 'whoto'),                          // Address Confirmation
  S(cue('withdraw', 'tick', 1, -.35), 'addrtype'),                         // the declaration, Submit
  S(T('confirm', -.25), 'confirm'),                        // Confirm order
  S(cue('confirm', 'enter', 1, -.15), 'verify'),                           // security codes
  S(T('wait', -.25), 'processing', 1.1, 300, 520),                        // Withdrawal Processing
  S(T('txid', -.2), 'processing', 1, 295, 640),                            // step 9: the card over it
  S(T('form', -.25), 'after', 1.12, 305, 780),                              // After sending, don't forget ...
  S(cue('form', 'fill', 1, -.1), 'form', 1.25, 295, 470),                  // Amount sent
  S(cue('form', 'paste', 1, -.15), 'hash', 1.25, 295, 330),                // the hash pasted
  S(cue('form', 'last', 1, -.1), 'hash', 1.8, 430, 386),                   // its last characters
  S(T('submit', -.2), 'hashstart', 1.15, 295, 700),                        // Submit payment for verification
  S(cueE('submit', 'payment', 2, -.2), 'submitted', 1.15, 295, 960),       // Payment submitted
  S(T('pending', -.25), 'pending', 1.08, 300, 760),                         // Pending deposits 1
  S(T('credited', -.2), 'credited'),                        // verified: Trading total $1,000.00
  S(E('credited', .25), 'details', 1, 295, 640),                           // Recent activity: deposit $1,000.00
  S(T('more', -.25), 'credited'),                                          // adding more later: the same Add funds button (21 Dec 2026)
];
for (let i = 1; i < SHOTS.length; i++) if (!(SHOTS[i].t > SHOTS[i - 1].t)) throw new Error('shots out of order at ' + i + ' ' + SHOTS[i].id);
function shotAt(t) { let i = 0; for (let k = 0; k < SHOTS.length; k++) { if (SHOTS[k].t <= t) i = k; else break; } return i; }
function frame(i, t) {
  // camera state of shot i at time t: glides from the previous shot of the same still
  const s = SHOTS[i], p = SHOTS[i - 1];
  if (!p || p.id !== s.id) return { z: s.z, fx: s.fx, fy: s.fy };
  const a = frame(i - 1, s.t), q = eio((t - s.t) / s.d);
  return { z: a.z + (s.z - a.z) * q, fx: a.fx + (s.fx - a.fx) * q, fy: a.fy + (s.fy - a.fy) * q };
}
function camCss(c) {
  const z = c.z, tx = cl(VW / 2 - z * K * c.fx, VW - z * VW, 0), ty = cl(VH / 2 - z * K * c.fy, VH - z * VH, 0);
  return `translate(${tx.toFixed(2)}px,${ty.toFixed(2)}px) scale(${z.toFixed(4)})`;
}
// rings: [still, [x0, y0, x1, y1], from, to]; taps: [still, [x, y], time]; drags: [still, [x0, y0], [x1, y1], from, to]
const RINGS = [
  ['dash', [20, 522, 292, 600], cue('funds', 'add', 1, -.15), cue('funds', 'or', 1, .1)],
  ['dash', [252, 1032, 334, 1106], cue('funds', 'funds', 2, -.25), E('funds', .3)],
  ['funds', [46, 592, 548, 684], cue('review', 'allow', 1, -.15), E('review', .6)],
  ['funds', [44, 792, 562, 852], cue('coin', 'choose', 1, -.2), cue('coin', 'choose', 1, .5)],
  ['drop', [24, 528, 572, 612], cue('coin', 'sending', 1, -.1), cue('coin', 'smart', 1, .45)],
  ['selected', [44, 494, 562, 578], cue('coin', 'smart', 1, .6), E('coin', .8)],
  ['info', [44, 722, 562, 802], cue('rule', 'send', 1, -.15), E('rule', .3)],
  ['info', [44, 832, 562, 908], cue('gas', 'keep', 1, -.15), E('gas', .4)],
  ['info', [96, 548, 494, 642], cue('open', 'tap', 1, -.15), cue('open', 'take', 1, -.2)],
  ['amount0', [96, 758, 484, 888], cue('intend', 'enter', 1, -.1), cue('intend', 'tick', 1, -.4)],
  ['amount', [96, 590, 474, 660], cue('intend', 'tick', 1, -.3), cue('intend', 'tick', 1, .3)],
  ['amount', [96, 770, 136, 810], cue('intend', 'tick', 1, -.15), cue('intend', 'accept', 1, -.2)],
  ['amount', [80, 902, 364, 988], cue('intend', 'accept', 1, -.15), E('intend', .5)],
  ['qr', [44, 548, 296, 786], cue('qr', 'q', 1, -.1), cue('qr', 'own', 1, -.1)],
  ['qr', [58, 822, 526, 904], cue('qr', 'own', 1, -.05), cue('qr', 'tap', 1, -.1)],
  ['qr', [56, 918, 214, 960], cue('qr', 'tap', 1, -.15), E('qr', .6)],
  ['qr', [58, 822, 218, 904], cue('check', 'first', 1, -.1), cue('check', 'last', 1, -.05)],
  ['qr', [372, 822, 526, 904], cue('check', 'last', 1, -.05), cue('check', 'never', 1, -.15)],
  ['bnover', [178, 392, 282, 500], cueE('binance', 'send', 1, -.3), cueE('binance', 'send', 1, .45)],
  ['method', [44, 860, 572, 990], cue('binance', 'withdraw', 1, -.2), E('binance', .6)],
  ['addr0', [262, 414, 360, 462], cue('paste', 'paste', 1, -.25), cue('paste', 'paste', 1, .5)],
  ['addr', [20, 334, 204, 408], cue('paste', 'check', 1, -.05), cue('paste', 'characters', 1, 0)],
  ['addr', [400, 334, 570, 408], cue('paste', 'characters', 1, 0), E('paste', .6)],
  ['addr', [32, 182, 254, 228], cue('network', 'choose', 1, -.15), cue('network', 'network', 1, .45)],
  ['network', [92, 172, 570, 338], cue('network', 'for', 1, -.1), cue('network', 'then', 1, -.3)],
  ['addrbsc', [32, 182, 138, 228], cue('network', 'then', 1, -.2), cue('network', 'next', 1, -.25)],
  ['addrbsc', [24, 1106, 566, 1176], cue('network', 'next', 1, -.2), E('network', .6)],
  ['amt1000', [20, 548, 578, 598], cue('fee', 'fee', 1, -.1), cue('fee', 'would', 1, -.1)],
  ['amt1000', [20, 606, 578, 658], cue('fee', 'arrive', 1, -.15), cue('fee', 'that', 1, -.25)],
  ['amt1001', [20, 318, 340, 404], cue('fee', 'send', 1, -.1), E('fee', .3)],
  ['amt1001', [20, 606, 578, 658], cue('fee', 'one', 3, 0), E('web3', .1)],
  ['amt1001', [22, 698, 568, 782], cue('withdraw', 'tap', 1, -.15), cue('withdraw', 'answer', 1, -.3)],
  ['addrtype', [56, 366, 578, 508], cue('withdraw', 'tick', 1, -.15), cue('withdraw', 'submit', 1, -.2)],
  ['addrtype', [302, 1108, 568, 1194], cue('withdraw', 'submit', 1, -.2), E('withdraw', .6)],
  ['confirm', [66, 268, 524, 334], cue('confirm', 'amount', 1, -.1), cue('confirm', 'network', 1, -.1)],
  ['confirm', [96, 418, 524, 494], cue('confirm', 'network', 1, -.1), cue('confirm', 'address', 1, -.1)],
  ['confirm', [96, 542, 534, 620], cue('confirm', 'address', 1, -.1), cue('confirm', 'then', 1, -.15)],
  ['confirm', [12, 1088, 578, 1168], cue('confirm', 'slide', 1, -.2), cue('confirm', 'enter', 1, -.2)],
  ['verify', [22, 556, 568, 776], cue('confirm', 'security', 1, -.2), E('confirm', .9)],
  ['processing', [36, 388, 554, 514], cue('wait', 'processing', 1, -.2), E('wait', .4)],
  ['after', [58, 718, 568, 848], T('form', -.05), cue('form', 'fill', 1, -.15)],
  ['form', [46, 326, 474, 450], cue('form', 'amount', 1, -.15), cue('form', 'paste', 1, -.2)],
  ['hash', [48, 356, 524, 416], cue('form', 'paste', 1, .05), cue('form', 'last', 1, -.15)],
  ['hash', [352, 356, 524, 416], cue('form', 'last', 1, .25), E('form', .7)],
  ['hashstart', [66, 714, 424, 792], cue('submit', 'tap', 1, -.15), cueE('submit', 'payment', 2, -.25)],
  ['submitted', [52, 942, 568, 1028], cueE('submit', 'payment', 2, 0), E('submit', .8)],
  ['pending', [306, 792, 570, 884], cue('pending', 'one', 1, -.15), E('habits', 0)],
  ['credited', [32, 626, 562, 744], cue('credited', 'trading', 1, -.15), E('credited', .3)],
  ['details', [44, 872, 572, 928], cue('next', 'your', 1, -.1), cue('next', 'trades', 1, -.1)],
  ['details', [412, 200, 574, 280], cue('cutoff', 'awaiting', 1, -.2), E('cutoff', .5)],
  ['credited', [20, 522, 292, 600], cue('more', 'additional', 1, -.2), E('more', .5)],
];
const TAPS = [
  ['dash', [156, 561], cue('funds', 'funds', 1, .05)], ['dash', [292, 1060], cue('funds', 'funds', 2, .1)],
  ['funds', [300, 822], cue('coin', 'choose', 1, .25)], ['drop', [300, 568], cue('coin', 'smart', 1, .2)],
  ['info', [295, 595], cue('open', 'click', 1, .2)],
  ['amount', [116, 790], cue('intend', 'tick', 1, .05)], ['amount', [222, 945], cue('intend', 'accept', 1, .25)],
  ['qr', [130, 939], cue('qr', 'copy', 1, .1)],
  ['bnover', [230, 434], cueE('binance', 'send', 1, .2)], ['method', [300, 905], cue('binance', 'asset', 1, .05)],
  ['addr0', [310, 438], cue('paste', 'paste', 1, .2)],
  ['addr', [140, 205], cue('network', 'network', 1, .2)], ['network', [300, 215], cue('network', 'that', 1, .5)],
  ['addrbsc', [295, 1141], cue('network', 'next', 1, .1)],
  ['amt1001', [295, 740], cue('withdraw', 'withdraw', 1, .1)],
  ['whoto', [100, 229], cue('withdraw', 'answer', 1, .3)], ['whoto', [435, 1150], cue('withdraw', 'honestly', 1, .3)],
  ['addrtype', [72, 392], cue('withdraw', 'tick', 1, .1)], ['addrtype', [435, 1150], cue('withdraw', 'submit', 1, .1)],
  ['processing', [295, 1136], cue('txid', 'history', 1, .05)],
  ['hashstart', [245, 754], cue('submit', 'submit', 1, .1)],
];
const DRAGS = [['confirm', [58, 1128], [530, 1128], cue('confirm', 'slide', 1, -.05), cue('confirm', 'slide', 1, .95)]];
TAPS.forEach(tp => snd('click', tp[2], 1)); RINGS.forEach(r => snd('tick', r[2], .5)); DRAGS.forEach(d => snd('whoosh', d[3], .6));

const STEPS = [
  { n: '1', title: 'Open Funds', key: 'On Parity', from: 'funds', t: tIn + .2 }, { n: '2', title: 'Coin and network', key: 'On Parity', from: 'coin' },
  { n: '3', title: 'Accept the conditions', key: 'On Parity', from: 'open' }, { n: '4', title: 'Copy your address', key: 'On Parity', from: 'qr' },
  { n: '5', title: 'Withdraw from Binance', key: 'In Binance', from: 'binance' }, { n: '6', title: 'The same network', key: 'In Binance', from: 'network' },
  { n: '7', title: 'Send enough', key: 'In Binance', from: 'fee' }, { n: '8', title: 'Confirm and send', key: 'In Binance', from: 'withdraw' },
  { n: '9', title: 'Copy the TxID', key: 'In Binance', from: 'txid' }, { n: '10', title: 'Submit your proof', key: 'Back on Parity', from: 'form' },
  { n: '!', title: 'Two smart habits', key: 'Good to know', from: 'habits', good: true },
  { n: '✓', title: 'Deposit credited', key: 'Verified', from: 'credited', good: true },
  { n: '→', title: 'What happens next', key: 'Good to know', from: 'next', good: true },
  { n: '+', title: 'Adding more later', key: 'Good to know', from: 'more', good: true }];
STEPS.forEach((s, i) => { if (i) { s.t = T(s.from, -.25); snd('whoosh', s.t, .8); } });
const dots = $('#dots'); for (let i = 0; i < 10; i++) dots.appendChild(document.createElement('i'));

const camA = $('#camA'), camB = $('#camB'), imA = camA.querySelector('img'), imB = camB.querySelector('img'), ovB = camB.querySelector('svg'), ovA = camA.querySelector('svg');
function drawOv(svg, id, t, z) {
  let h = ''; const sw = 5 / z;
  for (const [sid, [x0, y0, x1, y1], a, b] of RINGS) {
    if (sid !== id) continue; const o = win(t, a, b, .22, .25); if (o <= 0) continue;
    const pd = 7, dr = eo((t - a) / .45), w = x1 - x0, hh = y1 - y0, L = 2 * (w + hh + 4 * pd), pl = 1 + .025 * Math.sin((t - a) * 6);
    const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, W = (w + 2 * pd) * pl, H = (hh + 2 * pd) * pl;
    h += `<rect x="${(cx - W / 2).toFixed(1)}" y="${(cy - H / 2).toFixed(1)}" width="${W.toFixed(1)}" height="${H.toFixed(1)}" rx="16" fill="rgba(201,255,77,.07)" stroke="#9be02a" stroke-width="${sw.toFixed(2)}" opacity="${o.toFixed(3)}" stroke-dasharray="${(L * dr).toFixed(1)} ${L}" style="filter:drop-shadow(0 0 6px rgba(155,224,42,.8))"/>`;
  }
  const tap = (x, y, q) => {
    const pre = cl((q + .5) / .3), press = q < 0 ? 1 : q < .12 ? 1 - q / .12 * .25 : .75 + .25 * cl((q - .12) / .2), fade = q > .35 ? 1 - cl((q - .35) / .45) : 1;
    let s = `<circle cx="${x}" cy="${y}" r="${(22 * press / Math.sqrt(z)).toFixed(2)}" fill="rgba(255,255,255,.85)" stroke="#9be02a" stroke-width="${sw.toFixed(2)}" opacity="${(pre * fade).toFixed(3)}"/>`;
    if (q >= 0) s += `<circle cx="${x}" cy="${y}" r="${((24 + 70 * eo(q / .6)) / Math.sqrt(z)).toFixed(2)}" fill="none" stroke="#9be02a" stroke-width="${(6 * (1 - cl(q / .7)) / z).toFixed(2)}" opacity="${(1 - cl(q / .7)).toFixed(3)}"/>`;
    return s;
  };
  for (const [sid, [x, y], tt] of TAPS) { if (sid !== id) continue; const q = t - tt; if (q < -.5 || q > .8) continue; h += tap(x, y, q); }
  for (const [sid, [x0, y0], [x1, y1], a, b] of DRAGS) {
    if (sid !== id || t < a - .5 || t > b + .6) continue;
    const q = eio((t - a) / (b - a)), x = x0 + (x1 - x0) * q, y = y0 + (y1 - y0) * q, o = cl((t - a + .5) / .3) * (t > b ? 1 - cl((t - b) / .5) : 1);
    h += `<path d="M${x0} ${y0} L${x.toFixed(1)} ${y.toFixed(1)}" stroke="#9be02a" stroke-width="${(10 / z).toFixed(2)}" stroke-linecap="round" opacity="${(o * .55).toFixed(3)}"/>`;
    h += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(24 / Math.sqrt(z)).toFixed(2)}" fill="rgba(255,255,255,.85)" stroke="#9be02a" stroke-width="${sw.toFixed(2)}" opacity="${o.toFixed(3)}"/>`;
  }
  svg.innerHTML = h;
}
const cur = { A: '', B: '' };
async function setImg(im, key, id) { if (cur[key] === id) return; cur[key] = id; im.src = 'scr/' + id + '.jpg'; try { await im.decode(); } catch (e) { console.error('still', id, e && e.message); } }
async function phoneAt(t) {
  const i = shotAt(t), s = SHOTS[i], p = SHOTS[i - 1], c = frame(i, t);
  const settle = (!p || p.id !== s.id) ? 1 + .025 * (1 - eo((t - s.t) / .5)) : 1;
  await setImg(imB, 'B', s.id); camB.style.transform = camCss({ ...c, z: c.z * settle });
  drawOv(ovB, s.id, t, c.z);
  const q = p && p.id !== s.id ? cl((t - s.t) / .22) : 1;
  camB.style.opacity = q.toFixed(3);
  if (q < 1) { const pc = frame(i - 1, s.t); await setImg(imA, 'A', p.id); camA.style.transform = camCss(pc); drawOv(ovA, p.id, t, pc.z); camA.style.visibility = 'visible'; }
  else camA.style.visibility = 'hidden';
}

// annotation chips and cards over the phone (stage coordinates)
const ANN = $('#ann'); const notes = [];
function note(html, y, a, b, cls = 'chip', x = null) {
  const d = el(ANN, `<div class="${cls}" style="${cls === 'note' ? 'width:880px' : ''}">${html}</div>`, x == null ? `left:0;top:${y}px;width:1080px;display:flex;justify-content:center` : `left:${x}px;top:${y}px`);
  const n = { d, a, b, parts: [] }; notes.push(n); snd('pop', a, .6); return n;
}
note(ic('timer') + 'Up to 24 hours to verify', 1440, cue('review', 'allow', 1, -.1), E('review', .6));
note(ic('circle-check') + 'USDT on BNB Smart Chain (BEP20)', 1440, cue('coin', 'smart', 1, .6), E('coin', .8), 'chip lime');
note(`<div class="nk">The golden rule</div><div class="pills"><span class="pill g" data-t="${cue('rule', 'token')}">${ic('check')}The right token</span><span class="pill" data-t="${cue('rule', 'network')}">${ic('check')}The right network</span></div>`,
  1300, cue('rule', 'golden', 1, -.1), E('rule', .3), 'note');
note(`<div class="nk">Network fee, in the chain's own coin</div><div class="pills"><span class="pill g" data-t="${cue('gas', 'e', 1)}">${ic('fuel')}ETH on ERC20</span><span class="pill" data-t="${cue('gas', 'b', 2)}">${ic('fuel')}BNB on BEP20</span></div>`,
  1300, cue('gas', 'keep', 1, -.1), E('gas', .4), 'note');
note(ic('book-open') + 'Read the deposit conditions', 1440, cue('open', 'take', 1, -.1), E('open', .9));
note(ic('wallet') + 'Minimum deposit: $1,000', 300, cue('intend', 'enter', 1, -.1), cue('intend', 'tick', 1, -.35));
note(ic('copy') + 'Copy address, or scan the QR code', 1440, cue('qr', 'tap', 1, -.1), E('qr', .7));
note(`<div class="nk">Before you send, check</div><div class="pills"><span class="pill g" data-t="${cue('check', 'first')}">The first characters</span><span class="pill g" data-t="${cue('check', 'last')}">The last characters</span></div>`,
  300, cue('check', 'check', 1, -.1), cue('check', 'never', 1, -.15), 'note');
note(ic('shield-check') + 'Never copy an address from a video', 1440, cue('check', 'never', 1, -.1), E('check', .5), 'chip lime');
note(ic('wallet') + 'Any wallet that sends USDT works', 1440, cue('binance', 'any', 1, -.1), cueE('binance', 'send', 1, -.2));
note(ic('send') + 'Send, then Withdraw Asset', 1440, cueE('binance', 'send', 1, -.1), E('binance', .9));
note(ic('clipboard-paste') + 'Paste, then check again', 1440, cue('paste', 'paste', 1, .1), E('paste', .7));
note(`<div class="nk">Must match Parity</div><div class="pills"><span class="pill">Parity: BEP-20</span><span class="or" data-t="${cue('network', 'for', 1, -.1)}">=</span><span class="pill g" data-t="${cue('network', 'for')}">Binance: BSC</span></div>`,
  1300, cue('network', 'same', 1, -.1), cue('network', 'then', 1, -.3), 'note');
note(`<div class="nk">Binance takes the fee out</div><div class="pills"><span class="pill" data-t="${cue('fee', 'one', 1)}">Send $1,000</span><span class="or" data-t="${cue('fee', 'arrive', 1, -.1)}">→</span><span class="pill" data-t="${cue('fee', 'arrive')}">Arrives $999.99</span></div>
  <div class="pills" style="margin-top:16px"><span class="pill g" data-t="${cue('fee', 'that')}">Send $1,001</span><span class="or" data-t="${cue('fee', 'one', 3, -.1)}">→</span><span class="pill g" data-t="${cue('fee', 'one', 3)}">${ic('check')}Arrives $1,000.99</span></div>`,
  1180, cue('fee', 'binance', 1, -.1), E('fee', .3), 'note');
note('🦊 Web3 wallet: the fee comes on top', 1440, T('web3', -.1), E('web3', .4), 'chip');
note(ic('users') + 'Answer honestly', 1440, cue('withdraw', 'answer', 1, -.05), cue('withdraw', 'tick', 1, -.3));
note(`<div class="nk">One last check</div><div class="pills"><span class="pill g" data-t="${cue('confirm', 'amount')}">${ic('check')}Amount</span><span class="pill g" data-t="${cue('confirm', 'network')}">${ic('check')}Network</span><span class="pill g" data-t="${cue('confirm', 'address')}">${ic('check')}Address</span></div>`,
  1270, cue('confirm', 'check', 1, -.1), cue('confirm', 'slide', 1, -.3), 'note');
note(ic('lock') + 'Transactions cannot be cancelled', 1440, cue('confirm', 'slide', 1, -.1), cue('confirm', 'enter', 1, -.2), 'chip lime');
note(ic('hourglass') + 'Be patient: it can take a few minutes', 1440, cue('wait', 'binance', 1, -.1), E('wait', .5));
// step 9: Binance hides its History from screen recordings, so the way to the TxID is a card
const txc = note(`<div class="nk">Binance</div><div class="pills"><span class="pill" data-t="${cue('txid', 'history', 1, -.1)}">📜 History</span><span class="or" data-t="${cue('txid', 'history', 1, .15)}">›</span><span class="pill" data-t="${cue('txid', 'history', 1, .25)}">Your withdrawal</span><span class="or" data-t="${cue('txid', 'history', 1, .45)}">›</span><span class="pill g" data-t="${cue('txid', 'history', 1, .55)}">${ic('copy')}Copy TxID</span></div>
  <div class="pills" style="margin-top:18px"><span class="or" data-t="${cue('txid', 'or', 1, -.05)}">or</span><span class="pill" data-t="${cue('txid', 'email', 1, -.1)}">${ic('mail')}Binance's email</span></div>
  <div class="pills" style="margin-top:18px"><span class="pill g" data-t="${cue('find', 'starts', 1, -.05)}" style="font-family:var(--f-m);letter-spacing:.04em">0x ••••••• 3dc</span><span class="or" data-t="${cue('find', 'binance', 1)}">= TxID</span></div>
  <div class="pills" style="margin-top:18px"><span class="pill" data-t="${cue('safe', 'not', 1, -.05)}" style="box-shadow:inset 0 0 0 2px var(--lime)">${ic('key-round')}Not a password: safe to share</span></div>`,
  560, cue('txid', 'when', 1, -.1), E('safe', .5), 'note');
note(`<div class="nk">Fill in, then check</div><div class="pills"><span class="pill g" data-t="${cue('form', 'amount')}">Amount sent: $1,000</span><span class="pill" data-t="${cue('form', 'paste')}">${ic('clipboard-paste')}Transaction hash</span></div>`,
  1300, cue('form', 'fill', 1, -.1), cue('form', 'last', 1, -.2), 'note');
note(ic('search') + 'Its last characters match: 3dc', 1440, cue('form', 'last', 1, -.05), E('form', .7), 'chip lime');
note(ic('circle-check') + 'Payment submitted', 1440, cueE('submit', 'payment', 2, 0), E('submit', .8), 'chip lime');
note(ic('hourglass') + '1 pending deposit, while Parity checks it', 1440, cue('pending', 'one', 1, -.1), E('pending', .4));
note(`<div class="nk">Two smart habits</div><div class="pills"><span class="pill g" data-t="${cue('habits', 'keep')}">${ic('receipt')}Keep your receipt</span><span class="pill" data-t="${cue('habits', 'don')}">✋ One payment only</span></div>`,
  1300, cue('habits', 'two', 1, -.1), E('habits', .4), 'note');
note(ic('circle-check') + 'Verified: $1,000 trading total', 1440, cue('credited', 'verified', 1, -.05), E('credited', .4), 'chip lime');
// what happens next (episode 6, the page's #timing): posted, trades the day after, results the day after that; the 7 PM Panama cutoff
const DAY = (d, em, txt, t, g) => `<div data-t="${t}" style="text-align:center"><div class="mono" style="font-size:18px;color:var(--gold-hi);margin-bottom:10px">${d}</div><span class="pill${g ? ' g' : ''}" style="justify-content:center;width:100%">${em} ${txt}</span></div>`;
note(`<div class="nk">What happens next</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px">${DAY('Day 1', '📌', 'Posted', cue('next', 'posted'), 1)}${DAY('Day 2', '📈', 'Trades', cue('next', 'trades'))}${DAY('Day 3', '📊', 'Results', cue('next', 'results'), 1)}</div>
  <div class="pills" style="margin-top:18px;justify-content:center"><span class="pill" data-t="${cue('cutoff', 'send', 1, -.05)}">${ic('timer')}Before 7 PM Panama time</span><span class="or" data-t="${cue('cutoff', 'generally', 1, -.1)}">=</span><span class="pill g" data-t="${cue('cutoff', 'generally', 1, -.05)}">Generally same day</span></div>`,
  1330, cue('next', 'your', 1, -.25), E('cutoff', .5), 'note');
// Parity's new minimums (MTG, 21 Dec 2026, "PARITY | MORE FLEXIBILITY."): additional deposits from $250, the same steps
note(`<div class="nk">Adding more later?</div><div class="pills" style="justify-content:center"><span class="pill g" data-t="${cue('more', 'additional')}">${ic('plus')}Additional deposits: from $250</span></div>
  <div class="pills" style="margin-top:18px;justify-content:center"><span class="pill" data-t="${cue('more', 'steps')}">${ic('check')}Same steps: your address, the same network, your proof of payment</span></div>`,
  1330, T('more', -.1), E('more', .5), 'note');
notes.forEach(n => n.parts = [...n.d.querySelectorAll('[data-t]')].map(e => ({ e, t: +e.dataset.t })));
notes.forEach(n => n.parts.forEach(p => snd('tick', p.t, .55)));
const okb = burst(ANN, 540, 1200, 36, 31, ['#46e0a8', '#c9ff4d', '#ffd98e', '#fff']);
const okc = burst(ANN, 540, 900, 46, 37, ['#46e0a8', '#c9ff4d', '#ffd98e', '#fff']);
snd('pop', cueE('submit', 'payment', 2, 0), 1.1); snd('pop', cue('credited', 'verified', 1, -.05), 1.1);

// ------------------------------------------------------------------ after the steps: recap, questions, sharing, the ending
const RECAP = [['🔐', 'Get your deposit address', ['recap', 'get']], ['💸', 'Send USDT on the right network', ['recap', 'send']], ['🧾', 'Submit your proof of payment', ['recap', 'submit']]];
scene('recap', tOut - .15, T('cta', -.12), root => {
  const k = el(root, '<div class="mono" style="font-size:24px;color:var(--gold-hi);text-align:center">In this video</div><div class="mid st" style="text-align:center;margin-top:16px">You learned</div>', 'left:0;top:460px;width:1080px');
  const rows = rowsList(root, 700, RECAP, true);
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

// the client cut: questions go to the person who shared Parity, whose WhatsApp is on their own copy of the page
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
const ENDEMO = ['💵', '🔗', '✅', '🧾', '🎉'];
if (N) scene('end', tEnd - .1, TOTAL + 1, root => {
  const ph = el(root, disc(300), 'left:390px;top:300px');
  const l1 = bigline(root, 'Your deposit', 690, 'mid st'); const l2 = bigline(root, 'Done right', 795, 'big gt');
  const row = el(root, ENDEMO.map(e => `<span class="ej" style="display:inline-block;font-size:104px">${e}</span>`).join(''), 'left:0;top:1030px;width:1080px;display:flex;justify-content:center;gap:36px');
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
if (N) { ENDEMO.forEach((e, i) => snd('pop', tEnd + .6 + i * .2, .6)); snd('pop', tEnd + 1.7, .8); }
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
const EMO = [['welcome', 'well', 1, '👏', 'r'], ['check', 'never', 1, '🛡️', 'l'], ['fee', 'that', 1, '💡', 'r'], ['wait', 'patient', 1, '⏳', 'l'],
  ['submit', 'submitted', 1, '🎉', 'r'], ['credited', 'here', 1, '🎉', 'r'], ['next', 'next', 1, '🔜', 'l'], ['more', 'adding', 1, '➕', 'r'], ['cta', 'questions', 1, '💬', 'r']];
const emo = $('#emo');
const EM = EMO.filter(e => P[e[0]]).map(e => { const t0 = cue(e[0], e[1], e[2]); const d = el(emo, e[3], ''); d.className = 'e'; snd('pop', t0, .55); return { t0, d, side: e[4] }; });

// ------------------------------------------------------------------ captions (key words in lime)
const KEY = /^(Add|funds,?|Funds|USDT|USDC|BNB|Smart|Chain,?|BEP20\.?|ERC20,?|QR,?|Click|Copy|address\.?|Send,?|Withdraw,?|Asset\.?|BSC\.?|Next\.|Submit\.?|Accept|Continue\.|TxID\.|History,?|transaction|hash,?|ID|Amount|sent,?|\$1,001\.|7 PM|Panama|Awaiting|first|report\.)$/;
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
    await phoneAt(t);
    $('#dim').style.opacity = (win(t, cue('txid', 'when', 1, -.2), E('safe', .45), .35, .35) * .9).toFixed(3);
    // step band
    let st = STEPS[0]; STEPS.forEach(s => { if (t >= s.t) st = s; });
    const sp = pop(t, st.t, .4);
    $('#stepn').textContent = st.n; $('#stepn').style.transform = `scale(${sp.s.toFixed(3)})`; $('#stepn').style.background = st.good ? 'linear-gradient(180deg,#e8ffad,#c9ff4d)' : '';
    $('#stepn').style.fontSize = st.n.length > 1 ? '40px' : '';
    $('#stepk').textContent = st.good ? st.key : 'Step ' + st.n + ' of 10 · ' + st.key; $('#stept').textContent = st.title;
    $('#stept').style.opacity = sp.o.toFixed(3); $('#stept').style.transform = `translateX(${((1 - sp.o) * 30).toFixed(1)}px)`;
    const num = st.good ? 11 : +st.n; [...dots.children].forEach((d, i) => d.className = i + 1 < num ? 'on' : i + 1 === num ? 'now' : '');
    for (const n of notes) { const p = popw(t, n.a, n.b); put(n.d, { o: p.o, s: .9 + .1 * p.s }); for (const q of n.parts) { const r = pop(t, q.t, .35); q.e.style.opacity = r.o.toFixed(3); q.e.style.transform = `scale(${r.s.toFixed(3)})`; } }
    okb(t, cueE('submit', 'payment', 2, 0)); okc(t, cue('credited', 'verified', 1, -.05));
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
