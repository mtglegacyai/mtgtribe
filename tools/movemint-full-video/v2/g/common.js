// Shared helpers for the v2 graphics (card 940 x 1175). Scenes add themselves to S.
const CW = 940, CH = 1175;
const $ = s => document.querySelector(s), root = $('#root');
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eb = x => { x = cl(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
function el(cls, html, css) { const d = document.createElement('div'); d.className = cls; if (html != null) d.innerHTML = html; if (css) Object.assign(d.style, css); root.appendChild(d); return d; }
function pos(d, x, y) { d.style.left = x + 'px'; d.style.top = y + 'px'; }
// a pop-in: invisible before t0, springs to full size; optional slide
function pop(d, t, t0, dur = 0.3, from = 0.4, dy = 0) { const q = (t - t0) / dur; d.style.opacity = q < 0 ? 0 : cl(q * 3); d.style.transform = q < 0 ? `scale(${from})` : `translateY(${(dy * (1 - eo(q))).toFixed(1)}px) scale(${(from + (1 - from) * eb(q)).toFixed(3)})`; }
function show(d, on) { d.style.display = on ? '' : 'none'; }
function center(d, cx, cy) { const r = d.getBoundingClientRect(); d.style.left = (cx - r.width / 2) + 'px'; d.style.top = (cy - r.height / 2) + 'px'; }
// fade an element in at tIn and (optionally) out at tOut, each over dur seconds, with an optional slide (px) on the way in
function fade(d, t, tIn, tOut = 1e9, dur = 0.3, dy = 0) { const a = eo((t - tIn) / dur), b = 1 - eio((t - tOut) / dur); d.style.opacity = cl(Math.min(a, b)).toFixed(3); d.style.transform = `translateY(${(dy * (1 - a)).toFixed(1)}px)`; }
// a gentle idle float, for life in still moments (px amplitude, seconds per cycle)
function bob(t, amp = 6, per = 3, ph = 0) { return amp * Math.sin(2 * Math.PI * t / per + ph); }
// scene-only styles: css('.myClass{...}')
function css(txt) { const s = document.createElement('style'); s.textContent = txt; document.head.appendChild(s); }
const S = {};
