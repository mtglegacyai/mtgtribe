/* Parity explainer 2: the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame. */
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

/* ---------- Parity's mark ---------- */
const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
  'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
  'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
  'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'];
const mark = (id, s) => { $(id).innerHTML = `<svg viewBox="-4 -4 108 108" width="${s}" height="${s}">` + P.map((d, i) => `<path d="${d}" fill="${PC[i]}"/>`).join('') + '</svg>'; };
mark('hmk', 58); mark('pkm', 200); mark('emk', 200);

/* ---------- variant texts ---------- */
if (VAR !== 'mtg') $('addr').style.display = 'none';
if (VAR === 'neutral') { $('elead').textContent = 'Ask the person who shared this video:'; $('ectat').textContent = 'Show Me, Step By Step'; $('ewho').textContent = 'Learn first, then decide.'; }
if (VAR === 'site') { $('elead').textContent = 'Keep scrolling: it\u2019s all right here.'; $('ectat').textContent = 'Join Parity Now'; $('ewho').textContent = 'When you\u2019re ready.'; }

/* ---------- generated pieces ---------- */
const CCOL = ['#5e9ba9', '#2a5c8f', '#99b79d', '#e9bd66', '#7fd3e0'];
const crowds = [...document.querySelectorAll('.pl .cr')].map((box, j) => { const ds = [];
  for (let i = 0; i < 14; i++) { const d = document.createElement('i'); d.className = 'dot'; d.style.background = CCOL[(i * 3 + j) % 5];
    d.style.left = (20 + (i % 7) * 52 + (Math.floor(i / 7) % 2) * 20) + 'px'; d.style.top = (30 + Math.floor(i / 7) * 52) + 'px'; box.appendChild(d); ds.push(d); }
  return ds; });
const QS = ['Rain in Cape Town?', 'Rates cut in March?', 'Snow in Paris?', 'Oil above $80?', 'Election turnout?', 'Gold above $3K?', 'Rain in Lagos?', 'CPI above 3%?',
  'Heatwave in Delhi?', 'Bitcoin above 100K?', 'Rain in London?', 'Fuel price up?', 'Inflation down?', 'Storm in Miami?', 'Tech stocks up?', 'Rain in Nairobi?'];
const grid = $('grid'), GT = [];
QS.forEach((q, i) => { const d = document.createElement('div'); d.className = 'tile'; d.style.left = (i % 4) * 236 + 'px'; d.style.top = Math.floor(i / 4) * 196 + 'px';
  d.innerHTML = `<div class="qn">${q}</div><div class="pv">--</div>`; grid.appendChild(d); GT.push(d); });
const v1g = $('v1g'), V1T = [];
for (let i = 0; i < 12; i++) { const d = document.createElement('div'); d.className = 'tile'; d.style.left = (i % 4) * 236 + 'px'; d.style.top = Math.floor(i / 4) * 172 + 'px';
  d.innerHTML = `<div class="qn">${QS[i]}</div><div class="pv">--</div>`; v1g.appendChild(d); V1T.push(d); }

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? (id.startsWith('#') || id.includes(' ') || id.startsWith('.') ? Q(id) : $(id)) : id, a, b, type, din: o.din || .42, dout: o.dout || .3 });
const X = {};
const GO = .42;
// A: the hook (on screen from frame 0: it is the preview)
const A_OUT = C.P1 - GO;
on('h1', -1, A_OUT, 'slam'); on('h2', -1, A_OUT, 'slam'); on('tagA', -1, A_OUT, 'left'); on('tagB', -1, A_OUT, 'right'); on('gaplight', -1, A_OUT, 'fade');
on('gapq', -1, A_OUT, 'up');        // on the first frame too: it is the preview
// B
on('stay', C.STAY - .05, C.P2 - GO, 'up');
// C: two sides
const C_OUT = C.P3 - GO;
on('sides', C.P2, C_OUT, 'up', { din: .5 }); on('syes', C.YES2 - .05, null, 'pop'); on('sno', C.NO2 - .05, null, 'pop'); on('sres', C.RIGHT, null, 'up');
// D: the $1.00 rule
const D_OUT = C.P4 - GO;
on('rule', C.RULE - .3, D_OUT, 'pop'); on('eq', C.PLUS - .15, D_OUT, 'slam');
on('eqn', C.SIXTY - .1, D_OUT, 'fade'); on('e60', C.SIXTY - .05, null, 'pop'); on('e40', C.FORTY - .05, null, 'pop'); on('e100', C.SUM3 - .05, null, 'slam');
on('beam', C.SIXTY - .2, D_OUT, 'up'); on('bal', C.BAL - .05, D_OUT, 'pop');
// E: many platforms
const E_OUT = C.P5 - GO;
on('nobody', C.NOBODY - .2, E_OUT, 'pop');
['pa', 'pb', 'pc', 'pd'].forEach((id, i) => on(id, C.MANY + i * .14, E_OUT, 'pop'));
crowds.forEach((ds, j) => ds.forEach((d, i) => on(d, C.CROWD + j * .06 + i * .025, null, 'pop', { din: .25 })));
on('ownc', C.CROWD + .2, E_OUT, 'up');
// F: the bread, then the same question
const F_OUT = C.P7 - GO;
on('shA', C.BREAD - .1, F_OUT, 'left'); on('shB', C.BREAD + .05, F_OUT, 'right'); on('sameb', C.SAMEB - .05, F_OUT, 'pop');
on(Q('#shA .pt'), C.DIFF - .05, null, 'pop'); on(Q('#shB .pt'), C.DIFF + .1, null, 'pop'); on('moment', C.MOMENT - .2, F_OUT, 'up');
// G: the example
const G_OUT = C.WEATHER - GO;      // the gap stays on screen through "Hold both sides ... settle the same way"
on('exq', C.P7 + .1, G_OUT, 'up'); on('bA', C.A41 - .05, G_OUT, 'left'); on('bB', C.B55 - .05, G_OUT, 'right');
on('sumrow', C.S96 - .1, G_OUT, 'fade'); on('sm1', C.S96 - .05, null, 'pop'); on('sm2', C.FULL - .05, null, 'pop');
on('gapbar', C.GAPW - .1, G_OUT, 'up');
// H: either way
const H_OUT = C.P10 - GO;
on('hold', C.HOLD - .05, G_OUT, 'pop'); on('samew', C.HOLD + .8, G_OUT, 'fade');
on('oR', C.WEATHER - .05, H_OUT, 'left'); on('oS', C.WEATHER + .1, H_OUT, 'right'); on('either2', C.SHINE + .4, H_OUT, 'pop');
// I: the catch
const I_OUT = C.P11 - GO;
on('catch', C.CATCH - .3, I_OUT, 'pop'); on('ms', C.MS - .05, C.NOPERSON - .15, 'up');
GT.forEach((d, i) => on(d, C.THOUS + (i % 4) * .05 + Math.floor(i / 4) * .09, I_OUT, 'pop', { din: .3 }));
// J: Parity, four steps
on('pk', C.P11 - .05, C.ST1 - GO, 'pop', { din: .55 }); on(Q('#pk .s'), C.PARITY + .35, null, 'up');
const K_IN = C.P16;
on('steps', C.FOUR - .1, K_IN - GO, 'fade');
['s1', 's2', 's3', 's4'].forEach((id, i) => on(id, C.FOUR + i * .12, null, 'pop'));
on('v1', C.ST1, C.ST2 - GO, 'up'); V1T.forEach((d, i) => on(d, C.ST1 + .1 + i * .04, null, 'pop', { din: .25 }));
on('v2', C.ST2, C.ST3 - GO, 'up'); on('samer', C.RULES - .1, null, 'pop');
on('v3', C.ST3, C.ST4 - GO, 'fade'); on('f1', C.FEES - .1, null, 'left'); on('f2', C.THIN - .1, null, 'left'); on('f3', C.DIFFR - .1, null, 'left'); on('real', C.SWALLOW + .25, null, 'slam');
on('v4', C.ST4, K_IN - GO, 'fade'); on('fa', C.BOTH - .1, null, 'left'); on('fb', C.BOTH + .1, null, 'right'); on('bolt', C.FAST - .1, null, 'slam'); on('gap2', C.REAL - .1, null, 'up');
// K: what it is not
const K_OUT = C.P17 - GO;
on('n1', C.NOTG - .1, K_OUT, 'left'); on('n2', C.NOTC - .1, K_OUT, 'left'); on('n3', C.TWOPR - .1, K_OUT, 'slam');
// L: popcorn
on('pop1', C.P17, C.P18 - GO, 'up'); on('pop2', C.PAPIW - .05, C.P18 - GO, 'slam');
// M: the line
on(Q('#fin .l1'), C.P18, C.CTA - .25, 'up'); on(Q('#fin .l2'), C.NOW - .05, C.CTA - .25, 'slam');
// end card
const ECTA = C.CTA - .25;
on(Q('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(Q('#end .word'), C.CTA + .05, null, 'up');
on(Q('#end .ask'), C.CTA + .2, null, 'up'); on('elead', C.STEP - .4, null, 'up');
on('ecta', C.URL - .05, null, 'slam'); on('ewho', C.URL + 1.1, null, 'up'); on(Q('#end .risk'), C.URL + .6, null, 'fade');
document.querySelectorAll('#end .fg').forEach((d, i) => on(d, C.URL + .3 + i * .07, null, 'fg' + i, { din: .45 }));
on('epapi', C.CTA + .5, null, 'papi', { din: .55 });

/* ---------- Papi: his pop-ups (MTG: "pop up, from time to time ... more fun to watch") ---------- */
// pose, in, out, left, top, height, bubble words, bubble left, bubble top, tail side
const BR = [830, 1050, 390];      // small, bottom right (clear of every scene's content there)
const PAPI = [
  ['detective', -1, C.P1 - .35, 790, 1100, 330, '', 0, 0, 'r'],     // peeking at the gap from the first frame (the preview)
  ['wave', C.P1 - .05, C.P2 - GO, 330, 640, 760, 'Hi! I\u2019m Papi <span class="em">&#128075;</span>', 600, 560, 'l'],
  ['think', C.SAMEB - .1, C.P7 - GO, ...BR, 'Same bread? <span class="em">&#129300;</span>', 470, 1185, 'r'],
  ['wow', C.WEATHER - .2, C.P10 - GO, ...BR, 'Rain or shine! <span class="em">&#128558;</span>', 420, 1185, 'r'],
  ['dizzy', C.NOPERSON - .15, C.P11 - GO, 330, 640, 760, 'Too fast! <span class="em">&#128565;</span>', 610, 560, 'l'],
  ['detective', C.WATCH - .05, C.ST2 - GO, ...BR, 'Watching... <span class="em">&#128269;</span>', 440, 1185, 'r'],
  ['thumbs', C.FAST - .05, C.P16 - GO, ...BR, 'Both sides in! <span class="em">&#128077;</span>', 400, 1185, 'r'],
  ['popcorn', C.P17 - .1, C.P18 - GO, 330, 640, 780, 'Just watching the gap <span class="em">&#127871;</span>', 520, 560, 'l'],
];
window.PAPI_TIMES = PAPI.map(p => p[1]).filter(a => a >= 0);
const papi = $('papi'), pimg = $('papiimg'), bub = $('bub'), bubt = $('bubt');
const imgs = {}; ['wave', 'think', 'wow', 'dizzy', 'detective', 'thumbs', 'popcorn'].forEach(n => { const im = new Image(); im.src = `papi/papi-${n}.webp`; imgs[n] = im; });
let curPose = '', curBub = '';
function drawPapi(t) {
  const p = PAPI.find(x => t >= x[1] - .01 && t < x[2] + .3);
  if (!p) { papi.style.opacity = '0'; bub.style.opacity = '0'; return; }
  const [pose, a, b, x, y, h, words, bx, by, side] = p;
  if (pose !== curPose) { pimg.src = imgs[pose].src; curPose = pose; }
  const pin = a < 0 ? 1 : prog(t, a, .5), pout = prog(t, b, .3);
  const s = (.2 + .8 * back(pin)) * (1 - .4 * pout), bob = 8 * Math.sin((t - a) * 2.6), sway = 3 * Math.sin((t - a) * 1.7) + (1 - out3(pin)) * -14;
  papi.style.left = x + 'px'; papi.style.top = y + 'px'; papi.style.height = h + 'px';
  papi.style.opacity = (cl(pin * 3) * (1 - pout)).toFixed(3);
  papi.style.transform = `translateY(${(bob + (1 - out3(pin)) * 120).toFixed(1)}px) rotate(${sway.toFixed(2)}deg) scale(${s.toFixed(3)})`;
  if (words !== curBub) { bubt.innerHTML = words; curBub = words; bub.classList.toggle('r', side === 'r'); }
  if (!words) { bub.style.opacity = '0'; }
  const bin = prog(t, a + .45, .35);
  bub.style.left = bx + 'px'; bub.style.top = by + 'px';
  if (words) bub.style.opacity = (cl(bin * 3) * (1 - pout)).toFixed(3);
  bub.style.transformOrigin = side === 'r' ? '85% 100%' : '15% 100%';
  bub.style.transform = `scale(${(.3 + .7 * back(bin)).toFixed(3)}) translateY(${(4 * Math.sin((t - a) * 2.6 + .6)).toFixed(1)}px)`;
}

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
      case 'papi': y = 200 * (1 - out3(p)) + 8 * Math.sin((t - a) * 2.6); rot = 3 * Math.sin((t - a) * 1.7); sc = .6 + .4 * back(p); break;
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

/* ---------- the background network ---------- */
const net = $('net'), nx = net.getContext('2d'), NODES = [];
let sd = 91; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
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
  // A: the tags swing, the gap breathes
  X.tagA = `rotate(${(-6 + 4 * Math.sin(t * 2.1)).toFixed(2)}deg) translateX(${(-12 * prog(t, C.GAP0 - .1, .5)).toFixed(1)}px)`;
  X.tagB = `rotate(${(6 + 4 * Math.sin(t * 2.1 + 1)).toFixed(2)}deg) translateX(${(12 * prog(t, C.GAP0 - .1, .5)).toFixed(1)}px)`;
  X.gaplight = `scaleY(${(.85 + .15 * Math.sin(t * 3.2)).toFixed(3)}) scaleX(${(1 + .5 * prog(t, C.GAP0 - .1, .4)).toFixed(3)})`;
  // C: the two sides settle
  $('syv').textContent = t >= C.RIGHT + .25 ? '$1.00' : '?'; $('snv').textContent = t >= C.ZERO - .05 ? '$0' : '?';
  $('syes').style.boxShadow = t >= C.RIGHT + .25 ? 'inset 0 0 0 4px #ffd56b,0 0 40px rgba(255,213,107,.55)' : '';
  $('sno').style.filter = t >= C.ZERO - .05 ? `grayscale(${prog(t, C.ZERO - .05, .3).toFixed(2)}) brightness(${(1 - .3 * prog(t, C.ZERO - .05, .3)).toFixed(2)})` : '';
  // D: the beam tips, then levels on "perfectly balanced"
  const lv = io(prog(t, C.BAL - .6, .9)); Q('#bm').setAttribute('transform', `rotate(${(-9 * (1 - lv) + 1.5 * Math.sin(t * 3) * (1 - lv)).toFixed(2)} 400 128)`);
  // E: every platform's price ticks on its own
  ['pxa', 'pxb', 'pxc', 'pxd'].forEach((id, i) => { const v = Math.round([41, 45, 39, 47][i] + 2 * noise(t * 1.3 + i * 2)); $(id).textContent = 'YES ' + v + '\u00a2'; });
  crowds.forEach((ds, j) => ds.forEach((d, i) => { X[d.id] = ''; d.style.marginTop = (-11 + 4 * Math.sin(t * 3 + i + j)).toFixed(1) + 'px'; }));
  // F: the shops become platforms
  const m = prog(t, C.P6 - .1, .5);
  $('nmA').textContent = m > .5 ? 'PLATFORM A' : 'SHOP 1'; $('nmB').textContent = m > .5 ? 'PLATFORM B' : 'SHOP 2';
  $('itA').style.opacity = $('itB').style.opacity = (1 - m).toFixed(3); $('qA').style.opacity = $('qB').style.opacity = m.toFixed(3);
  $('ptA').textContent = m > .5 ? 'YES 41\u00a2' : '$1.10'; $('ptB').textContent = m > .5 ? 'YES 45\u00a2' : '$1.30';
  // G: the gap glows
  Q('#gapbar .hole').style.boxShadow = `0 0 ${Math.round(30 + 20 * Math.sin(t * 5))}px rgba(255,213,107,.8)`;
  // H: rain, then shine
  $('oR').style.boxShadow = t >= C.RAIN - .05 && t < C.SHINE - .05 ? 'inset 0 0 0 4px #ffd56b,0 0 50px rgba(255,213,107,.5)' : '';
  $('oS').style.boxShadow = t >= C.SHINE - .05 ? 'inset 0 0 0 4px #ffd56b,0 0 50px rgba(255,213,107,.5)' : '';
  // I: the prices move every second, faster and faster
  const sp = 1 + 5 * prog(t, C.MOVING - .2, 1.5);
  GT.forEach((d, i) => { const v = Math.round(50 + 40 * noise(t * sp * .9 + i * 1.7)); const pv = d.lastChild;
    pv.textContent = v + '\u00a2'; pv.style.color = noise(t * sp + i) > 0 ? '#5be3a0' : '#ff8a8a'; });
  // J: the steps light up; the radar sweeps; the link draws; the gap closes
  [['s1', C.ST1, C.ST2], ['s2', C.ST2, C.ST3], ['s3', C.ST3, C.ST4], ['s4', C.ST4, C.P16]].forEach(([id, a, b]) => $(id).classList.toggle('on', t >= a - .05 && t < b - .05));
  const sx = ((t - C.ST1) * 420) % 1100 - 80; $('scan').style.left = sx.toFixed(0) + 'px'; $('scan').style.opacity = t > C.ST1 ? '1' : '0';
  V1T.forEach((d, i) => { const v = Math.round(50 + 40 * noise(t * 1.6 + i * 1.3)); const pv = d.lastChild; pv.textContent = v + '\u00a2';
    const near = Math.abs((d.offsetLeft + 106) - sx) < 110; pv.style.color = near ? '#ffd56b' : '#dbe6ee'; });
  $('link').style.transform = `scaleX(${out3(prog(t, C.ST2 + 1.0, .7)).toFixed(3)})`;
  Q('#f1 s').style.textDecorationLine = t > C.FEES + .45 ? 'line-through' : 'none'; Q('#f2 s').style.textDecorationLine = t > C.THIN + .45 ? 'line-through' : 'none';
  Q('#f3 s').style.textDecorationLine = t > C.DIFFR + .45 ? 'line-through' : 'none';
  const hole = 4 * (1 - io(prog(t, C.CLOSES - .1, .4))); $('g2h').style.width = hole.toFixed(2) + '%'; $('g2f').style.width = (100 - hole).toFixed(2) + '%';
  $('g2f').textContent = hole < .05 ? 'Gap closed' : 'Both sides in';
  // M, end
  $('flash').style.opacity = (t >= C.NOW - .02 ? .32 * (1 - prog(t, C.NOW - .02, .35)) : 0).toFixed(3);
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = Q('#end .sheen'); const spp = t >= C.URL + .6 ? ((t - C.URL - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = spp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(spp)).toFixed(0)}px) skewX(-18deg)`;
  X.ecta = t >= C.URL ? `scale(${(1 + .05 * Math.max(0, Math.sin((t - C.URL - .9) * 3.2)) * (t > C.URL + .9 ? 1 : 0)).toFixed(3)})` : '';
  apply(t);
  drawPapi(t);
  // captions: hidden under the hook, the closing line and the end card (the picture says it there)
  const hideCap = t < C.P1 - .1 || t >= C.P18 - .1;
  const c = hideCap ? null : TL.caps.find(x => t >= x.t0 && t < x.t1);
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
Promise.all([document.fonts.ready, ...Object.values(imgs).map(i => i.decode().catch(() => {}))]).then(() => { R(0); window.READY = true; });
})();
