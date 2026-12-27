/* MTG's Neural Bet tutorial, deposit and withdraw (27 Dec 2026): every element is a pure function of time t (seconds), so any frame
   renders on its own. window.TL (paragraphs and spoken words with times), window.CH (caption chunks). window.R(t) draws frame t;
   window.SFX lists the sounds. Helpers and the signature ending from tools/parity-deposit/stage/deposit.js, in the guide's look.
   The phone's screens are drawn here (SCREENS), each labelled Sample Screen; NAV says which one shows when, TAPS and RINGS point at
   elements by their data-k name, on the words that name them. No earnings, no rates, no logo, no referral anywhere. */
(function () {
'use strict';
const TL = window.TL, CH = window.CH, TOTAL = TL.total;
const P = {}; TL.paras.forEach(p => P[p.id] = p);
const norm = w => w.toLowerCase().replace(/[^\w']/g, '');
function cue(id, word, n = 1, d = 0) { let k = 0; for (const w of P[id].words) if (norm(w.w).startsWith(word)) { if (++k === n) return w.t0 + d; } throw new Error('cue ' + id + ' ' + word); }
const T = (id, d = 0) => P[id].t0 + d, E = (id, d = 0) => P[id].t1 + d;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eb = x => { x = cl(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const lp = (a, b, q) => a + (b - a) * q;
function win(t, a, b, fi = .35, fo = .35) { if (t < a || t > b) return 0; return Math.min(fi > 0 ? eo((t - a) / fi) : 1, fo > 0 ? eo((b - t) / fo) : 1); }
function pop(t, t0, d = .45) { const q = (t - t0) / d; if (q < 0) return { o: 0, s: .55 }; return { o: eo(q * 1.7), s: .55 + .45 * eb(q) }; }
function popw(t, a, b, d = .42) { const p = pop(t, a, d); const out = t > b ? 1 - eo((t - b) / .3) : 1; return { o: p.o * out, s: p.s }; }
const hop = (t, t0, h = 60, n = 2, d = .34) => { const q = (t - t0) / d; if (q < 0 || q > n) return 0; return -h * Math.pow(.55, Math.floor(q)) * Math.sin((q % 1) * Math.PI); };
const $ = s => document.querySelector(s);
const SFX = window.SFX = [];
const snd = (name, t, gain = 1) => { if (t >= 0 && t <= TOTAL) SFX.push({ name, t: +t.toFixed(3), gain }); };
function ic(n, cls = 'ic') {
  const I = window.ICONS[n]; if (!I) throw new Error('icon ' + n);
  return I.t === 'b' ? `<svg class="${cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${I.d}"/></svg>`
    : `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I.d}</svg>`;
}
const el = (parent, html, css, cls) => { const d = document.createElement('div'); d.className = 'abs' + (cls ? ' ' + cls : ''); if (css) d.style.cssText = css; d.innerHTML = html; parent.appendChild(d); return d; };
function put(e, o) {
  if (!e) return; e.style.opacity = (o.o == null ? 1 : o.o).toFixed(3);
  e.style.transform = `translate(${(o.x || 0).toFixed(1)}px,${(o.y || 0).toFixed(1)}px) scale(${(o.s == null ? 1 : o.s).toFixed(4)}) rotate(${(o.r || 0).toFixed(2)}deg)`;
  e.style.visibility = (o.o == null || o.o > .002) ? 'visible' : 'hidden';
}
const txt = (e, s) => { if (e.__s !== s) { e.__s = s; e.innerHTML = s; } };
const rnd = seed => { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const TK = '<span class="tkm">' + ic('check') + '</span>';
// sprites: our robot (0..6 turn, 3 straight, 7 happy, 8 blink), the coin (16 frames), the walker (12 frames)
const botF = (e, n) => { e.style.backgroundPositionX = (n / 8 * 100).toFixed(2) + '%'; };
const coinF = (e, t, sp = 13, k = 0) => { e.style.backgroundPositionX = (((Math.floor(t * sp) + k) % 16 + 16) % 16 / 15 * 100).toFixed(3) + '%'; };
const walkF = (e, n) => { e.style.backgroundPositionX = ((n % 12 + 12) % 12 / 11 * 100).toFixed(3) + '%'; };
const mkBot = (root, x, y, s) => el(root, '', `left:${x}px;top:${y}px;width:${s}px;height:${s}px`, 'bot');
const mkCoin = (root, x, y, s) => el(root, '', `left:${x}px;top:${y}px;width:${s}px;height:${s}px`, 'coin');
const blink = (t, base = 3) => (t % 3.3 > 3.16 ? 8 : base);
const discHTML = s => `<div class="disc" style="width:${s}px;height:${s}px"><div class="bot" style="width:${s * .86}px;height:${s * .86}px;margin-top:${-s * .03}px"></div></div>`;
$('#hlogo').innerHTML = '<div class="bot" style="width:72px;height:72px"></div>';

// ------------------------------------------------------------------ times
const in1 = T('open', -.5), out1 = T('loan', -.2), in2 = T('ask', -.5), out2 = T('habits', -.2), tRec = T('recap', -.2), tEnd = E('bye', .25);

// ------------------------------------------------------------------ background dust
const DUST = []; { const r = rnd(9), d = $('#dust'); for (let i = 0; i < 46; i++) { const e = document.createElement('i'), s = 2 + r() * 4; e.style.width = e.style.height = s + 'px'; d.appendChild(e); DUST.push({ e, x: r() * 1080, y: r() * 1920, v: 6 + r() * 16, a: .12 + r() * .35, p: r() * 6 }); } }

// ------------------------------------------------------------------ full-screen scenes
const SC = $('#scenes'); const scenes = [];
function scene(name, a, b, build, update) { const root = el(SC, '', 'left:0;top:0;width:1080px;height:1920px'); root.className = 'sc'; const s = { name, a, b, root, ui: build(root) }; s.update = update; scenes.push(s); return s; }
const line = (root, html, y, cls = 'big', extra = '') => el(root, `<div class="${cls}" style="${extra}">${html}</div>`, `left:0;top:${y}px;width:1080px;text-align:center`);
const chipAt = (root, html, y, cls = '') => el(root, `<span class="chip ${cls}">${html}</span>`, `left:0;top:${y}px;width:1080px;display:flex;justify-content:center`);
function burst(root, x, y, n, seed, colors = ['#3fe0d0', '#76aaff', '#b698ff', '#ffffff', '#3ee6a5']) {
  const r = rnd(seed), ps = [];
  for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, v = 260 + r() * 520, sz = 9 + r() * 15; const d = el(root, '', `left:${x}px;top:${y}px;width:${sz}px;height:${sz}px;border-radius:${r() < .5 ? '50%' : '4px'};background:${colors[i % colors.length]}`); ps.push({ d, a, v, rot: r() * 720 - 360 }); }
  return (t, t0) => { const q = t - t0; for (const p of ps) { if (q < 0 || q > 1.2) { p.d.style.visibility = 'hidden'; continue; } const k = eo(q / 1.1); put(p.d, { x: Math.cos(p.a) * p.v * k, y: Math.sin(p.a) * p.v * k + 220 * q * q, o: 1 - cl((q - .55) / .6), r: p.rot * q }); } };
}
const rowsList = (root, top, items, tick) => {
  const lst = el(root, '', `left:80px;top:${top}px;width:920px`, 'rows');
  return items.map((r, i) => { const d = document.createElement('div'); d.className = 'row'; d.innerHTML = (tick ? '' : `<span class="n">${i + 1}</span>`) + `<span class="em">${r[0]}</span><span>${r[1]}</span>` + (tick ? `<span class="tk">${ic('check')}</span>` : ''); lst.appendChild(d); return d; });
};
// a train that carries coins and people: the picture of address (station) and network (line)
function mkTrain(root, x, y, w, seats, c1, c2, c3, id) {
  const h = w * 200 / 760, k = w / 760;
  const d = el(root, `<svg viewBox="0 0 760 200" style="position:absolute;inset:0;width:100%;height:100%;overflow:visible"><defs><linearGradient id="${id}" x1="0" x2="1"><stop offset="0" stop-color="${c1}"/><stop offset=".55" stop-color="${c2}"/><stop offset="1" stop-color="${c3}"/></linearGradient></defs>
    <ellipse cx="370" cy="190" rx="360" ry="12" fill="rgba(0,3,24,.5)"/><path d="M34 24H540C640 24 724 92 744 152Q750 172 728 172H34Q12 172 12 150V46Q12 24 34 24Z" fill="url(#${id})"/><path d="M34 24H540C600 24 660 50 700 88H12V46Q12 24 34 24Z" fill="rgba(255,255,255,.2)"/>
    <path d="M12 138H740" stroke="rgba(255,255,255,.55)" stroke-width="6"/><path d="M586 54C640 64 676 88 700 118H586Z" fill="#0b1437"/><circle cx="716" cy="150" r="10" fill="#fff6c9"/></svg>`, `left:${x}px;top:${y}px;width:${w}px;height:${h}px`);
  const occ = seats.map((s, i) => {
    const b = el(d, '', `left:${(40 + i * 134) * k}px;top:${46 * k}px;width:${112 * k}px;height:${78 * k}px;border-radius:${18 * k}px;background:#0b1437;overflow:hidden;box-shadow:inset 0 0 0 ${3 * k}px rgba(255,255,255,.35)`);
    return s === 'c' ? mkCoin(b, 20 * k, 8 * k, 72 * k) : el(b, s, `left:${19 * k}px;top:${8 * k}px;font-size:${70 * k}px;line-height:1`);
  });
  d.live = (t, ph = 0) => occ.forEach((o, i) => { if (o.classList.contains('coin')) coinF(o, t, 9, i * 3); o.style.transform = `translateY(${(4 * k * Math.sin(t * 6 + i * 1.7 + ph)).toFixed(1)}px)`; });
  return d;
}

// greeting: frame 0 is the cover (our robot and the hook)
scene('hi', 0, T('welcome', -.12), root => {
  const bot = mkBot(root, 300, 250, 480);
  const hook = el(root, '<div class="mid st" style="text-align:center">How To</div><div class="big gt" style="text-align:center;font-size:158px;line-height:1.02">Deposit</div><div class="big gt" style="text-align:center;font-size:158px;line-height:1.02">&amp; Withdraw</div><div class="mid st" style="text-align:center;margin-top:14px">On Neural Bet</div>', 'left:0;top:760px;width:1080px');
  const hookc = chipAt(root, TK + 'Every tap, step by step', 1330);
  const name = el(root, '<div class="big gt" style="font-size:250px;text-align:center;line-height:1">MTG</div><div class="mid st" style="text-align:center;margin-top:26px;font-size:66px">Your Digital Architect</div>', 'left:0;top:790px;width:1080px');
  const thx = chipAt(root, '❤️ Thank you for watching', 1230);
  const coins = [[110, 420, 110], [850, 330, 130], [70, 700, 80], [900, 660, 90]].map(c => mkCoin(root, ...c));
  return { bot, hook, hookc, name, thx, coins };
}, (s, t) => {
  const u = s.ui, tn = cue('hi', 'mtg', 1, -.15), th = cue('hi', 'thank');
  botF(u.bot, t > tn && t < tn + 1.9 || t > th ? 7 : t < .9 ? 3 : blink(t)); put(u.bot, { y: 12 * Math.sin(t * 2.2), r: 3 * Math.sin(t * 1.7) });
  u.coins.forEach((c, i) => { coinF(c, t, 11, i * 4); put(c, { y: 22 * Math.sin(t * 1.8 + i * 1.6), o: .95 }); });
  const ho = t < tn ? 1 : 1 - eo((t - tn) / .35); put(u.hook, { o: ho, y: (1 - ho) * -30 }); put(u.hookc, { o: ho });
  const pn = pop(t, tn + .1, .5); put(u.name, { o: pn.o, s: pn.s }); const pt = pop(t, th, .45); put(u.thx, { o: pt.o, s: pt.s });
});
snd('whoosh', cue('hi', 'mtg', 1, -.05)); snd('pop', cue('hi', 'thank'), .7);

// welcome: someone walks in with a phone, our robot comes and stands right next to them
scene('welcome', T('welcome', -.18), T('outline', -.12), root => {
  const l1 = line(root, 'First time<br>moving crypto?', 330, 'mid st', 'font-size:92px');
  const l2 = line(root, 'I\'m right<br>next to you', 330, 'mid gt', 'font-size:112px');
  const w = el(root, '', 'left:560px;top:610px;width:400px;height:720px', 'walk');
  const b = mkBot(root, 90, 640, 480);
  const sc = el(root, '😬', 'left:880px;top:580px;font-size:140px', 'em1');
  const fl = el(root, '', 'left:150px;top:1316px;width:800px;height:38px;border-radius:50%;background:rgba(63,224,208,.18)');
  const c = chipAt(root, ic('pointer') + 'One tap at a time', 1430);
  return { l1, l2, w, b, sc, fl, c };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('welcome', -.1), .45), r = cue('welcome', "i'm", 1, -.15), sw = eo((t - r) / .3);
  put(u.l1, { o: a.o * (1 - sw), s: a.s }); const p = pop(t, r + .05, .5); put(u.l2, { o: p.o, s: p.s });
  const q = eo((t - T('welcome', -.18)) / 2.1), wx = lp(560, 0, q); walkF(u.w, q < .97 ? Math.floor(t * 11) : 7); put(u.w, { x: wx, y: q < .97 ? -5 * Math.abs(Math.sin(t * 9)) : 0, o: 1 });
  const e = popw(t, cue('welcome', 'scary', 1, -.1), r - .1); put(u.sc, { o: e.o, s: e.s, x: 4 * Math.sin(t * 40) });
  const bq = eio((t - r + .35) / .8); put(u.b, { x: lp(-620, 0, bq), y: 14 * Math.sin(t * 2.4), o: 1, r: (1 - bq) * -8 }); botF(u.b, t > cue('welcome', 'next') ? 7 : 5);
  put(u.fl, { o: 1 }); const z = pop(t, cue('welcome', 'one', 1, -.05), .45); put(u.c, { o: z.o, s: z.s });
});
snd('whoosh', T('welcome', -.15)); snd('pop', cue('welcome', 'scary', 1, -.1), .7); snd('whoosh', cue('welcome', "i'm", 1, -.4), .8); snd('pop', cue('welcome', 'one', 1, -.05), .8);

const OUTLINE = [['📥', 'Deposit with crypto', ['outline', 'deposit']], ['📤', 'Withdraw it again', ['outline', 'withdraw']], ['🛡️', '3 habits that prevent expensive mistakes', ['outline', 'three']]];
scene('outline', T('outline', -.16), T('train', -.14), root => {
  const k = line(root, 'In This Video', 380, 'big gt', 'font-size:124px');
  const rows = rowsList(root, 640, OUTLINE, false);
  const pz = chipAt(root, ic('pause') + 'Pause any step, and follow along', 1330);
  return { k, rows, pz };
}, (s, t) => {
  const u = s.ui; const a = pop(t, T('outline', -.1), .45); put(u.k, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const p = pop(t, cue(...OUTLINE[i][2], 1, -.05), .42); put(d, { o: p.o, x: (1 - p.o) * -60 }); });
  const z = pop(t, cue('pause', 'pause', 1, -.05), .45); put(u.pz, { o: z.o, s: z.s * (1 + .015 * Math.sin(t * 5)) });
});
snd('whoosh', T('outline', -.12)); OUTLINE.forEach(r => snd('tick', cue(...r[2], 1, -.05))); snd('pop', cue('pause', 'pause', 1, -.05), .7);

// the train: the address is the station, the network is the line
scene('train', T('train', -.16), T('part1', -.14), root => {
  const h = line(root, 'Picture A Train', 300, 'mid st', 'font-size:96px');
  const rail = (y, c) => el(root, `<svg viewBox="0 0 1080 60" style="width:1080px;height:60px;display:block"><path d="M0 16H1080M0 34H1080" stroke="${c}" stroke-width="7"/><path d="M0 25H1080" stroke="${c}" stroke-opacity=".35" stroke-width="30" stroke-dasharray="12 34"/></svg>`, `left:0;top:${y}px;width:1080px;height:60px`);
  const r1 = rail(930, '#8f7bff'), r2 = rail(1290, '#ff9a6b');
  const st = el(root, `<svg viewBox="0 0 330 330" style="width:330px;height:330px;display:block;overflow:visible"><path d="M10 96L165 20L320 96V118H10Z" fill="#3fe0d0"/><rect x="34" y="118" width="16" height="200" fill="#8fb4ff"/><rect x="280" y="118" width="16" height="200" fill="#8fb4ff"/><rect x="60" y="148" width="210" height="150" rx="18" fill="#16245a" stroke="rgba(180,205,255,.5)" stroke-width="3"/><rect x="0" y="306" width="330" height="26" rx="8" fill="#dfe8ff"/></svg>
    <span style="position:absolute;left:60px;top:166px;width:210px;text-align:center;font:600 31px/1.2 var(--f-m)">0xA1B2<br>...C3D4</span>`, 'left:700px;top:598px;width:330px;height:330px');
  const la = el(root, '<span class="chip" style="font-size:34px">📍 The address: your station</span>', 'left:60px;top:500px');
  const ln = el(root, '<span class="chip" style="font-size:34px"><span style="width:26px;height:26px;border-radius:50%;background:#8f7bff"></span>The network: the line</span>', 'left:60px;top:1006px');
  const lx = el(root, '<span class="chip" style="font-size:34px"><span style="width:26px;height:26px;border-radius:50%;background:#ff9a6b"></span>Another line</span>', 'left:60px;top:1366px');
  const t2 = mkTrain(root, 0, 1112, 700, ['c', 'c', '😟', 'c'], '#7a3d2a', '#d9784d', '#ffb38a', 'tr2');
  const t1 = mkTrain(root, 0, 752, 700, ['👩🏾', 'c', '👨🏼', 'c'], '#27c4b9', '#4f86f5', '#8a63f0', 'tr1');
  const nev = el(root, '<span class="chip" style="font-size:38px">❓ It may never arrive</span>', 'left:480px;top:1366px');
  const m = el(root, `<span class="chip ok">${TK}Same address</span><span class="chip ok">${TK}Same network</span>`, 'left:0;top:1500px;width:1080px;display:flex;justify-content:center;gap:26px');
  return { h, r1, r2, st, la, ln, lx, t1, t2, nev, m };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('train', 'picture', 1, -.35), .45); put(u.h, { o: a.o, s: a.s });
  const t0 = T('train', -.16), r1 = eo((t - t0) / .5); put(u.r1, { o: r1 });
  const goI = eo((t - cue('train', 'picture')) / 1.3), go2 = eio((t - cue('train', 'right')) / 1.1);
  put(u.t1, { x: lp(-760, 20, goI) - (0) + go2 * 16, y: 1.5 * Math.sin(t * 14), o: 1 }); u.t1.live(t);
  const sa = pop(t, cue('train', 'address', 1, -.1), .5); put(u.st, { o: sa.o, s: sa.s }); put(u.la, { o: pop(t, cue('train', 'station', 1, -.1)).o, s: pop(t, cue('train', 'station', 1, -.1)).s });
  const n = pop(t, cue('train', 'network', 1, -.05), .45); put(u.ln, { o: n.o, s: n.s }); u.r1.style.filter = `drop-shadow(0 0 ${(26 * win(t, cue('train', 'network', 1, -.05), cue('train', 'right'), .3, .4)).toFixed(0)}px #a48bff)`;
  const w = cue('train', 'wrong', 1, -.15), wo = eo((t - w) / .35); put(u.r2, { o: wo }); const wp = pop(t, w + .1, .4); put(u.lx, { o: wp.o, s: wp.s });
  const g = cl((t - w - .1) / 3.1); put(u.t2, { x: lp(-760, 1180, g * g * .55 + g * .45), y: 1.5 * Math.sin(t * 15), o: wo }); u.t2.live(t, 2);
  const nv = pop(t, cue('train', 'never', 1, -.05), .45); put(u.nev, { o: nv.o, s: nv.s });
  const mm = pop(t, cue('train', 'match', 1, -.1), .45); put(u.m, { o: mm.o, s: mm.s });
});
snd('whoosh', T('train', -.12)); snd('pop', cue('train', 'address', 1, -.1), .8); snd('pop', cue('train', 'network', 1, -.05), .8); snd('whoosh', cue('train', 'wrong', 1, -.15), .8); snd('pop', cue('train', 'never', 1, -.05), .7); snd('tick', cue('train', 'match', 1, -.1), 1);

// part titles: coins go in, coins come out
function partScene(name, a, b, no, word, out) {
  scene(name, a, b, root => {
    const k = line(root, 'Part ' + no, 420, 'mid st', 'font-size:88px'), w = line(root, word, 530, 'big gt', 'font-size:' + (out ? 168 : 190) + 'px');
    const box = el(root, `<div class="glass" style="width:420px;height:300px;border-radius:64px;display:grid;place-items:center;color:#dfe8ff">${ic('wallet', 'ic" style="width:170px;height:170px')}</div>`, 'left:330px;top:1130px');
    const bot = mkBot(root, 400, 900, 280);
    const cs = [...Array(7)].map((_, i) => mkCoin(root, 480, 1200, 120));
    root.insertBefore(cs[0], box); cs.forEach(c => root.insertBefore(c, box));
    return { k, w, box, bot, cs };
  }, (s, t) => {
    const u = s.ui, t0 = a + .12, p = pop(t, t0, .4), q = pop(t, T(name) + .55, .5); put(u.k, { o: p.o, s: p.s }); put(u.w, { o: q.o, s: q.s });
    put(u.box, { o: 1, s: 1 + .03 * Math.sin(t * 9) }); put(u.bot, { y: 8 * Math.sin(t * 4), r: 4 * Math.sin(t * 3) }); botF(u.bot, 7);
    u.cs.forEach((c, i) => { const z = (t - t0 - i * .24) / .8, side = i % 2 ? 1 : -1; if (z < 0 || z > 1) { c.style.visibility = 'hidden'; return; } const f = out ? z : 1 - z, x = side * 520 * f, y = -420 * Math.sin(Math.min(1, f * 1.1) * Math.PI * .62) + 30 * f; put(c, { x, y, o: cl(z * 6) * cl((1 - z) * 6), s: .8 + .3 * f }); coinF(c, t, 15, i * 3); });
  });
  snd('whoosh', a + .05); snd('pop', T(name) + .55, 1); for (let i = 0; i < 4; i++) snd('tick', a + .9 + i * .3, .45);
}
partScene('part1', T('part1', -.16), in1 + .2, 1, 'Deposit', false);

// what it is: a loan, said once and calmly
scene('loan', out1 - .12, T('card', -.14), root => {
  const h = line(root, 'It\'s A Loan', 330, 'big gt', 'font-size:136px');
  const p1 = el(root, '🧑🏾', 'left:140px;top:560px;font-size:230px', 'em1'), l1 = el(root, '<div class="sub" style="text-align:center">You lend</div>', 'left:105px;top:810px;width:300px');
  const b = mkBot(root, 660, 530, 300), l2 = el(root, '<div class="sub" style="text-align:center">They borrow</div>', 'left:660px;top:810px;width:300px');
  const c = mkCoin(root, 480, 640, 120);
  const rk = chipAt(root, '⚖️ Loans carry risk: you can lose money', 920);
  const jar = (x, col, em, t1) => el(root, `<svg viewBox="0 0 380 330" style="width:380px;height:330px;display:block;overflow:visible"><rect x="70" y="8" width="240" height="44" rx="16" fill="${col}"/><path d="M84 52H296C300 84 350 92 350 140V270Q350 318 302 318H78Q30 318 30 270V140C30 92 80 84 84 52Z" fill="rgba(140,175,255,.14)" stroke="rgba(200,220,255,.6)" stroke-width="5"/></svg><span style="position:absolute;left:0;right:0;top:150px;text-align:center;font-size:76px;line-height:1.1">${em}</span><div style="text-align:center;font:800 40px/1.2 var(--f-b);margin-top:22px">${t1}</div>`, `left:${x}px;top:1060px;width:380px`);
  const j1 = jar(110, '#5b6b9c', '🏠🍞🎒', 'For living 🔒'), j2 = jar(590, '#3fe0d0', '', 'What you can spare');
  const jc = [[650, 1240], [745, 1262], [838, 1238], [700, 1180], [795, 1184]].map(q => mkCoin(root, q[0], q[1], 100));
  return { h, p1, l1, b, l2, c, rk, j1, j2, jc };
}, (s, t) => {
  const u = s.ui, a = pop(t, cue('loan', 'loan', 1, -.15), .5); put(u.h, { o: a.o, s: a.s });
  const p = pop(t, out1, .45), q = pop(t, out1 + .15, .45); put(u.p1, { o: p.o, s: p.s, y: hop(t, cue('loan', 'loan'), 40, 2) }); put(u.l1, { o: p.o }); put(u.b, { o: q.o, s: q.s, y: 8 * Math.sin(t * 2.5) }); put(u.l2, { o: q.o });
  const f = eio((t - cue('loan', 'loan', 1, .05)) / .8); coinF(u.c, t, 14); put(u.c, { o: p.o * (1 - cl((f - .92) / .08)), x: lp(-190, 250, f), y: -130 * Math.sin(f * Math.PI) + 20 }); botF(u.b, f > .9 ? 7 : 1);
  const r = pop(t, cue('loan', 'risk', 1, -.1), .45); put(u.rk, { o: r.o, s: r.s });
  const j = pop(t, cue('loan', 'only', 1, -.15), .5), k = pop(t, cue('loan', 'what', 2, -.25), .5); put(u.j1, { o: j.o, s: j.s }); put(u.j2, { o: k.o, s: k.s });
  u.jc.forEach((c, i) => { const z = eo((t - cue('loan', 'what', 2, -.05) - i * .09) / .4); put(c, { o: cl(z * 2) * k.o, y: (1 - z) * -160 }); coinF(c, 0, 0, 8); });
});
snd('whoosh', out1 - .05); snd('pop', cue('loan', 'loan', 1, -.15), .9); snd('tick', cue('loan', 'risk', 1, -.1), .8); snd('pop', cue('loan', 'only', 1, -.15), .6); snd('pop', cue('loan', 'what', 2, -.25), .8);

// paying by card, in one breath
scene('card', T('card', -.16), T('part2', -.14), root => {
  const h = line(root, 'Paying By Card?', 310, 'mid st', 'font-size:100px');
  const cd = el(root, `<div style="width:560px;height:340px;border-radius:40px;background:linear-gradient(120deg,#1c8f9e,#4c6ff0 48%,#8a5cf0);box-shadow:inset 0 3px 0 rgba(255,255,255,.35),0 50px 90px rgba(0,2,20,.6);padding:44px;color:#fff;position:relative"><div style="width:92px;height:68px;border-radius:14px;background:linear-gradient(140deg,#ffe6a6,#d9a440)"></div><div style="font:600 42px/1 var(--f-m);margin-top:52px;letter-spacing:.06em">**** **** 0000</div><div style="font:700 28px/1 var(--f-b);margin-top:30px;opacity:.85">Sample card</div></div>`, 'left:260px;top:470px;width:560px;height:340px');
  const tile = (x, w, big, small) => el(root, `<div class="glass" style="width:${w}px;height:260px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px"><b class="gt" style="font:800 104px/1.05 var(--f-d);letter-spacing:-.05em">${big}</b><span class="sub" style="font-size:38px">${small}</span></div>`, `left:${x}px;top:880px`);
  const a = tile(80, 450, '$200', 'minimum'), b = tile(550, 450, '3%', 'fee, added on top');
  const cal = el(root, `<div class="glass" style="width:920px;height:330px;display:flex;align-items:center;gap:44px;padding:0 44px"><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:9px;width:470px">${[...Array(30)].map((_, i) => `<i style="height:62px;border-radius:12px;display:grid;place-items:center;font:700 24px/1 var(--f-b);font-style:normal;background:rgba(150,180,255,.14)">${i + 1}</i>`).join('')}</div><div><b class="gt" style="font:800 84px/1 var(--f-d);letter-spacing:-.05em;display:block">30 days</b><span class="sub" style="font-size:38px;display:block;margin-top:14px">nothing can leave</span></div></div>`, 'left:80px;top:1170px;width:920px');
  return { h, cd, a, b, cal, days: [...cal.querySelectorAll('i')] };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('card', -.1), .45); put(u.h, { o: a.o, s: a.s });
  const c = eo((t - cue('card', 'card', 1, -.3)) / .7); u.cd.style.visibility = 'visible'; u.cd.style.opacity = c.toFixed(3); u.cd.style.transform = `perspective(1400px) translateY(${((1 - c) * 160 + 8 * Math.sin(t * 2)).toFixed(1)}px) rotateY(${(lp(-70, -12, c) + 7 * Math.sin(t * 1.3)).toFixed(1)}deg) rotateX(8deg)`;
  const p = pop(t, cue('card', 'two', 1, -.15), .45), q = pop(t, cue('card', 'fee', 1, -.1), .45), r = pop(t, cue('card', 'nothing', 1, -.15), .45); put(u.a, { o: p.o, s: p.s }); put(u.b, { o: q.o, s: q.s }); put(u.cal, { o: r.o, s: r.s });
  const n = Math.floor(cl((t - cue('card', 'nothing')) / 1.5) * 30); u.days.forEach((d, i) => { d.style.background = i < n ? 'linear-gradient(140deg,#5f8dff,#8a63f0)' : 'rgba(150,180,255,.14)'; });
});
snd('whoosh', T('card', -.12)); snd('pop', cue('card', 'two', 1, -.15), .8); snd('pop', cue('card', 'fee', 1, -.1), .8); snd('pop', cue('card', 'nothing', 1, -.15), .8); for (let i = 0; i < 6; i++) snd('tick', cue('card', 'nothing') + .1 + i * .24, .4);

partScene('part2', T('part2', -.16), in2 + .2, 2, 'Withdraw', true);

// ------------------------------------------------------------------ the phone's screens (drawn, sample data)
const SB = '<div class="sb"><b>9:41</b><u></u><span><i style="height:9px"></i><i style="height:14px"></i><i style="height:19px"></i><em></em></span></div>';
const SMP = '<div class="smp">Sample Screen</div>';
const BK = ic('chevron-right', 'ic bk');
const A1 = '<span class="adr"><em class="f">0xA1B2</em>...<em class="l">C3D4</em></span>', A2 = '<span class="adr"><em class="f">0xE5F6</em>...<em class="l">A7B8</em></span>';
const NAVB = on => `<div class="navb"><div${on === 1 ? ' class="on"' : ''} data-k="nhome">${ic('house')}Home</div><div${on === 2 ? ' class="on"' : ''} data-k="nearn">${ic('chart-column')}Earn</div><div${on === 3 ? ' class="on"' : ''} data-k="nhist">${ic('receipt')}History</div></div>`;
const CK = `<span class="ck">${ic('check')}</span>`;
function qr(seed) {     // a drawing of a QR code: random squares, it opens nothing
  const r = rnd(seed), n = 25; let s = '';
  const f = (x, y) => `<rect x="${x}" y="${y}" width="7" height="7" rx="1.6" fill="#10183a"/><rect x="${x + 1}" y="${y + 1}" width="5" height="5" rx="1" fill="#fff"/><rect x="${x + 2}" y="${y + 2}" width="3" height="3" rx=".7" fill="#10183a"/>`;
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { if ((x < 8 && y < 8) || (x > 16 && y < 8) || (x < 8 && y > 16) || (Math.abs(x - 12) < 4 && Math.abs(y - 12) < 4)) continue; if (r() < .48) s += `<rect x="${x + .05}" y="${y + .05}" width=".9" height=".9" rx=".25" fill="#10183a"/>`; }
  return `<div class="qr"><svg viewBox="0 0 25 25">${s}${f(0, 0)}${f(18, 0)}${f(0, 18)}</svg><div class="bot" style="position:absolute;left:118px;top:116px;width:94px;height:94px"></div></div>`;
}
const row = (k, tok, cls, a, b, r = '', x = '') => `<div class="lr" data-k="${k}" ${x}><span class="tok ${cls}">${tok}</span><div>${a}<small>${b}</small></div>${r}</div>`;
const SCREENS = {
  chats: `<div class="app tg">${SB}<div class="ah"><span>Chats</span>${ic('search')}</div>
    <div class="lr"><span class="ava">👩🏽</span><div>Mama<small>Did you eat today? ❤️</small></div></div>
    <div class="lr" data-k="chat" style="background:#1d2f57"><span class="ava"><div class="bot" style="width:74px;height:74px"></div></span><div>Neural Bet<small>Welcome back</small></div></div>
    <div class="lr"><span class="ava">⚽</span><div>Saturday Soccer<small>Who's bringing the ball?</small></div></div>
    <div class="lr"><span class="ava">👨🏿</span><div>Uncle Sam<small>Call me when you can</small></div></div>
    <div class="lr"><span class="ava">🎂</span><div>Birthday Plans<small>Cake is sorted!</small></div></div>
    <div class="lr"><span class="ava">🏫</span><div>School Parents<small>Trip on Friday</small></div></div>
    <div class="lr"><span class="ava">👵🏾</span><div>Gogo<small>Voice message</small></div></div>${SMP}</div>`,
  tg: `<div class="app tg">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:18px">${BK}<span class="ava" style="width:70px;height:70px"><div class="bot" style="width:62px;height:62px"></div></span>Neural Bet</span>${ic('menu')}</div>
    <div style="height:210px"></div><div class="bub">Hello 👋<br>What would you like to do?</div>
    <div class="tgm"><div class="w" data-k="dash" style="background:linear-gradient(100deg,#2a7bf0,#5a5cf2)">📊 Open dashboard</div><div>💰 Balance</div><div>📥 Deposit</div><div>📤 Withdraw</div><div>🧾 History</div><div>⚙️ Settings</div><div>🆘 Support</div></div>${SMP}</div>`,
  home: `<div class="app">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:14px">${ic('wallet')}Neural Wallet</span>${ic('menu')}</div>
    <div class="crd bal" data-k="bal"><small>Total balance</small><b class="v" data-v="tot">$0.00</b><span class="s">Wallet <b data-v="wal">$0.00</b> &nbsp;·&nbsp; Earn <b data-v="ern">$0.00</b></span></div>
    <div style="height:150px;display:flex;align-items:center;justify-content:center;gap:16px" class="s"><span class="tok">$</span><div><b style="font-weight:800;font-size:31px">USDC</b><small>on Polygon</small></div><b style="margin-left:auto;font-size:34px;font-weight:800" data-v="usd">0.00</b></div>
    <div class="btns"><div class="bt go" data-k="dep">${ic('arrow-down')}Deposit</div><div class="bt" data-k="rec">${ic('download')}Receive</div><div class="bt" data-k="snd">${ic('send')}Send</div></div>
    <div class="crd swc" data-k="sw"><div><b>Auto-deposit</b><small>What arrives goes straight to Neural Bet</small></div><div class="sw" data-v="sw"><i></i></div></div>${NAVB(1)}${SMP}</div>`,
  recv: `<div class="app">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Receive</span>${ic('menu')}</div>
    <div class="fld" data-k="sel"><small>Coin and network</small><div class="x" data-v="sel"></div></div>
    <div class="abs" data-v="card" style="left:30px;top:324px;width:558px"><div class="crd" style="text-align:center">${qr(4)}<small>Your wallet address</small><div data-k="adr" style="padding:10px 0 4px">${A1}</div></div><div class="two" style="margin-top:20px"><div class="btn" data-k="copy">Copy</div><div class="btn q">Share</div></div></div>
    <div class="toast" data-v="toast">${ic('check')}Address copied</div>
    <div class="abs" data-v="list" style="left:30px;top:322px;width:558px;border-radius:32px;background:#121a34;padding:10px 16px 22px;box-shadow:0 30px 80px rgba(0,0,0,.6),inset 0 0 0 1.5px rgba(150,180,255,.25)">
      <div style="display:flex;justify-content:space-between;padding:20px 14px 4px;font:800 27px/1 var(--f-b);color:#9fb0d8"><span data-k="hc">Coin</span><span data-k="hn">Network</span></div>
      ${[['$', '', 'USDC', 'Polygon', 'p1'], ['$', '', 'USDC', 'Ethereum', 'p2'], ['$', '', 'USDC', 'BNB Smart Chain', 'p3'], ['₮', 't', 'USDT', 'Polygon', 'p4'], ['₮', 't', 'USDT', 'Ethereum', 'p5']].map(q => `<div class="lr" data-k="${q[4]}" style="background:#1a2446;padding:18px 20px"><span class="tok ${q[1]}">${q[0]}</span><span class="cn">${q[2]}</span><span class="r nn" style="font-weight:700;color:#cfdcff">${q[3]}</span></div>`).join('')}</div>${SMP}</div>`,
  xhome: `<div class="app lt">${SB}<div class="ah"><span>Your Exchange</span>${ic('search')}</div>
    <div class="btns" style="margin:8px 0 26px"><div class="bt">${ic('plus')}Buy</div><div class="bt" data-k="xs">${ic('send')}Send</div><div class="bt" data-k="xd">${ic('download')}Deposit</div></div>
    <small style="font-weight:800;font-size:29px">Your crypto</small>
    ${row('usdc', '$', '', 'USDC', 'Digital dollar', '<b class="r" data-v="xb">250.00</b>')}${row('b2', '₿', 'y', 'Bitcoin', 'BTC', '<b class="r">0.00</b>')}${row('b3', 'Ξ', 'g', 'Ethereum', 'ETH', '<b class="r">0.00</b>')}${row('b4', 'S', 'p', 'Solana', 'SOL', '<b class="r">0.00</b>')}${row('b5', '₮', 't', 'USDT', 'Digital dollar', '<b class="r">0.00</b>')}
    <div class="toast" data-v="got" style="top:990px">${ic('check')}50.00 USDC arrived</div>${SMP}</div>`,
  xsend: `<div class="app lt">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Send USDC</span>${ic('receipt')}</div>
    <div class="fld" data-k="xa"><small>Address</small><div class="x" data-v="xa"></div><div class="pst" data-k="xp" data-v="xp">Paste</div></div>
    <div class="fld" data-k="xn"><small>Network</small><div class="x" data-v="xn"></div></div>
    <div class="fld" data-k="xm"><small>Amount</small><div class="x" data-v="xm"></div></div>
    <div class="crd" style="margin-top:18px;padding:8px 26px" data-v="sum"><div class="kv" data-k="fee"><span>Network fee</span><b data-v="fee">0.00 USDC</b></div><div class="kv" data-k="arr"><span>Will arrive</span><b data-v="arr">0.00 USDC</b></div><div class="kv"><span>Total</span><b data-v="ttl">0.00 USDC</b></div></div>
    <div class="btn" style="margin-top:26px" data-k="xc">Confirm</div>${SMP}
    <div class="shade" data-v="shade"></div><div class="sheet" data-v="sheet"><h4>Choose Network</h4>${row('n1', 'P', 'p', 'Polygon', 'Fee about $0.10', CK)}${row('n2', 'E', 'g', 'Ethereum', 'Another line', CK)}${row('n3', 'B', 'y', 'BNB Smart Chain', 'Another line', CK)}<small style="margin-top:24px;text-align:center">Match the network of your Neural Wallet</small></div></div>`,
  xsent: `<div class="app lt">${SB}<div class="ah"><span>Sent</span>${ic('share-2')}</div>
    <div style="text-align:center;padding:50px 0 34px"><div style="width:180px;height:180px;border-radius:50%;margin:0 auto 34px;display:grid;place-items:center;background:#17b98a;color:#fff;box-shadow:0 0 0 22px rgba(23,185,138,.16)">${ic('check', 'ic" style="width:104px;height:104px;stroke-width:3.2')}</div><div class="big-amt">10.00 <small>USDC</small></div><small style="font-size:29px">on its way to 0xA1B2...C3D4</small></div>
    <div class="fld" data-k="hash" style="min-height:150px"><small>Transaction hash</small><div class="x"><span class="adr" style="font-size:36px">0x7c3e...91af</span></div><div class="pst" data-k="hc2" style="top:42px" data-v="hc2">Copy</div></div>
    <div class="crd" style="margin-top:18px;padding:8px 26px"><div class="kv"><span>Network</span><b>Polygon</b></div><div class="kv"><span>Status</span><b>Sent</b></div></div>${SMP}</div>`,
  scan: `<div class="app lt" style="background:linear-gradient(180deg,#f4f1ff,#ece8ff)">${SB}<div class="ah"><span>Polygonscan</span>${ic('menu')}</div>
    <div class="fld" data-k="srch" style="border-radius:34px"><small>Search by transaction hash</small><div class="x" data-v="srch"></div></div>
    <div data-v="res" style="margin-top:22px"><div class="crd" style="padding:12px 28px"><div class="kv" data-k="ok"><span>Status</span><b style="color:#0b8f62;display:flex;align-items:center;gap:12px"><span class="tkm" style="width:36px;height:36px">${ic('check')}</span>Success</b></div><div class="kv"><span>From</span><b>Your exchange</b></div><div class="kv" data-k="to"><span>To</span><b><span class="adr" style="font-size:31px;color:#121a38">0xA1B2...C3D4</span></b></div><div class="kv"><span>Value</span><b>10.00 USDC</b></div></div></div>${SMP}</div>`,
  hist: `<div class="app">${SB}<div class="ah"><span>History</span>${ic('menu')}</div>
    <div style="display:flex;gap:12px;margin:6px 0 20px">${['All', 'Sent', 'Received', 'Earn'].map((q, i) => `<span style="padding:16px 24px;border-radius:30px;font:800 27px/1 var(--f-b);${i ? 'background:#18213f;color:#9fb0d8' : 'background:#eef3ff;color:#10183a'}">${q}</span>`).join('')}</div>
    <div data-v="h2" data-k="h2" class="lr" style="padding:26px 22px"><span class="tok" style="background:#1d6f5c">${ic('arrow-down')}</span><div>Received<small>Polygon · Completed</small></div><b class="r" style="color:#6ff0c0">+100.00</b></div>
    <div data-v="h1" data-k="h1" class="lr" style="padding:26px 22px"><span class="tok" style="background:#1d6f5c">${ic('arrow-down')}</span><div>Received<small>Polygon · Completed</small></div><b class="r" style="color:#6ff0c0">+10.00</b></div>
    ${NAVB(3)}${SMP}</div>`,
  earn: `<div class="app">${SB}<div class="ah"><span>Earn</span>${ic('menu')}</div>
    <div class="crd bal" data-k="ebal"><small>You have lent</small><b class="v" data-v="ern2">$0.00</b><span class="s">In your wallet <b data-v="wal2">$110.00</b></span></div>
    <div class="two" style="margin-top:22px"><div class="btn" data-k="ed">Deposit</div><div class="btn q" data-k="ew">Withdraw</div></div>
    <div class="crd" style="margin-top:26px"><b style="font-weight:800;font-size:33px">USD loan to Neural Bet</b><small style="margin-top:10px">Read the terms before you lend. A loan carries risk.</small></div>${NAVB(2)}${SMP}</div>`,
  meth: `<div class="app">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Deposit</span>${ic('menu')}</div>
    <div class="crd" data-k="fnw" style="padding:34px 30px;margin-top:10px"><div style="display:flex;gap:22px;align-items:center"><span class="tok" style="width:84px;height:84px">${ic('wallet')}</span><div><b style="font-weight:800;font-size:36px">From Neural Wallet</b><small style="margin-top:8px">110.00 USDC available · Polygon</small></div></div></div>
    <div class="crd" data-k="bc" style="padding:34px 30px;margin-top:20px"><div style="display:flex;gap:22px;align-items:center"><span class="tok g" style="width:84px;height:84px">${ic('receipt')}</span><div><b style="font-weight:800;font-size:36px">By card</b><small style="margin-top:8px">Only where it is available</small></div></div></div>${SMP}</div>`,
  rev: `<div class="app">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Check Your Loan</span>${ic('menu')}</div>
    <div class="crd" data-k="ramt" style="text-align:center;padding:34px 20px"><small>Amount to lend</small><div class="big-amt">100.00 <small>USDC</small></div><small>Minimum $100</small></div>
    <div class="crd" style="margin-top:22px;padding:10px 28px"><div class="kv" data-k="rbor" style="padding:28px 4px"><span>Borrower</span><b>Read who it is</b></div><div class="kv" data-k="rrep" style="padding:28px 4px"><span>Repayment terms</span><b>Open and read</b></div><div class="kv" style="padding:28px 4px"><span>Network</span><b>Polygon</b></div></div>
    <div class="btn" data-k="rcf" style="margin-top:30px">Confirm</div><div class="toast" data-v="lent" style="top:1060px">${ic('check')}100.00 USDC lent</div>${SMP}</div>`,
  wd: `<div class="app">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Withdraw From Earn</span></div>
    <div class="crd" data-k="av" style="padding:14px 28px"><div class="kv" style="border:0"><span>You can ask for</span><b>100.00 USDC</b></div></div>
    <div class="crd" data-k="wa" style="text-align:center;margin-top:20px;padding:36px 20px 30px"><small>Amount</small><div class="big-amt"><span data-v="wa">0</span> <small>USDC</small></div><small data-k="mn">From $5</small></div>
    <div style="display:flex;gap:14px;margin-top:20px">${['25%', '50%', 'Max'].map((q, i) => `<div class="btn q" style="flex:1;height:78px;font-size:30px" data-v="q${i}">${q}</div>`).join('')}</div>
    <div class="crd" style="margin-top:20px"><small style="font-size:27px">The amount is set aside, then it waits for approval. It is paid to your Neural Wallet.</small></div>
    <div class="btn" data-k="rq" style="margin-top:26px">Request withdrawal</div>${SMP}</div>`,
  pend: `<div class="app">${SB}<div class="ah"><span>Your Request</span></div>
    <div class="crd" style="text-align:center;padding:26px 20px"><div class="big-amt">50.00 <small>USDC</small></div><small>From Earn to your Neural Wallet</small></div>
    <div class="crd" style="margin-top:20px;padding:26px 28px">${[['Requested', 'The amount is set aside'], ['Approval', 'Waiting for a yes'], ['Paid', 'It lands in your Neural Wallet']].map((q, i) => `<div style="display:flex;gap:24px;align-items:center;height:132px" data-k="st${i}"><span data-v="st${i}" style="flex:none;width:72px;height:72px;border-radius:50%;display:grid;place-items:center;font-size:38px;background:#22305c">${i + 1}</span><div><b style="font-weight:800;font-size:34px">${q[0]}</b><small style="margin-top:4px" data-v="sx${i}">${q[1]}</small></div></div>`).join('')}</div>${SMP}</div>`,
  xdep: `<div class="app lt">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Deposit</span>${ic('receipt')}</div>
    <div class="fld" data-k="dc"><small>Coin</small><div class="x" data-v="dc"></div></div><div class="fld" data-k="dn"><small>Network</small><div class="x" data-v="dn"></div></div>
    <div data-v="dcard"><div class="crd" style="margin-top:18px;text-align:center;padding:4px 26px 22px">${qr(11)}<small>Your exchange address</small><div data-k="da" style="padding:8px 0 0">${A2}</div></div><div class="btn" data-k="dcp" style="margin-top:20px">Copy address</div></div>
    <div class="toast" data-v="dt" style="top:1110px">${ic('check')}Address copied</div>${SMP}</div>`,
  snd: `<div class="app">${SB}<div class="ah"><span style="display:flex;align-items:center;gap:16px">${BK}Send</span>${ic('menu')}</div>
    <div class="fld" data-k="sa"><small>To</small><div class="x" data-v="sa"></div><div class="pst" data-k="sp" data-v="sp">Paste</div></div>
    <div class="fld" data-k="scn"><small>Coin</small><div class="x"><span class="tok" style="width:48px;height:48px;font-size:26px">$</span>USDC</div></div>
    <div class="fld" data-k="snw"><small>Network</small><div class="x"><span class="tok p" style="width:48px;height:48px;font-size:26px">P</span>Polygon</div></div>
    <div class="fld" data-k="sm"><small>Amount</small><div class="x" data-v="sm"></div></div>
    <div class="btn" style="margin-top:26px" data-k="sc">Continue</div>${SMP}
    <div class="shade" data-v="ssh"></div><div class="sheet nws" data-v="ssheet" style="height:640px"><h4>One Last Look</h4><div class="kv"><span>To</span><b><span class="adr" style="font-size:31px">0xE5F6...A7B8</span></b></div><div class="kv"><span>Coin and network</span><b>USDC, Polygon</b></div><div class="kv"><span>Amount</span><b>50.00 USDC</b></div><div class="btn" data-k="sok" style="margin-top:22px">Confirm</div></div></div>`,
};
const SCRS = $('#scrs'), SR = {}, V = {};
for (const [id, h] of Object.entries(SCREENS)) { SCRS.insertAdjacentHTML('beforeend', h); const e = SCRS.lastElementChild; e.dataset.id = id; SR[id] = { e, k: {} }; V[id] = {}; e.querySelectorAll('[data-v]').forEach(q => V[id][q.dataset.v] = q); }
document.querySelectorAll('.qr .bot,.ava .bot').forEach(b => botF(b, 3));
function measure() { const b = SCRS.getBoundingClientRect(); for (const s of Object.values(SR)) s.e.querySelectorAll('[data-k]').forEach(q => { const r = q.getBoundingClientRect(); s.k[q.dataset.k] = [r.left - b.left, r.top - b.top, r.width, r.height]; }); }

// ---- the moments
const m = {
  chat: cue('open', 'chat', 1, .1), dash: cue('open', 'dashboard', 1, .1), off: cue('switch', 'turn', 1, .12), rec: cue('receive', 'receive', 1, .12), list: cue('receive', 'choose', 1, -.1), sel: cue('receive', 'polygon', 1, .15),
  copy: cue('copy', 'copy', 1, .12), xs: cue('paste', 'send', 1, .1), xp: cue('paste', 'paste', 1, .15), net: cue('network', 'choose', 1, .1), pol: cue('network', 'here', 1, .05), amt: cue('test', 'small', 1, -.1), xc: cue('test', 'confirm', 1, .15),
  hash: cue('track', 'hash', 1, .2), scan: cue('track', 'paste', 1, -.05), srch: cue('track', 'polygonscan', 1, .05), lands: cue('history', 'lands', 1, 0), hist: cue('history', 'history', 1, .1), rest: cue('history', 'rest', 1, .25),
  ne: cue('lend', 'earn', 1, .1), ed: cue('lend', 'deposit', 1, .1), fw: cue('lend', 'neural', 1, .15), rcf: cue('lend', 'confirm', 1, .15),
  ne2: cue('ask', 'earn', 1, .1), ew: cue('ask', 'withdraw', 1, .12), wa: cue('amount', 'type', 1, 0), rq: cue('amount', 'withdrawal', 1, .12), app: cue('lands', 'approved', 1, .05), land: cue('lands', 'lands', 1, .15),
  xd: cue('home', 'deposit', 1, .1), dc: cue('home', 'choose', 1, .25), dn: cue('home', 'polygon', 1, .05), dcp: cue('home', 'copy', 1, .12), snd: cue('send', 'send', 1, .1), sp: cue('send', 'paste', 1, .15), sm: cue('send', 'check', 1, -.35), sc: cue('send', 'then', 1, .02), sok: cue('send', 'confirm', 1, .2), got: cue('send', 'back', 2, 0),
};
const NAV = [
  [in1 - .5, 'chats', 'fade'], [m.chat + .22, 'tg', 'push'], [m.dash + .25, 'home', 'app'], [m.rec + .22, 'recv', 'push'], [cue('paste', 'exchange', 1, -.2), 'xhome', 'app'], [m.xs + .22, 'xsend', 'push'],
  [m.xc + .3, 'xsent', 'push'], [m.scan - .1, 'scan', 'app'], [T('history', -.25), 'home', 'app'], [m.hist + .22, 'hist', 'push'], [m.ne + .22, 'earn', 'push'], [m.ed + .22, 'meth', 'push'], [m.fw + .25, 'rev', 'push'],
  [in2 - .4, 'home', 'fade'], [m.ne2 + .22, 'earn', 'push'], [m.ew + .22, 'wd', 'push'], [m.rq + .35, 'pend', 'push'], [m.land - .35, 'home', 'app'], [cue('home', 'exchange', 1, -.3), 'xhome', 'app'], [m.xd + .22, 'xdep', 'push'],
  [cue('send', 'back', 1, -.05), 'home', 'app'], [m.snd + .22, 'snd', 'push'], [cue('send', 'there', 1, -.35), 'xhome', 'app'],
];
for (let i = 1; i < NAV.length; i++) if (!(NAV[i][0] > NAV[i - 1][0])) throw new Error('nav order ' + i + ' ' + NAV[i][1]);
const RINGS = [
  ['chats', 'chat', cue('open', 'go', 1, 0), m.chat + .2], ['tg', 'dash', cue('open', 'open', 1, -.1), m.dash + .25], ['home', 'bal', cue('open', 'this', 1, -.05), E('open', .5)],
  ['home', 'sw', cue('switch', 'look', 1, -.05), E('switch', .5)], ['home', 'rec', cue('receive', 'tap', 1, -.1), m.rec + .2],
  ['recv', 'hc', cue('receive', 'coin', 1, -.35), cue('receive', 'choose', 2, -.05), 12], ['recv', 'hn', cue('receive', 'choose', 2, 0), cue('receive', "we'll", 1, -.05), 12], ['recv', 'p1', cue('receive', "we'll", 1, 0), m.sel + .2],
  ['recv', 'copy', cue('copy', 'tap', 1, -.1), m.copy + .3], ['recv', 'adr', cue('copy', "that's", 1, 0), E('copy', .3), 14],
  ['xhome', 'usdc', cue('paste', 'find', 1, -.1), cue('paste', 'tap', 1, -.05)], ['xhome', 'xs', cue('paste', 'tap', 1, 0), m.xs + .2], ['xsend', 'xa', cue('paste', 'paste', 1, -.1), T('match', .1)],
  ['xsend', 'xn', cue('network', 'choose', 1, -.15), m.net + .15], ['xsend', 'n1', cue('network', 'polygon', 1, -.45), m.pol + .2], ['xsend', 'xn', cue('network', 'polygon', 2, -.1), E('network', .4)],
  ['xsend', 'xm', m.amt - .05, cue('test', 'check', 1, -.1)], ['xsend', 'fee', cue('test', 'check', 1, 0), cue('test', 'check', 2, -.08), 4], ['xsend', 'arr', cue('test', 'check', 2, 0), cue('test', 'and', 1, -.05), 4], ['xsend', 'xc', cue('test', 'and', 1, 0), m.xc + .28],
  ['xsent', 'hash', cue('track', 'your', 1, 0), m.scan - .15], ['scan', 'srch', m.scan + .3, m.srch + .5], ['scan', 'ok', m.srch + .9, E('track', .6), 4],
  ['home', 'bal', m.lands - .05, cue('history', 'see', 1, -.05)], ['home', 'nhist', cue('history', 'see', 1, 0), m.hist + .2], ['hist', 'h2', cue('history', 'app', 1, 0), cue('history', 'now', 1, -.05)], ['hist', 'h2', m.rest + .35, E('history', .9)],
  ['hist', 'nearn', cue('lend', 'open', 1, 0), m.ne + .2], ['earn', 'ed', cue('lend', 'tap', 1, -.02), m.ed + .2], ['meth', 'fnw', cue('lend', 'then', 1, .02), m.fw + .22],
  ['rev', 'ramt', cue('lend', 'minimum', 1, -.05), cue('lend', 'the', 3, -.05)], ['rev', 'rbor', cue('lend', 'borrower', 1, -.15), cue('lend', 'and', 1, .05), 4], ['rev', 'rrep', cue('lend', 'and', 1, .1), cue('lend', 'then', 2, -.05), 4], ['rev', 'rcf', cue('lend', 'then', 2, 0), m.rcf + .25],
  ['home', 'nearn', cue('ask', 'open', 1, 0), m.ne2 + .2], ['earn', 'ew', cue('ask', 'tap', 1, -.05), m.ew + .2], ['wd', 'av', cue('ask', 'see', 1, 0), E('ask', .5)],
  ['wd', 'wa', m.wa, cue('amount', 'and', 1, -.05)], ['wd', 'rq', cue('amount', 'and', 1, 0), m.rq + .3], ['pend', 'st1', cue('wait', 'waits', 1, 0), cue('wait', 'neural', 1, -.1), 4],
  ['home', 'bal', m.land + .1, cue('lands', 'keep', 1, -.1)], ['home', 'sw', cue('lands', 'keep', 1, -.05), E('lands', .6)],
  ['xhome', 'xd', cue('home', 'open', 1, 0), m.xd + .2], ['xdep', 'dc', m.dc - .25, cue('home', 'on', 2, 0)], ['xdep', 'dn', cue('home', 'on', 2, .05), cue('home', 'and', 1, 0)], ['xdep', 'dcp', cue('home', 'and', 1, .05), m.dcp + .3],
  ['home', 'snd', cue('send', 'tap', 1, -.05), m.snd + .2], ['snd', 'sa', cue('send', 'paste', 1, -.1), cue('send', 'check', 1, -.05)], ['snd', 'scn', cue('send', 'check', 1, .1), cue('send', 'network', 1, -.2)], ['snd', 'snw', cue('send', 'network', 1, -.15), cue('send', 'and', 1, 0)], ['snd', 'sm', cue('send', 'and', 1, .05), m.sc - .1],
  ['snd', 'sok', m.sok - .2, m.sok + .3], ['xhome', 'usdc', m.got - .1, E('send', .5)],
];
const TAPS = [['chats', 'chat', m.chat], ['tg', 'dash', m.dash], ['home', 'sw', m.off, 208], ['home', 'rec', m.rec], ['recv', 'sel', m.list + .02], ['recv', 'p1', m.sel], ['recv', 'copy', m.copy], ['xhome', 'xs', m.xs], ['xsend', 'xp', m.xp], ['xsend', 'xn', m.net], ['xsend', 'n1', m.pol], ['xsend', 'xc', m.xc],
  ['xsent', 'hc2', m.hash], ['scan', 'srch', m.srch], ['home', 'nhist', m.hist], ['hist', 'nearn', m.ne], ['earn', 'ed', m.ed], ['meth', 'fnw', m.fw], ['rev', 'rcf', m.rcf], ['home', 'nearn', m.ne2], ['earn', 'ew', m.ew], ['wd', 'rq', m.rq],
  ['xhome', 'xd', m.xd], ['xdep', 'dcp', m.dcp], ['home', 'snd', m.snd], ['snd', 'sp', m.sp], ['snd', 'sc', m.sc], ['snd', 'sok', m.sok]];
TAPS.forEach(q => snd('click', q[2], .9));
NAV.forEach((q, i) => { if (q[2] === 'app' && i) snd('whoosh', q[0], .45); });
RINGS.forEach(q => { if (!['xsend', 'snd'].includes(q[0]) || q[1] !== 'xa') snd('tick', q[2], .32); });

// ---- each screen's state at time t
const money = (t, steps) => { let v = steps[0]; for (let i = 1; i < steps.length; i++) { const [a, b] = steps[i]; if (t >= a) v = lp(v, b, eo((t - a) / .7)); } return v; };
const wallet = t => money(t, [0, [m.lands + .1, 10], [m.rest + .6, 110], [m.rcf + .3, 10], [m.land + .15, 60], [m.sok + .3, 10]]);
const earn = t => money(t, [0, [m.rcf + .3, 100], [m.rq + .3, 50]]);
const exch = t => money(t, [250, [m.xc + .3, 239.9], [m.rest, 139.8], [m.got, 189.8]]);
const $m = v => '$' + v.toFixed(2);
const typed = (t, t0, s, d = .5) => s.slice(0, Math.max(0, Math.ceil(cl((t - t0) / d) * s.length)));
const hint = s => `<span style="color:#8494bd;font-weight:600">${s}</span>`;
const POLY = '<span class="tok p" style="width:48px;height:48px;font-size:26px">P</span>Polygon', USDC = '<span class="tok" style="width:48px;height:48px;font-size:26px">$</span>USDC';
const cp = (e, t, t0, a, b) => txt(e, t > t0 ? b : a);
const toast = (e, t, a, b) => { const p = popw(t, a, b, .4); put(e, { o: p.o, s: p.s }); };
const fl = (scr, t) => {     // light the first and the last characters
  const f = win(t, cue('match', 'first', 1, -.05), 1e9, .2), l = win(t, cue('match', 'last', 1, -.05), 1e9, .2);
  return [f, l];
};
const UPD = {
  home(v, t) {
    const w = wallet(t), e = earn(t); txt(v.tot, $m(w + e)); txt(v.wal, $m(w)); txt(v.ern, $m(e)); txt(v.usd, w.toFixed(2));
    const q = 1 - eio((t - m.off) / .28); v.sw.style.background = q > .5 ? '#22c58b' : '#46527a'; v.sw.firstElementChild.style.left = (6 + 44 * q).toFixed(1) + 'px';
  },
  recv(v, t) {
    txt(v.sel, t > m.sel + .1 ? USDC + ' <span style="color:#9fb0d8;font-weight:700">on Polygon</span>' : hint('Choose both'));
    const o = t > m.sel + .12 ? 1 - eo((t - m.sel - .12) / .28) : eo((t - m.list) / .3); put(v.list, { o, y: (1 - o) * -24 });
    const c = eo((t - m.sel - .2) / .4); put(v.card, { o: c, y: (1 - c) * 30 });
    toast(v.toast, t, m.copy + .12, E('copy', .9));
    const hc = win(t, cue('receive', 'coin', 1, -.35), cue('receive', 'choose', 2, -.05), .2, .2), hn = win(t, cue('receive', 'choose', 2, 0), cue('receive', "we'll", 1, -.05), .2, .2);
    v.list.querySelectorAll('.cn').forEach(e => e.style.color = hc > .4 ? '#3fe0d0' : ''); v.list.querySelectorAll('.nn').forEach(e => e.style.color = hn > .4 ? '#3fe0d0' : '#cfdcff');
  },
  xhome(v, t) { txt(v.xb, exch(t).toFixed(2)); toast(v.got, t, m.got + .1, E('send', 3)); },
  xsend(v, t) {
    const a = t > m.xp + .08; txt(v.xa, a ? A1 : hint('Paste it here')); v.xp.style.opacity = a ? 0 : 1; const [f, l] = fl(0, t);
    if (a) { v.xa.querySelector('.f').style.cssText = `background:rgba(20,180,160,${(.3 * f).toFixed(2)});border-radius:10px;color:${f > .5 ? '#07776a' : ''}`; v.xa.querySelector('.l').style.cssText = `background:rgba(110,90,240,${(.28 * l).toFixed(2)});border-radius:10px;color:${l > .5 ? '#4a35c8' : ''}`; }
    txt(v.xn, t > m.pol + .1 ? POLY : hint('Choose')); const o = t > m.pol + .25 ? 1 - eio((t - m.pol - .25) / .35) : eio((t - m.net - .08) / .38);
    v.sheet.style.transform = `translateY(${((1 - o) * 860).toFixed(1)}px)`; v.sheet.style.visibility = o > .001 ? 'visible' : 'hidden'; v.shade.style.opacity = o.toFixed(3);
    v.sheet.querySelector('.ck').style.opacity = eo((t - m.pol) / .15).toFixed(2);
    const n = typed(t, m.amt, '10.00', .55); txt(v.xm, n ? n + ' USDC' : hint('0.00')); const z = t > m.amt + .6; txt(v.fee, z ? '0.10 USDC' : '0.00 USDC'); txt(v.arr, z ? '10.00 USDC' : '0.00 USDC'); txt(v.ttl, z ? '10.10 USDC' : '0.00 USDC');
  },
  xsent(v, t) { cp(v.hc2, t, m.hash + .08, 'Copy', 'Copied'); },
  scan(v, t) { txt(v.srch, t > m.srch + .08 ? '<span class="adr" style="font-size:36px">0x7c3e...91af</span>' : hint('Paste the hash')); const o = eo((t - m.srch - .4) / .4); put(v.res, { o, y: (1 - o) * 40 }); },
  hist(v, t) { const a = pop(t, m.hist + .45, .45), b = eo((t - m.rest - .25) / .4), mv = eio((t - m.rest - .1) / .45); const h = SR.hist.k.h2[3] + 14; put(v.h1, { o: a.o, s: a.s, y: (mv - 1) * h }); put(v.h2, { o: b, s: .9 + .1 * b }); },
  earn(v, t) { txt(v.ern2, $m(earn(t))); txt(v.wal2, $m(wallet(t))); },
  rev(v, t) { toast(v.lent, t, m.rcf + .2, out1 + 2); },
  wd(v, t) { txt(v.wa, typed(t, m.wa + .35, '50.00', .6) || '0'); v.q1.style.background = t > m.wa + 1 ? 'var(--go)' : ''; },
  pend(v, t) {
    const ok = t > m.app, s = (e, h, bg, c) => { txt(e, h); e.style.background = bg; e.style.color = c; };
    s(v.st0, ic('check', 'ic" style="stroke-width:3.4'), '#3ee6a5', '#04251a'); if (ok) s(v.st1, ic('check', 'ic" style="stroke-width:3.4'), '#3ee6a5', '#04251a'); else { s(v.st1, '⏳', '#2c3f7a', '#fff'); }
    v.st1.style.transform = ok ? `scale(${pop(t, m.app, .35).s.toFixed(3)})` : `rotate(${(Math.floor(t / 1.2) * 180 + 180 * eio((t % 1.2) / .5)).toFixed(0)}deg)`; txt(v.sx1, ok ? 'Approved' : 'Waiting for a yes'); txt(v.st2, '3');
  },
  xdep(v, t) {
    txt(v.dc, t > m.dc ? USDC : hint('Choose')); txt(v.dn, t > m.dn ? POLY : hint('Choose')); const o = eo((t - m.dn - .15) / .4); put(v.dcard, { o, y: (1 - o) * 40 }); toast(v.dt, t, m.dcp + .12, E('home', 1.4));
  },
  snd(v, t) {
    const a = t > m.sp + .08; txt(v.sa, a ? A2 : hint('Paste it here')); v.sp.style.opacity = a ? 0 : 1; const n = typed(t, m.sm, '50.00', .5); txt(v.sm, n ? n + ' USDC' : hint('0.00'));
    const o = eio((t - m.sc - .02) / .34); v.ssheet.style.transform = `translateY(${((1 - o) * 700).toFixed(1)}px)`; v.ssheet.style.visibility = o > .001 ? 'visible' : 'hidden'; v.ssh.style.opacity = o.toFixed(3);
  },
};
let NOW = [];
function phoneAt(t) {
  let i = 0; for (let k = 0; k < NAV.length; k++) if (NAV[k][0] <= t) i = k; else break;
  const [t0, id, kind] = NAV[i], q = i ? eio((t - t0) / (kind === 'push' ? .4 : .5)) : 1, prev = i && q < 1 ? NAV[i - 1][1] : null;
  for (const k in SR) { const e = SR[k].e, on = k === id || k === prev; e.style.visibility = on ? 'visible' : 'hidden'; if (on && UPD[k]) UPD[k](V[k], t); if (!on) SR[k].hid = 1; }
  // children set to visible by put() would show through a hidden screen: display does the hiding
  for (const k in SR) SR[k].e.style.display = (k === id || k === prev) ? 'block' : 'none';
  const A = SR[id].e; A.style.zIndex = 2; A.style.opacity = 1; A.style.transform = 'none'; A.style.filter = '';
  if (prev && prev !== id) {
    const B = SR[prev].e; B.style.zIndex = 1; B.style.opacity = 1; B.style.transform = 'none';
    if (kind === 'push') { A.style.transform = `translateX(${((1 - q) * 618).toFixed(1)}px)`; B.style.transform = `translateX(${(-170 * q).toFixed(1)}px)`; B.style.opacity = (1 - .5 * q).toFixed(3); }
    else if (kind === 'app') { A.style.transform = `translateY(${((1 - q) * 1341).toFixed(1)}px)`; B.style.transform = `scale(${(1 - .1 * q).toFixed(4)})`; B.style.opacity = (1 - .6 * q).toFixed(3); }
    else { A.style.opacity = q.toFixed(3); }
  }
  NOW = [id, q];
  // rings and finger
  RG.forEach(r => { const o = r.s === id && q > .9 ? win(t, r.a, r.b, .22, .18) : 0; r.d.style.visibility = o > 0 ? 'visible' : 'hidden'; if (o > 0) { r.d.style.opacity = o.toFixed(3); r.d.style.transform = `scale(${(1.12 - .12 * eo((t - r.a) / .3) + .012 * Math.sin((t - r.a) * 6)).toFixed(4)})`; } });
  let f = null; for (const p of TP) if (t > p.t - .55 && t < p.t + .42) f = p;
  const F = $('#fing'); if (!f || (f.s !== id && f.s !== prev)) F.style.visibility = 'hidden'; else {
    const a = eo((t - f.t + .55) / .5), pr = Math.max(0, 1 - Math.abs(t - f.t - .04) / .12), o = win(t, f.t - .55, f.t + .42, .2, .16);
    F.style.visibility = 'visible'; F.style.opacity = o.toFixed(3); F.style.transform = `translate(${(f.x - 66 + (1 - a) * 54).toFixed(1)}px,${(f.y - 6 + (1 - a) * 116).toFixed(1)}px) scale(${(1 - .12 * pr).toFixed(3)}) rotate(${(-6 + (1 - a) * 8).toFixed(1)}deg)`; }
  RP.forEach(r => { const z = (t - r.t) / .5, on = r.s === id || r.s === prev; if (!on || z < 0 || z > 1) { r.d.style.visibility = 'hidden'; return; } r.d.style.visibility = 'visible'; r.d.style.opacity = (1 - z).toFixed(3); r.d.style.transform = `scale(${(.4 + 1.2 * eo(z)).toFixed(3)})`; });
}
const RG = [], TP = [], RP = [];
function buildMarks() {
  const R = $('#rings');
  RINGS.forEach(([s, k, a, b, pad = 9]) => { const q = SR[s].k[k]; if (!q) throw new Error('ring ' + s + ' ' + k); if (!(b > a)) throw new Error('ring time ' + s + ' ' + k); const px = pad === 4 ? 20 : pad, py = pad === 4 ? -5 : pad, x = Math.max(9, q[0] - px), y = q[1] - py, w = Math.min(609, q[0] + q[2] + px) - x, h = q[3] + 2 * py; /* pad 4: one line of a list */ const d = el(R, '', `left:${x}px;top:${y}px;width:${w}px;height:${h}px;z-index:5`, 'ring'); RG.push({ s, d, a, b, cy: q[1] + q[3] / 2 }); });
  TAPS.forEach(([s, k, t, ox = 0, oy = 0]) => { const q = SR[s].k[k]; if (!q) throw new Error('tap ' + s + ' ' + k); const x = q[0] + q[2] / 2 + ox, y = q[1] + q[3] * (k === 'sw' ? .72 : .84) + oy; TP.push({ s, x, y, t }); RP.push({ s, t, d: el(R, '', `left:${x}px;top:${y}px`, 'rip') }); });
}

// ------------------------------------------------------------------ the notes over the phone
const ANN = $('#ann'), notes = [];
const note = (a, b, html, css, upd) => { const d = el(ANN, html, css, 'glass note'); const n = { a, b, d, upd }; notes.push(n); return d; };
const swi = on => `<span class="sw" style="margin:0;background:${on ? '#22c58b' : '#56638f'}"><i style="left:${on ? 50 : 6}px"></i></span>`;
// green: straight on; grey: it waits in the wallet
{
  const lane = (y, on, a, b, id) => `<div style="position:absolute;left:34px;top:${y}px;right:34px;height:170px;display:flex;align-items:center;gap:22px">${swi(on)}<b style="font:800 40px/1 var(--f-b);width:112px">${a}</b><div style="flex:1;height:10px;border-radius:5px;background:rgba(150,180,255,.22)"></div><div id="${id}" style="width:308px;height:140px;border-radius:30px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font:800 34px/1.12 var(--f-b);text-align:center;background:rgba(150,180,255,.13);box-shadow:inset 0 0 0 2.5px ${on ? 'rgba(62,230,165,.6)' : 'rgba(170,190,235,.5)'}">${b}</div></div>`;
  const d = note(cue('switch', 'green', 1, -.15), m.off - .35, lane(24, 1, 'Green', '🤝<span>Lent out at once</span>', 'laneG') + lane(206, 0, 'Grey', '👛<span>Waits in your wallet</span>', 'laneY'), 'left:70px;top:286px;width:940px;height:400px;padding:0', t => {
    const g = cue('switch', 'arrives', 1, -.2), y = cue('switch', 'it', 1, -.1), a = eio((t - g) / .85), b = eio((t - y) / .8);
    coinF(c1, t, 14); coinF(c2, t, 14); put(c1, { o: win(t, g - .3, 1e9, .2) * (1 - cl((a - .9) / .1)), x: lp(0, 330, a), y: -46 * Math.sin(a * Math.PI) }); put(c2, { o: win(t, y - .3, 1e9, .2), x: lp(0, 205, b), y: b < 1 ? -46 * Math.sin(b * Math.PI) : 4 * Math.sin(t * 4) });
    $('#laneG').style.transform = `scale(${(1 + .06 * Math.sin(cl((t - g - .8) / .35) * Math.PI)).toFixed(3)})`; d.children[1].style.opacity = (.32 + .68 * eo((t - cue('switch', 'grey', 1, -.15)) / .3)).toFixed(3);
  });
  const c1 = mkCoin(d, 290, 56, 100), c2 = mkCoin(d, 290, 238, 100);
  snd('pop', cue('switch', 'green', 1, -.15), .8); snd('pop', cue('switch', 'grey', 1, -.15), .8);
}
note(cue('copy', 'never', 1, -.12), E('copy', .7), '<div style="display:flex;align-items:center;gap:26px;font:800 44px/1.15 var(--f-b)"><span style="font-size:84px;line-height:1">⌨️</span><span>Never type it by hand.<br><span style="color:#8fdcf0">Copy, then paste.</span></span></div>', 'left:150px;top:1320px;width:780px');
snd('pop', cue('copy', 'never', 1, -.12), .8);
{   // the two addresses, side by side: the first characters, then the last ones
  const r = (a, i) => `<div style="display:flex;align-items:center;justify-content:space-between;padding:${i ? 20 : 4}px 0"><span style="font:800 34px/1.1 var(--f-b);color:#cbd8f8">${a}</span><span class="adr" style="font-size:52px"><em class="f" style="border-radius:12px;padding:4px 6px">0xA1B2</em>...<em class="l" style="border-radius:12px;padding:4px 6px">C3D4</em></span></div>`;
  const d = note(cue('match', 'compare', 1, -.1), E('match', .7), r('Neural Wallet', 0) + r('Your exchange', 1) + `<div style="display:flex;justify-content:center;margin-top:20px"><span class="chip ok" id="mok">${TK}They match</span></div>`, 'left:70px;top:1130px;width:940px;padding:34px 40px', t => {
    const [f, l] = fl(0, t); d.querySelectorAll('.f').forEach(e => e.style.background = `rgba(63,224,208,${(.34 * f).toFixed(2)})`); d.querySelectorAll('.l').forEach(e => e.style.background = `rgba(164,139,255,${(.42 * l).toFixed(2)})`);
    const p = pop(t, cue('match', 'match', 1, -.05), .4), e = $('#mok'); e.style.opacity = p.o; e.style.transform = `scale(${p.s})`; });
  snd('pop', cue('match', 'compare', 1, -.1), .8); snd('tick', cue('match', 'first', 1, -.05), .8); snd('tick', cue('match', 'last', 1, -.05), .8); snd('pop', cue('match', 'match', 1, -.05), 1);
}
{   // same station, same line: the train of the beginning arrives
  const d = note(cue('network', 'and', 1, -.1), E('network', .75), '<div style="position:absolute;left:36px;right:36px;top:274px;height:12px;border-radius:6px;background:#8f7bff"></div><div class="kick" style="position:absolute;left:0;right:0;top:322px;text-align:center;letter-spacing:.06em;font-size:32px;text-transform:none">Polygon here <span style="color:#fff">=</span> Polygon there</div>', 'left:70px;top:1180px;width:940px;height:390px;padding:0;overflow:hidden', t => {
    const q = eio((t - cue('network', 'and', 1, -.05)) / 1.5); tr.style.transform = `translate(${lp(-560, 96, q).toFixed(1)}px,${(1.2 * Math.sin(t * 14)).toFixed(1)}px)`; tr.live(t); const p = pop(t, cue('network', 'station', 1, -.05), .4); put(st, { o: p.o, s: p.s }); });
  const tr = mkTrain(d, 0, 124, 560, ['👩🏾', 'c', '👨🏼', 'c'], '#27c4b9', '#4f86f5', '#8a63f0', 'tr3');
  const st = el(d, '<svg viewBox="0 0 200 210" style="width:200px;height:210px;display:block"><path d="M4 62L100 12L196 62V78H4Z" fill="#3fe0d0"/><rect x="18" y="78" width="11" height="124" fill="#8fb4ff"/><rect x="171" y="78" width="11" height="124" fill="#8fb4ff"/><rect x="38" y="94" width="124" height="84" rx="12" fill="#16245a" stroke="rgba(180,205,255,.5)" stroke-width="3"/></svg><span style="position:absolute;left:38px;top:112px;width:124px;text-align:center;font-size:50px;line-height:1">👛</span>', 'left:700px;top:64px');
  snd('whoosh', cue('network', 'and', 1, -.1), .7); snd('pop', cue('network', 'station', 1, -.05), .9);
}
{   // the money travels: a coin runs along the road, from the exchange to the wallet
  const d = note(cue('track', 'and', 1, -.1), E('track', .95), '<div style="position:absolute;left:150px;right:150px;top:150px;height:12px;border-radius:6px;background:repeating-linear-gradient(90deg,#76aaff 0 26px,transparent 26px 44px)"></div><span style="position:absolute;left:34px;top:88px;font-size:104px;line-height:1">🏦</span><span style="position:absolute;right:34px;top:88px;font-size:104px;line-height:1">👛</span><div style="position:absolute;left:0;right:0;top:232px;text-align:center;font:800 38px/1 var(--f-b);color:#cbd8f8">Watch your money travel</div>', 'left:110px;top:1240px;width:860px;height:310px;padding:0', t => {
    const q = eio((t - cue('track', 'watch', 1, -.05)) / 1.25); coinF(c, t, 18); put(c, { x: lp(0, 480, q), y: -36 * Math.abs(Math.sin(q * Math.PI * 3)), o: 1 - cl((q - .96) / .04) }); });
  const c = mkCoin(d, 140, 96, 110); snd('whoosh', cue('track', 'and', 1, -.1), .6); snd('pop', cue('track', 'watch', 1, 1.15), .9);
}
note(cue('history', 'test', 1, -.1), cue('history', 'now', 1, -.05), '<div style="display:flex;align-items:center;justify-content:center;gap:22px;font:800 50px/1 var(--f-b)">🎉 Your test arrived</div>', 'left:210px;top:1230px;width:660px;padding:40px 20px');
note(cue('history', 'now', 1, .02), E('history', 1), '<div style="display:flex;align-items:center;justify-content:center;gap:22px;font:800 50px/1.15 var(--f-b)"><span style="font-size:70px">📤</span> Now send the rest</div>', 'left:190px;top:1230px;width:700px;padding:34px 20px');
snd('pop', cue('history', 'test', 1, -.1), 1); snd('pop', cue('history', 'now', 1, .02), .8);
note(cue('lend', 'minimum', 1, -.05), cue('lend', 'the', 3, -.02), '<div style="display:flex;align-items:center;justify-content:center;gap:26px"><span style="font:800 40px/1.1 var(--f-b);color:#cbd8f8">Minimum with crypto</span><b class="gt" style="font:800 100px/1.05 var(--f-d);letter-spacing:-.05em">$100</b></div>', 'left:170px;top:1330px;width:740px;padding:24px 26px');
snd('pop', cue('lend', 'minimum', 1, -.05), .9);
note(cue('amount', 'from', 1, -.1), cue('amount', 'and', 1, .1), '<div style="display:flex;align-items:center;justify-content:center;gap:26px"><span style="font:800 44px/1.1 var(--f-b);color:#cbd8f8">From</span><b class="gt" style="font:800 100px/1.05 var(--f-d);letter-spacing:-.05em">$5</b><span style="font:800 44px/1.1 var(--f-b);color:#cbd8f8">up</span></div>', 'left:270px;top:1330px;width:540px;padding:24px 26px');
snd('pop', cue('amount', 'from', 1, -.1), .9);
{   // how long: what the videos say, what the terms say; somebody waits with a coffee
  const d = note(cue('wait', 'minutes', 1, -.4), E('wait', .8), '<div style="display:flex;gap:22px"><div class="tw" style="flex:1;border-radius:30px;background:rgba(150,180,255,.12);padding:26px 24px;text-align:center"><div style="font:800 32px/1.1 var(--f-b);color:#8fdcf0">Their videos</div><div style="font:800 50px/1.1 var(--f-d);letter-spacing:-.04em;margin:16px 0 8px">Minutes</div><div style="font:700 31px/1.2 var(--f-b);color:#cbd8f8">48 hours at most</div></div><div class="tw" style="flex:1;border-radius:30px;background:rgba(150,180,255,.12);padding:26px 24px;text-align:center"><div style="font:800 32px/1.1 var(--f-b);color:#c3b2ff">Their written terms</div><div style="font:800 50px/1.1 var(--f-d);letter-spacing:-.04em;margin:16px 0 8px">No time</div><div style="font:700 31px/1.2 var(--f-b);color:#cbd8f8">is named</div></div></div><div class="cof" style="display:flex;align-items:center;justify-content:center;gap:22px;margin-top:24px;font:800 42px/1 var(--f-b)"><span class="who" style="font-size:92px;line-height:1;display:inline-block">🧑🏽</span><span class="cup" style="font-size:74px;line-height:1;display:inline-block">☕</span>Give it time</div>', 'left:70px;top:1110px;width:940px;padding:28px', t => {
    const tw = d.querySelectorAll('.tw'), a = pop(t, cue('wait', 'minutes', 1, -.3), .4), b = pop(t, cue('wait', 'written', 1, -.1), .4), c = pop(t, cue('wait', 'give', 1, -.15), .4);
    tw[0].style.opacity = a.o; tw[0].style.transform = `scale(${a.s})`; tw[1].style.opacity = b.o; tw[1].style.transform = `scale(${b.s})`; const f = d.querySelector('.cof'); f.style.opacity = c.o; f.style.transform = `scale(${c.s})`; d.querySelector('.cup').style.transform = `translate(${(-26 * Math.abs(Math.sin(t * 2.4))).toFixed(1)}px,${(-16 * Math.abs(Math.sin(t * 2.4))).toFixed(1)}px) rotate(${(-20 * Math.abs(Math.sin(t * 2.4))).toFixed(1)}deg)`; });
  snd('pop', cue('wait', 'minutes', 1, -.3), .8); snd('pop', cue('wait', 'written', 1, -.1), .8); snd('pop', cue('wait', 'give', 1, -.15), .7);
}
{   // it lands: the coins drop into the wallet
  const d = el(ANN, '', 'left:0;top:0;width:1080px;height:10px'), cs = [0, 1, 2, 3, 4].map(i => mkCoin(d, 440 + (i % 3) * 70, 250, 96));
  notes.push({ a: m.land - .1, b: m.land + 1.6, d, raw: 1, upd: t => cs.forEach((c, i) => { const q = cl((t - m.land - .05 - i * .13) / .5); coinF(c, t, 16, i * 3); put(c, { o: q > 0 && q < 1 ? 1 : 0, y: lp(-60, 260, q * q), s: 1 - .35 * q }); }) });
  for (let i = 0; i < 4; i++) snd('tick', m.land + .45 + i * .13, .5);
}
{   // home again
  const d = el(ANN, '', 'left:0;top:0;width:1080px;height:10px'), b = burst(d, 540, 1000, 46, 31);
  notes.push({ a: m.got - .1, b: m.got + 1.7, d, raw: 1, upd: t => b(t, m.got + .1) }); snd('pop', m.got + .1, 1); snd('pop', cue('send', 'well'), .9);
}

// ------------------------------------------------------------------ the step band
const D = (t, n, title) => ({ t, part: 1, n, title }), W = (t, n, title) => ({ t, part: 2, n, title });
const STEPS = [D(in1, 1, 'Open The App'), D(T('switch', -.15), 2, 'Check The Switch'), D(T('receive', -.15), 3, 'Tap Receive'), D(T('copy', -.15), 4, 'Copy Your Address'), D(T('paste', -.15), 5, 'Paste It On Your Exchange'), D(T('network', -.15), 6, 'Pick The Same Network'), D(T('test', -.15), 7, 'Send A Small Test'), D(T('track', -.15), 8, 'Follow Your Money'), D(T('lend', -.15), 9, 'Lend It, If You Want To'),
  W(in2, 1, 'Open Earn, Tap Withdraw'), W(T('amount', -.15), 2, 'Type Your Amount'), W(T('wait', -.15), 2, 'Wait For Approval'), W(T('lands', -.15), 3, 'It Lands In Your Wallet'), W(T('home', -.15), 4, 'Copy Your Exchange Address'), W(T('send', -.15), 5, 'Send It Home')];
STEPS.forEach((s, i) => { if (i) snd('whoosh', s.t, .6); });
const dots = $('#dots'); dots.innerHTML = '<i></i>'.repeat(9);

// ------------------------------------------------------------------ habits, recap and the signature ending
scene('habits', out2 - .12, tRec + .1, root => {
  const h = line(root, '3 Habits To Keep', 300, 'mid gt', 'font-size:108px');
  const card = (y, a, b) => el(root, `<div class="glass" style="width:920px;height:350px;position:relative"><div style="position:absolute;left:366px;top:0;right:24px;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:16px"><b style="font:800 50px/1.12 var(--f-d);letter-spacing:-.035em">${a}</b><span class="sub" style="font-size:37px">${b}</span></div></div>`, `left:80px;top:${y}px;width:920px;height:350px`);
  const c1 = card(470, 'Write your key on paper', 'If you lose it, nobody can bring it back'), c2 = card(846, 'Never share that key', 'Not even with support'), c3 = card(1222, 'Test a withdrawal', 'Before you add more');
  const pap = el(c1, `<svg viewBox="0 0 210 260" style="width:210px;height:260px;display:block"><path d="M10 14Q10 4 20 4H160L200 44V244Q200 256 190 256H20Q10 256 10 244Z" fill="#fffaf0"/><path d="M160 4L200 44H160Z" fill="#d8cdb4"/>${[70, 106, 142, 178, 214].map((y, i) => `<path class="ln" d="M34 ${y}q10 -14 20 0t20 0t20 0t20 0t20 0t20 0" fill="none" stroke="#3b4c8f" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1"/>`).join('')}</svg>`, 'left:66px;top:45px;transform-origin:50% 50%');
  const pen = el(c1, '✏️', 'left:60px;top:60px;font-size:96px', 'em1');
  const key = el(c2, '🗝️', 'left:30px;top:100px;font-size:120px', 'em1'), hand = el(c2, '🙅🏾‍♀️', 'left:142px;top:106px;font-size:146px', 'em1');
  const wal = el(c3, '👛', 'left:128px;top:112px;font-size:150px', 'em1'), co = mkCoin(c3, 40, 60, 92);
  return { h, c: [c1, c2, c3], ln: [...pap.querySelectorAll('.ln')], pen, key, hand, wal, co };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('habits', -.05), .45), k = [cue('habits', 'one', 1, -.05), cue('habits', 'two', 1, -.05), cue('habits', 'three', 2, -.05)]; put(u.h, { o: a.o, s: a.s });
  const act = t < k[1] ? 0 : t < k[2] ? 1 : 2; u.c.forEach((c, i) => { const p = pop(t, k[i], .45); put(c, { o: p.o * (i < act ? .72 : 1), s: p.s }); });
  const w = cl((t - cue('habits', 'write')) / 1.9) * 5; u.ln.forEach((l, i) => l.style.strokeDashoffset = (1 - cl(w - i)).toFixed(3)); const li = Math.min(4, Math.floor(w)), lf = w >= 5 ? 1 : w % 1; put(u.pen, { x: 40 + 120 * lf, y: li * 36 - 26 + 6 * Math.sin(t * 30) * (w < 5 ? 1 : 0), o: 1 - eo((t - cue('habits', 'write') - 2) / .4) });
  put(u.hand, { r: 6 * Math.sin(t * 9) * win(t, k[1], k[2], .2, .2), s: 1 }); put(u.key, { r: -10 + 5 * Math.sin(t * 3) });
  const q = eio((t - cue('habits', 'withdrawal')) / .7); coinF(u.co, t, 14); put(u.co, { x: lp(130, -4, q), y: -90 * Math.sin(q * Math.PI) + lp(60, 0, q), o: win(t, cue('habits', 'withdrawal', 1, -.1), 1e9, .15) }); put(u.wal, { r: 5 * Math.sin(cl((t - cue('habits', 'withdrawal')) / .4) * Math.PI) });
});
snd('whoosh', out2 - .05); ['one', 'two'].forEach(w => snd('pop', cue('habits', w, 1, -.05), .9)); snd('pop', cue('habits', 'three', 2, -.05), .9);

const RECAP = [['📥', 'Deposit with crypto', ['recap', 'deposit']], ['📤', 'Withdraw it again', ['recap', 'withdraw']], ['🏦', 'Send it back to your exchange', ['recap', 'send']]];
const RULES = [['Same coin', ['recap', 'same', 1]], ['Same network', ['recap', 'same', 2]], ['Small test first', ['recap', 'small', 1]]];
scene('recap', tRec - .12, T('cta', -.14), root => {
  const h = line(root, 'You Learned How To', 340, 'mid gt', 'font-size:98px'); const rows = rowsList(root, 540, RECAP, true);
  const ch = RULES.map((r, i) => el(root, `<span class="chip ok" style="font-size:44px;padding:22px 40px">${TK}${r[0]}</span>`, `left:0;top:${1100 + i * 128}px;width:1080px;display:flex;justify-content:center`));
  return { h, rows, ch };
}, (s, t) => {
  const u = s.ui, a = pop(t, tRec, .45); put(u.h, { o: a.o, s: a.s });
  u.rows.forEach((d, i) => { const c = cue(...RECAP[i][2]); const p = pop(t, Math.min(c - .5, tRec + .25 + i * .2), .4); put(d, { o: p.o, x: (1 - p.o) * 60 }); const tk = d.querySelector('.tk'), q = pop(t, c, .35); tk.style.opacity = q.o; tk.style.transform = `scale(${q.s})`; });
  u.ch.forEach((d, i) => { const p = pop(t, cue(...RULES[i][1], -.05), .42); put(d, { o: p.o, s: p.s }); });
});
snd('whoosh', tRec - .05); RECAP.forEach(r => snd('tick', cue(...r[2]))); RULES.forEach(r => snd('pop', cue(...r[1], -.05), .8));

const ADDR = 'mtgtribe.com/neuralbet';
scene('cta', T('cta', -.16), T('share', -.12), root => {
  const h = line(root, 'Every Step,<br>In Writing', 310, 'mid st', 'font-size:104px');
  const pg = el(root, `<div class="glass" style="width:560px;height:330px;padding:34px;position:relative"><div style="display:flex;align-items:center;gap:18px;font:800 32px/1 var(--f-d)"><div class="bot" style="width:70px;height:70px"></div>How To Deposit</div>${[0, 1, 2].map(i => `<div class="pl" style="display:flex;align-items:center;gap:18px;margin-top:26px"><span style="width:38px;height:38px;border-radius:12px;background:var(--go)"></span><span style="height:18px;border-radius:9px;background:rgba(170,195,255,.42);width:${[380, 310, 350][i]}px"></span></div>`).join('')}</div>`, 'left:260px;top:570px');
  const url = el(root, `<span class="urlp" style="font-size:60px">${ADDR}</span>`, 'left:0;top:950px;width:1080px;display:flex;justify-content:center');
  const wa = el(root, `<div style="width:190px;height:190px;border-radius:50%;display:grid;place-items:center;background:#25d366;box-shadow:0 0 0 12px rgba(37,211,102,.2),0 0 70px rgba(37,211,102,.5);color:#fff">${ic('whatsapp', 'ic" style="width:104px;height:104px')}</div>`, 'left:445px;top:1150px');
  const c = chipAt(root, '💬 Stuck? Message me, right from the page', 1400);
  const b = burst(root, 540, 1010, 34, 13); return { h, pg, url, wa, c, b, pl: [...pg.querySelectorAll('.pl')] };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('cta', -.1), .45), w = pop(t, cue('cta', 'whatsapp', 1, -.1), .5), r = pop(t, cue('cta', 'mtg', 1, -.05), .5), p = pop(t, cue('cta', 'every', 1, -.05), .5);
  put(u.h, { o: a.o, s: a.s }); put(u.pg, { o: p.o, s: p.s, y: 6 * Math.sin(t * 2) }); u.pl.forEach((e, i) => { const z = eo((t - cue('cta', 'step') - i * .16) / .3); e.style.opacity = z; e.style.transform = `translateX(${(1 - z) * 40}px)`; });
  put(u.url, { o: r.o, s: r.s * (1 + .02 * Math.sin((t - T('cta')) * 4)) }); put(u.wa, { o: w.o, s: w.s, r: 5 * Math.sin(t * 5) * w.o }); const z = pop(t, cue('cta', 'message', 1, -.1), .45); put(u.c, { o: z.o, s: z.s }); u.b(t, cue('cta', 'mtg'));
});
snd('whoosh', T('cta', -.12)); snd('pop', cue('cta', 'mtg', 1, -.05), 1); snd('pop', cue('cta', 'message', 1, -.1), .7); snd('pop', cue('cta', 'whatsapp', 1, -.1), .9);

const TEAM = ['👩🏾', '👨🏻', '👵🏽', '🧔🏿', '👩🏼', '👴🏾', '👨🏽'];
scene('share', T('share', -.16), T('teach', -.12), root => {
  const l1 = line(root, 'This video is for', 470, 'mid st'), l2 = line(root, 'Every Team', 570, 'big gt', 'font-size:166px');
  const pp = TEAM.map((e, i) => el(root, e, `left:${28 + i * 146}px;top:836px;font-size:126px`, 'em1'));
  const sh = el(root, `<div style="width:180px;height:180px;border-radius:50%;display:grid;place-items:center;color:#fff;background:var(--go);box-shadow:0 0 70px rgba(100,110,255,.7)">${ic('share-2', 'ic" style="width:92px;height:92px')}</div>`, 'left:450px;top:1060px');
  const c = chipAt(root, '🔗 Feel free to share it', 1300), b = burst(root, 540, 1150, 30, 11); return { l1, l2, pp, sh, c, b };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('share', -.1), .45), b = pop(t, cue('share', 'every'), .5), c = pop(t, cue('share', 'share', 1, -.1), .5);
  put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); u.pp.forEach((e, i) => { const t0 = cue('share', 'every') + i * .07, p = pop(t, t0, .35); put(e, { o: p.o, s: p.s, y: hop(t, t0 + .1, 60, 3, .32) + (t > t0 + 1.1 ? -14 * Math.abs(Math.sin(t * 5 + i)) : 0) }); });
  put(u.sh, { o: c.o, s: c.s }); put(u.c, { o: c.o, s: c.s }); u.b(t, cue('share', 'share'));
});
snd('whoosh', T('share', -.12)); snd('pop', cue('share', 'every'), .8); snd('pop', cue('share', 'share', 1, -.1), 1);

scene('teach', T('teach', -.16), T('pays', -.1), root => {
  const l1 = line(root, 'We learn best', 600, 'big st', 'font-size:132px'), l2 = line(root, 'when we teach', 750, 'big gt', 'font-size:132px'), l3 = line(root, 'others', 900, 'big gt', 'font-size:132px'), b = burst(root, 540, 960, 30, 17); return { l1, l2, l3, b };
}, (s, t) => { const u = s.ui, a = pop(t, cue('teach', 'we'), .4), b = pop(t, cue('teach', 'when'), .45), c = pop(t, cue('teach', 'others', 1, -.1), .45); put(u.l1, { o: a.o, s: a.s }); put(u.l2, { o: b.o, s: b.s }); put(u.l3, { o: c.o, s: c.s }); u.b(t, cue('teach', 'teach')); });
snd('whoosh', T('teach', -.12)); snd('pop', cue('teach', 'teach'), 1);

scene('pays', T('pays', -.12), T('nfa', -.1), root => {
  const l = [line(root, 'It pays to', 540, 'mid st'), line(root, 'Pay attention', 650, 'big gt', 'font-size:134px'), line(root, '&amp; take', 830, 'mid st'), line(root, 'ACTION', 930, 'big gt', 'font-size:228px')], b = burst(root, 540, 1050, 40, 19); return { l, b };
}, (s, t) => { const u = s.ui, q = [pop(t, cue('pays', 'it')), pop(t, cue('pays', 'pay', 2)), pop(t, cue('pays', 'take')), pop(t, cue('pays', 'action'), .5)]; u.l.forEach((e, i) => put(e, { o: q[i].o, s: q[i].s })); u.b(t, cue('pays', 'action')); });
snd('whoosh', T('pays', -.1)); snd('pop', cue('pays', 'action'), 1.1);

scene('nfa', T('nfa', -.16), T('bye', -.12), root => {
  const sh = el(root, `<div style="width:230px;height:230px;border-radius:50%;display:grid;place-items:center;color:#fff;background:var(--go);box-shadow:0 0 70px rgba(100,110,255,.6)">${ic('shield-check', 'ic" style="width:120px;height:120px')}</div>`, 'left:425px;top:560px');
  const l1 = line(root, 'Education,', 860, 'mid st'), l2 = line(root, 'not financial advice', 960, 'mid gt'), c = chipAt(root, ic('search') + 'Always do your own research', 1140); return { sh, l1, l2, c };
}, (s, t) => { const u = s.ui, a = pop(t, T('nfa', -.1), .45), b = pop(t, cue('nfa', 'not'), .45), c = pop(t, cue('nfa', 'always'), .45); put(u.sh, { o: a.o, s: a.s }); put(u.l1, { o: a.o }); put(u.l2, { o: b.o, s: b.s }); put(u.c, { o: c.o, s: c.s }); });
snd('whoosh', T('nfa', -.12)); snd('pop', cue('nfa', 'always'), .6);

scene('bye', T('bye', -.16), tEnd, root => {
  const bot = mkBot(root, 410, 250, 260), ty = line(root, 'Thank you <span class="ej">❤️</span>', 510, 'big st', 'font-size:116px');
  const best = el(root, '<div class="big gt" style="text-align:center;font-size:140px;line-height:1.05">You are</div><div class="big gt" style="text-align:center;font-size:140px;line-height:1.05">the best <span class="ej">✨</span></div>', 'left:0;top:680px;width:1080px');
  const sig = el(root, '<div style="font:italic 700 62px/1.1 var(--f-b);color:#8fdcf0;text-align:center">Crypto-Regards,</div><div style="font:800 76px/1 var(--f-d);letter-spacing:-.02em;text-align:center;margin-top:20px">MTG 👑</div><div style="text-align:center;font:700 40px/1 var(--f-b);color:#cbd8f8;margin-top:18px">Your Digital Architect</div>', 'left:0;top:1040px;width:1080px');
  const see = chipAt(root, '🤝 See you in the next one', 1350);
  const hearts = []; const r = rnd(5); for (let i = 0; i < 16; i++) hearts.push({ d: el(root, '❤️', `left:${100 + r() * 860}px;top:1560px;font-size:${40 + r() * 40}px`), dl: r() * 1.2, sp: 300 + r() * 300, sw: r() * 60 - 30 });
  return { bot, ty, best, sig, see, hearts };
}, (s, t) => {
  const u = s.ui, a = pop(t, T('bye', -.1), .45), b = pop(t, cue('bye', 'you', 2), .5), c = pop(t, cue('bye', "i'm"), .5), d = pop(t, cue('bye', 'see'), .45);
  botF(u.bot, 7); put(u.bot, { o: a.o, s: a.s, r: 5 * Math.sin(t * 5), y: 6 * Math.sin(t * 3) }); put(u.ty, { o: a.o, s: a.s }); put(u.best, { o: b.o, s: b.s }); put(u.sig, { o: c.o, y: (1 - c.o) * 40 }); put(u.see, { o: d.o, s: d.s });
  u.hearts.forEach(h => { const q = t - T('bye') - h.dl; put(h.d, { o: q < 0 ? 0 : Math.min(1, q * 3) * (1 - cl((q - 1.6) / .6)), y: -h.sp * q, x: Math.sin(q * 3) * h.sw }); });
});
snd('whoosh', T('bye', -.12)); snd('pop', cue('bye', 'you', 2), 1); snd('pop', cue('bye', 'see'), .7);

const BADGES = [['tiktok', '#000'], ['youtube', '#ff0033'], ['facebook', '#1877f2'], ['telegram', '#26a5e4'], ['whatsapp', '#25d366']];
scene('end', tEnd - .1, TOTAL + 1, root => {
  const ph = el(root, discHTML(350), 'left:365px;top:330px');
  const l = line(root, 'Let\'s Get This Crypto! <span class="ej">💪</span>', 760, 'mid gt', 'font-size:80px');
  const sig = el(root, '<div style="font:800 44px/1 var(--f-b);text-align:center">MTG 👑 | Your Digital Architect</div>', 'left:0;top:880px;width:1080px');
  const url = el(root, `<span class="urlp" style="font-size:62px">${ADDR}</span>`, 'left:0;top:990px;width:1080px;display:flex;justify-content:center');
  const rw = el(root, BADGES.map(b => `<span style="width:120px;height:120px;border-radius:32px;display:grid;place-items:center;color:#fff;background:${b[1]};${b[0] === 'tiktok' ? 'box-shadow:-4px -3px 0 #25f4ee,4px 3px 0 #fe2c55' : 'box-shadow:0 12px 30px ' + b[1] + '66'}">${ic(b[0], 'ic" style="width:66px;height:66px')}</span>`).join(''), 'left:0;top:1190px;width:1080px;display:flex;justify-content:center;gap:30px');
  const h = el(root, '<div style="text-align:center;font:800 32px/1.5 var(--f-b);color:#cbd8f8">@musathegiant &nbsp;·&nbsp; @mtgtribe<br>WhatsApp MTG: +27 72 171 4626</div>', 'left:0;top:1344px;width:1080px');
  const risk = el(root, '<div style="text-align:center;font:600 29px/1.4 var(--f-b);color:var(--mut)">Education only, not financial advice. Always do your own research.</div>', 'left:60px;top:1760px;width:960px');
  return { ph, l, sig, url, rw, h, risk, b: burst(root, 540, 520, 40, 23), bot: ph.querySelector('.bot') };
}, (s, t) => {
  const u = s.ui, a = pop(t, tEnd, .5), b = pop(t, tEnd + .25, .45), c = pop(t, tEnd + .45, .45), d = pop(t, tEnd + .65, .45); botF(u.bot, t % 2.2 < 1.5 ? 7 : 3);
  put(u.ph, { o: a.o, s: a.s * (1 + .015 * Math.sin((t - tEnd) * 3)) }); put(u.l, { o: b.o, s: b.s }); put(u.sig, { o: b.o }); put(u.url, { o: c.o, s: c.s * (1 + .02 * Math.sin((t - tEnd) * 4)) }); put(u.rw, { o: d.o, y: (1 - d.o) * 40 }); put(u.h, { o: d.o }); put(u.risk, { o: d.o }); u.b(t, tEnd + .1);
});
snd('whoosh', tEnd - .05); snd('pop', tEnd + .45, 1);

// ------------------------------------------------------------------ emoji beside the phone on key words, and our robot, who follows
const EMO = [['switch', 'before', 1, '✋🏾'], ['copy', 'copy', 1, '📋'], ['match', 'must', 1, '👀'], ['test', 'small', 1, '🧪'], ['track', 'follow', 1, '🔎'], ['history', 'lands', 1, '🎉'], ['lend', 'confirm', 1, '🤝'], ['wait', 'waits', 1, '⏳'], ['lands', 'lands', 1, '🎉'], ['send', 'well', 1, '👏🏾']];
const EM = EMO.map(e => { const t0 = cue(e[0], e[1], e[2]); const d = el($('#emo'), e[3], '', 'e'); snd('pop', t0, .5); return { t0, d }; });
const HAPPY = [[m.dash + .4, E('open', .6)], [m.off + .1, m.off + 1], [m.copy + .1, m.copy + 1], [cue('match', 'match', 1, -.05), E('match', .8)], [cue('network', 'station'), E('network', .8)], [m.xc + .3, m.xc + 1.4], [m.srch + .8, E('track', .9)], [m.lands, m.lands + .9], [cue('history', 'test'), E('history', 1)], [m.rcf + .1, out1 + 1], [m.rq + .1, m.rq + 1], [m.land, m.land + 1.3], [m.dcp, m.dcp + 1.2], [m.sok, out2 + 1]];
function sideBot(t, o) {
  const b = $('#sidebot'); if (o <= 0) { b.style.visibility = 'hidden'; return; }
  let y = 520; for (const r of RG) if (r.a <= t) { const c = cl(r.cy + 278 - 105, 300, 860); y = lp(y, c, eio((t - r.a) / .55)); }
  const hp = HAPPY.some(h => t > h[0] && t < h[1]); botF(b, hp ? 7 : blink(t, 5)); put(b, { o, x: (1 - o) * -200, y: y + 8 * Math.sin(t * 2.6) + (hp ? -16 * Math.abs(Math.sin(t * 6)) : 0), r: 3 * Math.sin(t * 1.9) });
}

// ------------------------------------------------------------------ captions
const KEY = /^(Open|dashboard\.|Auto-deposit|switch\.?|Green|Grey|grey\.|grey,|Receive\.|coin,|network[.,:]?|USDC,?|Polygon[,.]?|Copy\.|Send[,.]?|paste|first|last|fee,|arrive,|confirm\.|transaction|hash\.|Polygonscan,|History,|Earn,|Deposit[,.]|From|Neural|Wallet\.?|\$100\.|\$5|borrower,|repayment|terms,|Withdraw\.|Request|withdrawal\.|minutes,|48|hours|amount,)$/;
const capln = $('#capln'); let capIdx = -2;
function captions(t) {
  if (t > tEnd - .05) { put($('#cap'), { o: 0 }); return; }
  let k = -1; for (let i = 0; i < CH.length; i++) if (t >= CH[i].t0 - .08) k = i; else break;
  if (k < 0 || t > CH[k].t1 + .5) { put($('#cap'), { o: 0 }); return; }
  put($('#cap'), { o: 1 });
  if (k !== capIdx) { const st = (t > in1 && t < out1) || (t > in2 && t < out2); capln.innerHTML = CH[k].ws.map(w => `<span class="w${st && KEY.test(w.w) ? ' k' : ''}">${w.w}</span>`).join(' '); capIdx = k;
    capln.style.width = ''; let l = 1e9, r = 0; for (const e of capln.children) { l = Math.min(l, e.offsetLeft); r = Math.max(r, e.offsetLeft + e.offsetWidth); } capln.style.width = Math.ceil(r - l + 4) + 'px'; }     // the box hugs two balanced lines
  const ws = capln.children, c = CH[k];
  for (let i = 0; i < ws.length; i++) { const on = t >= c.ws[i].t0 - .03 && (i === ws.length - 1 ? t <= c.t1 + .3 : t < c.ws[i + 1].t0 - .03); ws[i].classList.toggle('on', on); }
}

// ------------------------------------------------------------------ draw frame t
let part = 0;
window.R = async function (t) {
  $('#prog').style.width = (cl(t / TOTAL) * 1080).toFixed(1) + 'px';
  put($('#gl1'), { x: 60 * Math.sin(t * .22), y: 70 * Math.cos(t * .17) }); put($('#gl2'), { x: 70 * Math.cos(t * .19), y: 80 * Math.sin(t * .23) }); put($('#gl3'), { x: 60 * Math.sin(t * .15 + 1) });
  DUST.forEach(d => { d.e.style.transform = `translate(${(d.x + 14 * Math.sin(t * .5 + d.p)).toFixed(1)}px,${(((d.y - d.v * t) % 1960 + 1960) % 1960 - 20).toFixed(1)}px)`; d.e.style.opacity = (d.a * (.6 + .4 * Math.sin(t * 1.3 + d.p))).toFixed(3); });
  put($('#hud'), { o: t > tEnd - .1 ? 1 - eo((t - tEnd + .1) / .4) : 1 }); botF($('#hlogo').firstElementChild, blink(t + 1));
  const np = t < T('part1', -.16) ? 0 : t < T('part2', -.16) ? 1 : t < out2 ? 2 : 3;
  if (np !== part || !$('#hchip').innerHTML) { part = np; $('#hchip').innerHTML = [ic('smartphone') + 'Step By Step', ic('arrow-down') + 'Deposit', ic('arrow-up') + 'Withdraw', ic('check') + 'You Did It'][np]; }
  for (const s of scenes) { const o = win(t, s.a, s.b, s.a <= 0 ? 0 : .32, .32); s.root.style.opacity = o.toFixed(3); s.root.style.display = o > 0 ? 'block' : 'none'; if (o > 0) s.update(s, t); }
  // the phone
  const p1 = win(t, in1 - .1, out1 + .1, .5, .4), p2 = win(t, in2 - .1, out2 + .1, .5, .4), po = Math.max(p1, p2), a = p1 >= p2 ? in1 : in2, b = p1 >= p2 ? out1 : out2;
  const inq = eo((t - a + .1) / .75), outq = eo((b + .1 - t) / .5), g = Math.min(inq, outq), ph = $('#phone');
  ph.style.display = po > 0 ? 'block' : 'none'; $('#ann').style.display = po > 0 ? 'block' : 'none'; put($('#step'), { o: po });
  if (po > 0) {
    ph.style.opacity = po.toFixed(3); ph.style.transform = g < 1 ? `perspective(2400px) translateY(${((1 - g) * 190).toFixed(1)}px) rotateY(${((1 - g) * -24).toFixed(2)}deg) scale(${(.93 + .07 * g).toFixed(4)})` : 'none';
    phoneAt(t);
    let st = STEPS[0]; STEPS.forEach(s => { if (t >= s.t) st = s; });
    const sp = pop(t, st.t, .4), n = st.part === 1 ? 9 : 5; $('#stepn').textContent = st.n; $('#stepn').style.transform = `scale(${sp.s.toFixed(3)})`;
    $('#stepk').textContent = `${st.part === 1 ? 'Deposit' : 'Withdraw'} · Step ${st.n} of ${n}`; $('#stept').textContent = st.title; $('#stept').style.opacity = sp.o.toFixed(3); $('#stept').style.transform = `translateX(${((1 - sp.o) * 30).toFixed(1)}px)`;
    [...dots.children].forEach((d, i) => { d.style.display = i < n ? '' : 'none'; d.className = i + 1 < st.n ? 'on' : i + 1 === st.n ? 'now' : ''; });
    for (const q of notes) { const p = popw(t, q.a, q.b), on = p.o > .002; q.d.style.display = on ? 'block' : 'none'; if (on) { put(q.d, q.raw ? { o: 1 } : { o: p.o, s: .86 + .14 * p.s, y: 0 }); if (q.upd) q.upd(t); } }
  }
  sideBot(t, po > 0 ? Math.min(eo((t - a - .25) / .5), eo((b - t) / .3)) : 0);
  for (const e of EM) { const q = t - e.t0; if (q < 0 || q > 1.9) { e.d.style.visibility = 'hidden'; continue; } const p = pop(t, e.t0, .4), out = 1 - cl((q - 1.4) / .5); e.d.style.left = '908px'; e.d.style.top = '940px'; put(e.d, { o: p.o * out * po, s: p.s, y: -70 * eo(q / 1.9) + hop(t, e.t0 + .1, 30, 2), r: Math.sin(q * 6) * 7 }); }
  captions(t);
};
window.READY = document.fonts.ready.then(async () => { await Promise.all(['800 40px Sora', '700 40px Manrope', '600 40px Mono'].map(f => document.fonts.load(f))); await new Promise(r => setTimeout(r, 200)); measure(); buildMarks(); return true; });
})();
