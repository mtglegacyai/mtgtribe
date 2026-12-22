/* Parity explainer 3 (Why Now): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame.
   The engine (registry, Papi, background, captions) is episode 2's; Papi never speaks here: he reacts on Leo's words, full body on the left
   (the scene makes room on the right) or in his card for the two clips that zoom in. */
(() => {
const VAR = 'site';
const TL = window.TLS[VAR]; if (!TL) throw new Error('no timeline');
const C = new Proxy(TL.cue, { get: (o, k) => { if (!(k in o)) throw new Error('missing cue ' + String(k)); return o[k]; } });
window.TL = TL;
const $ = id => { const e = document.getElementById(id); if (!e) throw new Error('missing #' + id); return e; };
const Q = sel => { const e = document.querySelector(sel); if (!e) throw new Error('missing ' + sel); return e; };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const out3 = p => 1 - Math.pow(1 - p, 3), io = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const back = p => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
const prog = (t, a, d) => cl((t - a) / d);
const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
  'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
  'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}">` + P.map((d, i) => `<path d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 58); mark('emk', 200);
let sd = 91; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;

/* ---------- generated pieces ---------- */
const VOL = [['Jan', 27], ['Feb', 22.9], ['Mar', 26.6], ['Apr', 30.1], ['May', 31.3], ['Jun', 53.2], ['Jul', 58.2], ['Aug', 52], ['Sep', 79.5]];   // Parity's presentation
const BARS = VOL.map(([m, v], i) => { const d = document.createElement('div'); d.className = 'b'; d.innerHTML = `<b style="bottom:calc(${(v / 79.5 * 100).toFixed(1)}% + 14px)">$${v}B</b><i style="height:${(v / 79.5 * 100).toFixed(1)}%"></i><em>${m}</em>`;
  $('bars').appendChild(d); return d; });
const TIX = [];
for (let i = 0; i < 5; i++) { const d = document.createElement('div'); d.className = 'tk'; d.style.left = (40 + i * 150) + 'px';
  d.innerHTML = `<div class="tt">CONCERT &#183; ROW ${String.fromCharCode(65 + i)}</div><div class="tp">$50</div>`; $('tix').appendChild(d); TIX.push(d); }
const MSG = [];
for (let i = 0; i < 24; i++) { const d = document.createElement('div'); d.className = 'msg'; d.innerHTML = `<i></i>New message`; $('pscr').appendChild(d); MSG.push(d); }

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? (id.startsWith('#') || id.includes(' ') || id.startsWith('.') ? Q(id) : $(id)) : id, a, b, type, din: o.din || .42, dout: o.dout || .3 });
const X = {};
const GO = .42;
// A: the hook (frame 0 is the preview)
const A_OUT = C.P2 - GO;
on('a1', -1, A_OUT, 'slam'); on('a2', -1, A_OUT, 'fade'); on('ach', -1, A_OUT, 'up');
on('a3', C.THREE - .2, C.UNPACK - .25, 'pop'); on('a4', C.UNPACK - .1, A_OUT, 'fade');
['a41', 'a42', 'a43'].forEach((id, i) => on(id, [C.BEHIND, C.WHOS, C.WHYNOW][i] - .2, null, 'pop'));
// B: what volume means
const B_OUT = C.P3 - GO;
on('b0', C.P2 - .1, B_OUT, 'pop'); on('b1', C.P2 + .35, B_OUT, 'slam');
TIX.forEach((d, i) => on(d, C.FACE + .1 + i * .14, B_OUT, 'tick' + i, { din: .5 }));
on('bsum', C.CONCERT + .2, C.POCKET - .6, 'up');
on('bpk', C.POCKET - .45, B_OUT, 'pop'); on('bnot', C.NOTD - .25, B_OUT, 'fade');
['bn1', 'bn2', 'bn3'].forEach((id, i) => on(id, [C.NOTD, C.REV, C.PROF][i] - .15, null, 'pop'));
// C: 24 times
const C_OUT = C.P4 - GO;
on('c0', C.P3 - .1, C_OUT, 'pop'); on('cbig', C.TWENTY4 - .25, C_OUT, 'slam'); on('clab', C.TWENTY4 + .2, C_OUT, 'up'); on('crow', C.NINETY9 - .1, C_OUT, 'up');
on('phone', C.PHONE - .3, C_OUT, 'up', { din: .5 });
// D: 10 times
const D_OUT = C.P5 - GO;
on('dbig', C.TEN - .15, D_OUT, 'slam'); on('dlab', C.TEN + .2, D_OUT, 'up'); on('drow', C.SIX60 - .1, D_OUT, 'up');
on('dst', C.STAD - .25, C.CITY - .1, 'pop'); on('dcity', C.CITY - .05, D_OUT, 'slam'); on('dtx', C.CITY + .2, D_OUT, 'up');
// E: more gaps
const E_OUT = C.P6 - GO;
on('e0', C.P5 - .1, E_OUT, 'pop'); ['pA', 'pB', 'pC', 'pD'].forEach((id, i) => on(id, C.P5 + .25 + i * .1, E_OUT, 'pop'));
on('gp1', C.DIFF - .05, E_OUT, 'slam'); on('gp2', C.DIFF + .25, E_OUT, 'slam'); on('e1', C.GAPS - .3, E_OUT, 'up');
// F: ten trillion
const F_OUT = C.P7 - GO;
on('f0', C.P6 - .1, F_OUT, 'pop'); on('fsrc', C.BERN - .1, F_OUT, 'up'); on('fbig', C.TRIL - .15, F_OUT, 'slam'); on('fyr', C.Y2035 - .1, F_OUT, 'up');
on('fzer', C.TRIL + .4, F_OUT, 'fade'); on('fstp', C.FORECAST - .2, F_OUT, 'stamp');
// G: who is behind Parity, then the story so far
const G1_OUT = C.P8 - GO, G_OUT = C.P9 - GO;
on('g0', C.P7 - .1, G1_OUT, 'pop');
// the answer lands on the question: JD's face (MTG, 19 Dec 2026: "pop up his smiley face ... so that people can see the face of the man behind Parity")
on('gfc', C.WHO7 + .55, G1_OUT, 'up', { din: .5 }); on('gmono', C.WHO7 + .75, G1_OUT, 'pop', { din: .5 });
on('gt1', C.MECH - .1, null, 'left'); on('gt2', C.TECH - .1, null, 'left'); on('gbin', C.BINANCE - .3, G1_OUT, 'up');
on('gtl', C.P8 - .05, G_OUT, 'fade'); on('gs1', C.P8 + .05, null, 'left'); on('gs2', C.AUGUST - .15, null, 'left'); on('gs3', C.OCTOBER - .15, null, 'left');
on('gchef', C.CHEF - .2, G_OUT, 'pop');
// H: now, pre-launch; the road to the launch
const H_OUT = C.P11 - GO;
on('h0', C.PRE - .2, H_OUT, 'pop'); on('hbig', C.THOUS - .3, H_OUT, 'slam'); on('hlab', C.MIN - .1, H_OUT, 'up');
on('hup', C.EXPECT - .1, H_OUT, 'up'); on('hbird', C.EARLY - .15, H_OUT, 'pop');
on('hev', C.P10 - .1, H_OUT, 'fade'); on('he1', C.PANAMA - .25, null, 'left'); on('he2', C.LAUNCH - .2, null, 'left');
// I: the recap
const I_OUT = C.CTA - .25;
on('i1', C.BOOM - .2, I_OUT, 'slam'); on('i2', C.TESTED - .3, I_OUT, 'slam'); on('i3', C.EARLY11 - .2, I_OUT, 'slam');
// end card
const ECTA = C.CTA - .25;
on(Q('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(Q('#end .word'), C.CTA + .05, null, 'up');
on(Q('#end .ask'), C.CTA + .2, null, 'up'); on('elead', C.TAKE + .2, null, 'up');
on('ecta', C.JOIN - .25, null, 'slam'); on('ewho', C.REG - .1, null, 'up'); on('emin', C.FUND - .1, null, 'up'); on(Q('#end .risk'), C.FUND + .6, null, 'fade');
document.querySelectorAll('#end .fg').forEach((d, i) => on(d, C.JOIN + .05 + i * .07, null, 'fg' + i, { din: .45 }));

function apply(t) {
  for (const s of S) {
    const { el, a, b, type, din, dout } = s;
    if (t < a - 1e-4 || (b != null && t >= b + dout)) { el.style.opacity = '0'; continue; }
    const p = a < 0 ? 1 : prog(t, a, din), q = b == null ? 0 : prog(t, b, dout);
    let op = out3(p), sc = 1, x = 0, y = 0, rot = 0;
    switch (type) {
      case 'pop': sc = .55 + .45 * back(p); break;
      case 'up': y = 56 * (1 - out3(p)); break;
      case 'left': x = -90 * (1 - out3(p)); break;
      case 'right': x = 90 * (1 - out3(p)); break;
      case 'slam': sc = 1 + .45 * (1 - out3(p)); break;
      case 'fade': break;
      case 'stamp': sc = 1 + .8 * (1 - out3(p)); rot = -4 + 4 * (1 - out3(p)); break;
      default:
        if (type.startsWith('tick')) { const k = +type[4]; rot = (k - 2) * 7 * out3(p); y = 120 * (1 - out3(p)) + Math.abs(k - 2) * 14; sc = .7 + .3 * back(p); }
        if (type.startsWith('fg')) {
          const k = +type[2], dir = [[0, -1], [0, 1], [-1, 0], [1, 0]][k], tap = 10 * Math.max(0, Math.sin((t - a) * 6.2 - k * .6));
          const d = 260 * (1 - out3(p)) - tap; x = -dir[0] * d; y = -dir[1] * d; sc = .7 + .3 * back(p);
        }
    }
    if (q > 0) { op *= 1 - q; sc *= 1 - .05 * q; y -= 26 * q; }
    el.style.opacity = op.toFixed(3);
    el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${sc.toFixed(4)}) rotate(${rot.toFixed(1)}deg) ${X[el.id] || ''}`;
  }
}

/* ---------- Papi ---------- */
const CARDCLIP = new Set(['find', 'execute']);
const SKIP = { find: .55, execute: .5, leftpoint: .4 };                     // these two zoom in after half a second: the card starts on the close up
const SIDE = { x: -190, y: 700, s: 740, m: 'side' };
const CUT = { mindblown: SIDE, filter: SIDE, wiggle: SIDE, nod: SIDE, popcorn: SIDE, dance: SIDE, watch: SIDE, shades: SIDE, visor: SIDE, chef: SIDE,
  leftpoint: { x: -182, y: 1082, s: 560, m: 'scene' },          // MTG: his LEFT hand, close to the gold button: the fingertip sits just under it
  point: { x: -170, y: 1300, s: 620, m: 'scene' }, bye: { x: 300, y: 1440, s: 480, m: 'scene' } };
const PL = TL.papi.map(d => ({ ...d, card: CARDCLIP.has(d.name), n: Math.round(d.len * 24) }));
for (let i = 0; i < PL.length; i++) {                         // never two of him at once: a card closes as soon as his whole body arrives
  const d = PL[i]; if (d.card) continue;
  for (const c of PL) if (c.card && c.at < d.at && c.out > d.at - .3) {
    c.out = Math.max((c.say1 || c.at + 1) + .08, Math.min(c.out, d.at - .25)); d.at = Math.max(d.at, c.out + .15);
  }
}
window.PAPI = PL;
const pcard = $('pcard'), pcimg = $('pcimg'), pcut = $('pcut'), psimg = $('psimg'), pshadow = $('pshadow'), peek = $('peek'), peekimg = $('peekimg');
const fpath = (n, f) => `papi-frames/${n}/${String(f).padStart(4, '0')}.webp`;
let curC = '', curS = '';
function clipTime(d, t) {
  if (d.segs) { let k = 0; for (let i = 0; i < d.segs.length; i++) if (t >= d.segs[i][0] - 1e-6) k = i;
    const [om, u] = d.segs[k]; return [u + Math.max(0, t - om), k]; }
  let ct = t - d.at + (SKIP[d.name] || 0);
  const L = d.len - .05;
  if (d.name === 'leftpoint' && ct > 5.0) { const per = 2 * 1.3, r = (ct - 5.0) % per; ct = r < per / 2 ? 5.0 - r : 3.7 + (r - per / 2); return [ct, 0]; }   // two jabs, then the arm held out
  if (ct > L && (d.name === 'bye' || d.name === 'dance' || d.name === 'shades')) { const per = 2 * (L - 2.2); const r = (ct - L) % per; ct = r < per / 2 ? L - r : 2.2 + (r - per / 2); }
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
  // the card
  if (!card) { pcard.style.opacity = '0'; }
  else {
    const [ct, k] = clipTime(card, t), src = fpath(card.name, frameOf(card, ct));
    if (src !== curC) { pcimg.src = src; curC = src; }
    const pin = prog(t, card.at - .02, .45), pout = prog(t, card.out, .3);
    const bob = 6 * Math.sin((t - card.at) * 2.4);
    pcard.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
    pcard.style.transform = `translateY(${(bob + 260 * (1 - out3(pin)) + 40 * pout).toFixed(1)}px) scale(${((.55 + .45 * back(pin)) * (1 - .25 * pout)).toFixed(4)}) rotate(${(1.2 * Math.sin((t - card.at) * 1.6)).toFixed(2)}deg)`;
    pcimg.style.transform = `scale(${(1 + .07 * (k % 2)).toFixed(3)})`;
  }
  // his whole body
  if (!cut) { pcut.style.opacity = '0'; pshadow.style.opacity = '0'; }
  else {
    const g = CUT[cut.name], [ct] = clipTime(cut, t), src = fpath(cut.name, frameOf(cut, ct));
    if (src !== curS) { psimg.src = src; curS = src; }
    const pin = prog(t, cut.at - .02, .45), pout = cut.out >= TL.T - .01 ? 0 : prog(t, cut.out, .32);
    const from = g.m === 'side' ? -260 : 0, sc = (.6 + .4 * back(pin)) * (1 - .3 * pout);
    pcut.style.left = g.x + 'px'; pcut.style.top = g.y + 'px'; pcut.style.width = pcut.style.height = g.s + 'px';
    pcut.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
    pcut.style.transform = `translate(${(from * (1 - out3(pin))).toFixed(1)}px,${(120 * (1 - out3(pin))).toFixed(1)}px) scale(${sc.toFixed(4)})`;
    pshadow.style.left = (g.x + g.s * .3) + 'px'; pshadow.style.width = (g.s * .4) + 'px'; pshadow.style.top = (g.y + g.s * .955) + 'px';
    pshadow.style.opacity = (cl(pin * 2) * (1 - pout) * .9).toFixed(3);
  }
  // the first frame: Papi peeking at the two prices (the preview), until his card opens
  const pk = PL.find(d => d.name === 'mindblown');
  if (t < pk.at) { if (peekimg.getAttribute('src') !== fpath('mindblown', 0)) peekimg.src = fpath('mindblown', 0);
    peek.style.opacity = (1 - prog(t, pk.at - .35, .3)).toFixed(3); peek.style.transform = `translateY(${(10 * Math.sin(t * 2.2) + 60 * prog(t, pk.at - .35, .3)).toFixed(1)}px)`; }
  else peek.style.opacity = '0';
}

/* ---------- the background network ---------- */
const net = $('net'), nx = net.getContext('2d'), NODES = [];
for (let i = 0; i < 34; i++) NODES.push({ x: rnd() * 1080, y: rnd() * 1920, r: 60 + rnd() * 140, w: .05 + rnd() * .12, ph: rnd() * 6.28, g: rnd() < .18 });
function drawNet(t, dim) {
  nx.clearRect(0, 0, 1080, 1920);
  const pts = NODES.map(n => ({ x: n.x + n.r * Math.cos(t * n.w + n.ph), y: n.y + n.r * .6 * Math.sin(t * n.w * 1.3 + n.ph), g: n.g }));
  nx.lineWidth = 2;
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const d = Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y);
    if (d < 330) { nx.strokeStyle = `rgba(127,211,224,${((1 - d / 330) * .2 * dim).toFixed(3)})`; nx.beginPath(); nx.moveTo(pts[i].x, pts[i].y); nx.lineTo(pts[j].x, pts[j].y); nx.stroke(); }
  }
  for (const p of pts) { nx.fillStyle = p.g ? `rgba(255,213,107,${(.6 * dim).toFixed(3)})` : `rgba(127,211,224,${(.4 * dim).toFixed(3)})`; nx.beginPath(); nx.arc(p.x, p.y, p.g ? 5 : 3.5, 0, 6.283); nx.fill(); }
}
const noise = s => Math.sin(s * 1.7) * .5 + Math.sin(s * 3.1 + 1.3) * .3 + Math.sin(s * 7.3 + .4) * .2;
const cap = Q('#cap .ln'); let capKey = '';

function R(t) {
  drawNet(t, 1 - .3 * prog(t, ECTA, .5));
  $('prog').firstChild.style.transform = `scaleX(${cl(t / TL.T).toFixed(4)})`;
  // A: January, then September light up
  BARS.forEach((b, i) => { const hot = (i === 0 && t >= C.JAN - .1 && t < C.SEV) || (i === 8 && t >= C.SEV - .1);
    b.classList.toggle('hot', hot); b.querySelector('b').style.opacity = (i === 0 || i === 8) && (t < C.JAN - .15 || hot || t >= C.SEV) ? '1' : '0';
    const pump = i === 8 ? 1 + .06 * Math.max(0, Math.sin((t - C.SEV) * 6)) * (t > C.SEV && t < C.SEV + 2 ? 1 : 0) : 1;
    b.querySelector('i').style.transform = `scaleY(${pump.toFixed(3)})`; });
  X.a1 = `scale(${(1 + .03 * Math.sin(t * 2)).toFixed(3)})`;
  // B: the tickets fan out, then fade back as the wallet shows
  // C: one message an hour, then twenty four
  const n = t < C.ONEMSG - .1 ? 0 : t < C.TWENTY4B - .1 ? 1 : 1 + Math.floor(23 * cl((t - C.TWENTY4B + .1) / 1.1));
  MSG.forEach((m, i) => { const on_ = i < n; m.style.opacity = on_ ? '1' : '0'; m.style.top = (60 + i * 52 - Math.max(0, n - 9) * 52) + 'px';
    m.style.transform = on_ ? `scale(${(1 - .25 * Math.max(0, (n - 1 - i) / 24)).toFixed(3)})` : ''; });
  X.phone = n > 1 ? `rotate(${(2 * Math.sin(t * 30) * (1 - prog(t, C.TWENTY4B + 1.2, .5))).toFixed(2)}deg)` : '';
  // D: the stadiums bounce; the city glows
  X.dst = `translateY(${(8 * Math.sin(t * 7)).toFixed(1)}px)`;
  // E: four platforms, four prices out of step; the gaps sparkle
  [['pxA', 44, 0], ['pxB', 51, 1.3], ['pxC', 47, 2.6], ['pxD', 39, 3.9]].forEach(([id, b, ph]) => { const v = Math.round(b + 3 * Math.sin(t * 2.3 + ph));
    $(id).innerHTML = `${v}&#162;<small>YES</small>`; });
  X.gp1 = `scale(${(1 + .08 * Math.sin(t * 7)).toFixed(3)})`; X.gp2 = `scale(${(1 + .08 * Math.sin(t * 7 + 1)).toFixed(3)})`;
  // F: the zeros roll in
  const zr = cl((t - C.TRIL - .4) / 1.2); $('fzer').textContent = '$10' + ',000'.repeat(Math.round(4 * zr));
  // G: the founder's monogram glows; the step being told lights up
  X.gfc = ''; [['gs1', C.MARCH, C.AUGUST], ['gs2', C.AUGUST, C.OCTOBER], ['gs3', C.OCTOBER, C.P9]].forEach(([id, a, b]) => $(id).classList.toggle('hot', t >= a - .15 && t < b - .15));
  // H: the minimum pulses once; the arrow climbs
  X.hup = `translateY(${(-4 * Math.abs(Math.sin(t * 3))).toFixed(1)}px)`;
  // end
  $('flash').style.opacity = (t >= C.P11 - .02 ? .25 * (1 - prog(t, C.P11 - .02, .35)) : 0).toFixed(3);
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = Q('#end .sheen'); const spp = t >= C.JOIN + .6 ? ((t - C.JOIN - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = spp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(spp)).toFixed(0)}px) skewX(-18deg)`;
  X.ecta = t >= C.JOIN ? `scale(${(1 + .05 * Math.max(0, Math.sin((t - C.JOIN - .9) * 3.2)) * (t > C.JOIN + .9 ? 1 : 0)).toFixed(3)})` : '';
  apply(t);
  drawPapi(t);
  const sc = 1 - .48 * io(sqCard) - .24 * io(sqSide);
  const W = $('W'); W.style.transformOrigin = sqSide > sqCard ? '1040px 560px' : '540px 250px';
  W.style.transform = sc < .9999 ? `scale(${sc.toFixed(4)})` : '';
  // captions: hidden on frame 0 to the first word (the hook says it in big letters) and under the end card
  const c = t >= ECTA ? null : TL.caps.find(x => t >= x.t0 && t < x.t1);
  const capEl = $('cap');
  if (!c) capEl.style.opacity = '0';
  else {
    const key = c.t0.toFixed(3);
    if (key !== capKey) { cap.innerHTML = c.w.map(w => `<span class="w${w.k ? ' k' : ''}">${w.w}</span>`).join(''); capKey = key; }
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
