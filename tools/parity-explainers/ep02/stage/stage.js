/* Parity explainer 2 (the remake): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame.
   Papi is alive: TL.papi holds his clips on the timeline. A talking clip plays in his card (its long pauses cut, with a punch in at each cut),
   a silent one plays as his whole body in the scene (or in the card, for the clips that zoom in). The scene squeezes up (card) or right
   (whole body) to make room for him, so nothing he reacts to leaves the screen. */
(() => {
const VAR = new URLSearchParams(location.search).get('v') || 'mtg';
const TL = window.TLS[VAR]; if (!TL) throw new Error('no timeline for ' + VAR);
const C = new Proxy(TL.cue, { get: (o, k) => { if (!(k in o)) throw new Error('missing cue ' + String(k)); return o[k]; } });
window.TL = TL;
const $ = id => { const e = document.getElementById(id); if (!e) throw new Error('missing #' + id); return e; };
const Q = sel => { const e = document.querySelector(sel); if (!e) throw new Error('missing ' + sel); return e; };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const out3 = p => 1 - Math.pow(1 - p, 3), io = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const back = p => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
const prog = (t, a, d) => cl((t - a) / d);
const lerp = (a, b, p) => a + (b - a) * p;

/* ---------- Parity's mark ---------- */
const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
  'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
  'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}">` + P.map((d, i) => `<path d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 58); mark('kmk', 220); mark('emk', 200);

/* ---------- variant texts ---------- */
if (VAR !== 'mtg') $('addr').style.display = 'none';
if (VAR === 'neutral') { $('elead').textContent = 'Ask the person who shared this video:'; $('ectat').textContent = 'Show Me, Step By Step'; $('ewho').textContent = 'Learn first, then decide.'; }
if (VAR === 'site') { $('elead').textContent = 'Keep scrolling: it\u2019s all right here.'; $('ectat').textContent = 'Join Parity Now'; $('ewho').textContent = 'When you\u2019re ready.'; }

/* ---------- generated pieces ---------- */
let sd = 91; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
const PCOL = ['#5e9ba9', '#7fd3e0', '#99b79d', '#e9bd66', '#c9a2e6', '#f0a36b'];
const person = (box, x, y, c) => { const d = document.createElement('div'); d.className = 'person'; d.style.left = x + 'px'; d.style.top = y + 'px';
  d.innerHTML = `<i style="--c:${c}"></i>`; box.appendChild(d); return d; };
const crowds = [...document.querySelectorAll('.pl .cr')].map((box, j) => { const ds = [], n = [12, 7, 10, 5][j];
  for (let i = 0; i < n; i++) ds.push(person(box, 24 + (i % 6) * 64 + (Math.floor(i / 6) % 2) * 30, 34 + Math.floor(i / 6) * 70, PCOL[(i * 2 + j) % 6]));
  return ds; });
const crA = [], crB = [];
for (let i = 0; i < 16; i++) crA.push(person($('crA'), 24 + (i % 8) * 46, 30 + Math.floor(i / 8) * 64, PCOL[i % 6]));
for (let i = 0; i < 3; i++) crB.push(person($('crB'), 130 + i * 70, 62, PCOL[(i * 3) % 6]));
const sky = $('sky'), STARS = [];
for (let i = 0; i < 46; i++) { const s = document.createElement('i'); s.className = 'st'; s.style.left = (rnd() * 900) + 'px'; s.style.top = (rnd() * 400) + 'px';
  s.dataset.ph = rnd() * 6.28; sky.insertBefore(s, sky.firstChild); STARS.push(s); }
const bus = $('bus'), FOLK = ['&#129489;', '&#128105;', '&#128104;', '&#129493;', '&#128116;', '&#128103;'], WIN = [];
for (let i = 0; i < 6; i++) { const w = document.createElement('div'); w.className = 'win' + (i === 3 ? ' gap' : ''); w.style.left = (70 + i * 150) + 'px';
  w.innerHTML = i === 3 ? '<div class="gl">GAP</div><span class="em" style="opacity:0">&#129489;</span>' : `<span class="em">${FOLK[i]}</span>`; bus.appendChild(w); WIN.push(w); }
[140, 760].forEach(x => { const w = document.createElement('div'); w.className = 'whl'; w.style.left = x + 'px'; bus.appendChild(w); });
const QS = ['Moon landing this year?', 'Rates cut in March?', 'Snow in Paris?', 'Oil above $80?', 'New phone in June?', 'Gold above $3K?', 'Bridge open by May?',
  'Film tops box office?', 'Heatwave in Delhi?', 'Bitcoin above 100K?', 'Fuel price down?', 'Inflation down?', 'Final goes to extra time?', 'Tech stocks up?',
  'Train line open in 2027?', 'Turnout above 60%?'];
const wall = $('wall'), WT = [];
QS.forEach((q, i) => { const d = document.createElement('div'); d.className = 'tile'; d.style.left = (i % 4) * 236 + 'px'; d.style.top = Math.floor(i / 4) * 196 + 'px';
  d.innerHTML = `<div class="qn">${q}</div><div class="pv">--</div>`; wall.appendChild(d); WT.push(d); });
const lgrid = $('lgrid'), LT = [];
const LQ = ['Rates cut in March?', 'Moon landing this year?', 'Snow in Paris?', 'Oil above $80?', 'Gold above $3K?', 'New phone in June?', 'Fuel price down?',
  'Tech stocks up?', 'Film tops box office?', 'Inflation down?', 'Moon landing this year?', 'Bridge open by May?'];
LQ.forEach((q, i) => { const d = document.createElement('div'); d.className = 'tile'; d.style.left = (i % 4) * 236 + 'px'; d.style.top = Math.floor(i / 4) * 172 + 'px';
  d.innerHTML = `<div class="qn">${i === 1 ? 'Platform A: ' : i === 10 ? 'Platform B: ' : ''}${q}</div><div class="pv">--</div>`; lgrid.appendChild(d); LT.push(d); });
(() => { const a = LT[1], b = LT[10], ax = a.offsetLeft + 106, ay = a.offsetTop + 75, bx = b.offsetLeft + 106, by = b.offsetTop + 75, L = $('llink');
  L.style.left = ax + 'px'; L.style.top = (ay - 5) + 'px'; L.style.width = Math.hypot(bx - ax, by - ay) + 'px'; L.dataset.r = Math.atan2(by - ay, bx - ax) * 180 / Math.PI; })();

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? (id.startsWith('#') || id.includes(' ') || id.startsWith('.') ? Q(id) : $(id)) : id, a, b, type, din: o.din || .42, dout: o.dout || .3 });
const X = {};
const GO = .42;
// A: the hook (on screen from frame 0: it is the preview)
const A_OUT = C.ITIS - .15;
on('a1', -1, A_OUT, 'slam'); on('a2', -1, A_OUT, 'slam'); on('sA', -1, A_OUT, 'left'); on('sB', -1, A_OUT, 'right'); on('neq', C.TWO0 - .1, A_OUT, 'slam');
// B: intro
on('b1', C.EVERY - .1, C.P2 - GO, 'pop'); on('b2', C.END1 - .05, C.GO - .2, 'up'); on('b3', C.GO - .1, C.P2 - GO, 'slam');
// C: the rocket question
const C_OUT = C.P3 - GO;
on('c0', C.P2 - .1, C_OUT, 'up', { din: .5 }); on('cy', C.YES2 - .1, C_OUT, 'pop'); on('cn', C.NO2 - .1, C_OUT, 'pop'); on('cres', C.RIGHT - .05, C_OUT, 'up');
// D: one dollar, torn in two; then "remember that"
const D_OUT = C.P4 - GO;
on('d0', C.P3 - .1, D_OUT, 'pop'); on('bill', C.PICTURE - .2, D_OUT, 'pop', { din: .5 });
on('tgy', C.YES3 - .05, null, 'pop'); on('tgn', C.NO3 - .05, null, 'pop');
on('deq', C.TOGETHER - .1, D_OUT, 'slam'); on('deq2', C.WHOLE - .05, D_OUT, 'up');
on('dpin', C.P4 - .05, C.P5 - GO, 'slam'); on('dmat', C.MATTER - .2, C.P5 - GO, 'up');
on('badge', C.MATTER + .5, C.P11 - .2, 'pop');
// E: every platform, its own crowd
const E_OUT = C.P6 - GO;
on('e0', C.NOTICE - .25, E_OUT, 'pop');
['pa', 'pb', 'pc', 'pd'].forEach((id, i) => on(id, C.EVERYP - .1 + i * .12, E_OUT, 'pop'));
crowds.forEach((ds, j) => ds.forEach((d, i) => on(d, C.EVERYP + .3 + j * .1 + i * .03, null, 'pop', { din: .25 })));
on('e1', C.CROWD - .1, E_OUT, 'up');
// F: mangoes in two towns, then two screens
const F_OUT = C.P8 - GO;
on('tA', C.MANGO - .15, F_OUT, 'left'); on('tB', C.TOWNS - .1, F_OUT, 'right');
crA.forEach((d, i) => on(d, C.PACKED - .1 + i * .05, null, 'pop', { din: .25 })); crB.forEach((d, i) => on(d, C.QUIET + i * .15, null, 'pop', { din: .3 }));
on(Q('#tA .pt'), C.PACKED + .3, null, 'pop'); on(Q('#tB .pt'), C.QUIET + .4, null, 'pop');
on('f1', C.SAMEM - .1, C.P7 - .2, 'pop'); on('f3', C.TRAVEL - .1, F_OUT, 'pop');
// G: the gap
const G_OUT = C.P10 - GO;
on('g0', C.P8 - .15, G_OUT, 'pop'); on('gq', C.P8 + .1, G_OUT, 'up'); on('gA', C.PLA - .15, G_OUT, 'left'); on('gB', C.PLB - .15, G_OUT, 'right');
on('geq', C.COUNT + .1, G_OUT, 'fade'); on('ge1', C.COUNT + .4, null, 'pop'); on('ge2', C.COUNT + 1.75, null, 'pop'); on('ge3', C.COUNT + 3.2, null, 'pop');
on('gbar', C.HALVES - .25, G_OUT, 'up'); on('gapc', C.WHOLE9 + .1, G_OUT, 'slam');
// H: two doors, both keys
const H_OUT = C.P11 - GO;
on('h0', C.DOORS - .25, H_OUT, 'pop'); on('dL', C.DOORS - .1, H_OUT, 'left'); on('dR', C.DOORS + .05, H_OUT, 'right');
on('keys', C.HOLDING - .05, H_OUT, 'pop'); on('hk95', C.FOR95 - .1, C.LANDS - .3, 'pop'); on('hset', C.SETTLES10 - .15, H_OUT, 'pop');
// I: real life
const I_OUT = C.P12 - GO;
on('i0', C.P11 - .05, I_OUT, 'up', { din: .5 }); on('i1', C.BOTH11 - .15, null, 'left'); on('i2', C.FEES11 - .3, null, 'left');
// J: the bus, then the flood of prices
const J_BUS = C.THOUS - .25;
on('j0', C.P12 - .1, J_BUS, 'pop'); on('jth', C.WHY + .3, C.WAIT - .35, 'pop'); on('j1', C.WAIT - .1, J_BUS, 'pop'); on('bus', C.WAIT + .1, J_BUS, 'right', { din: .7 });
on('taken', C.TAKEN - .05, J_BUS, 'slam'); on('j2', C.TAKEN + .15, J_BUS, 'up');
const K_IN = C.PARITY - .2;
on('wall', C.THOUS - .1, K_IN, 'fade');
WT.forEach((d, i) => on(d, C.THOUS + (i % 4) * .05 + Math.floor(i / 4) * .08, K_IN, 'pop', { din: .3 }));
// K: Parity comes in
on('k1', C.NOPERSON - .1, K_IN, 'pop');
on('k0', C.PARITY - .15, C.ST1 - GO, 'pop', { din: .55 });
on('k2', C.THREE - .2, C.ST1 - GO, 'fade'); ['k21', 'k22', 'k23'].forEach((id, i) => on(id, C.THREE - .1 + i * .18, null, 'pop'));
on('k3', C.CLOCK - .15, C.ST1 - GO, 'up');
// L, M, N: find, filter, execute
const O_IN = C.P17;
on('steps', C.ST1 - .2, O_IN - GO, 'fade'); ['s1', 's2', 's3'].forEach((id, i) => on(id, C.ST1 - .1 + i * .1, null, 'pop'));
on('lv', C.ST1, C.ST2 - GO, 'up'); LT.forEach((d, i) => on(d, C.ST1 + .1 + i * .04, null, 'pop', { din: .25 }));
on('lmatch', C.TWOD + .2, null, 'pop');
on('mv', C.ST2, C.ST3 - GO, 'fade'); on('m1', C.MATCH - .2, null, 'left'); on('m2', C.FEES - .15, null, 'left'); on('m3', C.THIN - .15, null, 'left'); on('m4', C.SWALLOW + .25, null, 'slam');
on('nv', C.ST3, O_IN - GO, 'fade'); on('na', C.BOTH - .2, null, 'left'); on('nb', C.BOTH, null, 'right'); on('bolt', C.FAST - .1, null, 'slam'); on('nbar', C.REALG - .2, null, 'up');
// O: what it is not
const O_OUT = C.P18 - GO;
on('o0', C.P17 - .05, O_OUT, 'pop'); on('o1', C.LANDS17 + .2, O_OUT, 'left'); on('o2', C.CRYPTO - .15, O_OUT, 'left'); on('o3', C.TWOPR - .1, O_OUT, 'slam');
// P: the line
on(Q('#fin .l1'), C.P18, C.CTA - .25, 'up'); on(Q('#fin .l2'), C.NOW - .05, C.CTA - .25, 'slam');
// end card
const ECTA = C.CTA - .25;
on(Q('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(Q('#end .word'), C.CTA + .05, null, 'up');
on(Q('#end .ask'), C.CTA + .2, null, 'up'); on('elead', C.STEP - .4, null, 'up');
on('ecta', C.URL - .05, null, 'slam'); on('ewho', C.URL + 1.1, null, 'up'); on(Q('#end .risk'), C.URL + .6, null, 'fade');
document.querySelectorAll('#end .fg').forEach((d, i) => on(d, C.URL + .3 + i * .07, null, 'fg' + i, { din: .45 }));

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
      default:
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
const CARDCLIP = new Set(['shock', 'proud', 'mango', 'count', 'point', 'dizzy', 'bulb', 'find', 'execute']);
const SKIP = { find: .55, execute: .5 };                     // these two zoom in after half a second: the card starts on the close up
const CUT = { dance: { x: 130, y: 640, s: 820, m: 'scene' }, wiggle: { x: -190, y: 700, s: 740, m: 'side' }, filter: { x: -190, y: 700, s: 740, m: 'side' },
  popcorn: { x: 220, y: 820, s: 640, m: 'scene' }, bye: { x: 280, y: 1400, s: 520, m: 'scene' } };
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
  if (ct > L && (d.name === 'bye' || d.name === 'dance')) { const per = 2 * (L - 2.2); const r = (ct - L) % per; ct = r < per / 2 ? L - r : 2.2 + (r - per / 2); }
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
  const pk = PL.find(d => d.name === 'shock');
  if (t < pk.at) { if (peekimg.getAttribute('src') !== fpath('shock', 0)) peekimg.src = fpath('shock', 0);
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
const tpath = $('tpath'), TPL = tpath.getTotalLength(), rkt = $('rkt');
const fmtC = v => '$' + v.toFixed(2);

function R(t) {
  drawNet(t, 1 - .3 * prog(t, ECTA, .5));
  $('prog').firstChild.style.transform = `scaleX(${cl(t / TL.T).toFixed(4)})`;
  // A: both clocks tick together (the same second), the two prices flash
  const sec = 7 + Math.floor(Math.max(0, t)); document.querySelectorAll('.ck2').forEach(e => { e.textContent = `10:42:${String(sec % 60).padStart(2, '0')}`; });
  const fl = t > C.TWO0 - .1 && t < C.SHOCK ? .5 + .5 * Math.sin(t * 10) : 0;
  document.querySelectorAll('.scr .px').forEach(e => { e.style.boxShadow = `inset 0 0 0 4px #3fd18d,0 0 ${(20 + 40 * fl).toFixed(0)}px rgba(255,213,107,${(.25 + .5 * fl).toFixed(2)})`; });
  X.neq = `rotate(${(4 * Math.sin(t * 3)).toFixed(2)}deg)`;
  // C: the rocket flies to the Moon, the stars twinkle, the sides settle
  STARS.forEach(s => { s.style.opacity = (.35 + .65 * Math.abs(Math.sin(t * 1.3 + +s.dataset.ph))).toFixed(2); });
  const rp = .8 * io(prog(t, C.ROCKET - .3, C.MOON - C.ROCKET + .9)), pt = tpath.getPointAtLength(TPL * rp), pt2 = tpath.getPointAtLength(Math.min(TPL, TPL * rp + 4));
  const ang = Math.atan2(pt2.y - pt.y, pt2.x - pt.x) * 180 / Math.PI + 45;
  rkt.style.left = (pt.x + 6 * Math.sin(t * 6) * (rp >= .8 ? 1 : 0)).toFixed(1) + 'px'; rkt.style.top = (pt.y + 4 * Math.sin(t * 5)).toFixed(1) + 'px';
  rkt.style.transform = `rotate(${(rp >= .8 ? ang + 8 * Math.sin(t * 4) : ang).toFixed(1)}deg)`;
  $('rq').style.opacity = rp >= .79 && t < C.P3 ? (.6 + .4 * Math.sin(t * 5)).toFixed(2) : '0'; $('rq').style.left = (pt.x - 20) + 'px'; $('rq').style.top = (pt.y - 175) + 'px';
  $('tpath').style.strokeDashoffset = (-t * 40).toFixed(0);
  $('cyv').textContent = t >= C.RIGHT + .3 ? '$1.00' : '?\u00a2'; $('cnv').textContent = t >= C.ZERO - .05 ? '$0' : '?\u00a2';
  $('cy').style.boxShadow = t >= C.RIGHT + .3 ? 'inset 0 0 0 4px #ffd56b,0 0 50px rgba(255,213,107,.6)' : '';
  $('cn').style.filter = t >= C.ZERO - .05 ? `grayscale(${prog(t, C.ZERO - .05, .3).toFixed(2)}) brightness(${(1 - .35 * prog(t, C.ZERO - .05, .3)).toFixed(2)})` : '';
  // D: the dollar tears, the halves drift apart, then come back together
  const tear = io(prog(t, C.TORN - .1, .5)) * (1 - io(prog(t, C.TOGETHER - .2, .6)));
  $('hl').style.transform = `translate(${(-70 * tear).toFixed(1)}px,${(12 * tear).toFixed(1)}px) rotate(${(-6 * tear).toFixed(2)}deg)`;
  $('hr').style.transform = `translate(${(70 * tear).toFixed(1)}px,${(-12 * tear).toFixed(1)}px) rotate(${(6 * tear).toFixed(2)}deg)`;
  const glow = prog(t, C.WHOLE - .1, .4); Q('#bill').style.filter = glow > 0 ? `drop-shadow(0 0 ${(50 * glow).toFixed(0)}px rgba(255,213,107,${(.8 * glow).toFixed(2)}))` : '';
  // the reminder badge flashes when the two prices only make 95 cents
  const bf = t > C.S95 - .1 && t < C.WHOLE9 + 1.2 ? .5 + .5 * Math.sin(t * 12) : 0;
  $('badge').style.boxShadow = `inset 0 0 0 ${bf ? 4 : 2}px ${bf ? '#ff8a8a' : '#e9bd66'},0 0 ${(40 * bf).toFixed(0)}px rgba(255,138,138,${(.7 * bf).toFixed(2)})`;
  X.badge = `scale(${(1 + .25 * bf).toFixed(3)})`;
  // E: the crowds bob
  crowds.forEach((ds, j) => ds.forEach((d, i) => { d.style.marginTop = (-31 + 5 * Math.sin(t * 3.2 + i * .9 + j)).toFixed(1) + 'px'; }));
  crA.forEach((d, i) => { d.style.marginTop = (-31 + 6 * Math.sin(t * 4 + i)).toFixed(1) + 'px'; }); crB.forEach((d, i) => { d.style.marginTop = (-31 + 3 * Math.sin(t * 1.5 + i)).toFixed(1) + 'px'; });
  // F: one price climbs, the other stays low; then the towns become two screens
  const climb = io(prog(t, C.CLIMBS - .1, 1.2)), m = prog(t, C.P7 + .4, .5);
  $('ptA').textContent = m > .5 ? 'YES 37\u00a2' : fmtC(1 + .6 * climb); $('arA').textContent = m > .5 ? '' : climb > .05 ? '\u25b2' : '';
  $('ptB').textContent = m > .5 ? 'YES 42\u00a2' : '$0.90'; $('arB').textContent = m > .5 ? '' : t > C.LOW - .1 ? '\u25bc' : '';
  $('nmA').textContent = m > .5 ? 'PLATFORM A' : 'TOWN 1'; $('nmB').textContent = m > .5 ? 'PLATFORM B' : 'TOWN 2';
  $('itA').style.opacity = $('itB').style.opacity = (1 - m).toFixed(3); $('qA').style.opacity = $('qB').style.opacity = m.toFixed(3);
  $('crA').style.opacity = $('crB').style.opacity = (1 - m).toFixed(3);
  // G: the two prices light up; the sum; the gap glows
  $('gAy').classList.toggle('hot', t >= C.A37 - .05); $('gBn').classList.toggle('hot', t >= C.B58 - .05);
  $('ge3v').textContent = t >= C.S95 - .05 ? '95\u00a2' : '?';
  X.ge3 = t >= C.S95 - .05 ? `scale(${(1 + .35 * (1 - out3(prog(t, C.S95 - .05, .4)))).toFixed(3)})` : '';
  const hg = .5 + .5 * Math.sin(t * 6); Q('#gbar .hole').style.boxShadow = t > C.WHOLE9 ? `0 0 ${(30 + 30 * hg).toFixed(0)}px 6px rgba(255,213,107,.9)` : '';
  // H: the doors open, one outcome, then the other
  const oL = out3(prog(t, C.LANDS - .15, .45)) * (1 - io(prog(t, C.NOT10 + .15, .4))), oR = out3(prog(t, C.NOT10 + .35, .45));
  $('lfL').style.transform = `rotateY(${(-100 * oL).toFixed(1)}deg)`; $('lfR').style.transform = `rotateY(${(-100 * oR).toFixed(1)}deg)`;
  const kn = t > C.BEHIND - .1 && t < C.HOLDING ? Math.sin((t - C.BEHIND) * 30) * 3 * (1 - prog(t, C.BEHIND, .6)) : 0;
  X.dL = `rotate(${kn.toFixed(2)}deg)`; X.dR = `rotate(${(-kn).toFixed(2)}deg)`;
  X.keys = t > C.KEYS - .1 ? `rotate(${(5 * Math.sin((t - C.KEYS) * 9) * (1 - prog(t, C.KEYS, 1.2))).toFixed(2)}deg)` : '';
  // J: blink, and the seat is taken; then the prices flicker faster and faster
  const bl = prog(t, C.BLINK - .05, .14) * (1 - prog(t, C.BLINK + .2, .14));
  $('blinkT').style.height = $('blinkB').style.height = (960 * io(bl)).toFixed(0) + 'px';
  const tk = t >= C.TAKEN - .1; const gw = WIN[3]; gw.querySelector('.em').style.opacity = tk ? '1' : '0'; gw.querySelector('.gl').style.opacity = tk ? '0' : '1';
  gw.style.boxShadow = tk ? 'inset 0 0 0 5px #0f3a4c' : `inset 0 0 0 5px #e9b04a,0 0 ${(40 + 25 * Math.sin(t * 6)).toFixed(0)}px rgba(255,213,107,.9)`;
  gw.style.background = tk ? 'linear-gradient(180deg,#bfe8f2,#7fb7c9)' : '';
  X.bus = `translateY(${(3 * Math.sin(t * 9)).toFixed(1)}px)`;
  const frz = t >= C.NOPERSON - .05, sp = frz ? 0 : 1 + 6 * prog(t, C.CHANGING - .3, 1.6);
  WT.forEach((d, i) => { const tt = frz ? C.NOPERSON : t; const v = Math.round(50 + 40 * noise(tt * sp * .9 + i * 1.7 + (frz ? 0 : t * sp))); const pv = d.lastChild;
    pv.textContent = v + '\u00a2'; pv.style.color = frz ? '#dbe6ee' : (noise(t * sp + i) > 0 ? '#5be3a0' : '#ff8a8a'); });
  X.wall = !frz && t > C.CHANGING ? `translate(${(3 * Math.sin(t * 37)).toFixed(1)}px,${(2 * Math.sin(t * 29)).toFixed(1)}px)` : '';
  // L, M, N: the steps light up; the radar; the false gaps go; both sides in, the gap closes
  [['s1', C.ST1, C.ST2], ['s2', C.ST2, C.ST3], ['s3', C.ST3, C.P17]].forEach(([id, a, b]) => $(id).classList.toggle('on', t >= a - .05 && t < b - .05));
  const sx = ((t - C.ST1) * 420) % 1100 - 80; $('scan').style.left = sx.toFixed(0) + 'px'; $('scan').style.opacity = t > C.ST1 && t < C.TWOD ? '1' : '0';
  LT.forEach((d, i) => { const hit = (i === 1 || i === 10) && t >= C.TWOD - .05; const v = i === 1 ? (hit ? 'YES 37\u00a2' : Math.round(50 + 40 * noise(t * 1.6 + i)) + '\u00a2')
      : i === 10 ? (hit ? 'NO 58\u00a2' : Math.round(50 + 40 * noise(t * 1.6 + i)) + '\u00a2') : Math.round(50 + 40 * noise(t * 1.6 + i * 1.3)) + '\u00a2';
    const pv = d.lastChild; pv.textContent = v; d.classList.toggle('hit', hit);
    const near = Math.abs((d.offsetLeft + 106) - sx) < 110 && t < C.TWOD; pv.style.color = hit ? '#ffd56b' : near ? '#bff3ff' : '#dbe6ee';
    d.style.opacity = hit || t < C.TWOD ? '' : '.45'; });
  $('llink').style.transform = `rotate(${$('llink').dataset.r}deg) scaleX(${out3(prog(t, C.TWOD + .1, .6)).toFixed(3)})`;
  ['m2', 'm3'].forEach((id, i) => { const a = [C.FEES, C.THIN][i]; Q('#' + id + ' s').style.textDecorationLine = t > a + .45 ? 'line-through' : 'none';
    X[id] = t > a + .6 ? `translateX(${(-30 * prog(t, a + .6, .4)).toFixed(1)}px)` : ''; $(id).style.filter = t > a + .6 ? 'saturate(.4) brightness(.7)' : ''; });
  const hole = 5 * (1 - io(prog(t, C.CLOSES - .1, .45))); $('nbh').style.width = hole.toFixed(2) + '%'; $('nbf').style.width = (100 - hole).toFixed(2) + '%';
  $('nbf').textContent = hole < .05 ? 'Gap closed' : 'Both sides in';
  // O: the rocket wobbles; it doesn't matter which way it goes
  X.o0 = `rotate(${(8 * Math.sin(t * 3)).toFixed(2)}deg)`;
  // P, end
  $('flash').style.opacity = (t >= C.NOW - .02 ? .32 * (1 - prog(t, C.NOW - .02, .35)) : 0).toFixed(3);
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = Q('#end .sheen'); const spp = t >= C.URL + .6 ? ((t - C.URL - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = spp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(spp)).toFixed(0)}px) skewX(-18deg)`;
  X.ecta = t >= C.URL ? `scale(${(1 + .05 * Math.max(0, Math.sin((t - C.URL - .9) * 3.2)) * (t > C.URL + .9 ? 1 : 0)).toFixed(3)})` : '';
  apply(t);
  drawPapi(t);
  // the scene makes room for Papi: up for his card, to the right for his whole body on the left
  const sc = 1 - .48 * io(sqCard) - .24 * io(sqSide);
  const W = $('W'); W.style.transformOrigin = sqSide > sqCard ? '1040px 560px' : '540px 250px';
  W.style.transform = sc < .9999 ? `scale(${sc.toFixed(4)})` : '';
  // captions: Leo's are hidden under the hook (the picture says it), all are hidden under the closing line and the end card
  const hideAll = t >= C.P18 - .1;
  const c = hideAll ? null : TL.caps.find(x => t >= x.t0 && t < x.t1 && !(x.who === 'N' && t < C.ITIS - .1));
  const capEl = $('cap');
  if (!c) capEl.style.opacity = '0';
  else {
    const key = c.t0.toFixed(3);
    if (key !== capKey) { cap.innerHTML = c.w.map(w => `<span class="w${w.k ? ' k' : ''}">${w.w}</span>`).join(''); cap.classList.toggle('p', c.who === 'P'); capKey = key; }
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
