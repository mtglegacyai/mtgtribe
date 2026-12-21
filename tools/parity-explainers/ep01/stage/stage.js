/* Parity explainer 1: the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame. */
(() => {
const VAR = new URLSearchParams(location.search).get('v') || 'mtg';
const TL = window.TLS[VAR]; if (!TL) throw new Error('no timeline for ' + VAR);
const C = new Proxy(TL.cue, { get: (o, k) => { if (!(k in o)) throw new Error('missing cue ' + String(k)); return o[k]; } });
window.TL = TL;
const $ = id => { const e = document.getElementById(id); if (!e) throw new Error('missing #' + id); return e; };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const out3 = p => 1 - Math.pow(1 - p, 3), io = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const back = p => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
const prog = (t, a, d) => cl((t - a) / d);

/* ---------- Parity's mark ---------- */
const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
  'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
  'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s, pre) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}">` + P.map((d, i) =>
  `<path id="${pre}${i}" d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 58, 'h'); mark('pmkm', 170, 'p'); mark('emk', 260, 'e');

/* ---------- variant texts ---------- */
if (VAR !== 'mtg') $('addr').style.display = 'none';
if (VAR === 'site') {    // his Parity page itself (MTG, 19 Dec 2026): the viewer is already there: the page's own Join button, no address
  $('elead').textContent = 'Keep scrolling: it\u2019s all explained right here.';
  $('ectat').textContent = 'Join Parity Now';
  $('ewho').textContent = 'Register and create your account';
}
if (VAR === 'neutral') {
  $('elead').textContent = 'Ask the person who shared this video:';
  $('ectat').textContent = 'Show Me, Step By Step';
}

/* ---------- generated pieces ---------- */
const people = $('people');
for (let i = 0; i < 12; i++) { const d = document.createElement('i'); d.className = 'pp'; d.style.left = (20 + i * 68) + 'px'; d.style.top = (70 + (i % 2) * 30) + 'px'; people.appendChild(d); }
const crowd = $('crowd'), CD = [];
const CCOL = ['#5e9ba9', '#2a5c8f', '#99b79d', '#e9bd66', '#7fd3e0'];
for (let r = 0; r < 5; r++) for (let c = 0; c < 12; c++) {
  const d = document.createElement('i'); d.className = 'dot'; const k = r * 12 + c;
  d.style.background = CCOL[(k * 7) % 5]; crowd.appendChild(d);
  CD.push({ d, x: 40 + c * 74 + (r % 2) * 20, y: 30 + r * 72, k });
}
const many = $('manyd'), MD = [];
for (let r = 0; r < 8; r++) for (let c = 0; c < 20; c++) {
  const d = document.createElement('i'); d.className = 'dot'; d.style.width = d.style.height = '12px'; d.style.margin = '-6px 0 0 -6px';
  d.style.background = CCOL[(r * 20 + c) * 3 % 5]; d.style.left = (12 + c * 21.6) + 'px'; d.style.top = (14 + r * 18) + 'px'; many.appendChild(d); MD.push(d);
}
const crs = [$('cra'), $('crb')], CRD = [[], []];
crs.forEach((box, j) => { for (let i = 0; i < 10; i++) { const d = document.createElement('i'); d.className = 'pp'; d.style.width = d.style.height = '44px';
  d.style.left = (i % 5) * 72 + 'px'; d.style.top = (Math.floor(i / 5) * 58 + 26) + 'px'; d.style.transform = 'scale(.8)'; box.appendChild(d); CRD[j].push(d); } });

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? $(id) : id, a, b, type, din: o.din || .42, dout: o.dout || .3, base: o.base || '' });
const X = {};   // extra transforms set by the custom drawing below

// A: the hook (shown from frame 0, it is the preview)
const GO = .42;                 // a scene starts leaving this long before the next one arrives: never two scenes at once
const A_OUT = C.P1 - GO;
on('hk1', -1, A_OUT, 'up'); on('hk2', -1, A_OUT, 'slam'); on('hk3', -1, A_OUT, 'up'); on('tag', -1, A_OUT, 'pop');
// B
const B_OUT = C.CALLED - GO;
on('qc1', C.Q1, B_OUT, 'left'); on('qc2', C.Q2, B_OUT, 'right'); on('qc3', C.Q3, B_OUT, 'left');
on('bil', C.BIL, B_OUT, 'slam');
on('nmring', C.CALLED, C.P3 - GO, 'ring'); on('nm', C.CALLED, C.P3 - GO, 'slam');
on('how', C.HOW, C.P3 - GO, 'up');
// C: the market card
const C_OUT = C.P5 - GO;
on('mc', C.P3, C_OUT, 'up', { din: .5 });
on(document.querySelector('#mc .q'), C.P3 + .5, null, 'up');
people.querySelectorAll('.pp').forEach((d, i) => on(d, C.P3 + .25 + i * .07, C.TWO - .2, 'pop'));
on('buy', C.BUY, C.TWO - .2, 'left'); on('sell', C.SELL, C.TWO - .2, 'right');
on('two', C.TWO, null, 'up'); on('by', C.YES, null, 'pop'); on('bn', C.NO, null, 'pop');
on('ruler', C.ZERO - .45, C.RIGHT - .12, 'fade');
on(document.querySelector('#ruler .t0'), C.ZERO, null, 'pop'); on(document.querySelector('#ruler .t1'), C.DOLLAR, null, 'pop');
on('outr', C.RIGHT, null, 'left'); on('outw', C.WRONG, null, 'left'); on('coin', C.RPAY - .35, null, 'coin', { din: .55 });
// D: the crowd's best guess
const D_OUT = C.P6 - GO;
on('clever', C.CLEVER, D_OUT, 'pop');
CD.forEach(o => on(o.d, C.P5 + .9 + (o.k % 12) * .03 + Math.floor(o.k / 12) * .05, C.S70 + .05, 'pop', { dout: .2 }));
on('ypr', C.S70 - .05, D_OUT, 'pop');
on('gaugesvg', C.PCT, D_OUT, 'pop'); on('gauge', C.PCT, D_OUT, 'pop');
// E: like a weather forecast
const E_OUT = C.P7 - GO;
on('fc', C.P6, E_OUT, 'left'); on(document.querySelector('#fc .v'), C.RAIN70, null, 'slam');
on('mk2', C.RAIN70 + .25, E_OUT, 'right');
on('one', C.ONE, C.MOVES - .1, 'up'); on('many', C.THOUSANDS, C.MOVES - .1, 'up');
MD.forEach((d, i) => on(d, C.THOUSANDS + ((i * 37) % 160) / 160 * 1.0, C.MOVES - .1, 'pop', { din: .25 }));
on('spark', C.MOVES, E_OUT, 'fade'); on('live', C.MOVES, E_OUT, 'pop'); on('news', C.NEWS, E_OUT, 'up');
// F: the example
const F_OUT = C.P10 - GO;
on('ex', C.P7, F_OUT, 'up', { din: .5 });
on(document.querySelector('#ex .q'), C.P7 + .3, null, 'up');
on('chart', C.E70 - .2, null, 'fade'); on('exy', C.E70, null, 'pop'); on('exn', C.E70 + .3, null, 'pop');
on('clouds', C.CLOUDS - .1, null, 'clouds', { din: 1.4 });
document.querySelectorAll('#buys .chip').forEach((d, i) => on(d, C.BUYYES + i * .16, C.RAINS - .12, 'pop'));
on('stamp', C.RAINS, C.SELLANY - .12, 'up'); on('sellany', C.SELLANY, null, 'up'); on('rain', C.RAINS - .2, null, 'fade', { din: .6 });
// G: almost anything
const G_OUT = C.P11 - GO;
on('any', C.P10, G_OUT, 'up');
[['ti1', C.ANY], ['ti2', C.ELEC], ['ti3', C.SPORTS], ['ti4', C.ECON], ['ti5', C.CRYPTO], ['ti6', C.AWARD]].forEach(([id, a]) => on(id, a, G_OUT, 'pop'));
// H: not new
const H_OUT = C.P12 - GO;
on('notnew', C.P11, H_OUT, 'up'); on('year', C.Y1988 - .95, H_OUT, 'slam');
on('iowa', C.IOWA, H_OUT, 'up'); on('fore', C.FORE, H_OUT, 'left'); on('polls', C.POLLS, H_OUT, 'left');
// I: the big names
const I_OUT = C.P13 - GO;
on('names', C.P12, I_OUT, 'up'); on('pl1', C.KAL, I_OUT, 'left'); on(document.querySelector('#pl1 .chip'), C.REG, null, 'pop');
on('pl2', C.POLY, I_OUT, 'right'); on(document.querySelector('#pl2 .chip'), C.CHAIN, null, 'pop'); on('tens', C.TENS, I_OUT, 'slam');
// J: never notice
const J_OUT = C.P14 - GO;
on(document.querySelector('#nv .em'), C.P13, J_OUT, 'pop'); on(document.querySelector('#nv .l1'), C.P13 + .15, J_OUT, 'up'); on(document.querySelector('#nv .l2'), C.NOTICE - .1, J_OUT, 'slam');
// K: two prices
const K_OUT = C.CLOSE - .05;
on('sameq', C.P14, K_OUT, 'up'); on('ca', C.P14 + .3, K_OUT, 'left'); on('cb', C.P14 + .45, K_OUT, 'right');
CRD.forEach(a => a.forEach((d, i) => on(d, C.OWN + i * .05, null, 'pop', { din: .3 })));
on('ownl', C.OWN, K_OUT, 'up'); on('pxa', C.A41, null, 'slam'); on('pxb', C.B55, null, 'slam');
on('s1', C.S96, null, 'pop'); on('s2', C.FULL, null, 'pop'); on('sum', C.S96 - .05, K_OUT, 'fade');
on('gap', C.GAPW - .1, C.FIND - .15, 'up');
// L: milliseconds, Find Check Act, Parity
const L_OUT = C.P17 - GO;
on('msx', C.MS - .05, L_OUT, 'pop');
on('st1', C.FIND, L_OUT, 'left'); on('st2', C.CHECK, L_OUT, 'left'); on('st3', C.ACT, L_OUT, 'left');
on('pmk', C.PARITY - .1, L_OUT, 'pop', { din: .55 });
// M: recap
const M_OUT = C.P18 - GO;
on('knw', C.KNOW - .1, M_OUT, 'up'); on('rc1', C.TURNS, M_OUT, 'left'); on('rc2', C.SHOWS, M_OUT, 'left'); on('rc3', C.SHOWS + 1.3, M_OUT, 'left');
// N: the line
on(document.querySelector('#fin .l1'), C.P18, C.CTA - .25, 'up'); on(document.querySelector('#fin .l2'), C.NOW - .05, C.CTA - .25, 'slam');
// end card
const ECTA = C.CTA - .25;
on(document.querySelector('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(document.querySelector('#end .word'), C.CTA + .05, null, 'up');
on(document.querySelector('#end .ask'), C.CTA + .2, null, 'up'); on('elead', C.STEP - .5, null, 'up');
on('ecta', C.URL - .05, null, 'slam'); on('ewho', C.URL + 1.1, null, 'up'); on(document.querySelector('#end .risk'), C.URL + .6, null, 'fade');
document.querySelectorAll('#end .fg').forEach((d, i) => on(d, C.URL + .3 + i * .07, null, 'fg' + i, { din: .45 }));

function apply(t) {
  for (const s of S) {
    const { el, a, b, type, din, dout } = s;
    if (t < a - 1e-4 || (b != null && t >= b + dout)) { el.style.opacity = '0'; continue; }   // opacity, never visibility: a child can not outshine its card
    const p = a < 0 ? 1 : prog(t, a, din), q = b == null ? 0 : prog(t, b, dout);
    let op = out3(p), sc = 1, x = 0, y = 0, rot = 0, extra = '';
    switch (type) {
      case 'pop': sc = .55 + .45 * back(p); break;
      case 'up': y = 56 * (1 - out3(p)); break;
      case 'left': x = -90 * (1 - out3(p)); break;
      case 'right': x = 90 * (1 - out3(p)); break;
      case 'slam': sc = 1 + .45 * (1 - out3(p)); break;
      case 'fade': break;
      case 'ring': sc = .6 + .4 * out3(p); op = out3(p) * (1 - .55 * prog(t, a + .6, .8)); break;
      case 'coin': y = -560 * (1 - back(p)); rot = 360 * (1 - out3(p)); op = cl(p * 4); break;
      case 'clouds': x = -900 * (1 - out3(p)) + 30 * Math.sin(t * .6); op = .9 * out3(p); y = 0; break;
      default:
        if (type.startsWith('fg')) {   // the four fingers fly in from their side, then keep tapping toward the button
          const k = +type[2], dir = [[0, -1], [0, 1], [-1, 0], [1, 0]][k], tap = 10 * Math.max(0, Math.sin((t - a) * 6.2 - k * .6));
          const d = 260 * (1 - out3(p)) - tap; x = -dir[0] * d; y = -dir[1] * d; sc = .7 + .3 * back(p);
        }
    }
    if (q > 0) { op *= 1 - q; sc *= 1 - .05 * q; y -= 26 * q; }
    el.style.opacity = op.toFixed(3);
    el.style.transform = `${s.base} translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${sc.toFixed(4)}) rotate(${rot.toFixed(1)}deg) ${X[el.id] || ''}`;
  }
}

/* ---------- the background network ---------- */
const net = $('net'), nx = net.getContext('2d'), NODES = [];
let sd = 77; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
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

/* ---------- small helpers for the custom pieces ---------- */
const noise = s => Math.sin(s * 1.7) * .5 + Math.sin(s * 3.1 + 1.3) * .3 + Math.sin(s * 7.3 + .4) * .2;
const yv = v => 324 - v / 100 * 288;
const rainc = $('rain').getContext('2d'), DROPS = [];
for (let i = 0; i < 90; i++) DROPS.push({ x: rnd() * 920, sp: 900 + rnd() * 600, ph: rnd() * 1200, l: 26 + rnd() * 30 });
const cap = document.querySelector('#cap .ln'); let capKey = '';

function R(t) {
  // background: a little quieter under "never notice" and the end card
  const dim = 1 - .55 * (prog(t, C.P13 - .2, .4) * (1 - prog(t, C.P14 - .1, .4))) - .3 * prog(t, ECTA, .5);
  drawNet(t, dim);
  $('prog').firstChild.style.transform = `scaleX(${cl(t / TL.T).toFixed(4)})`;
  // A: the price tag swings and its digits roll
  $('tag').style.transformOrigin = '50% 0';
  X.tag = `rotate(${(7 * Math.sin(t * 2.2)).toFixed(2)}deg)`;
  $('tagtx').textContent = t < .05 ? '?\u00a2' : (Math.floor(t * 14) % 3 === 0 ? '?\u00a2' : (10 + Math.floor((t * 37) % 89)) + '\u00a2');
  // C: prices on the buttons
  $('byp').textContent = t >= C.PRICE ? '?\u00a2' : ''; $('bnp').textContent = t >= C.PRICE + .15 ? '?\u00a2' : '';
  document.querySelector('#ruler .bar').style.transform = `scaleX(${out3(prog(t, C.ZERO - .45, .9)).toFixed(3)})`;
  $('outw').style.filter = t >= C.NOTHING ? `grayscale(${prog(t, C.NOTHING, .3).toFixed(2)}) brightness(${(1 - .3 * prog(t, C.NOTHING, .3)).toFixed(2)})` : '';
  // D: the crowd flows into one price, the gauge fills
  const cv = io(prog(t, C.CROWD, Math.max(.6, C.S70 - C.CROWD)));
  for (const o of CD) {
    const tx = 450, ty = 480, jig = 6 * Math.sin(t * 3 + o.k);
    o.d.style.left = (o.x + (tx - o.x) * cv + jig * (1 - cv)).toFixed(1) + 'px'; o.d.style.top = (o.y + (ty - o.y) * cv).toFixed(1) + 'px';
  }
  $('ypv').textContent = Math.round(70 * out3(prog(t, C.S70, .55))) + '\u00a2';
  X.ypr = `translateY(${(-420 * io(prog(t, C.PCT - .15, .5))).toFixed(1)}px)`;
  const gp = out3(prog(t, C.PCT, Math.max(.6, C.PERCENT - C.PCT + .5)));
  $('garc').setAttribute('stroke-dasharray', `${(1257 * .7 * gp).toFixed(1)} 1257`); $('gpct').textContent = Math.round(70 * gp) + '%';
  // E: the market moves with the news
  if (t >= C.MOVES - .1) {
    const N = 60, pts = [], t0 = t - C.MOVES;
    for (let i = 0; i < N; i++) {
      const tt = t - (N - 1 - i) * .09; let v = 70 + 4 * noise(tt * 1.4);
      if (tt > C.NEWS + .2) v += 7 * out3(prog(tt, C.NEWS + .2, .6));
      pts.push([i / (N - 1) * 860 + 20, 170 - (v - 55) * 5.2]);
    }
    const show = Math.max(2, Math.round(N * cl(t0 / 1.2)));
    const pp = pts.slice(N - show);
    $('spk').setAttribute('d', 'M' + pp.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L'));
    const L = pts[N - 1]; $('spd').setAttribute('cx', L[0]); $('spd').setAttribute('cy', L[1]);
    const lv = Math.round(70 + 4 * noise(t * 1.4) + (t > C.NEWS + .2 ? 7 * out3(prog(t, C.NEWS + .2, .6)) : 0));
    $('spn').textContent = lv + '\u00a2'; $('spn').setAttribute('x', Math.min(L[0] - 40, 800)); $('spn').setAttribute('y', Math.max(34, L[1] - 22));
    $('mk2v').textContent = lv + '\u00a2'; $('mk2p').textContent = lv + '%';
  } else { $('mk2v').textContent = '70\u00a2'; $('mk2p').textContent = '70%'; }
  // F: the chart, the clouds, the rain, the result
  const c0 = C.E70 - .2, c1 = C.RAINS + .2;
  if (t >= c0) {
    const pts = [], n = 80, f = cl((t - c0) / (c1 - c0));
    for (let i = 0; i <= Math.round(n * f); i++) {
      const tt = c0 + (c1 - c0) * i / n; let v = 70 + 1.6 * noise(tt * 2);
      v += 15 * io(prog(tt, C.CLIMB - .2, Math.max(.8, C.E85 - C.CLIMB + .5)));
      pts.push([i / n * 790 + 20, yv(v)]);
    }
    if (t >= C.YPAY) pts.push([812, yv(70 + 15 + 15 * out3(prog(t, C.YPAY, .5)))]);
    $('cpath').setAttribute('d', 'M' + pts.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L'));
    const L = pts[pts.length - 1]; $('cdot').setAttribute('cx', L[0]); $('cdot').setAttribute('cy', L[1]);
  } else $('cpath').setAttribute('d', '');
  const up = out3(prog(t, C.CLIMB, Math.max(.8, C.E85 - C.CLIMB + .5)));
  if (t < C.YPAY) { $('exyv').textContent = Math.round(70 + 15 * up) + '\u00a2'; }
  else { $('exyv').textContent = '$1.00'; }
  if (t < C.NPAY) $('exnv').textContent = Math.round(30 - 15 * up) + '\u00a2'; else $('exnv').textContent = '$0';
  X.exy = t >= C.YPAY ? `scale(${(1 + .08 * Math.sin(Math.PI * prog(t, C.YPAY, .4))).toFixed(3)})` : '';
  $('exy').style.boxShadow = t >= C.YPAY ? `inset 0 0 0 4px #ffd56b,0 0 ${Math.round(40 * prog(t, C.YPAY, .3))}px rgba(255,213,107,.6)` : '';
  $('exn').style.filter = t >= C.NPAY ? `grayscale(${prog(t, C.NPAY, .3).toFixed(2)}) brightness(${(1 - .35 * prog(t, C.NPAY, .3)).toFixed(2)})` : '';
  rainc.clearRect(0, 0, 920, 1120);
  if (t >= C.RAINS - .2) {
    const a = cl((t - C.RAINS + .2) / .6) * (1 - prog(t, C.P10 - .3, .3));
    rainc.strokeStyle = `rgba(170,215,240,${(.55 * a).toFixed(3)})`; rainc.lineWidth = 3; rainc.lineCap = 'round';
    for (const d of DROPS) { const y = ((t - C.RAINS) * d.sp + d.ph) % 1200 - 60; rainc.beginPath(); rainc.moveTo(d.x, y); rainc.lineTo(d.x - 6, y + d.l); rainc.stroke(); }
  }
  // H: the year rolls back
  $('year').textContent = String(2026 - Math.round(38 * io(prog(t, C.Y1988 - .9, 1.1))));
  // K/L: the gap closes in milliseconds
  X.gap = `translateY(${(-420 * io(prog(t, C.CLOSE - .1, .45))).toFixed(1)}px)`;
  const hole = 4 * (1 - io(prog(t, C.CLOSE + .25, .35)));
  document.querySelector('#gap .hole').style.width = hole.toFixed(2) + '%';
  document.querySelector('#gap .fill').style.width = (100 - hole).toFixed(2) + '%';
  document.querySelector('#gap .chp').textContent = hole < .05 ? 'Gap closed' : 'The price gap: 4\u00a2';
  document.querySelector('#gap .note').style.opacity = (1 - prog(t, C.CLOSE - .1, .3)).toFixed(2);
  // N, end
  $('flash').style.opacity = (t >= C.NOW - .02 ? .32 * (1 - prog(t, C.NOW - .02, .35)) : 0).toFixed(3);
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = document.querySelector('#end .sheen'); const sp = t >= C.URL + .6 ? ((t - C.URL - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = sp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(sp)).toFixed(0)}px) skewX(-18deg)`;
  X.ecta = t >= C.URL ? `scale(${(1 + .05 * Math.max(0, Math.sin((t - C.URL - .9) * 3.2)) * (t > C.URL + .9 ? 1 : 0)).toFixed(3)})` : '';
  apply(t);
  // captions (hidden under the hook, "never notice", the closing line and the end card: the picture says it there)
  const hideCap = t < C.P1 - .1 || (t >= C.P13 - .1 && t < C.P14 - .1) || t >= C.P18 - .1;
  const c = hideCap ? null : TL.caps.find(x => t >= x.t0 && t < x.t1);
  const capEl = $('cap');
  if (!c) { capEl.style.opacity = '0'; }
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

window.QA = () => {   // visible text that leaves the frame or its line
  const bad = [];
  document.querySelectorAll('#stage *').forEach(e => {
    if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    const st = getComputedStyle(e); let p = e, vis = true;
    while (p && p.id !== 'stage') { const s = getComputedStyle(p); if (+s.opacity < .05 || s.display === 'none') { vis = false; break; } p = p.parentElement; }
    if (!vis) return;
    const rg = document.createRange(); rg.selectNodeContents(e); const r = rg.getBoundingClientRect();
    if (r.width === 0) return;
    if (r.left < 30 || r.right > 1050 || r.top < 30 || r.bottom > 1890) bad.push([e.id || e.className || e.tagName, Math.round(r.left), Math.round(r.right), Math.round(r.top), Math.round(r.bottom), e.textContent.trim().slice(0, 30)]);
    if (st.whiteSpace === 'nowrap' && e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0) bad.push(['overflow', e.id || e.className, e.scrollWidth, e.clientWidth]);
  });
  return bad;
};
document.fonts.ready.then(() => { R(0); window.READY = true; });
})();
