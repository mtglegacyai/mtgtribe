/* Parity explainer 5 (This Is Not Crypto Trading): the picture, frame by frame. window.R(t) draws time t; window.QA() lists text that leaves
   the frame. The engine (registry, Papi, background, captions, end card) is episodes 2 to 4's, with episode 2's talking card for Papi's two
   lines. New here: the crystal ball and the measuring tape (drawn in code), the chart inside the ball that sinks under water, the fear and greed
   dial, the new bridge, the 3c gap measured, the stopwatch and the phone that unlocks too late, the 24/7 dial, the pre-flight checklist, the side
   by side card. Every Papi reaction sits on the words it answers; his LEFT hand points at the gold button from the moment it appears. */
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
mark('hmk', 58); mark('emk', 200); mark('mmk', 150); mark('pmk', 56);
if (VAR !== 'mtg') $('addr').style.display = 'none';      // the address pill is MTG's cut only
let sd = 77; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;

/* ---------- the two tools, drawn in code ---------- */
let gid = 0;
function ballSVG() {
  const k = 'ballgrad' + (gid++);
  return `<svg viewBox="0 0 200 230" width="100%" height="100%"><defs><radialGradient id="${k}" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#f4fbff"/>` +
    `<stop offset=".28" stop-color="#bfe8ff"/><stop offset=".62" stop-color="#4f9fd0"/><stop offset="1" stop-color="#173f66"/></radialGradient></defs>` +
    `<ellipse cx="100" cy="214" rx="74" ry="12" fill="#000" opacity=".35"/>` +
    `<path d="M48 196 Q100 176 152 196 L142 216 Q100 228 58 216Z" fill="#b8862a"/><ellipse cx="100" cy="196" rx="54" ry="11" fill="#e9bd66"/>` +
    `<circle cx="100" cy="104" r="88" fill="url(#${k})"/>` +
    `<g class="sw" style="transform-origin:100px 104px"><path d="M52 104 Q100 54 148 104" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="7" stroke-linecap="round"/>` +
    `<path d="M66 128 Q100 160 136 122" fill="none" stroke="#e6d4ff" stroke-opacity=".55" stroke-width="6" stroke-linecap="round"/>` +
    `<path d="M80 86 Q104 74 122 92" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="5" stroke-linecap="round"/></g>` +
    `<ellipse cx="70" cy="66" rx="24" ry="13" fill="#fff" opacity=".75" transform="rotate(-32 70 66)"/>` +
    `<circle cx="100" cy="104" r="88" fill="none" stroke="#d8f1ff" stroke-opacity=".7" stroke-width="3"/></svg>`;
}
function tapeSVG() {
  const k = 'tapeclip' + (gid++); let ticks = '';
  for (let i = 0; i <= 26; i++) ticks += `<line x1="${150 + i * 10}" y1="112" x2="${150 + i * 10}" y2="${112 + (i % 5 ? 10 : 20)}" stroke="#222" stroke-width="2.5"/>`;
  for (let i = 1; i <= 5; i++) ticks += `<text x="${150 + i * 50 - 7}" y="140" font-family="Manrope" font-weight="800" font-size="14" fill="#222">${i}</text>`;
  return `<svg viewBox="0 0 420 200" width="100%" height="100%"><defs><clipPath id="${k}"><rect class="clr" x="150" y="96" width="0" height="60"/></clipPath></defs>` +
    `<g clip-path="url(#${k})"><rect x="150" y="110" width="262" height="34" fill="#ffd23f" stroke="#b8860b" stroke-width="2"/>${ticks}` +
    `<rect x="404" y="102" width="10" height="50" rx="2" fill="#9aa3ab"/></g>` +
    `<rect x="12" y="30" width="170" height="150" rx="36" fill="#ffcc2e" stroke="#c58f00" stroke-width="5"/>` +
    `<rect x="12" y="150" width="170" height="30" rx="14" fill="#e3a90f"/>` +
    `<circle cx="96" cy="104" r="46" fill="#2b2f36"/><circle cx="96" cy="104" r="20" fill="#4a505a"/><circle cx="96" cy="104" r="7" fill="#ffcc2e"/>` +
    `<rect x="62" y="36" width="68" height="16" rx="8" fill="#2b2f36"/></svg>`;
}
document.querySelectorAll('.ballx').forEach(d => { d.innerHTML = ballSVG(); });
document.querySelectorAll('.tapex').forEach(d => { d.innerHTML = tapeSVG(); });
const setTape = (el, f) => { el.querySelector('.clr').setAttribute('width', (262 * cl(f)).toFixed(1)); };
const spinBall = (el, t) => { el.querySelector('.sw').style.transform = `rotate(${(t * 70) % 360}deg)`; };
setTape(Q('#atl .tapex'), .55);

/* ---------- the chart inside the ball, the water ---------- */
const WALK = []; { let y = 360; for (let i = 0; i <= 34; i++) { WALK.push([70 + i * 14, y]); y += (rnd() - .5) * 70 + Math.sin(i * .8) * 12; y = cl(y, 230, 470); } }
const CL = $('cline'), CD = $('cdrop');
/* ---------- the fear and greed dial ---------- */
{ const g = $('gauge'), cx = 420, cy = 430, R0 = 360, R1 = 280, cols = ['#e5484d', '#f08c3a', '#f5c84c', '#9bd44b', '#34c780'];
  let h = '';
  for (let i = 0; i < 5; i++) { const a0 = Math.PI * (1 - i / 5), a1 = Math.PI * (1 - (i + 1) / 5) + .015;
    const p = (r, a) => `${(cx + r * Math.cos(a)).toFixed(1)} ${(cy - r * Math.sin(a)).toFixed(1)}`;
    h += `<path d="M${p(R0, a0)} A${R0} ${R0} 0 0 1 ${p(R0, a1)} L${p(R1, a1)} A${R1} ${R1} 0 0 0 ${p(R1, a0)}Z" fill="${cols[i]}"/>`; }
  h += `<text x="70" y="474" font-family="Anton" font-size="54" fill="#ff8a8a">FEAR</text><text x="640" y="474" font-family="Anton" font-size="54" fill="#5be3a0">GREED</text>`;
  h += `<g id="needle"><path d="M${cx - 16} ${cy} L${cx} ${cy - 300} L${cx + 16} ${cy}Z" fill="#eef5f9"/><circle cx="${cx}" cy="${cy}" r="30" fill="#0a2231" stroke="#eef5f9" stroke-width="8"/></g>`;
  g.innerHTML = h; }
/* ---------- the bridge (unfinished, with its gap; or finished) ---------- */
function bridgeSVG(done) {
  let s = `<rect x="0" y="270" width="940" height="90" fill="#0f4c6e"/><path d="M0 290 Q60 280 120 290 T240 290 T360 290 T480 290 T600 290 T720 290 T840 290 T960 290" fill="none" stroke="#5fb2d6" stroke-width="4" opacity=".7"/>`;
  for (const x of [230, 680]) s += `<rect x="${x}" y="50" width="30" height="240" rx="4" fill="#a9c0cc"/><rect x="${x - 8}" y="44" width="46" height="16" rx="4" fill="#cfdde4"/>`;
  for (const [tx, sx] of [[245, 60], [245, 420], [695, 520], [695, 880]]) s += `<line x1="${tx}" y1="56" x2="${sx}" y2="222" stroke="#cfdde4" stroke-width="4"/>`;
  s += `<rect x="20" y="220" width="${done ? 900 : 400}" height="24" rx="4" fill="#e1eaef"/>`;
  if (!done) s += `<rect x="520" y="220" width="400" height="24" rx="4" fill="#e1eaef"/><text x="470" y="215" text-anchor="middle" font-family="Anton" font-size="110" fill="#ffd56b">?</text>` +
    `<line x1="760" y1="20" x2="760" y2="220" stroke="#e9bd66" stroke-width="8"/><line x1="760" y1="24" x2="560" y2="24" stroke="#e9bd66" stroke-width="8"/><line x1="580" y1="24" x2="580" y2="90" stroke="#9aa3ab" stroke-width="3"/>`;
  else s += `<path d="M380 160 l40 40 l80 -90" fill="none" stroke="#5be3a0" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>`;
  return s;
}
$('bridge').innerHTML = bridgeSVG(false);
document.querySelectorAll('.bmini').forEach(e => { e.innerHTML = bridgeSVG(e.dataset.done === '1'); });
/* ---------- the 24/7 dial ---------- */
{ let h = ''; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, r0 = i % 6 ? 262 : 244;
    h += `<line x1="${(290 + Math.sin(a) * r0).toFixed(1)}" y1="${(290 - Math.cos(a) * r0).toFixed(1)}" x2="${(290 + Math.sin(a) * 276).toFixed(1)}" y2="${(290 - Math.cos(a) * 276).toFixed(1)}" stroke="rgba(127,211,224,.6)" stroke-width="${i % 6 ? 3 : 6}"/>`; }
  $('mtk').innerHTML = h; }
/* runway dashes */
for (let i = 0; i < 9; i++) { const d = document.createElement('i'); d.style.left = (40 + i * 110) + 'px'; $('nrun').appendChild(d); }

/* ---------- the registry: what appears when ---------- */
const S = [];
const on = (id, a, b, type = 'pop', o = {}) => S.push({ el: typeof id === 'string' ? (id.startsWith('#') || id.includes(' ') || id.startsWith('.') ? Q(id) : $(id)) : id, a, b, type, din: o.din || .42, dout: o.dout || .3 });
const X = {};
const GO = .42;
const SITE = VAR === 'site';
// A: the hook (frame 0 is the preview: IS PARITY JUST CRYPTO TRADING? the ball VS the tape, Papi peeking)
const A_OUT = C.P1 - GO;
on('a0', -1, A_OUT, 'fade'); on('a1', -1, A_OUT, 'slam'); on('a2', -1, A_OUT, 'slam'); on('atl', -1, C.P0 - .2, 'up');
on('ano', C.NO0 - .05, A_OUT, 'slam', { din: .3 }); on('aun', C.DIFF - .35, A_OUT, 'up');
// B: two tools
const B_OUT = C.P2 - GO;
on('b0', C.P1 - .1, B_OUT, 'up'); on('bball', C.TWO1 + .15, B_OUT, 'pop'); on('btape', C.TWO1 + .4, B_OUT, 'pop');
on('bg', C.GUESSES - .15, B_OUT, 'up'); on('bm', C.MEASURES - .15, B_OUT, 'up'); on('bq', C.GUESSQ - .2, B_OUT, 'up');
// C and D: crypto trading is the crystal ball; one bad headline; underwater
const CD_OUT = C.P4 - GO;
on('c0', C.P2 - .1, C.HEADLINE - .35, 'up'); on('cbl', C.CRYPTO2 - .25, CD_OUT, 'pop'); on('cbase', C.CRYPTO2 - .2, CD_OUT, 'up');
on('cup', C.UP - .15, C.HEADLINE - .2, 'pop'); on('cdown', C.DOWN - .15, C.HEADLINE - .2, 'pop'); on('chope', C.HOPE - .3, C.BAD - .3, 'up');
on('dnews', C.HEADLINE - .35, CD_OUT, 'left'); on('dunder', C.UNDER - .2, CD_OUT, 'slam');
// E: glued to the screen
const E_OUT = C.P5 - GO;
on('e0', C.P4 - .1, E_OUT, 'slam'); on('e1', C.CHARTS - .25, E_OUT, 'left'); on('e2', C.NEWS - .25, E_OUT, 'left'); on('e3', C.HYPE - .25, E_OUT, 'left');
// F: emotions take the wheel
const F_OUT = C.P6 - GO;
on('f0', C.P5 - .1, F_OUT, 'up'); on('gauge', C.EMOT - .2, F_OUT, 'pop'); on('f1', C.SELLS - .1, F_OUT, 'slam'); on('f2', C.BUYS - .1, F_OUT, 'slam');
// G: the switch
const G_OUT = C.P7 - GO;
on('g1', C.P6 - .1, G_OUT, 'up'); on('gball', C.P6 - .05, G_OUT, 'pop'); on('gx', C.DOWN6 - .05, G_OUT, 'pop', { din: .3 });
on('g2', C.PICK - .2, G_OUT, 'up'); on('gtape', C.PICK - .1, G_OUT, 'up');
// H: the question
const H_OUT = C.P8 - GO;
on('h0', C.P7 - .1, H_OUT, 'up'); on('h1', C.QUESTION - .1, H_OUT, 'pop'); on('bridge', C.BRIDGE7 - .3, H_OUT, 'up');
on('hy', C.YES7 - .1, H_OUT, 'slam'); on('hor', C.YES7 + .2, H_OUT, 'fade'); on('hn', C.NO7 - .1, H_OUT, 'slam'); on('h3', C.SETTLES7 - .3, H_OUT, 'up');
// I and J: two prices, together 97c, the 3c gap, measured
const IJ_OUT = C.P10 - GO, I_OUT = C.P9 - .3;
on('i0', C.P8 - .1, IJ_OUT, 'up'); on('ia', C.PA - .2, IJ_OUT, 'left'); on('ib', C.PB - .2, IJ_OUT, 'right');
on('is1', C.TOGETHER - .2, I_OUT, 'up'); on('is2', C.NINETY - .15, I_OUT, 'slam'); on('iend', C.END8 - .45, I_OUT, 'up');
on('jbar', C.P9 - .2, IJ_OUT, 'up'); on('jblade', C.THREE - .05, IJ_OUT, 'fade', { din: .2 }); on('j3', C.THREE, IJ_OUT, 'pop');
on('j1', C.NOBODY - .2, IJ_OUT, 'left'); on('j2', C.MEASURED - .2, IJ_OUT, 'left');
// K: either way, maths not opinion
const K_OUT = C.P11 - GO;
on('k0', C.P10 - .1, K_OUT, 'up'); on('k1', C.OPENS - .25, K_OUT, 'left'); on('k2', C.NOT10 - .2, K_OUT, 'right');
on('k3', C.SETTLES10 - .2, K_OUT, 'up'); on('k4', C.MATHS - .15, K_OUT, 'slam');
// L: milliseconds; the phone is too slow
const L_OUT = C.P12 - GO;
on('l0', C.CATCH - .2, L_OUT, 'slam'); on('lsw', C.GAPS11 - .2, L_OUT, 'pop'); on('lgap', C.GAPS11 - .1, L_OUT, 'pop');
on('lcl', C.MILLI + .45, L_OUT, 'slam'); on('lphone', C.BYTIME - .2, L_OUT, 'up'); on('lgone', C.GONE - .1, L_OUT, 'slam');
// M: around the clock
const M_OUT = C.P13 - GO;
on('m0', C.P12 - .1, M_OUT, 'up'); on('mdial', C.P12 + .05, M_OUT, 'pop');
// N: the pre-flight checklist
const N_OUT = C.P15 - GO;
on('n0', C.P13 - .1, N_OUT, 'slam'); on('nrun', C.P13 + .15, N_OUT, 'up'); on('nclip', C.P14 - .3, N_OUT, 'up');
on('nr1', C.COSTS - .2, null, 'left'); on('nr2', C.LIQ - .2, null, 'left'); on('nr3', C.SAME14 - .2, null, 'left'); on('nr4', C.EXEC - .2, null, 'left');
on('nnogo', C.NOGO - .1, N_OUT, 'slam');
// O: side by side
const O_OUT = C.P16 - GO;
on('o0', C.P15 - .1, O_OUT, 'up'); on('ol', C.SIDE15 - .25, O_OUT, 'left'); on('or', C.SIDE15 - .05, O_OUT, 'right'); on('ovs', C.TAPE15, O_OUT, 'pop');
document.querySelectorAll('#ol li').forEach((e, i) => on(e, C.BALL15 + .1 + i * .22, null, 'left'));
document.querySelectorAll('#or li').forEach((e, i) => on(e, C.TAPE15 + .1 + i * .22, null, 'left'));
// P: Parity's own words
const P_OUT = C.P17 - GO;
on('pq', C.P16 - .1, P_OUT, 'pop');
// Q: the payoff
const Q_OUT = C.WHICHP - GO;
on('q1', C.P17 - .1, Q_OUT, 'up'); on('q2', C.ISNT - .25, Q_OUT, 'slam'); on('q3', C.ISNT + .12, Q_OUT, 'slam');
// R: Papi's question; tell us in the comments, send it to a friend
const ECTA = C.CTA - .25;
on('r1', C.CRYSTALP - .2, ECTA, 'pop'); on('r2', C.TAPEP - .2, ECTA, 'pop');
if (!SITE) { on('r3', C.COMMENTS - .4, ECTA, 'up'); on('r4', C.SEND - .25, ECTA, 'up'); }
else ['r3', 'r4'].forEach(id => { $(id).style.display = 'none'; });     // his page: no comments line
// end card: this cut's own call to action
const END = { mtg: ['Go to', 'mtgtribe.com/parity', "It's all explained, step by step."],
  neutral: ['', 'Ask For The Full Picture', 'from the person who shared this video'],
  site: ['Keep scrolling: it\'s all explained right here.', 'Join Parity Now', 'Register and create your account'] }[VAR];
$('elead').textContent = END[0]; $('ectat').textContent = END[1]; $('ewho').textContent = END[2];
if (VAR === 'mtg') $('ecta').style.fontSize = '64px';
on(Q('#end .mk'), C.CTA - .1, null, 'pop', { din: .6 }); on(Q('#end .word'), C.CTA + .05, null, 'up');
on(Q('#end .ask'), C.PICTURE - .3, null, 'slam');
if (END[0]) on('elead', SITE ? C.KEEP - .1 : C.ACT - .1, null, 'up');
on('ecta', C.BTN, null, 'slam'); on('ewho', SITE ? C.REG - .1 : C.EXPL - .1, null, 'up'); on('emin', C.LEARN - .15, null, 'up'); on(Q('#end .risk'), C.LEARN + .6, null, 'fade');
if (SITE) { on('escroll', C.EXPL - .2, C.BTN - .45, 'up'); on('earrow', C.EXPL + .3, C.BTN - .45, 'fade'); }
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
const CARDCLIP = new Set(['facepalm', 'execute']);
const SKIP = { facepalm: .55, execute: .5 };            // these zoom in: the card starts on the close up
const SIDE = { x: -190, y: 700, s: 740, m: 'side' };
const CUT = { ball: SIDE, glued: SIDE, tape: SIDE, nod: SIDE, watch: SIDE, pilot: SIDE, nono: SIDE,
  hammock: { x: 230, y: 890, s: 600, m: 'scene' },        // in his hammock under the 24/7 dial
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
const LOOPR = { leftpoint: [3.7, 5.0], pilot: [.5, 3.3], hammock: [.3, 5.0] };   // pilot: he keeps ticking his boxes until the box fails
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
    pshadow.style.opacity = (cl(pin * 2) * (1 - pout) * .9 * (cut.name === 'hammock' ? .5 : 1)).toFixed(3);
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
  // A: the "?" goes as NO lands; the tools teaser
  $('aq').style.opacity = (1 - prog(t, C.NO0 - .05, .2)).toFixed(3);
  spinBall(Q('#atl .ballx'), t);
  // B: the ball's mist turns; the tape's blade runs out on "measuring tape"
  spinBall($('bball'), t); setTape($('btape'), out3(prog(t, C.TAPE1, .6)) * .92 + .08 * Math.sin(Math.max(0, t - C.MEASURES) * 4) * prog(t, C.MEASURES, .2));
  X.bball = t > C.CRYSTAL1 - .1 && t < C.CRYSTAL1 + .7 ? `scale(${(1 + .1 * Math.sin(Math.PI * prog(t, C.CRYSTAL1 - .1, .8))).toFixed(3)})` : '';
  X.bq = t > C.GUESSQ + .4 ? `scale(${(1 + .03 * Math.sin((t - C.GUESSQ) * 4)).toFixed(3)})` : '';
  // C: the chart inside the ball, up or down; D: the headline, the drop, the water
  const n = Math.round(lerp(2, WALK.length, prog(t, C.CRYPTO2, C.HEADLINE - C.CRYPTO2)));
  const bob = t < C.HEADLINE ? 26 * Math.sin((t - C.CRYPTO2) * 3.2) : 0;
  const pts = WALK.slice(0, n).map(([x, y], i) => [x, i === n - 1 ? y + bob : y]);
  CL.setAttribute('points', pts.map(p => p.join(',')).join(' '));
  const last = pts[pts.length - 1], dp = out3(prog(t, C.HEADLINE + .1, .55));
  CD.setAttribute('points', t < C.HEADLINE + .1 ? '' : `${last[0]},${last[1]} ${last[0] + 60 * dp},${last[1] + (660 - last[1]) * dp}`);
  const lvl = lerp(720, 300, io(prog(t, C.HEADLINE + .4, C.UNDER + .3 - C.HEADLINE - .4)));
  let wp = `M0 ${lvl}`; for (let x = 0; x <= 700; x += 20) wp += ` L${x} ${(lvl + 10 * Math.sin(x / 50 + t * 3) + 6 * Math.sin(x / 23 - t * 2)).toFixed(1)}`;
  $('dwav').setAttribute('d', wp + ' L700 720 L0 720Z');
  X.cup = t >= C.UP && t < C.DOWN ? `scale(${(1 + .08 * Math.sin((t - C.UP) * 9)).toFixed(3)})` : '';
  X.cdown = t >= C.DOWN ? `scale(${(1 + .08 * Math.sin((t - C.DOWN) * 9)).toFixed(3)})` : '';
  X.dunder = t > C.UNDER ? `translateY(${(6 * Math.sin((t - C.UNDER) * 4)).toFixed(1)}px)` : '';
  // F: the needle swings to fear, then to greed
  { let a = 6 * Math.sin(t * 5);
    if (t >= C.FEAR - .1) a = lerp(a, -64 + 4 * Math.sin(t * 9), out3(prog(t, C.FEAR - .1, .35)));
    if (t >= C.GREED - .1) a = lerp(-64, 64 + 4 * Math.sin(t * 9), back(prog(t, C.GREED - .1, .45)));
    $('needle').setAttribute('transform', `rotate(${a.toFixed(1)} 420 430)`); }
  // G: the ball goes down, greyed; the tape snaps out
  spinBall($('gball'), t);
  { const dp2 = out3(prog(t, C.DOWN6 - .1, .45)); X.gball = `translateY(${(120 * dp2).toFixed(1)}px)`; $('gball').style.filter = `grayscale(${dp2.toFixed(2)}) brightness(${(1 - .4 * dp2).toFixed(2)})`; }
  setTape($('gtape'), back(prog(t, C.TAPE6 - .05, .5)));
  // J: the blade measures the gap; the gap glows
  Q('#jblade i').style.transform = `scaleX(${out3(prog(t, C.THREE - .05, .4)).toFixed(3)})`;
  Q('#jbar .gp').style.boxShadow = t > C.THREE - .1 ? `inset 0 0 0 3px #ffd56b,0 0 ${(30 + 20 * Math.sin((t - C.THREE) * 5)).toFixed(0)}px rgba(255,213,107,.7)` : 'inset 0 0 0 3px #ffd56b';
  // K: maths, not opinion
  X.k4 = t > C.MATHS + .5 ? `scale(${(1 + .03 * Math.sin((t - C.MATHS) * 4)).toFixed(3)})` : '';
  // L: the stopwatch runs in milliseconds, the gap closes; the phone unlocks too late
  { const st = Math.max(0, t - (C.GAPS11 - .2)); $('lrd').textContent = '0.0' + String(Math.floor(st * 997) % 100).padStart(2, '0') + ' s';   // the hundredths and thousandths race: milliseconds
    Q('#lsw .hand').style.transform = `rotate(${(st * 720 % 360).toFixed(1)}deg)`;
    $('lgb').style.transform = `scaleX(${(1 - out3(prog(t, C.MILLI + .05, .4))).toFixed(3)})`;
    const rp = prog(t, C.UNLOCK - .1, C.GONE - C.UNLOCK + .2);
    $('lring').setAttribute('stroke-dasharray', `${(440 * rp).toFixed(1)} 440`);
    $('llk').textContent = t >= C.GONE - .1 ? '\u{1F513}' : '\u{1F512}'; }
  // M: the sun and the moon go round, the sweep keeps watching
  { const a = (t - C.TECH) * .9; $('msw').style.transform = `rotate(${((t - C.TECH) * 140).toFixed(1)}deg)`;
    $('msun').style.left = (290 + Math.sin(a) * 235).toFixed(1) + 'px'; $('msun').style.top = (290 - Math.cos(a) * 235).toFixed(1) + 'px';
    $('mmoon').style.left = (290 - Math.sin(a) * 235).toFixed(1) + 'px'; $('mmoon').style.top = (290 + Math.cos(a) * 235).toFixed(1) + 'px'; }
  // N: each box ticked on "Checked"; the plane rolls a little with each tick; one box fails: no go
  { const ck = [C.CHK1, C.CHK2, C.CHK3, C.CHK4];
    ['nr1', 'nr2', 'nr3', 'nr4'].forEach((id, i) => { const bx = Q('#' + id + ' .bx'); const fail = i === 1 && t >= C.FAILS - .05;
      const want = fail ? '\u2715' : t >= ck[i] - .05 ? '\u2713' : ''; if (bx.textContent !== want) bx.textContent = want;
      bx.className = 'bx' + (fail ? ' x' : want ? ' v' : '');
      const pp = fail ? prog(t, C.FAILS - .05, .25) : prog(t, ck[i] - .05, .25); bx.style.transform = want ? `scale(${(.6 + .4 * back(pp)).toFixed(3)})` : '';
      Q('#' + id).style.color = fail ? '#b3262b' : '#203040'; });
    const done = ck.filter(c => t >= c).length, rollTo = 30 + done * 150;
    const roll = t < C.FAILS ? lerp(30 + Math.max(0, done - 1) * 150, rollTo, out3(prog(t, ck[Math.max(0, done - 1)], .5))) : 30 + 4 * 150;
    $('nplane').style.left = roll.toFixed(1) + 'px';
    $('nplane').style.transform = t >= C.NOGO - .1 && t < C.NOGO + .5 ? `translateX(${(8 * Math.sin((t - C.NOGO) * 50)).toFixed(1)}px)` : ''; }
  // P: Parity's words light up as they are said
  [['pb1', C.PREDICT], ['pb2', C.INEFF]].forEach(([id, a]) => { const p = prog(t, a - .05, .3);
    $(id).style.textShadow = p > 0 ? `0 0 ${(24 * p).toFixed(0)}px rgba(255,213,107,${(.7 * p).toFixed(2)})` : 'none'; });
  // flashes on the big turns
  const fl = Math.max(t >= C.NO0 ? .2 * (1 - prog(t, C.NO0, .3)) : 0, t >= C.ISNT ? .2 * (1 - prog(t, C.ISNT, .35)) : 0, t >= C.MATHS ? .14 * (1 - prog(t, C.MATHS, .3)) : 0);
  $('flash').style.opacity = fl.toFixed(3);
  // end card
  $('end').style.opacity = out3(prog(t, ECTA, .5)).toFixed(3);
  const sh = Q('#end .sheen'); const spp = t >= C.BTN + .6 ? ((t - C.BTN - .6) % 2.4) / 1.1 : 2;
  sh.style.opacity = spp < 1 ? '1' : '0'; sh.style.transform = `translateX(${(-200 + 1000 * cl(spp)).toFixed(0)}px) skewX(-18deg)`;
  if (SITE) { const sp = Math.max(0, t - (C.EXPL - .2)); $('els').style.transform = `translateY(${(-(sp * 70) % (7 * 76)).toFixed(1)}px)`;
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
