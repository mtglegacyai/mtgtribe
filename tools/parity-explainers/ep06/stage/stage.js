/* Parity explainer 6 (Your First Week With Parity): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves
   the frame. The engine (registry, Papi, background, captions, end card) is episodes 2 to 5's, with the talking card for Papi's two questions.
   New here: the seven stops of the first week, the invitation with its seal, the door with a second lock (the code typed digit by digit), the
   Funds tab and the two digital dollars, Parity's Funds form filled in (exact labels), the parcel tracker turning into Posted, Trades, Results,
   the 7 PM clock, the Monday strip, the loop, the hourglass, the 90 cells, the metro line of the recap. Every Papi reaction sits on the words it
   answers; his LEFT hand points at the gold button from the moment it appears. */
(() => {
const VAR = window.VAR || 'mtg';
const TL = window.TLS[VAR]; if (!TL) throw new Error('no timeline');
const C = new Proxy(TL.cue, { get: (o, k) => { if (!(k in o)) throw new Error('missing cue ' + String(k)); return o[k]; } });
const HAS = k => k in TL.cue;
window.TL = TL;
const $ = id => { const e = document.getElementById(id); if (!e) throw new Error('missing #' + id); return e; };
const Q = sel => { const e = document.querySelector(sel); if (!e) throw new Error('missing ' + sel); return e; };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const out3 = p => 1 - Math.pow(1 - p, 3), io = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const back = p => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
const prog = (t, a, d) => cl((t - a) / d);
const lerp = (a, b, p) => a + (b - a) * p;
const P_ = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
  'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
  'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}">` + P_.map((d, i) => `<path d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 58); mark('emk', 200);
if (VAR !== 'mtg') $('addr').style.display = 'none';      // the address pill is MTG's cut only
let sd = 77; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;


/* ---------- drawn in code ---------- */
const STOPS = ['Invitation', '2FA', 'Funds', 'Proof', 'Posted', 'Trades', 'Results'];
STOPS.forEach((n, i) => { const x = 40 + i * 820 / 6;
  $('atrk').insertAdjacentHTML('beforeend', `<div class="dt" id="ad${i}" style="left:${x}px"></div><div class="tx" style="left:${x}px">${n}</div>`); });
const METRO = ['Your invitation', 'A second lock', 'Add funds', 'Your proof', 'Posted', 'Trades', 'Results'];
METRO.forEach((n, i) => $('metro').insertAdjacentHTML('beforeend', `<div class="stn" id="ms${i}" style="top:${i * 128}px"><i></i>${n}</div>`));
for (let i = 0; i < 90; i++) $('grid').insertAdjacentHTML('beforeend', '<i></i>');
const CELLS = [...document.querySelectorAll('#grid i')];
$('seal').innerHTML = `<svg viewBox="0 0 100 100" width="64" height="64"><path d="M50 18 L58 40 L82 40 L62 54 L70 78 L50 63 L30 78 L38 54 L18 40 L42 40Z" fill="#ffd56b" opacity=".9"/></svg>`;
for (let i = 0; i < 12; i++) $('clk').insertAdjacentHTML('afterbegin', `<i class="tk" style="transform:rotate(${i * 30}deg)"></i>`);

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? (id.startsWith('#') || id.includes(' ') || id.startsWith('.') ? Q(id) : $(id)) : id, a, b, type, din: o.din || .42, dout: o.dout || .3 });
const X = {};
const GO = .42;
const SITE = VAR === 'site';
// A: the hook (frame 0 is the preview: YOUR FIRST WEEK with the seven stops, Papi peeking)
const A_OUT = C.P1 - GO;
on('a0', -1, A_OUT, 'fade'); on('a1', -1, A_OUT, 'slam'); on('a2', -1, A_OUT, 'slam'); on('atrk', -1, A_OUT, 'up'); on('a3', C.STEPBY - .2, A_OUT, 'up');
// B: step 1, the invitation
const B_OUT = C.P2 - GO;
on('b0', C.P1 - .1, B_OUT, 'up'); on('inv', C.P1 + .3, B_OUT, 'pop'); on('b1', C.ONLY - .2, B_OUT, 'slam');
on('b2', C.TAPLINK - .2, B_OUT, 'up'); on('b5', C.FREE - .1, B_OUT, 'slam'); on('b3', C.JFEE - .2, B_OUT, 'left'); on('b4', C.MFEE - .2, B_OUT, 'left');
// C: step 2, a second lock
const C_OUT = C.P3 - GO;
on('c0', C.P2 - .1, C_OUT, 'up'); on('door', C.P2 + .05, C_OUT, 'up'); on('lk1', C.P2 + .3, C_OUT, 'pop'); on('lk2', C.LOCK - .15, C_OUT, 'pop');
on('c1', C.GOOGLE - .2, C_OUT, 'up'); on('c2', C.NEEDS - .2, C_OUT, 'up');
// D: step 3, add funds
const D_OUT = C.P4 - GO;
on('d0', C.P3 - .1, D_OUT, 'up'); on('d1', C.P3 + .3, D_OUT, 'up'); on('d2', C.USDT - .2, D_OUT, 'pop'); on('d3', C.USDC - .2, D_OUT, 'pop');
on('d4', C.DIGITAL - .2, D_OUT, 'up'); on('d5', C.ERC - .2, D_OUT, 'left'); on('d6', C.BEP - .2, D_OUT, 'right'); on('d7', C.NODEP - .45, D_OUT, 'up');
on('d8', C.THOUS - .3, D_OUT, 'slam'); on('d9', C.RISE - .25, D_OUT, 'up');
on('d10', C.ADDMORE - .3, D_OUT, 'slam'); on('d11', C.ADD250 - .1, D_OUT, 'up');      // the new minimums (21 Dec 2026): add more from $250
// E: the proof of payment
const E_OUT = C.WHENP - GO;
on('e0', C.P4 - .1, E_OUT, 'slam'); on('form', C.PROOF - .2, E_OUT, 'up'); on('e1', C.KEEP - .2, E_OUT, 'up'); on('e2', C.NEVER - .2, E_OUT, 'up');
// F: Papi's question
const F_OUT = C.P5 - GO;
on('f0', C.WHENP - .1, F_OUT, 'up');
// G: the parcel
const G_OUT = C.P6 - GO;
on('g0', C.P5 - .1, G_OUT, 'up'); on('trk', C.PARCEL - .25, G_OUT, 'up'); on('g2', C.STAGES - .3, G_OUT, 'up');
// H: one day after the other
const H_OUT = C.P7 - GO;
on('h0', C.P6 - .1, H_OUT, 'up'); on('h1', C.POSTED6 - .25, H_OUT, 'pop'); on('h2', C.TRADES6 - .25, H_OUT, 'pop'); on('h3', C.RESULTS6 - .25, H_OUT, 'pop');
on('h4', C.THAT6 - .2, H_OUT, 'up');
// I: the 7 PM cutoff
const I_OUT = C.P8 - GO;
on('i0', C.P7 - .1, I_OUT, 'slam'); on('i3', C.COURIER - .25, I_OUT, 'up'); on('clk', C.CUTOFF - .25, I_OUT, 'pop'); on('i4', C.SEVEN - .1, I_OUT, 'slam');
on('i1', C.BEFORE - .2, I_OUT, 'left'); on('i2', C.AFTER - .2, I_OUT, 'left');
// J: sent on Monday
const J_OUT = C.P9 - GO;
on('j0', C.P8 - .1, J_OUT, 'up'); on('wk', C.MON - .25, J_OUT, 'up');
// K: added back automatically
const K_OUT = C.P10 - GO;
on('k0', C.P9 - .1, K_OUT, 'up'); on('loop', C.ADDED - .3, K_OUT, 'pop'); on('k1', C.NEXT9 - .25, K_OUT, 'up');
// L: taking funds out
const L_OUT = C.P11 - GO;
on('l0', C.P10 - .15, L_OUT, 'slam'); on('l3', C.WD20 - .3, L_OUT, 'slam'); on('hg', C.H48 - .95, L_OUT, 'pop'); on('l1', C.H48 - .2, L_OUT, 'slam'); on('l2', C.FEE1 - .2, L_OUT, 'up');
// M: the 90-day hold
const M_OUT = C.P12 - GO, CALOUT = TL.papi.find(d => d.name === 'calendar').out;
on('m0', C.P11 - .1, M_OUT, 'slam'); on('grid', C.NINETY - .3, M_OUT, 'up'); on('m1', C.EXTRA - .25, M_OUT, 'up');
on('m3', Math.max(C.AFTER90, CALOUT + .1), M_OUT, 'pop'); on('m2', Math.max(C.AFTER90, CALOUT + .1) + .15, M_OUT, 'up');
// N: clear rules
const N_OUT = C.P13 - GO;
on('n1', C.CLEAR - .1, N_OUT, 'slam');
// O: seven stops
const O_OUT = C.P14 - GO;
on('o0', C.P13 - .1, O_OUT, 'up'); on('metro', C.P13 + .1, O_OUT, 'up');
METRO.forEach((_, i) => on('ms' + i, C['R' + (i + 1)] - .3, O_OUT, 'left'));
on('o2', C.NOSURP13 - .25, O_OUT, 'slam');
// P: now you know
const ECTA = C.CTA - .25;
on('q1', C.P14 - .1, ECTA, 'up'); on('qwave', C.GUAR - .3, ECTA, 'fade'); on('q2', C.NOWKNOW - .2, ECTA, 'slam'); on('q3', C.EXACTLY - .2, ECTA, 'slam');
// end card: this cut's own call to action
const END = { mtg: ['Go to', 'mtgtribe.com/parity', 'Every step is there, with videos to help.'],
  neutral: ['', 'Ask For Your Invitation', 'from the person who shared this video'],
  site: ['Every step is right here on this page.', 'Join Parity Now', 'Register and create your account'] }[VAR];
$('elead').textContent = END[0]; $('ectat').textContent = END[1]; $('ewho').textContent = END[2];
if (VAR === 'mtg') $('ecta').style.fontSize = '64px';
on(Q('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(Q('#end .word'), C.CTA + .05, null, 'up');
on(Q('#end .ask'), C.DAYONE - .35, null, 'slam');
if (END[0]) on('elead', SITE ? C.EXPL - .1 : C.ACT - .1, null, 'up');
on('ecta', C.BTN, null, 'slam'); on('ewho', VAR === 'site' ? C.REG - .1 : VAR === 'neutral' ? C.PERSON - .1 : C.EXPL - .1, null, 'up');
on('emin', C.LEARN - .15, null, 'up'); on(Q('#end .risk'), C.LEARN + .6, null, 'fade');
if (SITE) { on('escroll', C.EXPL + .1, C.BTN - .45, 'up'); on('earrow', C.EXPL + .5, C.BTN - .45, 'fade'); }
else ['escroll', 'earrow'].forEach(id => { $(id).style.display = 'none'; });
document.querySelectorAll('#end .fg').forEach((d, i) => on(d, C.BTN + .3 + i * .07, null, 'fg' + (d.classList.contains('up') ? 0 : d.classList.contains('dn') ? 1 : 3), { din: .45 }));

function apply(t) {
  for (const s of S) {
    const { el, a, b, type, din, dout } = s;
    if (t < a - 1e-4 || (b != null && t >= b + dout)) { el.style.opacity = '0'; continue; }
    const p = a < 0 ? 1 : prog(t, a, din), q = b == null ? 0 : prog(t, b, dout);
    let op = out3(p), sc = 1, x = 0, y = 0;
    switch (type) {
      case 'pop': sc = .55 + .45 * back(p); break;
      case 'up': y = 56 * (1 - out3(p)); break;
      case 'left': x = -90 * (1 - out3(p)); break;
      case 'right': x = 90 * (1 - out3(p)); break;
      case 'slam': sc = 1 + .45 * (1 - out3(p)); break;
      case 'fade': break;
      default:
        if (type.startsWith('fg')) {
          const k = +type[2], dir = [[0, -1], [0, 1], [-1, 0], [1, 0]][k], tap = 10 * Math.max(0, Math.sin((t - a) * 6.2 - k * .6));
          const d = 260 * (1 - out3(p)) - tap; x = -dir[0] * d; y = -dir[1] * d; sc = .7 + .3 * back(p);
        }
    }
    if (q > 0) { op *= 1 - q; sc *= 1 - .05 * q; y -= 26 * q; }
    el.style.opacity = op.toFixed(3);
    el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${sc.toFixed(4)}) ${X[el.id] || ''}`;
  }
}

/* ---------- Papi ---------- */
const CARDCLIP = new Set(['execute']);
const SKIP = { execute: .5 };                            // it zooms in: the card starts on the close up
const SIDE = { x: -190, y: 700, s: 740, m: 'side' };
const CUT = { envelope: SIDE, phonecode: SIDE, receipt: SIDE, parcel: SIDE, watch: SIDE, nod: SIDE,
  calendar: { x: 190, y: 620, s: 700, m: 'scene' },        // at his easel, crossing off the days, under the 90 cells
  leftpoint: { x: -182, y: 1082, s: 560, m: 'scene' } };    // MTG: his LEFT hand, close to the gold button: the fingertip sits just under it
const PL = TL.papi.map(d => ({ ...d, card: d.talk || CARDCLIP.has(d.name), n: Math.round(d.len * 24) }));
for (let i = 0; i < PL.length; i++) {                         // never two of him at once: a card closes as soon as his whole body arrives
  const d = PL[i]; if (d.card) continue;
  for (const c of PL) if (c.card && c.at < d.at && c.out > d.at - .3) { c.out = Math.max((c.say1 || c.at + 1) + .08, Math.min(c.out, d.at - .25)); d.at = Math.max(d.at, c.out + .15); }
}
window.PAPI = PL;
const pcard = $('pcard'), pcimg = $('pcimg'), pcut = $('pcut'), psimg = $('psimg'), pshadow = $('pshadow'), peek = $('peek'), peekimg = $('peekimg');
const fpath = (n, f) => `papi-frames/${n}/${String(f).padStart(4, '0')}.webp`;
let curC = '', curS = '';
const LOOPR = { leftpoint: [3.7, 5.0], envelope: [2.5, 3.3] };   // envelope: he keeps reading his invitation (the clip cuts to a close up after 3.4 s)
function clipTime(d, t) {
  if (d.segs) { let k = 0; for (let i = 0; i < d.segs.length; i++) if (t >= d.segs[i][0] - 1e-6) k = i;
    const [om, u] = d.segs[k]; return [u + Math.max(0, t - om), k]; }
  let ct = t - d.at + (d.skip != null ? d.skip : (SKIP[d.name] || 0));
  if (LOOPR[d.name]) { const [lo, hi] = LOOPR[d.name]; if (ct > hi) { const per = 2 * (hi - lo), r = (ct - hi) % per; ct = r < per / 2 ? hi - r : lo + (r - per / 2); } }
  return [ct, 0];
}
const frameOf = (d, ct) => Math.max(0, Math.min(d.n - 1, Math.floor(ct * 24 + 1e-6)));
let sqCard = 0, sqSide = 0;
function drawPapi(t) {
  sqCard = 0; sqSide = 0;
  let card = null, cut = null;
  for (const d of PL) {
    if (t < d.at - .02 || t >= d.out + .32) continue;
    const env = out3(prog(t, d.at - .05, .38)) * (1 - prog(t, d.out, .32));
    if (d.card) { card = d; sqCard = Math.max(sqCard, env); } else { cut = d; if (CUT[d.name].m === 'side') sqSide = Math.max(sqSide, env); }
  }
  if (!card) pcard.style.opacity = '0';
  else {
    const [ct, k] = clipTime(card, t), src = fpath(card.name, frameOf(card, ct));
    if (src !== curC) { pcimg.src = src; curC = src; }
    const pin = prog(t, card.at - .02, .45), pout = prog(t, card.out, .3), bob = 6 * Math.sin((t - card.at) * 2.4);
    pcard.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
    pcard.style.transform = `translateY(${(bob + 260 * (1 - out3(pin)) + 40 * pout).toFixed(1)}px) scale(${((.55 + .45 * back(pin)) * (1 - .25 * pout)).toFixed(4)}) rotate(${(1.2 * Math.sin((t - card.at) * 1.6)).toFixed(2)}deg)`;
    pcimg.style.transform = `scale(${(1 + .07 * (k % 2)).toFixed(3)})`;
  }
  if (!cut) { pcut.style.opacity = '0'; pshadow.style.opacity = '0'; }
  else {
    const g = CUT[cut.name], [ct] = clipTime(cut, t), src = fpath(cut.name, frameOf(cut, ct));
    if (src !== curS) { psimg.src = src; curS = src; }
    psimg.style.transform = g.flip ? 'scaleX(-1)' : '';
    const pin = prog(t, cut.at - .02, .45), pout = cut.out >= TL.T - .01 ? 0 : prog(t, cut.out, .32);
    const from = g.m === 'side' ? -260 : 0, sc = (.6 + .4 * back(pin)) * (1 - .3 * pout);
    pcut.style.left = g.x + 'px'; pcut.style.top = g.y + 'px'; pcut.style.width = pcut.style.height = g.s + 'px';
    pcut.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
    pcut.style.transform = `translate(${(from * (1 - out3(pin))).toFixed(1)}px,${(120 * (1 - out3(pin))).toFixed(1)}px) scale(${sc.toFixed(4)})`;
    pshadow.style.left = (g.x + g.s * .3) + 'px'; pshadow.style.width = (g.s * .4) + 'px'; pshadow.style.top = (g.y + g.s * .955) + 'px';
    pshadow.style.opacity = (cl(pin * 2) * (1 - pout) * .9 * (cut.name === 'calendar' ? .6 : 1)).toFixed(3);
  }
  // frame 0: Papi peeking up at the question (the preview), until his card opens
  const pk = PL[0];
  if (t < pk.at) { if (peekimg.getAttribute('src') !== fpath(pk.name, 0)) peekimg.src = fpath(pk.name, 0);
    peek.style.opacity = (1 - prog(t, pk.at - .35, .3)).toFixed(3); peek.style.transform = `translateY(${(10 * Math.sin(t * 2.2) + 60 * prog(t, pk.at - .35, .3)).toFixed(1)}px)`; }
  else peek.style.opacity = '0';
}

/* ---------- the background network ---------- */
const net = $('net'), nx = net.getContext('2d'), NODES = [];
for (let i = 0; i < 34; i++) NODES.push({ x: rnd() * 1080, y: rnd() * 1920, r: 60 + rnd() * 140, w: .05 + rnd() * .12, ph: rnd() * 6.28, g: rnd() < .18 });
function drawNet(t, dim) {
  nx.clearRect(0, 0, 1080, 1920); if (dim < .01) return;
  const pts = NODES.map(n => ({ x: n.x + n.r * Math.cos(t * n.w + n.ph), y: n.y + n.r * .6 * Math.sin(t * n.w * 1.3 + n.ph), g: n.g }));
  nx.lineWidth = 2;
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const d = Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y);
    if (d < 330) { nx.strokeStyle = `rgba(127,211,224,${((1 - d / 330) * .2 * dim).toFixed(3)})`; nx.beginPath(); nx.moveTo(pts[i].x, pts[i].y); nx.lineTo(pts[j].x, pts[j].y); nx.stroke(); }
  }
  for (const p of pts) { nx.fillStyle = p.g ? `rgba(255,213,107,${(.6 * dim).toFixed(3)})` : `rgba(127,211,224,${(.4 * dim).toFixed(3)})`; nx.beginPath(); nx.arc(p.x, p.y, p.g ? 5 : 3.5, 0, 6.283); nx.fill(); }
}

const cap = Q('#cap .ln'); let capKey = '';

function R(t) {
  drawNet(t, 1 - .3 * prog(t, ECTA, .5));
  $('prog').firstChild.style.transform = `scaleX(${cl(t / TL.T).toFixed(4)})`;
  // A: the week fills up, stop by stop, on "your first week"
  { const f = out3(prog(t, C.WEEK - .15, C.STEPBY + .2 - C.WEEK)); $('atfl').style.width = (820 * Math.max(f, .001)).toFixed(1) + 'px';
    STOPS.forEach((_, i) => { $('ad' + i).className = 'dt' + (i === 0 || f >= i / 6 - .01 ? ' on' : ''); }); }
  X.a3 = t > C.NOSURP ? `scale(${(1 + .05 * Math.sin(Math.PI * prog(t, C.NOSURP, .5))).toFixed(3)})` : '';
  // B: the seal glows; FREE breathes
  $('seal').style.transform = `scale(${(1 + .06 * Math.sin(t * 4)).toFixed(3)})`;
  X.inv = `rotate(${(1.2 * Math.sin(t * 1.3)).toFixed(2)}deg)`;
  X.b5 = t > C.FREE + .4 ? `rotate(-6deg) scale(${(1 + .04 * Math.sin((t - C.FREE) * 4)).toFixed(3)})` : 'rotate(-6deg)';
  // C: the code is typed in, digit by digit, then the second lock glows
  { const n = Math.floor(6 * prog(t, C.TURN, C.GOOGLE - C.TURN)), dg = '482917';
    const want = [...Array(6)].map((_, i) => i < n ? dg[i] : '\u2022').join(' '); if ($('code').textContent !== want) $('code').textContent = want;
    $('lk2').style.boxShadow = n >= 6 ? `inset 0 0 0 6px #5be3a0,0 0 ${(40 + 16 * Math.sin(t * 5)).toFixed(0)}px rgba(91,227,160,.6)` : ''; }
  // D: the Funds tab is tapped; the coins turn
  X.dfund = ''; $('dfund').style.transform = t > C.TAPF - .1 && t < C.TAPF + .5 ? `scale(${(1 - .12 * Math.sin(Math.PI * prog(t, C.TAPF - .1, .6))).toFixed(3)})` : '';
  X.d2 = `scaleX(${(.82 + .18 * Math.cos(t * 2.2)).toFixed(3)})`; X.d3 = `scaleX(${(.82 + .18 * Math.cos(t * 2.2 + 1.4)).toFixed(3)})`;
  X.d8 = t > C.THOUS + .3 ? `scale(${(1 + .025 * Math.sin((t - C.THOUS) * 4)).toFixed(3)})` : '';
  // E: the amount, then the hash, then the button is pressed
  { const typ = (el, s, a, d) => { const k = Math.round(s.length * prog(t, a, d)); const w = s.slice(0, k); if (el.textContent !== w) el.textContent = w; el.className = 'fld' + (t >= a && t < a + d + .4 ? ' on' : ''); };
    typ($('famt'), '$1,000', C.AMOUNT, .55); typ($('fhash'), '0x7a3f9e51b2...c91e', C.HASH - .3, .9);
    const b = $('fbt'), pr = prog(t, C.SUBMIT - .05, .3); const want = t >= C.SUBMIT + .1 ? '\u2713 Submit payment for verification' : 'Submit payment for verification';
    if (b.textContent !== want) b.textContent = want; b.className = 'bt' + (t >= C.SUBMIT + .1 ? ' on' : '');
    b.style.transform = pr > 0 && pr < 1 ? `scale(${(1 - .06 * Math.sin(Math.PI * pr)).toFixed(3)})` : ''; }
  X.e2 = t > C.TWICE ? `translateX(${(t < C.TWICE + .5 ? 8 * Math.sin((t - C.TWICE) * 40) : 0).toFixed(1)}px)` : '';
  // G: the tracker: dispatched, in transit, delivered; then Parity's three words under them
  { const marks = [C.DISP, C.TRANSIT, C.DELIV]; const f = t < C.TRANSIT ? .5 * out3(prog(t, C.DISP, C.TRANSIT - C.DISP)) : .5 + .5 * out3(prog(t, C.TRANSIT, C.DELIV - C.TRANSIT));
    $('gfl').style.transform = `scaleX(${Math.max(f, .001).toFixed(3)})`;
    [C.POSTED5, C.TRADES5, C.RESULTS5].forEach((a, i) => { const st = $('gs' + (i + 1)); st.className = 'st' + (t >= marks[i] - .1 ? ' on' : '');
      st.querySelector('span').style.opacity = out3(prog(t, a - .15, .3)).toFixed(3);
      st.querySelector('i').style.transform = t >= marks[i] - .1 && t < marks[i] + .5 ? `scale(${(1 + .14 * Math.sin(Math.PI * prog(t, marks[i] - .1, .6))).toFixed(3)})` : ''; }); }
  // H: each day lights as it is said
  [['h1', C.POSTED6], ['h2', C.TRADES6], ['h3', C.RESULTS6]].forEach(([id, a], i, arr) => { const nx = arr[i + 1] ? arr[i + 1][1] : C.P7;
    $(id).style.boxShadow = t >= a - .1 && t < nx - .1 ? 'inset 0 0 0 4px #ffd56b,0 0 40px rgba(255,213,107,.35),0 24px 60px rgba(0,0,0,.5)' : ''; });
  // I: the clock runs to 7, the cutoff
  { const h = lerp(4, 7, io(prog(t, C.CUTOFF - .2, C.SEVEN + .2 - C.CUTOFF)));
    $('chh').style.transform = `rotate(${(h * 30).toFixed(1)}deg)`; $('cmm').style.transform = `rotate(${((h * 360) % 360).toFixed(1)}deg)`; }
  X.i4 = t > C.PANAMA ? `scale(${(1 + .04 * Math.sin(Math.PI * prog(t, C.PANAMA, .5))).toFixed(3)})` : '';
  // J: Monday: posted; Tuesday: trading; Wednesday: results
  [['w1', C.POSTMON], ['w2', C.TUE], ['w3', C.WED]].forEach(([id, a]) => { const p = prog(t, a - .15, .4);
    $(id).style.opacity = out3(p).toFixed(3); $(id).style.transform = `scale(${(.6 + .4 * back(p)).toFixed(3)})`; });
  // K: the loop closes, then keeps turning
  { const f = out3(prog(t, C.ADDED - .2, C.AUTO + .6 - C.ADDED)); $('lpc').setAttribute('stroke-dasharray', `${(1194 * f).toFixed(1)} 1200`);
    $('lpc').setAttribute('transform', `rotate(${(-90 + Math.max(0, t - C.AUTO - .4) * 90).toFixed(1)} 250 250)`); }
  // L: the sand runs
  { const f = prog(t, C.H48 - .75, L_OUT - C.H48 + .75), ty = lerp(110, 222, f), w = 74 * (226 - ty) / 116;
    $('hgt').setAttribute('d', f >= 1 ? '' : `M${(140 - w).toFixed(1)} ${ty.toFixed(1)} L${(140 + w).toFixed(1)} ${ty.toFixed(1)} L140 226Z`);
    const bh = 16 + 96 * f; $('hgb').setAttribute('d', `M60 424 L220 424 L${(140 + 40 * (1 - f)).toFixed(1)} ${(424 - bh).toFixed(1)} L${(140 - 40 * (1 - f)).toFixed(1)} ${(424 - bh).toFixed(1)}Z`);
    $('hgs').style.opacity = f > 0 && f < 1 ? '1' : '0'; }
  // M: the days fill: gold to day 40, amber while "earlier", then all the way to 90 and green
  { const d1 = 40 * out3(prog(t, C.HOLD - .2, C.EARLIER - C.HOLD + .1)), d2 = 50 * io(prog(t, C.AFTER90 - .2, .9)), n = Math.round(d1 + d2);
    const col = t >= C.AFTER90 + .7 ? '#3fd18d' : t >= C.EARLIER - .1 && t < C.AFTER90 - .2 ? '#e9a24a' : '#ffd56b';
    CELLS.forEach((c, i) => { const want = i < n ? col : ''; if (c.dataset.c !== want) { c.style.background = want; c.dataset.c = want; } }); }
  X.m1 = `translateY(${(360 * (1 - io(prog(t, CALOUT - .1, .5)))).toFixed(1)}px)`;
  // P: results go up and down: the line is drawn left to right
  { const f = io(prog(t, C.GUAR - .2, C.NOWKNOW - C.GUAR)), pts = [];
    for (let x = 0; x <= 860 * f; x += 12) pts.push([20 + x, 100 + 62 * Math.sin(x / 70) * Math.cos(x / 190) + 18 * Math.sin(x / 23)]);
    if (pts.length < 2) pts.push([20, 100], [21, 100]);
    $('qwl').setAttribute('points', pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' '));
    const L_ = pts[pts.length - 1]; $('qwd').setAttribute('cx', L_[0].toFixed(1)); $('qwd').setAttribute('cy', L_[1].toFixed(1)); }
  // O: the line runs down, station by station
  { let k = 0; for (let i = 0; i < 7; i++) if (t >= C['R' + (i + 1)] - .1) k = i + 1;
    const f = k === 0 ? 0 : (k - 1) / 6; $('mfl').style.transform = `scaleY(${Math.max(.001, lerp((Math.max(0, k - 2)) / 6, f, out3(prog(t, C['R' + Math.max(1, k)] - .1, .35)))).toFixed(3)})`;
    METRO.forEach((_, i) => { $('ms' + i).className = 'stn' + (i < k ? ' on' : ''); }); }
  X.o0 = t > C.STOPS - .1 ? `scale(${(1 + .06 * Math.sin(Math.PI * prog(t, C.STOPS - .1, .5))).toFixed(3)})` : '';
  // flashes on the big turns
  const fl = Math.max(t >= C.CLEAR ? .16 * (1 - prog(t, C.CLEAR, .3)) : 0, t >= C.NOWKNOW ? .2 * (1 - prog(t, C.NOWKNOW, .35)) : 0);
  $('flash').style.opacity = fl.toFixed(3);
  // end card
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = Q('#end .sheen'); const spp = t >= C.BTN + .6 ? ((t - C.BTN - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = spp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(spp)).toFixed(0)}px) skewX(-18deg)`;
  if (SITE) { const sp = Math.max(0, t - (C.EXPL + .1)); $('els').style.transform = `translateY(${(-(sp * 70) % (7 * 76)).toFixed(1)}px)`;
    X.earrow = `translateY(${(14 * Math.abs(Math.sin(t * 3.4))).toFixed(1)}px)`; }
  X.ecta = t >= C.BTN + .9 ? `scale(${(1 + .05 * Math.max(0, Math.sin((t - C.BTN - .9) * 3.2))).toFixed(3)})` : '';
  apply(t);
  drawPapi(t);
  const sc = 1 - .48 * io(sqCard) - .24 * io(sqSide);
  const Wd = $('W'); Wd.style.transformOrigin = sqSide > sqCard ? '1040px 560px' : '540px 250px';
  Wd.style.transform = sc < .9999 ? `scale(${sc.toFixed(4)})` : '';
  // captions: hidden on frame 0 (the hook says it in big letters) and under the end card; Papi's in his own teal box
  const c = t >= ECTA ? null : TL.caps.find(x => t >= x.t0 && t < x.t1);
  const capEl = $('cap');
  if (!c) capEl.style.opacity = '0';
  else {
    const key = c.t0.toFixed(3);
    if (key !== capKey) { cap.innerHTML = c.w.map(w => `<span class="w${w.k ? ' k' : ''}">${w.w}</span>`).join(''); cap.className = 'ln' + (c.who === 'P' ? ' p' : ''); capKey = key; }
    const pin = prog(t, c.t0, .16);
    capEl.style.opacity = out3(pin).toFixed(3); cap.style.transform = `translateY(${(14 * (1 - out3(pin))).toFixed(1)}px)`;
    cap.querySelectorAll('.w').forEach((s, i) => { const w = c.w[i]; const on_ = t >= w.a; const pp = prog(t, w.a, .14);
      s.style.opacity = on_ ? '1' : '.38'; s.style.transform = on_ ? `scale(${(1 + .12 * Math.sin(Math.PI * pp)).toFixed(3)})` : ''; });
  }
}
window.R = R;

window.QA = () => {
  const bad = [];
  document.querySelectorAll('#stage *').forEach(e => {
    if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    let p = e, vis = true;
    while (p && p.id !== 'stage') { const s = getComputedStyle(p); if (+s.opacity < .05 || s.display === 'none') { vis = false; break; } p = p.parentElement; }
    if (!vis) return;
    const rg = document.createRange(); rg.selectNodeContents(e); const r = rg.getBoundingClientRect();
    if (r.width === 0) return;
    if (r.left < 30 || r.right > 1050 || r.top < 30 || r.bottom > 1890) bad.push([e.id || e.className || e.tagName, Math.round(r.left), Math.round(r.right), Math.round(r.top), Math.round(r.bottom), e.textContent.trim().slice(0, 30)]);
  });
  return bad;
};
document.fonts.ready.then(() => { R(0); window.READY = true; });
})();
