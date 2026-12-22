/* Parity promo 1 (Spot The Difference): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame.
   One grammar all through: two cinemas, A above and B below (cinema.mp4), whose marquee boards carry the question and the price. Then both endings
   (record.mp4, norecord.mp4), the wall of questions (canvas), Find, Check, Act fast, the film reel of the page's own videos, the golden ticket, the end card. */
(() => {
const VAR = window.VAR, WIDE = document.body.className === 'wide';
const TL = window.TLS[VAR]; if (!TL) throw new Error('no timeline'); window.TL = TL;
const C = new Proxy(TL.cue, { get: (o, k) => { if (!(k in o)) throw new Error('missing cue ' + String(k)); return o[k]; } });
const $ = id => { const e = document.getElementById(id); if (!e) throw new Error('missing #' + id); return e; };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), out3 = p => 1 - Math.pow(1 - p, 3), io = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const back = p => 1 + 2.5 * Math.pow(p - 1, 3) + 1.5 * Math.pow(p - 1, 2), prog = (t, a, d) => cl((t - a) / d), lerp = (a, b, p) => a + (b - a) * p;
const P_ = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z', 'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z', 'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}" style="display:block">` + P_.map((d, i) => `<path d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 56); mark('hmk2', 112); mark('aimk', 180); mark('emk', 220);
if (VAR !== 'mtg') $('addr').style.display = 'none';
let sd = 4242; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
const COV = ['what-is-a-prediction-market-parity-arbitrage', 'parity-arbitrage-2fa-setup-tutorial', 'how-to-deposit-on-parity-arbitrage-from-binance', 'parity-arbitrage-proof-of-payment', 'how-to-start-parity-arbitrage-first-week', 'is-parity-arbitrage-crypto-trading'];
$('reel').innerHTML = COV.map(n => `<div class="f"><img src="../../../../parity/img/${n}-cover-960.webp" alt=""></div>`).join('');
const PPL = ['🚶🏽‍♀️', '🏃🏾‍♂️', '🚶🏻‍♂️', '🏃🏼‍♀️', '🚶🏿‍♀️', '🚶🏽‍♂️'];
$('ppl').innerHTML = PPL.map((e, i) => `<span class="ab em ppl" id="pp${i}">${e}</span>`).join('');

/* ---------- what appears when ---------- */
const S = [], X = {};
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: $(id), a, b, type, din: o.din || .34, dout: o.dout || .22 });
const E1 = C.P2 - .12, E2 = C.P3 - .1, E3 = C.TC - .18, E4 = C.NOW4 - .15, E5 = C.P5 - .14, E6 = C.P6 - .14, E7 = C.PRE - .16, E8 = C.P7 - .14, E9 = C.IMIN - .12, EE = C.CTA - .16;
on('title', -1, C.SAME - .2, 'fade');
on('sA', -1, E3, 'fade'); on('sB', -1, E3, 'fade');
on('cd', -1, C.FOUND - .1, 'pop');
on('rA', C.PRICE - .05, C.SAME - .1, 'slam'); on('rB', C.PRICE + .12, C.SAME - .1, 'slam');
on('same', C.SAME - .05, C.TWOP - .1, 'slam'); on('twop', C.TWOP, E1, 'slam');
on('tA', C.PLAT - .42, C.GAPQ - .15, 'left'); on('tB', C.PLAT - .12, C.GAPQ - .15, 'left'); on('tC', E1 + .3, E2, 'left'); on('tD', E1 + .4, E2, 'left');
on('gapbar', C.GAPQ - .05, E1, 'pop'); on('aim', C.PAR1 - .15, E1, 'slam'); on('hunt', C.PAR1 - .05, E1, 'slam');
on('sum', C.C46 - .1, C.TOG + .2, 'fade', { dout: .15 }); on('k1', C.C46 - .06, null, 'pop'); on('plus', C.NO - .05, null, 'pop'); on('k2', C.C52 - .06, null, 'pop'); on('k3', C.C98 - .1, E2, 'slam');
on('one', C.ONESIDE + .3, E3, 'slam');
on('pt', C.TC - .1, C.NOBODY - .1, 'up'); on('pot', C.TC, C.NOBODY - .1, 'up'); on('costs', C.COSTS - .1, C.NOBODY - .1, 'slam');
on('nob', C.NOBODY - .06, E4, 'slam'); on('dice', C.NOBODY + .12, E4, 'pop');
on('thou', C.THOUS - .1, C.GAPS - .1, 'slam'); on('dn', C.NOW4 + .3, C.GAPS, 'fade'); on('blink', C.CLOSE - .05, E5, 'slam');
on('aimk', C.PAR5 - .15, E6, 'pop'); on('aih', C.PAR5 - .05, E6, 'slam'); on('f1', C.FIND - .1, E6, 'left'); on('f2', C.CHECK - .1, E6, 'right'); on('f3', C.ACT - .1, E6, 'slam');
on('newt', C.P6 - .08, C.STEP - .4, 'slam'); on('reel', C.P6 + .1, E7, 'right'); on('evs', C.STEP - .32, E7, 'slam');
on('ticket', C.PRE - .1, E8, 'pop', { din: .45 }); on('seat', C.PRE, E8, 'slam'); on('q1', C.PRE + .1, null, 'slam'); on('q2', C.PERS - .15, null, 'up'); on('q3', C.TODAY - .05, null, 'pop'); on('ppl', C.PRE + .2, E8, 'fade');
on('owl', C.P7 + .1, E9, 'pop'); on('q4', C.PRE + .25, C.TODAY - .1, 'pop'); on('gua', C.P7 - .08, EE, 'up'); on('lrn', C.LEARN - .08, E9, 'slam'); on('dec', C.DECIDE - .08, E9, 'slam');
const END = { mtg: ['mtgtribe.com/parity', 'Pre-launch,<br>by personal invitation', 'Then tap <span class="g">JOIN</span>'], neutral: ['Ask For Your Invitation', 'From the person<br>who shared this video', ''], site: ['JOIN PARITY NOW', 'Any gold Join button<br>on this page', ''] }[VAR]; $('emin').innerHTML = END[2];
$('ectat').textContent = END[0]; $('ewho').innerHTML = END[1];
on('end', EE, null, 'fade', { din: .3 }); on('emk', EE, null, 'pop', { din: .5 }); on('eword', EE + .1, null, 'up'); on('eask', EE + .3, null, 'slam');
on('ecta', C.BTN, null, 'slam'); on('fu', C.BTN + .3, null, 'fg0', { din: .45 }); on('fr', C.BTN + .4, null, 'fg3', { din: .45 });
on('ewho', C.BTN + .6, null, 'up'); on('emin', VAR === 'mtg' ? C.JOIN - .1 : C.CLAIM, null, 'slam'); on('erisk', C.CTA + .8, null, 'fade');
function apply(t) {
  for (const s of S) {
    const { el, a, b, type, din, dout } = s;
    if (t < a - 1e-4 || (b != null && t >= b + dout)) { el.style.opacity = '0'; el.style.visibility = 'hidden'; continue; }
    el.style.visibility = 'visible';
    const p = a < 0 ? 1 : prog(t, a, din), q = b == null ? 0 : prog(t, b, dout); let op = out3(cl(p * 1.6)), sc = 1, x = 0, y = 0;
    if (type === 'pop') sc = .55 + .45 * back(p); else if (type === 'up') y = 60 * (1 - out3(p)); else if (type === 'left') x = -160 * (1 - out3(p)); else if (type === 'right') x = 160 * (1 - out3(p));
    else if (type === 'slam') sc = 1 + .5 * (1 - out3(p));
    else if (type.startsWith('fg')) { const k = +type[2], dir = [[0, -1], [0, 1], [-1, 0], [1, 0]][k], tap = 12 * Math.max(0, Math.sin((t - a) * 6.2)), d = 240 * (1 - out3(p)) - tap; x = -dir[0] * d; y = -dir[1] * d; if (k === 0) { y = -d; } if (k === 3) { x = d; } }
    if (q > 0) { op *= 1 - q; sc *= 1 - .06 * q; }
    el.style.opacity = op.toFixed(3); el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${sc.toFixed(4)}) ${X[el.id] || ''}`;
  }
}

/* ---------- moving pictures ---------- */
const setSrc = (id, s) => { const e = $(id); if (e.getAttribute('src') !== s) e.src = s; };
const N = { cinema: 157, record: 124, norecord: 124 };
const fr = (n, ct) => { const k = N[n] - 1; let f = Math.floor(Math.max(0, ct) * 24); f %= 2 * k; if (f > k) f = 2 * k - f; return `fr/${n}/${String(f + 1).padStart(4, '0')}.jpg`; };

/* ---------- the wall of questions ---------- */
const wc = $('wall'), wx = wc.getContext('2d'), WW = WIDE ? 1296 : 1080; wc.width = WW;
const ICON = ['🎬', '⚽', '🌧️', '🏀', '🏆', '🚀', '🎤', '❄️', '🎾', '📱', '🥇', '🏏', '🎮', '🌡️', '🏎️', '🎵', '⛳', '🏉', '🛰️', '🎂'];
const CW = 236, CH = 196, COLS = 21, ROWS = 27, MID = [10, 13];
const TILE = []; for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) { const y = 20 + Math.floor(rnd() * 60); TILE.push({ r, c, e: (r === MID[1] && c === MID[0]) ? '🎬' : ICON[Math.floor(rnd() * ICON.length)], p: y, on: rnd() * 1.0, gap: rnd() < .24, ph: rnd() * 2.6 }); }
const rr = (x, y, w, h, r) => { wx.beginPath(); wx.roundRect(x, y, w, h, r); };
function drawWall(t) {
  const a = Math.min(prog(t, C.NOW4 - .1, .25), 1 - prog(t, C.P6 - .16, .25)); wc.style.visibility = a > 0 ? 'visible' : 'hidden'; if (a <= 0) return;
  wx.clearRect(0, 0, WW, 1920); wx.globalAlpha = a;
  const night = io(prog(t, C.NIGHT - .25, .6)), z = lerp(3.4, .62, out3(prog(t, C.NOW4 - .1, 2.1))) * (1 - .06 * prog(t, C.THOUS, 5));
  const dimAI = io(prog(t, C.P5 - .1, .5));
  const cx = WW / 2, cy = 960 + 30 * Math.sin(t * .5);
  // the sky behind the wall: day, then night
  const g = wx.createLinearGradient(0, 0, 0, 1920); const mix = (d, n) => `rgb(${d.map((v, i) => Math.round(lerp(v, n[i], night))).join(',')})`;
  g.addColorStop(0, mix([64, 140, 178], [5, 14, 36])); g.addColorStop(.55, mix([28, 78, 112], [6, 16, 34])); g.addColorStop(1, mix([14, 44, 70], [4, 11, 23])); wx.fillStyle = g; wx.fillRect(0, 0, WW, 1920);
  wx.textAlign = 'center'; wx.textBaseline = 'middle';
  for (const q of TILE) {
    const x = cx + (q.c - MID[0] - .5) * CW * z, y = cy + (q.r - MID[1] - .5) * CH * z, w = (CW - 16) * z, h = (CH - 16) * z;
    if (x > WW || y > 1920 || x + w < 0 || y + h < 0) continue;
    // a gap lights up, then snaps shut
    let lit = 0, snap = 0; if (q.gap && t > C.GAPS - .25) { const k = ((t - C.GAPS + .25 + q.ph) % 2.0); if (k < .34) lit = 1; else if (k < .52) { snap = 1 - (k - .34) / .18; } }
    wx.fillStyle = lit ? '#ffd56b' : `rgb(${Math.round(lerp(14, 9, night))},${Math.round(lerp(44, 26, night))},${Math.round(lerp(74, 52, night))})`; rr(x, y, w, h, 18 * z); wx.fill();
    wx.lineWidth = Math.max(1.5, 4 * z); wx.strokeStyle = lit ? '#fff3c9' : snap ? `rgba(255,138,138,${snap.toFixed(2)})` : 'rgba(127,211,224,.42)'; wx.stroke();
    wx.font = `${Math.round(82 * z)}px "Noto Color Emoji"`; wx.fillStyle = '#fff'; wx.fillText(q.e, x + w * .5, y + h * .36);
    wx.font = `400 ${Math.round(54 * z)}px Anton`; wx.fillStyle = lit ? '#1d1400' : '#ffd56b'; wx.fillText(lit ? 'GAP!' : snap ? 'CLOSED' : `YES ${q.p + Math.round(1.4 * Math.sin(t * 2 + q.ph * 9))}¢`, x + w * .5, y + h * .79);
  }
  // readable words on top: shade, and the searchlights of premiere night when Parity's AI looks
  const s1 = wx.createLinearGradient(0, 0, 0, 1920); s1.addColorStop(0, 'rgba(4,11,23,.86)'); s1.addColorStop(.3, 'rgba(4,11,23,.5)'); s1.addColorStop(.42, 'rgba(4,11,23,.06)'); s1.addColorStop(1, 'rgba(4,11,23,.35)'); wx.fillStyle = s1; wx.fillRect(0, 0, WW, 1920);
  if (dimAI > 0) { wx.fillStyle = `rgba(4,11,23,${(.62 * dimAI).toFixed(3)})`; wx.fillRect(0, 0, WW, 1920); wx.globalCompositeOperation = 'lighter';
    for (const s of [-1, 1]) { const an = s * (.42 - .22 * Math.sin((t - C.P5) * 1.5 + s)); wx.save(); wx.translate(cx + s * 380, 1940); wx.rotate(-an); const b = wx.createLinearGradient(0, 0, 0, -2000); b.addColorStop(0, `rgba(255,226,150,${(.5 * dimAI).toFixed(3)})`); b.addColorStop(1, 'rgba(127,211,224,0)'); wx.fillStyle = b; wx.beginPath(); wx.moveTo(-14, 0); wx.lineTo(-190, -2000); wx.lineTo(190, -2000); wx.lineTo(14, 0); wx.fill(); wx.restore(); } wx.globalCompositeOperation = 'source-over'; }
  wx.globalAlpha = 1;
}

/* ---------- Papi: every reaction is the act its words name ---------- */
const PL = TL.papi.map(d => ({ name: d.name, at: d.at - .06, out: d.name === 'twocents' ? C.NOBODY - .16 : d.say1 + .12, segs: d.segs, card: true }));
const cutp = (name, at, out, g, o = {}) => PL.push({ name, at, out, g, skip: o.skip || 0, loop: o.loop, rate: o.rate || 1 });
cutp('find', -1, C.FOUND - .12, { x: 660, y: 1092, s: 396 }, { loop: [0, .55], rate: .5 });                    // he plays too, with his magnifying glass
cutp('catch', C.GAPS - .25, C.P5 - .1, { x: 160, y: 690, s: 800 }, { skip: 1.05 });                          // jumps, claps, opens his hands: nothing
cutp('popcorn', C.PERFECT - .1, C.PRE - .14, { x: 290, y: 930, s: 540 }, { skip: .1 });
cutp('leftpoint', C.BTN, 1e9, { x: -182, y: 1082, s: 560 }, { skip: .4, loop: [3.7, 5.0] });
const LAST = d => 123;
function drawPapi(t) {
  const pc = $('pcard'), pi = $('pcimg'), cu = $('pcut'), ps = $('psimg'), sh = $('pshadow'); let card = null, cut = null;
  for (const d of PL) if (t >= d.at && t < d.out + .2) { if (d.card) card = d; else cut = d; }
  const f = (d, ct) => `papi-frames/${d.name}/${String(Math.max(0, Math.min(LAST(d), Math.floor(ct * 24 + 1e-6)))).padStart(4, '0')}.webp`;
  if (!card) pc.style.opacity = '0'; else {
    let k = 0; for (let i = 0; i < card.segs.length; i++) if (t >= card.segs[i][0] - 1e-6) k = i;
    setSrc('pcimg', f(card, card.segs[k][1] + Math.max(0, t - card.segs[k][0])));
    const p = prog(t, card.at, .3), q = prog(t, card.out, .2), big = card.name !== 'found';
    pc.style.width = pc.style.height = (big ? 760 : 430) + 'px'; pc.style.left = (big ? 160 : 100) + 'px'; pc.style.top = (big ? (card.name === 'twocents' ? 660 : 560) : 1032) + 'px';
    pc.style.opacity = (cl(p * 3) * (1 - q)).toFixed(3); pc.style.transform = `translateY(${(200 * (1 - out3(p))).toFixed(1)}px) scale(${((.6 + .4 * back(p)) * (1 - .15 * q)).toFixed(4)}) rotate(${(1.2 * Math.sin(t * 1.6)).toFixed(2)}deg)`;
    pi.style.transform = `scale(${1 + .06 * (k % 2)})`;
  }
  if (!cut) { cu.style.opacity = '0'; sh.style.opacity = '0'; } else {
    const g = cut.g; let ct = Math.max(0, t - Math.max(cut.at, 0)) * cut.rate + cut.skip;
    if (cut.loop) { const [lo, hi] = cut.loop; if (ct > hi) { const per = 2 * (hi - lo), r = (ct - hi) % per; ct = r < per / 2 ? hi - r : lo + (r - per / 2); } }
    setSrc('psimg', f(cut, ct)); const p = cut.at < 0 ? 1 : prog(t, cut.at, .34), q = prog(t, cut.out, .2);
    Object.assign(cu.style, { left: g.x + 'px', top: g.y + 'px', width: g.s + 'px', height: g.s + 'px', opacity: (cl(p * 3) * (1 - q)).toFixed(3), transform: `translateY(${(140 * (1 - out3(p))).toFixed(1)}px) scale(${((.6 + .4 * back(p)) * (1 - .2 * q)).toFixed(4)})` });
    Object.assign(sh.style, { left: (g.x + g.s * .3) + 'px', width: (g.s * .4) + 'px', top: (g.y + g.s * .955) + 'px', opacity: (cl(p * 2) * (1 - q)).toFixed(3) });
  }
}

const cap = document.querySelector('#cap .ln'); let capKey = '';
function R(t) {
  setSrc('bg', `fr/bg/${String(1 + Math.floor(t * 15) % 191).padStart(4, '0')}.jpg`);
  $('prog').firstChild.style.transform = `scaleX(${cl(t / TL.T).toFixed(4)})`;
  // the cinemas: one living street, then two endings
  const cs = fr('cinema', t); if (t < E3 + .3) { setSrc('iA', cs); setSrc('iB', cs); }
  const rA = prog(t, C.REC - .08, .12), rB = prog(t, C.NOREC - .08, .12);
  if (rA > 0 && t < E3 + .3) { setSrc('iA2', fr('record', t - C.REC + .5)); setSrc('iB2', fr('norecord', t - C.NOREC + .2)); }
  else { setSrc('iA2', fr('record', .5)); setSrc('iB2', fr('norecord', .2)); }
  $('iA2').style.opacity = rA; $('iB2').style.opacity = rB;
  const flip = (id, p) => { const e = $(id); e.style.transform = `perspective(900px) rotateX(${p.toFixed(1)}deg)`; e.style.visibility = Math.abs(p) >= 90 ? 'hidden' : 'visible'; };
  const f2 = prog(t, C.NO - .3, .36), fa = prog(t, C.REC - .1, .3), fb = prog(t, C.NOREC - .1, .3);
  flip('bA', 180 * io(fa)); flip('bA2', -180 + 180 * io(fa)); flip('bB', 180 * io(f2)); flip('bN', f2 < 1 ? -180 + 180 * io(f2) : 180 * io(fb)); flip('bB2', -180 + 180 * io(fb));
  // whose turn it is: the other screen rests
  const t2 = t > E1 ? (t < C.NO - .3 ? [0, .66] : t < C.TOG - .1 ? [.55, 0] : t < C.REC - .1 ? [.25, .25] : t < C.NOREC - .1 ? [0, .7] : t < C.ONESIDE ? [.5, 0] : [.3, .3]) : t > C.GAPQ ? [.5, .5] : [0, 0];
  dimA += (t2[0] - dimA) * 1; dimB += (t2[1] - dimB) * 1; $('dA').style.opacity = dimA; $('dB').style.opacity = dimB;
  const mv = io(prog(t, E1, .4)) * (1 - io(prog(t, E2, .35)));
  X.sA = `translateY(${(-160 * mv).toFixed(1)}px) scale(${(1 - .1 * mv).toFixed(4)})`; X.sB = `translateY(${(-236 * mv).toFixed(1)}px) scale(${(1 - .1 * mv).toFixed(4)})`;
  // countdown: 3, 2, 1 on the words
  $('cdn').textContent = t >= C.ONE - .04 ? '1' : t >= C.TWO - .04 ? '2' : '3';
  const hit = Math.max(...['THREE', 'TWO', 'ONE'].map(k => t >= C[k] - .04 ? 1 - prog(t, C[k] - .04, .3) : 0)); X.cd = `scale(${(1 + .3 * hit).toFixed(3)})`;
  $('cdc').setAttribute('stroke-dashoffset', (591 * prog(t, C.THREE, C.ONE + .4 - C.THREE)).toFixed(1));
  X.rA = `scale(${(1 + .05 * Math.sin(t * 9)).toFixed(3)})`; X.rB = X.rA;
  X.aim = `rotate(${(40 * (1 - out3(prog(t, C.PAR1 - .15, .7)))).toFixed(1)}deg)`;
  X.gapbar = t > C.GAP1 ? `scale(${(1 + .05 * Math.sin(Math.PI * prog(t, C.GAP1 - .03, .35))).toFixed(3)})` : '';
  { const j = io(prog(t, C.TOG - .05, .3)); X.k1 = `translateX(${(285 * j).toFixed(1)}px)`; X.k2 = `translateX(${(-285 * j).toFixed(1)}px)`; }
  X.one = t > C.DOLLAR ? `scale(${(1 + .1 * Math.sin(Math.PI * prog(t, C.DOLLAR - .03, .35))).toFixed(3)})` : '';
  $('slash').setAttribute('stroke-dashoffset', (92 * (1 - out3(prog(t, C.GUESS - .1, .3)))).toFixed(1)); X.dice = `rotate(${(8 * Math.sin(t * 5)).toFixed(1)}deg)`;
  { const a = prog(t, C.DAY - .4, 1.0), b = prog(t, C.NIGHT - .25, .5); $('sun').style.transform = `translate(${lerp(-120, 20, out3(a)).toFixed(0)}px,${(500 + 620 * io(b)).toFixed(0)}px) rotate(${(t * 40).toFixed(0)}deg)`; $('sun').style.opacity = 1 - b;
    $('moon').style.transform = `translate(800px,${lerp(1100, 500, back(b)).toFixed(0)}px) rotate(${(8 * Math.sin(t * 2)).toFixed(1)}deg)`; $('moon').style.opacity = cl(b * 2); }
  drawWall(t);
  X.reel = `translateX(${(-330 * (t - C.P6) ).toFixed(1)}px)`;
  $('owl1').style.transform = `translateY(${(-14 * Math.abs(Math.sin(t * 3.2))).toFixed(1)}px) rotate(${(4 * Math.sin(t * 2.4)).toFixed(1)}deg)`; { const o = back(prog(t, C.LEARN - .25, .4)); $('owl2').style.opacity = cl(prog(t, C.LEARN - .25, .15)); $('owl2').style.transform = `scale(${(.3 + .7 * o).toFixed(3)}) rotate(${(5 * Math.sin(t * 3.2 + 1)).toFixed(1)}deg)`; }
  X.ticket = `rotate(${(1.6 * Math.sin((t - C.PRE) * 1.7)).toFixed(2)}deg)`;
  PPL.forEach((_, i) => { const a = C.PRE + .2 + i * .22, tx = 40 + i * 168, p = prog(t, a, 1.1), e = $('pp' + i); const go = out3(p), hop = p < 1 ? 16 * Math.abs(Math.sin((t - a) * 13)) : 34 * Math.abs(Math.sin((t - a - 1.1) * 5 + i)) * (((t * .8 + i * .37) % 1.6) < .9 ? 1 : .2);
    e.style.transform = `translate(${lerp(1150 + i * 40, tx, go).toFixed(1)}px,${(-hop).toFixed(1)}px) rotate(${(p < 1 ? -5 : 4 * Math.sin(t * 5 + i)).toFixed(1)}deg)`; });
  { const sh = document.querySelector('#ecta .sheen'), s = t >= C.BTN + .6 ? ((t - C.BTN - .6) % 2.2) / 1.1 : 2; sh.style.opacity = s < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1200 * cl(s)).toFixed(0)}px) skewX(-18deg)`; }
  X.ecta = t >= C.BTN + .5 ? `scale(${(1 + .04 * Math.max(0, Math.sin((t - C.BTN - .5) * 3.6))).toFixed(3)})` : '';
  X.eask = t >= C.CLAIM ? `scale(${(1 + .08 * Math.sin(Math.PI * prog(t, C.CLAIM - .03, .4))).toFixed(3)})` : '';
  const punch = (a, w, d) => t >= a ? w * (1 - prog(t, a, d)) : 0;
  $('flash').style.opacity = Math.max(punch(C.PRICE, .16, .25), punch(C.REC - .08, .28, .3), punch(C.PRE - .1, .2, .3), punch(EE, .22, .3)).toFixed(3);
  apply(t); drawPapi(t);
  $('rA').parentElement; const c = t >= EE ? null : TL.caps.find(x => t >= x.t0 && t < x.t1), ce = $('cap');
  if (!c || t < .02) ce.style.opacity = '0'; else { const key = c.t0.toFixed(3);
    if (key !== capKey) { cap.innerHTML = c.w.map(w => `<span class="w${w.k ? ' k' : ''}">${w.w}</span>`).join(''); cap.className = 'ln' + (c.who === 'P' ? ' p' : ''); capKey = key; }
    ce.style.opacity = out3(prog(t, c.t0, .12)).toFixed(3);
    cap.querySelectorAll('.w').forEach((s, i) => { const o = t >= c.w[i].a, pp = prog(t, c.w[i].a, .14); s.style.opacity = o ? '1' : '.42'; s.style.transform = o ? `scale(${(1 + .1 * Math.sin(Math.PI * pp)).toFixed(3)})` : ''; }); }
}
let dimA = 0, dimB = 0;
window.R = R;
window.QA = () => { const bad = [], L = WIDE ? 128 : 20, RR = WIDE ? 1168 : 1060; document.querySelectorAll('#stage *').forEach(e => {
  if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || e.closest('#ppl')) return; let p = e; while (p && p.id !== 'stage') { const s = getComputedStyle(p); if (+s.opacity < .05 || s.visibility === 'hidden') return; p = p.parentElement; }
  const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); if (r.width && (r.left < L || r.right > RR || r.top < 30 || r.bottom > 1720)) bad.push([e.id || e.className || e.tagName, Math.round(r.left), Math.round(r.right), Math.round(r.top), Math.round(r.bottom), e.textContent.trim().slice(0, 30)]); }); return bad; };
Promise.all([document.fonts.load('400 40px Anton'), document.fonts.load('800 40px Manrope'), document.fonts.load('40px "Noto Color Emoji"')]).then(() => { R(0); window.READY = true; });
})();
