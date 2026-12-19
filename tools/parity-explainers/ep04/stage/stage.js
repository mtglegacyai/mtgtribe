/* Parity explainer 4 (the compensation plan): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame.
   The engine (registry, Papi, background, captions) is episodes 2 and 3's. New here: the team network (you, 10, 100, 1,000 lights, drawn in
   #team), the math written out as it is said, the running team count and the per-level amounts, the candle, the skyline, the night clock.
   Every amount is MTG's example at Parity's own $100 example number, labelled EXAMPLE ONLY on screen from the example to the honest line. */
(() => {
const VAR = window.VAR || 'mtg';
const TL = window.TLS[VAR]; if (!TL) throw new Error('no timeline');
const C = new Proxy(TL.cue, { get: (o, k) => { if (!(k in o)) throw new Error('missing cue ' + String(k)); return o[k]; } });
window.TL = TL;
const $ = id => { const e = document.getElementById(id); if (!e) throw new Error('missing #' + id); return e; };
const Q = sel => { const e = document.querySelector(sel); if (!e) throw new Error('missing ' + sel); return e; };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const out3 = p => 1 - Math.pow(1 - p, 3), io = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
const back = p => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); };
const prog = (t, a, d) => cl((t - a) / d);
const lerp = (a, b, p) => a + (b - a) * p;
const fmt = n => Math.round(n).toLocaleString('en-US');
const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
  'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
  'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}">` + P.map((d, i) => `<path d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 58); mark('emk', 200);
let sd = 77; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;

/* ---------- generated pieces ---------- */
const SKY = [300, 430, 250, 520, 360, 470, 230, 400, 280].map((hgt, i) => {
  const d = document.createElement('div'); d.className = 'bd'; d.style.height = hgt + 'px';
  for (let y = 30; y < hgt - 40; y += 54) for (let x = 14; x < 80; x += 32) if (rnd() < .62) { const w = document.createElement('i'); w.style.left = x + 'px'; w.style.top = y + 'px'; d.appendChild(w); }
  if (i === 3) { const c = document.createElement('div'); c.className = 'crane'; d.appendChild(c); }
  $('sky').appendChild(d); return d; });
const CANDLES = [];
{ const mk = (x, y, main) => { const d = document.createElement('div'); d.className = 'cd' + (main ? ' main' : ''); d.style.left = x + 'px'; d.style.top = y + 'px';
    d.innerHTML = '<div class="gl"></div><div class="wax"></div><div class="wick"></div><div class="fl"></div>'; $('cand').appendChild(d); return d; };
  CANDLES.push(mk(450, 140, true));
  for (let r = 0; r < 2; r++) for (let i = 0; i < 5; i++) CANDLES.push(mk(450 + (i - 2) * 170, 470 + r * 230, false)); }
const STARS = [];
for (let i = 0; i < 46; i++) { const s = document.createElement('i'); s.className = 'st'; s.style.left = (rnd() * 1080) + 'px'; s.style.top = (rnd() * 1300) + 'px';
  const z = 2 + rnd() * 5; s.style.width = s.style.height = z + 'px'; $('night').appendChild(s); STARS.push([s, rnd() * 6.28, .6 + rnd() * 1.6]); }
{ let d = 'M0 150'; for (let x = 0; x <= 800; x += 20) d += ` L${x} ${(150 + 62 * Math.sin(x / 61) * Math.cos(x / 137) + 26 * Math.sin(x / 23)).toFixed(1)}`; $('spark').setAttribute('d', d); }
const SPARK = $('spark'); const SPL = SPARK.getTotalLength(); SPARK.style.strokeDasharray = SPL; SPARK.style.strokeDashoffset = SPL;

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? (id.startsWith('#') || id.includes(' ') || id.startsWith('.') ? Q(id) : $(id)) : id, a, b, type, din: o.din || .42, dout: o.dout || .3 });
const X = {};
const GO = .42;
// A: the hook (frame 0 is the preview: IT ALL STARTS WITH 10 PEOPLE, 10 -> 1,110?)
const A_OUT = C.P2 - GO;
on('ahead', -1, C.K1110 - .3, 'fade'); on('anum', -1, A_OUT, 'slam'); on('alab', -1, A_OUT, 'up'); on('atz', -1, C.K1110 - .2, 'up');
on('asm', C.SMALL - .25, A_OUT, 'up'); on('abg', C.BIG1 - .3, A_OUT, 'up');
// B: for the builders
const B_OUT = C.P3 - GO;
on('b1', C.P2 - .1, B_OUT, 'up'); on('b2', C.BUILD - .2, B_OUT, 'slam'); on('b3', C.PIC - .35, B_OUT, 'up'); on('b4', C.OKAY - .55, B_OUT, 'up');
on('sky', C.P2 - .1, B_OUT, 'fade');
// C: the plan, and the two rules
const C_OUT = C.P5 - GO;
on('c0', C.P3 - .1, C_OUT, 'pop'); on('plan', C.NINE - .45, C_OUT, 'up');
on('ctg', C.OPT - .2, C_OUT, 'fade', { din: .2 }); on('cg1', C.OPT - .15, null, 'pop'); on('cg2', C.DAILY - .15, null, 'pop'); on('cg3', C.DEEP - .35, null, 'pop');
on('cl1', C.NINE - .2, null, 'left'); on('cl2', C.FOUR - .2, null, 'left'); on('cl3', C.TWO - .2, null, 'left');
on('r1', C.EARN - .35, C_OUT, 'up'); on('r2', C.NEVER - .2, C_OUT, 'up'); on('qual', C.QUAL - .2, C_OUT, 'slam');
// D: the example number
const D_OUT = C.P6 - GO;
on('d0', C.P5 - .1, D_OUT, 'pop'); on('d1', C.HUND5 - .2, D_OUT, 'slam'); on('d2', C.HUND5 + .35, D_OUT, 'up'); on('d3', C.PNUM - .7, D_OUT, 'pop');
on('d4', C.REAL5 - .3, D_OUT, 'fade'); on('d5', C.REAL5 - .2, D_OUT, 'up');
on('exo', C.SHOWS - .2, C.P15 - .3, 'pop');
// E: level 1
const E_OUT = C.P7 - GO;
on('t1', C.LV1 - .2, E_OUT, 'pop'); on('k1c', C.TIMES6 - .55, E_OUT, 'up'); on('k1b', C.NINE6 - .2, null, 'slam');
on('lg1', C.NINETY, null, 'pop');
// F: the candle
const F_OUT = C.P8 - GO;
on('f0', C.P7 - .1, F_OUT, 'pop'); on('cand', C.CANDLE - .35, F_OUT, 'fade'); on('f1', C.SHRINK - .45, F_OUT, 'up'); on('f2', C.ROOM - .25, F_OUT, 'up');
// G: level 2
const G_OUT = C.P9 - GO;
on('t2', C.LV2 - .2, G_OUT, 'pop'); on('k2c', C.TIMES8 - .55, G_OUT, 'up'); on('k2b', C.FOUR8 - .2, null, 'slam'); on('lg2', C.FOURH, null, 'pop');
// H: level 3
const H_OUT = C.P10 - GO;
on('t3', C.LV3 - .2, H_OUT, 'pop'); on('k3c', C.TIMES9 - .55, H_OUT, 'up'); on('k3b', C.TWO9 - .2, null, 'slam'); on('lg3', C.TWOK, null, 'pop');
// I: read that again
const I_OUT = C.P11 - GO;
on('i0', C.P10 - .1, I_OUT, 'pop'); on('ism', C.SMALLEST - .2, I_OUT, 'pop'); on('ibg', C.BIGGEST - .25, I_OUT, 'slam'); on('iwh', C.WHERE10 - .35, I_OUT, 'up');
// J: all together
const J_OUT = C.P12 - GO;
on('j0', C.P11 - .1, J_OUT, 'pop'); on('jsum', C.NINETY11 - .35, J_OUT, 'up');
on('jr1', C.NINETY11 - .15, null, 'left'); on('jr2', C.PLUS1 - .1, null, 'left'); on('jr3', C.PLUS2 - .1, null, 'left');
on('jtot', C.THATS - .1, J_OUT, 'slam', { din: .5 }); on('jteam', C.TEAM - .25, J_OUT, 'up'); on('jyou', C.INTRO11 - .3, J_OUT, 'up');
// K: the secret is teaching
const K_OUT = C.P13 - GO;
on('k1', C.P12 - .1, K_OUT, 'up'); on('k2', C.RECRUIT - .35, K_OUT, 'slam'); on('k2s', C.TEACHING - .3, K_OUT, 'fade');
on('k3', C.TEACHING - .1, K_OUT, 'slam'); on('k4', C.EACH - .2, K_OUT, 'slam'); on('kq', C.LEARN - .45, K_OUT, 'up');
// L: go far, go together
const L_OUT = C.P14 - GO;
on('l1', C.FAST - .55, L_OUT, 'left'); on('l2', C.FAR - .45, L_OUT, 'right');
// M: an example, not a promise
const M_OUT = C.P15 - GO;
on('mh', C.P14 - .1, M_OUT, 'up'); on('m1', C.PACE - .45, null, 'left'); on('m2', C.VARIES - .35, null, 'left'); on('m3', C.VARIES + .45, null, 'left');
on('mw', C.WHYB - .2, M_OUT, 'slam');
// N: sleep on that
const ECTA = C.CTA - .25;
on('clock', C.P15 - .1, ECTA, 'pop'); on('n1', C.SLEEP - .1, ECTA, 'up'); on('n2', C.IFCAN - .1, ECTA, 'up');
// end card: this cut's own call to action
const HAS = k => k in TL.cue;
const END = { mtg: ['Go to', 'mtgtribe.com/parity', 'and claim your place', HAS('URL') ? TL.cue.URL - .2 : 0, HAS('CLAIM') ? TL.cue.CLAIM : 0],
  neutral: ['', 'Ask For Your Invitation', 'from the person who shared this video', C.ACT - .15, HAS('PERSON') ? TL.cue.PERSON : 0],
  site: ['Tap any gold Join button', 'Join Parity Now', 'Register, then fund with at least $1,000', HAS('JOIN') ? TL.cue.JOIN - .25 : 0, HAS('REG') ? TL.cue.REG : 0] }[VAR];
$('elead').textContent = END[0]; $('ectat').textContent = END[1]; $('ewho').textContent = END[2];
if (VAR === 'mtg') $('ecta').style.fontSize = '64px';
on(Q('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(Q('#end .word'), C.CTA + .05, null, 'up');
on(Q('#end .ask'), C.START16 - .3, null, 'slam');
if (END[0]) on('elead', C.ACT - .1, null, 'up');
on('ecta', END[3], null, 'slam'); on('ewho', END[4] - .1, null, 'up'); on('emin', C.THEN16 - .15, null, 'up'); on(Q('#end .risk'), C.THEN16 + .6, null, 'fade');
document.querySelectorAll('#end .fg').forEach((d, i) => on(d, END[3] + .3 + i * .07, null, 'fg' + i, { din: .45 }));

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

/* ---------- the team: you, 10, 100, 1,000 ---------- */
const team = $('team'), tx = team.getContext('2d');
const N1 = [], N2 = [], N3 = [];
for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5; N1.push({ a, r: 170 }); }
for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) N2.push({ p: i, a: N1[i].a + (j - 4.5) * .056, r: 300 + (j % 2) * 30 });
for (let k = 0; k < 1000; k++) { const p = Math.floor(k / 10), i = Math.floor(p / 10), j = p % 10, m = k % 10;
  N3.push({ p, a: N1[i].a + ((j * 10 + m) - 49.5) * .00628 + (rnd() - .5) * .004, r: 440 + (m % 3) * 22 + rnd() * 16 }); }
const SCHED = t => t < C.P3
  ? { a1: () => -1, a2: k => C.K1110 + .05 + k * .004, a3: k => C.K1110 + .35 + k * .0008 }
  : { a1: i => C.TENP + i * .09, a2: k => C.TEACH8 + .15 + k * .012, a3: k => C.TEACH9 + .15 + k * .0018 };
function teamView(t) {          // where the team sits and how bright it is, scene by scene
  const fin = (a, d = .35) => out3(prog(t, a, d)), fout = (a, d = .35) => 1 - prog(t, a, d);
  if (t < C.P3) return { al: fout(A_OUT), cx: 540, cy: 1110, s: lerp(.9, .62, io(prog(t, C.K1110, 1))), dim: 1 - .78 * prog(t, C.SMALL - .3, .5), rot: 0 };
  if (t < C.P7) return { al: fin(C.P6 - .25) * fout(E_OUT), cx: 540, cy: 790, s: 1.6, dim: 1, rot: 0 };
  if (t < C.P10) { const s = t < C.TEACH9 - .2 ? lerp(1.6, 1.12, io(prog(t, C.TEACH8 - .2, .9))) : lerp(1.12, .9, io(prog(t, C.TEACH9 - .2, .9)));
    return { al: fin(C.P8 - .3) * fout(H_OUT + 2), cx: 540, cy: 790, s, dim: 1, rot: 0 }; }
  if (t < C.P11) return { al: lerp(1, .32, io(prog(t, C.P10 - .2, .6))), cx: 540, cy: 790, s: .9, dim: 1, rot: 0, pulse: prog(t, C.PEOPLE10 - .2, .3) };
  if (t < C.P12) return { al: .9 * fout(J_OUT), cx: 540, cy: lerp(790, 520, io(prog(t, C.P11 - .3, .7))), s: lerp(.9, .5, io(prog(t, C.P11 - .3, .7))), dim: 1, rot: 0 };
  if (t < C.P13) return { al: 0, cx: 540, cy: 790, s: .85, dim: 1, rot: 0 };
  return { al: fin(C.P13 - .25, .5) * fout(L_OUT), cx: 540, cy: 760, s: .85, dim: 1, rot: (t - C.P13) * .05 };
}
const shown = { n: 0 };
function drawTeam(t) {
  tx.clearRect(0, 0, 1080, 1920);
  const v = teamView(t); if (v.al < .003) { shown.n = 0; return; }
  const sc = SCHED(t), P_ = (ap) => ap < 0 ? 1 : prog(t, ap, .22);
  const pos = (a, r) => [v.cx + Math.cos(a + v.rot) * r * v.s, v.cy + Math.sin(a + v.rot) * r * v.s];
  const p1 = N1.map((n, i) => P_(sc.a1(i))), p2 = N2.map((n, k) => P_(sc.a2(k))), p3 = N3.map((n, k) => P_(sc.a3(k)));
  shown.n = p1.filter(x => x > .5).length + p2.filter(x => x > .5).length + p3.filter(x => x > .5).length;
  tx.save(); tx.globalAlpha = v.al * v.dim;
  // links
  tx.lineWidth = 1; for (let k = 0; k < N3.length; k++) if (p3[k] > 0) { const n = N3[k], m = N2[n.p], [x1, y1] = pos(m.a, m.r), [x2, y2] = pos(n.a, n.r);
    tx.strokeStyle = `rgba(127,211,224,${(.18 * p3[k]).toFixed(3)})`; tx.beginPath(); tx.moveTo(x1, y1); tx.lineTo(x2, y2); tx.stroke(); }
  tx.lineWidth = 2; for (let k = 0; k < N2.length; k++) if (p2[k] > 0) { const n = N2[k], m = N1[n.p], [x1, y1] = pos(m.a, m.r), [x2, y2] = pos(n.a, n.r);
    tx.strokeStyle = `rgba(127,211,224,${(.45 * p2[k]).toFixed(3)})`; tx.beginPath(); tx.moveTo(x1, y1); tx.lineTo(x2, y2); tx.stroke(); }
  tx.lineWidth = 4; for (let i = 0; i < 10; i++) if (p1[i] > 0) { const [x2, y2] = pos(N1[i].a, N1[i].r);
    tx.strokeStyle = `rgba(255,213,107,${(.7 * p1[i]).toFixed(3)})`; tx.beginPath(); tx.moveTo(v.cx, v.cy); tx.lineTo(x2, y2); tx.stroke(); }
  // lights
  const glow = v.pulse ? .5 + .5 * Math.sin((t - C.PEOPLE10) * 7) * v.pulse : 0;
  for (let k = 0; k < N3.length; k++) if (p3[k] > 0) { const [x, y] = pos(N3[k].a, N3[k].r); const r = Math.max(1.6, 4.2 * v.s) * (.4 + .6 * back(p3[k]));
    tx.fillStyle = `rgba(${glow > 0 ? '255,230,160' : '200,245,250'},${((.75 + .25 * glow) * cl(p3[k] * 2)).toFixed(3)})`; tx.beginPath(); tx.arc(x, y, r * (1 + .5 * glow), 0, 6.283); tx.fill(); }
  for (let k = 0; k < N2.length; k++) if (p2[k] > 0) { const [x, y] = pos(N2[k].a, N2[k].r); const r = Math.max(3, 8 * v.s) * (.4 + .6 * back(p2[k]));
    tx.fillStyle = `rgba(127,211,224,${cl(p2[k] * 2).toFixed(3)})`; tx.beginPath(); tx.arc(x, y, r, 0, 6.283); tx.fill(); }
  for (let i = 0; i < 10; i++) if (p1[i] > 0) { const [x, y] = pos(N1[i].a, N1[i].r); const r = Math.max(6, 15 * v.s) * (.4 + .6 * back(p1[i]));
    const g = tx.createRadialGradient(x, y, 0, x, y, r * 2.6); g.addColorStop(0, `rgba(255,213,107,${(.55 * p1[i]).toFixed(3)})`); g.addColorStop(1, 'rgba(255,213,107,0)');
    tx.fillStyle = g; tx.beginPath(); tx.arc(x, y, r * 2.6, 0, 6.283); tx.fill();
    tx.fillStyle = `rgba(255,224,138,${cl(p1[i] * 2).toFixed(3)})`; tx.beginPath(); tx.arc(x, y, r, 0, 6.283); tx.fill(); }
  // you
  const ry = Math.max(16, 34 * v.s), gy = tx.createRadialGradient(v.cx, v.cy, 0, v.cx, v.cy, ry * 3);
  gy.addColorStop(0, 'rgba(255,213,107,.6)'); gy.addColorStop(1, 'rgba(255,213,107,0)'); tx.fillStyle = gy; tx.beginPath(); tx.arc(v.cx, v.cy, ry * 3, 0, 6.283); tx.fill();
  tx.fillStyle = '#ffd56b'; tx.beginPath(); tx.arc(v.cx, v.cy, ry, 0, 6.283); tx.fill();
  tx.fillStyle = '#1d1400'; tx.font = `800 ${Math.round(ry * .62)}px Manrope`; tx.textAlign = 'center'; tx.textBaseline = 'middle'; tx.fillText('YOU', v.cx, v.cy + 1);
  tx.restore();
}

/* ---------- Papi ---------- */
const CARDCLIP = new Set(['find', 'execute', 'calc', 'teach']);
const SKIP = { find: .55, execute: .5, calc: .7, teach: .7 };     // these zoom in after half a second: the card starts on the close up
const SIDE = { x: -190, y: 700, s: 740, m: 'side' };
const CUT = { mindblown: SIDE, shades: SIDE, nod: SIDE, wiggle: SIDE, dance: SIDE, watch: SIDE,
  point: { x: -170, y: 1300, s: 620, m: 'scene' }, bye: { x: 300, y: 1440, s: 480, m: 'scene' } };
const PL = TL.papi.map(d => ({ ...d, card: CARDCLIP.has(d.name), n: Math.round(d.len * 24) }));
for (let i = 0; i < PL.length; i++) {
  const d = PL[i]; if (d.card) continue;
  for (const c of PL) if (c.card && c.at < d.at && c.out > d.at - .3) { c.out = Math.max(c.at + 1.08, Math.min(c.out, d.at - .25)); d.at = Math.max(d.at, c.out + .15); }
}
window.PAPI = PL;
const pcard = $('pcard'), pcimg = $('pcimg'), pcut = $('pcut'), psimg = $('psimg'), pshadow = $('pshadow'), peek = $('peek'), peekimg = $('peekimg');
const fpath = (n, f) => `papi-frames/${n}/${String(f).padStart(4, '0')}.webp`;
let curC = '', curS = '';
function clipTime(d, t) {
  let ct = t - d.at + (SKIP[d.name] || 0);
  const L = d.len - .05;
  if (ct > L && (d.name === 'bye' || d.name === 'dance' || d.name === 'shades' || d.name === 'watch')) { const per = 2 * (L - 2.2); const r = (ct - L) % per; ct = r < per / 2 ? L - r : 2.2 + (r - per / 2); }
  return ct;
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
    const src = fpath(card.name, frameOf(card, clipTime(card, t)));
    if (src !== curC) { pcimg.src = src; curC = src; }
    const pin = prog(t, card.at - .02, .45), pout = prog(t, card.out, .3), bob = 6 * Math.sin((t - card.at) * 2.4);
    pcard.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
    pcard.style.transform = `translateY(${(bob + 260 * (1 - out3(pin)) + 40 * pout).toFixed(1)}px) scale(${((.55 + .45 * back(pin)) * (1 - .25 * pout)).toFixed(4)}) rotate(${(1.2 * Math.sin((t - card.at) * 1.6)).toFixed(2)}deg)`;
  }
  if (!cut) { pcut.style.opacity = '0'; pshadow.style.opacity = '0'; }
  else {
    const g = CUT[cut.name], src = fpath(cut.name, frameOf(cut, clipTime(cut, t)));
    if (src !== curS) { psimg.src = src; curS = src; }
    const pin = prog(t, cut.at - .02, .45), pout = cut.out >= TL.T - .01 ? 0 : prog(t, cut.out, .32);
    const from = g.m === 'side' ? -260 : 0, sc = (.6 + .4 * back(pin)) * (1 - .3 * pout);
    pcut.style.left = g.x + 'px'; pcut.style.top = g.y + 'px'; pcut.style.width = pcut.style.height = g.s + 'px';
    pcut.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
    pcut.style.transform = `translate(${(from * (1 - out3(pin))).toFixed(1)}px,${(120 * (1 - out3(pin))).toFixed(1)}px) scale(${sc.toFixed(4)})`;
    pshadow.style.left = (g.x + g.s * .3) + 'px'; pshadow.style.width = (g.s * .4) + 'px'; pshadow.style.top = (g.y + g.s * .955) + 'px';
    pshadow.style.opacity = (cl(pin * 2) * (1 - pout) * .9).toFixed(3);
  }
  // frame 0: Papi peeking up at the 10 (the preview), until his first reaction
  const pk = PL[0];
  if (t < pk.at) { if (peekimg.getAttribute('src') !== fpath('mindblown', 0)) peekimg.src = fpath('mindblown', 0);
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
const win = (t, a, b, d = .35) => out3(prog(t, a, d)) * (1 - prog(t, b, d));

function R(t) {
  const nightA = out3(prog(t, C.P15 - .35, .6)) * (1 - prog(t, ECTA, .5));
  drawNet(t, (1 - .3 * prog(t, ECTA, .5)) * (1 - nightA) * (1 - .5 * win(t, C.P6 - .3, C.P12 - GO)));
  $('prog').firstChild.style.transform = `scaleX(${cl(t / TL.T).toFixed(4)})`;
  // A: 10 counts up to 1,110 as the whole team lights up
  const cu = prog(t, C.K1110, 1.3); $('anum').textContent = t < C.K1110 ? '10' : fmt(10 + 1100 * out3(cu));
  X.anum = t >= C.K1110 && t < C.K1110 + 1.6 ? `scale(${(1 + .06 * Math.sin(cu * Math.PI)).toFixed(3)})` : '';
  // B: the skyline rises, building by building
  SKY.forEach((d, i) => { d.style.transform = `scaleY(${out3(prog(t, C.P2 + .1 + i * .12, .7)).toFixed(3)})`; });
  // C: each bar grows to its share (9, 4, 2)
  ['cl1', 'cl2', 'cl3'].forEach((id, i) => { Q('#' + id + ' .bar').style.transform = `scaleX(${out3(prog(t, [C.NINE, C.FOUR, C.TWO][i] + .1, .7)).toFixed(3)})`; });
  // D: real income goes up and down: the line draws itself around the $100 line
  SPARK.style.strokeDashoffset = (SPL * (1 - io(prog(t, C.REAL5 - .2, 1.6)))).toFixed(1);
  // the levels: the team chip counts what is lit, the ledger shows each level's share
  drawTeam(t);
  const lv = Math.max(win(t, C.TENP - .15, E_OUT), win(t, C.P8 - .2, C.P11 - GO));
  $('tmc').style.opacity = lv.toFixed(3); $('ledg').style.opacity = lv.toFixed(3);
  if (lv > 0) $('tmn').textContent = fmt(shown.n);
  // F: the candle lights ten others; its own flame never shrinks; the room gets brighter
  CANDLES.forEach((c, i) => { const lit = i === 0 ? prog(t, C.CANDLE - .1, .3) : prog(t, C.LIGHT + .05 + (i - 1) * .1, .25);
    const fl = c.querySelector('.fl'), gl = c.querySelector('.gl');
    const fk = 1 + .07 * Math.sin(t * 17 + i) + .04 * Math.sin(t * 29 + i * 2);
    fl.style.transform = `scale(${(out3(lit) * fk).toFixed(3)},${(out3(lit) * (2 - fk)).toFixed(3)}) rotate(${(3 * Math.sin(t * 9 + i)).toFixed(1)}deg)`;
    fl.style.opacity = cl(lit * 2).toFixed(3); gl.style.opacity = (out3(lit) * (.8 + .2 * Math.sin(t * 11 + i))).toFixed(3); });
  $('room').style.opacity = (out3(prog(t, C.ROOM - .2, 1.2)) * (1 - prog(t, F_OUT, .35))).toFixed(3);
  // J: the total counts up
  const tp = prog(t, C.THATS, 1.3); $('jtv').textContent = '$' + fmt(2490 * out3(tp));
  // K: recruiting is struck through as teaching arrives
  $('k2s').style.transform = `scaleX(${out3(prog(t, C.TEACHING - .3, .4)).toFixed(3)})`;
  // N: the night: stars twinkle, the clock's colon blinks
  $('night').style.opacity = nightA.toFixed(3);
  STARS.forEach(([s, ph, w]) => { s.style.opacity = (.35 + .65 * (.5 + .5 * Math.sin(t * w + ph))).toFixed(3); });
  $('clk').textContent = Math.floor(t * 2) % 2 === 0 ? '2:47' : '2 47';
  X.n2 = `translateY(${(-4 * Math.abs(Math.sin(t * 2.2))).toFixed(1)}px)`;
  // flashes on the two big reveals
  const fl1 = t >= C.K1110 ? .22 * (1 - prog(t, C.K1110, .35)) : 0, fl2 = t >= C.THATS ? .28 * (1 - prog(t, C.THATS, .4)) : 0;
  $('flash').style.opacity = Math.max(fl1, fl2).toFixed(3);
  // end card
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = Q('#end .sheen'); const spp = t >= END[3] + .6 ? ((t - END[3] - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = spp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(spp)).toFixed(0)}px) skewX(-18deg)`;
  X.ecta = t >= END[3] + .9 ? `scale(${(1 + .05 * Math.max(0, Math.sin((t - END[3] - .9) * 3.2))).toFixed(3)})` : '';
  apply(t);
  drawPapi(t);
  const sc = 1 - .48 * io(sqCard) - .24 * io(sqSide);
  const W = $('W'); W.style.transformOrigin = sqSide > sqCard ? '1040px 560px' : '540px 250px';
  W.style.transform = sc < .9999 ? `scale(${sc.toFixed(4)})` : '';
  // captions: hidden on frame 0 (the hook says it in big letters) and under the end card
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
