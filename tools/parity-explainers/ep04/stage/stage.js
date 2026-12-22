/* Parity explainer 4 (the compensation plan): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves the frame.
   The engine (registry, Papi, background, captions) is episodes 2 and 3's. New here: the team network (you, 10, 100, 1,000 lights, drawn in
   #team), the math written out as it is said, the running team count and the per-level amounts, the candle, the skyline, the night clock.
   Every amount is MTG's example at Parity's own $100 example number, labelled EXAMPLE ONLY on screen from the example to the honest line.
   Version 2 adds the leadership chapter (O0 to O10) between the proverb and the honest line: the five habits, who joins, your 10 strong
   partners, who they are, you need 10, here is your vehicle. Every Papi reaction sits on the words it answers. */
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
mark('hmk', 58); mark('emk', 200); mark('phmk', 150); mark('o10m', 120);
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


/* ---------- version 2: the leadership chapter's pieces ---------- */
const PER = (c, extra = '') => `<div class="person pp" style="--c:${c};${extra}"><i></i></div>`;
const TILES = [];
for (let i = 0; i < 9; i++) { const d = document.createElement('div'); d.className = 'tile' + (i === 4 ? ' you' : '');
  d.innerHTML = PER(i === 4 ? '#ffd56b' : '#7fd3e0', 'left:50%;top:60%;transform:scale(2.1)') + `<span class="nm">${i === 4 ? 'You' : 'Team'}</span>`;
  $('tiles').appendChild(d); TILES.push(d); }
const SEATS = [];                                     // three rows of seats; yours in the middle row; your team fills the seats around you
for (let r = 0; r < 3; r++) { const w = 640 + r * 120, n = 8;
  for (let i = 0; i < n; i++) { const d = document.createElement('div'); d.className = 'seat';
    const x = 470 - w / 2 + i * w / (n - 1), y = 290 + r * 140; d.style.left = x + 'px'; d.style.top = y + 'px';
    const you = r === 1 && i === 3; d.innerHTML = '<div class="bk"></div><div class="bs"></div>' + PER(you ? '#ffd56b' : '#7fd3e0', 'left:50%;top:-6px');
    $('hall').appendChild(d); SEATS.push({ d, r, i, you, dist: Math.hypot(i - 3, (r - 1) * 1.4) }); } }
const TEAMSEATS = SEATS.filter(z => !z.you).sort((a, b) => a.dist - b.dist).slice(0, 9);
const STEPS = [];                                     // your footsteps, then theirs in the same steps
{ const B = (u) => { const p0 = [110, 470], p1 = [420, 520], p2 = [560, 90], p3 = [870, 70], m = 1 - u;
    return [0, 1].map(k => m * m * m * p0[k] + 3 * m * m * u * p1[k] + 3 * m * u * u * p2[k] + u * u * u * p3[k]); };
  const NS = 'http://www.w3.org/2000/svg';
  for (let i = 0; i < 9; i++) { const u = .05 + i * .11, [x, y] = B(u), [x2, y2] = B(u + .01), ang = Math.atan2(y2 - y, x2 - x) * 180 / Math.PI, side = i % 2 ? 1 : -1;
    const g = (fill, sc) => { const e = document.createElementNS(NS, 'g');
      e.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(ang + 90).toFixed(1)}) translate(${side * 24},0) scale(${sc})`);
      e.innerHTML = `<ellipse cx="0" cy="-12" rx="16" ry="27" fill="${fill}"/><ellipse cx="0" cy="28" rx="12" ry="14" fill="${fill}"/>`; $('stsvg').appendChild(e); return e; };
    STEPS.push([g('#ffd56b', 1), g('#7fd3e0', .62)]); } }
const HEARTS = [];
$('hts').style.cssText = 'position:absolute;inset:0;z-index:2';
for (let i = 0; i < 7; i++) { const h = document.createElement('div'); h.className = 'ht'; h.textContent = '\u2764\uFE0F'; $('hts').appendChild(h); HEARTS.push(h); }
const CROWD = [];                                     // 60 people: 20 won't, 16 join and do nothing, 14 do something, 10 build with you
{ const kinds = [].concat(Array(20).fill('w'), Array(16).fill('n'), Array(14).fill('s'), Array(10).fill('b'));
  let s2 = 4242; const r2 = () => (s2 = (s2 * 16807) % 2147483647) / 2147483647;   // its own sequence: version 1's pictures stay exactly as they were
  for (let i = kinds.length - 1; i > 0; i--) { const j = Math.floor(r2() * (i + 1)); [kinds[i], kinds[j]] = [kinds[j], kinds[i]]; }
  let nb = 0;
  kinds.forEach((k, idx) => { const col = idx % 10, row = Math.floor(idx / 10); const d = document.createElement('div'); d.innerHTML = PER('#7fd3e0'); const e = d.firstChild;
    e.style.left = (40 + col * 80) + 'px'; e.style.top = (70 + row * 100) + 'px'; $('crowd').appendChild(e);
    CROWD.push({ e, k, x: 40 + col * 80, y: 70 + row * 100, b: k === 'b' ? nb++ : -1, i: idx }); }); }
const DASH = [];
{ const NS = 'http://www.w3.org/2000/svg'; for (let i = 0; i < 9; i++) { const l = document.createElementNS(NS, 'line'); l.setAttribute('stroke', '#ffd56b'); l.setAttribute('stroke-linecap', 'round'); $('rdash').appendChild(l); DASH.push(l); } }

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
const L_OUT = C.LP0 - GO;
on('l1', C.FAST - .55, L_OUT, 'left'); on('l2', C.FAR - .45, L_OUT, 'right');
// O: the leadership chapter (version 2)
const O0_OUT = C.LP1 - GO, O1_OUT = C.LP2 - GO, O2_OUT = C.LP3 - GO, O3_OUT = C.LP4 - GO, O4_OUT = C.LP5 - GO, O5_OUT = C.LP6 - GO,
  O6_OUT = C.LP7 - GO, O7_OUT = C.LP8 - GO, O8A_OUT = C.LP9 - GO, O8B_OUT = C.LP10 - GO, O8C_OUT = C.LP11 - GO, O9_OUT = C.LP12 - GO, O10_OUT = C.P14 - GO;
on('o0a', C.LP0 - .1, O0_OUT, 'up'); on('o0b', C.LEADQ - .3, O0_OUT, 'slam');
on('o0x1', C.TITLE - .4, O0_OUT, 'left'); on('o0x2', C.SPEECH - .45, O0_OUT, 'left'); on('o0v', C.SMALLT - .3, O0_OUT, 'pop');
on('hab', C.LP1 - .25, O5_OUT, 'fade');
on('o1t', C.SHOW - .25, O1_OUT, 'slam'); on('call', C.ZOOM - .4, O1_OUT, 'up');
on('o1n', C.ALONE1 - .4, C.INVITE - .25, 'pop', { dout: .2 }); on('o1y', C.INVITE - .05, O1_OUT, 'pop');
on('hall', C.LIVEEV - .4, O2_OUT, 'up'); on('o2t', C.ALONE2 - .45, O2_OUT, 'slam');
on('o2c', C.SIT - .25, O2_OUT, 'fade', { din: .1 }); on('o2c1', C.SIT - .15, null, 'pop'); on('o2c2', C.LEARNT - .15, null, 'pop'); on('o2c3', C.GROW - .15, null, 'pop');
on('o3t', C.LP3 - .1, O3_OUT, 'up'); on('o3r', C.SUPPORT - .35, O3_OUT, 'fade', { din: .1 });
on('o3a', C.SUPPORT - .3, null, 'left'); on('o3b', C.TRAIN - .45, null, 'left'); on('o3c', C.ALWAYS - .3, null, 'left');
on('o4t', C.EXAMPLE2 - .5, O4_OUT, 'slam'); on('steps', C.EXAMPLE2 - .3, O4_OUT, 'fade');
on('o4a', C.THEYW - .2, O4_OUT, 'up'); on('o4s', C.THEYLL - .25, O4_OUT, 'fade', { din: .1 }); on('o4b', C.THEYLL - .1, O4_OUT, 'slam');
on('o5t', C.GOLIVE - .35, O5_OUT, 'slam'); on('ph', C.TIKTOK - .35, O5_OUT, 'up');
on('cm1', C.EXPLAIN - .15, O5_OUT, 'right'); on('cm2', C.HOWW - .25, O5_OUT, 'right'); on('cm3', C.TEACHM - .35, O5_OUT, 'right'); on('o5m', C.TEACHM - .2, O5_OUT, 'pop');
on('crowd', C.LP6 - .1, O7_OUT, 'fade'); on('o6l', C.WONT - .3, O6_OUT, 'fade', { din: .1 });
on('lw', C.WONT - .2, null, 'pop'); on('ln', C.NOTHING - .35, null, 'pop'); on('lsm', C.SOMETH - .35, null, 'pop'); on('lb', C.BUILDW - .3, null, 'pop');
on('o7a', C.TENSP - .25, O7_OUT, 'slam'); on('o7b', C.PARTN - .25, O7_OUT, 'up'); on('o7c', C.BIGD - .3, O7_OUT, 'up');
on('o8', C.LP8 - .1, O8C_OUT, 'pop');
on('e1', C.SICK - .3, O8A_OUT, 'left'); on('e2', C.HUNGRY - .3, O8A_OUT, 'left'); on('e3', C.READY - .3, O8A_OUT, 'left');
on('mon', C.SALARY - .45, O8B_OUT, 'up'); on('e4', C.GIVE - .3, O8B_OUT, 'left'); on('e5', C.LOOK - .3, O8B_OUT, 'left');
on('cloud', C.CARRIED - .2, O8C_OUT, 'pop'); on('o8y', C.TENY - .3, O8C_OUT, 'slam'); on('o8w', C.STILL - .3, O8C_OUT, 'up');
on('o9a', C.LP11 - .1, O9_OUT, 'up'); on('o9b', C.HUNDREDP - .35, O9_OUT, 'slam'); on('o9s', C.HUNDREDP + .3, O9_OUT, 'fade', { din: .1 });
on('o9c', C.NEEDTEN - .3, O9_OUT, 'slam'); on('o9d', C.EACHL - .25, O9_OUT, 'up');
on('road', C.LP12 - .15, O10_OUT, 'fade', { din: .5 }); on('o10q', C.LP12 - .05, C.HERE - .3, 'up', { dout: .2 }); on('o10a', C.HERE - .1, O10_OUT, 'slam');
on('o10m', C.HERE - .05, O10_OUT, 'pop', { din: .6 }); on('o10s1', C.LP12 + .3, O10_OUT, 'left'); on('o10s2', C.TAKES - .3, O10_OUT, 'right');
on('o10b', C.UPTO - .5, O10_OUT, 'up');
// M: an example, not a promise
const M_OUT = C.P15 - GO;
on('mh', C.P14 - .1, M_OUT, 'up'); on('m1', C.PACE - .45, null, 'left'); on('m2', C.VARIES - .35, null, 'left'); on('m3', C.VARIES + .45, null, 'left');
on('mw', C.WHYB - .2, M_OUT, 'slam');
// N: sleep on that
const ECTA = C.CTA - .25;
on('clock', C.P15 - .1, ECTA, 'pop'); on('n1', C.SLEEP - .1, C.LAPTOP - .15, 'up'); on('n2', C.IFCAN - .1, C.LAPTOP - .15, 'up');
on('n3', C.LAPTOP + .1, ECTA, 'up'); on('n4', C.LAPTOP + .55, ECTA, 'slam');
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
const SCHED = t => t >= C.LP11 - .6
  ? { a1: i => C.NEEDTEN + .15 + i * .07, a2: k => C.EACHL + .1 + k * .006, a3: k => C.TEACHL + .1 + k * .0009 }
  : t < C.P3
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
  if (t >= C.LP11 - .6) return { al: fin(C.LP11 - .2, .5) * fout(O9_OUT), cx: 540, cy: 1010, s: .48, dim: 1,
    rot: (t - C.LP11) * .03 + .6 * Math.pow(prog(t, C.RUNNING, 4), 1.6) };      // running with you: the team turns with you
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
const CARDCLIP = new Set(['find', 'execute', 'calc', 'teach', 'example', 'golive']);
const SKIP = { find: .55, execute: .5, calc: .7, teach: .7, example: .5, golive: .45 };     // these zoom in after half a second: the card starts on the close up
const SIDE = { x: -190, y: 700, s: 740, m: 'side' };
const CUT = { mindblown: SIDE, shades: SIDE, nod: SIDE, wiggle: SIDE, dance: SIDE, watch: SIDE, wave: SIDE,
  pointup: { ...SIDE, flip: true },                            // MTG, 19 Dec 2026: Papi points AT what matters: his clip points up and left,
                                                               // so it is mirrored to point up and right, at the road and "Here it is."
  lapels: SIDE, zoomcall: SIDE, beckon: SIDE, shrug: SIDE, flex: SIDE, heart: SIDE, run: SIDE, yawn: SIDE,
  build: { x: -30, y: 870, s: 620, m: 'side', sq: .37 },
  bed: { x: 150, y: 680, s: 780, m: 'scene' }, laptop: { x: 190, y: 690, s: 700, m: 'scene' },   // the night: asleep, the alarm, the flip, at work
  leftpoint: { x: -182, y: 1082, s: 560, m: 'scene' },          // MTG: his LEFT hand, close to the gold button: the fingertip sits just under it          // his building stays on screen: smaller, and the scene squeezes a little more
  point: { x: -40, y: 1445, s: 520, m: 'scene', flip: true },   // mirrored: his finger points up and right, at the gold button (never off screen)
  bye: { x: 300, y: 1440, s: 480, m: 'scene' } };
const PL = TL.papi.map(d => ({ ...d, card: CARDCLIP.has(d.name), n: Math.round(d.len * 24) }));
for (let i = 0; i < PL.length; i++) {
  const d = PL[i]; if (d.card) continue;
  for (const c of PL) if (c.card && c.at < d.at && c.out > d.at - .3) { c.out = Math.max(c.at + 1.08, Math.min(c.out, d.at - .25)); d.at = Math.max(d.at, c.out + .15); }
}
window.PAPI = PL;
const pcard = $('pcard'), pcimg = $('pcimg'), pcut = $('pcut'), psimg = $('psimg'), pshadow = $('pshadow'), peek = $('peek'), peekimg = $('peekimg');
const fpath = (n, f) => `papi-frames/${n}/${String(f).padStart(4, '0')}.webp`;
let curC = '', curS = '';
const LOOPR = { heart: [.15, 2.05], point: [1.2, 5.0], leftpoint: [3.7, 5.0] };   // leftpoint: his two jabs at the button, then the arm held out   // point: he keeps pointing at the button, back and forth, until he waves;                           // his heart clip cuts to a close up of his hand at 2.1 s: its first part, back and forth
function clipTime(d, t) {
  let ct = t - d.at + (d.skip != null ? d.skip : (SKIP[d.name] || 0));
  if (LOOPR[d.name]) { const [lo, hi] = LOOPR[d.name]; if (ct > hi) { const per = 2 * (hi - lo), r = (ct - hi) % per; ct = r < per / 2 ? hi - r : lo + (r - per / 2); } return ct; }
  const L = d.len - .05;
  if (ct > L && (d.name === 'bye' || d.name === 'dance' || d.name === 'shades' || d.name === 'watch')) { const per = 2 * (L - 2.2); const r = (ct - L) % per; ct = r < per / 2 ? L - r : 2.2 + (r - per / 2); }
  return ct;
}
const frameOf = (d, ct) => Math.max(0, Math.min(d.n - 1, Math.floor(ct * 24 + 1e-6)));
let sqCard = 0, sqSide = 0, sqAmt = .24;
function drawPapi(t) {
  sqCard = 0; sqSide = 0; sqAmt = .24;
  let card = null, cut = null;
  for (const d of PL) {
    if (t < d.at - .02 || t >= d.out + .32) continue;
    const env = out3(prog(t, d.at - .05, .38)) * (1 - prog(t, d.out, .32));
    if (d.card) { card = d; sqCard = Math.max(sqCard, env); } else { cut = d; if (CUT[d.name].m === 'side') { sqSide = Math.max(sqSide, env); sqAmt = CUT[d.name].sq || .24; } }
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
    psimg.style.transform = g.flip ? 'scaleX(-1)' : '';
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
  // O: the leadership chapter
  ['o0s1', 'o0s2'].forEach((id, i) => { $(id).style.transform = `scaleX(${out3(prog(t, [C.TITLE, C.SPEECH][i] + .35, .35)).toFixed(3)})`; });
  if (t > C.LP1 - .5 && t < O5_OUT + .5) { const act = t < C.LP2 - .2 ? 1 : t < C.LP3 - .2 ? 2 : t < C.LP4 - .2 ? 3 : t < C.LP5 - .2 ? 4 : 5;
    for (let k = 1; k <= 5; k++) { const e = $('hb' + k); const c = k === act ? 'hb on' : k < act ? 'hb dn' : 'hb'; if (e.className !== c) e.className = c;
      const tx = ['', 'Show up', 'Go together', 'Support', 'Example', 'Go live'][k]; const want = (k < act ? '\u2713 ' : '') + tx; if (e.textContent !== want) e.textContent = want; } }
  TILES.forEach((d, i) => { const a = i === 4 ? C.ZOOM - .2 : C.INVITE + .15 + [0, 1, 2, 3, 0, 4, 5, 6, 7][i] * .12, p = prog(t, a, .3);
    const pp = d.querySelector('.pp'); pp.style.opacity = cl(p * 2).toFixed(3); pp.style.transform = `scale(${(2.1 * (.5 + .5 * back(p))).toFixed(3)})`;
    d.querySelector('.nm').style.opacity = cl(p * 2).toFixed(3);
    d.style.background = i === 4 ? '#183447' : p > 0 ? `rgba(25,60,80,${(.5 + .5 * p).toFixed(3)})` : '#0f2433'; });
  SEATS.forEach(z => { const k = TEAMSEATS.indexOf(z), a = z.you ? C.ALONE2 - .3 : C.GOWITH + .1 + k * .11, p = (z.you || k >= 0) ? prog(t, a, .3) : 0, pp = z.d.querySelector('.pp');
    pp.style.opacity = cl(p * 2).toFixed(3); pp.style.transform = `translateY(${(30 * (1 - out3(p))).toFixed(1)}px) scale(${(1.5 * (.6 + .4 * back(p))).toFixed(3)})`;
    z.d.querySelector('.bk').style.boxShadow = p > .5 ? `inset 0 0 0 3px ${z.you ? '#e9bd66' : '#7fd3e0'}` : 'inset 0 0 0 2px rgba(127,211,224,.25)'; });
  STEPS.forEach(([g1, g2], i) => { const p1 = prog(t, C.EXAMPLE2 - .1 + i * .2, .25), p2 = prog(t, C.THEYLL + .05 + i * .13, .22);
    g1.style.opacity = cl(p1 * 1.5).toFixed(3); g2.style.opacity = cl(p2 * 1.5).toFixed(3); });
  $('o4s').style.transform = `scaleX(${out3(prog(t, C.THEYLL - .2, .4)).toFixed(3)})`;
  const hw = win(t, C.GOLIVE, O5_OUT);
  HEARTS.forEach((h, i) => { if (hw <= 0) { h.style.opacity = '0'; return; } const ph = ((t - C.GOLIVE) * .55 + i / 7) % 1;
    h.style.left = (470 + 30 * Math.sin(ph * 7 + i * 1.7)).toFixed(1) + 'px'; h.style.top = (1230 - ph * 640).toFixed(1) + 'px';
    h.style.opacity = (hw * Math.sin(Math.PI * ph)).toFixed(3); h.style.transform = `scale(${(.7 + .5 * ph).toFixed(3)})`; });
  if (t > C.LP6 - .5 && t < O7_OUT + .5) {
    const ap = k => prog(t, C.JOINY - .25 + k * .012, .3), mv = io(prog(t, C.ONES - .1, 1.1));
    CROWD.forEach(z => { const e = z.e, a = ap(z.i); let col = '#7fd3e0', op = cl(a * 2), sc = 1.55 * (.6 + .4 * back(a)), dy = 0, x = z.x, y = z.y;
      if (z.k === 'w') { const p = prog(t, C.WONT - .1, .5); col = p > .5 ? '#4a5a66' : col; op *= 1 - .72 * p; dy = 18 * p; }
      if (z.k === 'n') { const p = prog(t, C.NOTHING - .1, .5); col = p > .5 ? '#5f7d8c' : col; op *= 1 - .45 * p; }
      if (z.k === 's') { const p = prog(t, C.SOMETH - .1, .4); sc *= 1 + .12 * Math.sin(Math.PI * p); }
      if (z.k === 'b') { const p = prog(t, C.BUILDW - .1, .4); col = p > .3 ? '#ffd56b' : col; sc *= 1 + .25 * out3(p);
        x = lerp(z.x, 58 + z.b * 76, mv); y = lerp(z.y, 470, mv); sc *= 1 + .1 * mv; }
      else op *= 1 - prog(t, C.ONES - .1, .5);
      e.style.left = x.toFixed(1) + 'px'; e.style.top = (y + dy).toFixed(1) + 'px'; e.style.setProperty('--c', col);
      e.style.opacity = op.toFixed(3); e.style.transform = `scale(${sc.toFixed(3)})`;
      e.style.filter = z.k === 'b' && t > C.BUILDW ? 'drop-shadow(0 0 14px rgba(255,213,107,.8))' : ''; }); }
  { const p = prog(t, C.SALARY - .1, C.DOES + .4 - (C.SALARY - .1)), mp = .6 * p;
    $('mfm').style.transform = `scaleX(${(1 - mp).toFixed(4)})`; $('mfs').style.transform = `scaleX(${(1 - p).toFixed(4)})`;
    $('mdays').textContent = (30 - Math.round(30 * mp)) + ' days left'; const sl = Math.round(100 * (1 - p));
    $('msal').textContent = sl > 0 ? sl + '% left' : 'gone'; $('msal').className = sl > 0 ? '' : 'gone'; }
  $('o8n').textContent = String(Math.round(10 + 10 * out3(prog(t, C.TWENTY - .1, .6))));
  X.cloud = `translateY(${(8 * Math.sin(t * 1.6)).toFixed(1)}px)`;
  $('o9s').style.transform = `scaleX(${out3(prog(t, C.HUNDREDP + .3, .4)).toFixed(3)})`;
  if (t > C.LP12 - .5 && t < O10_OUT + .5) { const f = (t - C.LP12) * .35;
    DASH.forEach((l, i) => { const u = ((i / DASH.length) + f) % 1, y1 = 70 + 730 * u * u, u2 = Math.min(1, u + .045), y2 = 70 + 730 * u2 * u2;
      l.setAttribute('x1', 540); l.setAttribute('x2', 540); l.setAttribute('y1', y1.toFixed(1)); l.setAttribute('y2', y2.toFixed(1));
      l.setAttribute('stroke-width', (3 + 14 * u).toFixed(1)); l.setAttribute('opacity', (.3 + .7 * u).toFixed(2)); });
    $('rhz').setAttribute('opacity', (.55 + .45 * out3(prog(t, C.HERE - .1, .6)) + .05 * Math.sin(t * 3)).toFixed(3)); }
  X.o10m = t > C.HERE + .6 ? `scale(${(1 + .05 * Math.sin((t - C.HERE) * 3)).toFixed(3)})` : '';
  // N: the night: stars twinkle, the clock's colon blinks
  $('night').style.opacity = nightA.toFixed(3);
  STARS.forEach(([s, ph, w]) => { s.style.opacity = (.35 + .65 * (.5 + .5 * Math.sin(t * w + ph))).toFixed(3); });
  { const mm = t >= C.LAPTOP ? '48' : '47'; $('clk').textContent = Math.floor(t * 2) % 2 === 0 ? '2:' + mm : '2 ' + mm; }
  const ring = t >= C.ALARM && t < C.ALARM + 2.6 ? 1 - prog(t, C.ALARM + 2.1, .5) : 0;   // the alarm rings: the clock shakes and glows
  X.clock = ring > 0 ? `rotate(${(7 * ring * Math.sin(t * 70)).toFixed(2)}deg)` : '';
  $('clock').style.boxShadow = `inset 0 0 0 4px #24324a,0 0 ${(60 + 80 * ring).toFixed(0)}px rgba(255,80,80,${(.25 + .5 * ring).toFixed(2)})`;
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
  const sc = 1 - .48 * io(sqCard) - sqAmt * io(sqSide);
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
