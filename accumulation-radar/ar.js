/* Accumulation Radar (mtgtribe.com/accumulation-radar), 22 Dec 2026. The page is complete without this file (dated research
   figures). This adds, in the visitor's own browser: live prices, ranks, supply, ATH, ATL and performance from CoinGecko every
   60 seconds, charts (7 days from CoinGecko; 30 days, 1 year and Max from Binance, or CoinGecko where Binance has no match), the
   Fear and Greed index, the $ and R switch, sorting, filters, the size check and the countdowns.
   A Binance chart is only drawn when its last price is within 6% of CoinGecko's price for that coin: tickers are shared (LIT on
   Binance is Litentry, not Lighter), so a ticker alone is never trusted. */
(function () {
'use strict';
const d = document, CG = 'https://api.coingecko.com/api/v3', TZ = 'Africa/Johannesburg';
const $ = (s, r) => (r || d).querySelector(s), $$ = (s, r) => [...(r || d).querySelectorAll(s)];
const DATA = JSON.parse($('#ar-data').textContent), C = DATA.coins, BY = {};
C.forEach((c, i) => { BY[c.sym] = c; c.n = i; c.card = $('#c-' + c.sym.toLowerCase()); c.rung = $('.road [data-sym="' + c.sym + '"]'); c.range = '7'; });
const S = { ccy: 'USD', zar: null, t: null, busy: false, mult: 1, ref: DATA.ref, glob: null };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- numbers ---------- */
function money(usd) {
 const z = S.ccy === 'ZAR' && S.zar, v = usd * (z ? S.zar : 1), s = z ? 'R' : '$', a = Math.abs(v);
 if (a >= 1e15) return s + Math.round(v / 1e12).toLocaleString('en-US') + 'T';
 if (a >= 1e12) return s + (v / 1e12).toFixed(a >= 1e14 ? 0 : a >= 1e13 ? 1 : 2) + 'T';
 if (a >= 1e9) return s + (v / 1e9).toFixed(a >= 1e11 ? 0 : 1) + 'B';
 if (a >= 1e6) return s + (v / 1e6).toFixed(1) + 'M';
 if (a >= 1000) return s + Math.round(v).toLocaleString('en-US');
 if (a >= 1) return s + v.toFixed(2);
 if (a >= 0.01) return s + v.toFixed(4);
 return a > 0 ? s + v.toFixed(Math.min(14, 2 - Math.floor(Math.log10(a)))) : s + '0';
}
function count(n) {
 if (n >= 1e12) return +(n / 1e12).toFixed(2) + ' trillion';
 if (n >= 999.5e6) return (n / 1e9).toFixed(n >= 1e11 ? 0 : 1) + ' billion';
 return (n / 1e6).toFixed(n >= 1e8 ? 0 : 1) + ' million';
}
const xf = (x) => x >= 9.95 ? String(Math.round(x)) : x.toFixed(1);
const pct = (v) => typeof v === 'number' && isFinite(v) ? '<span class="' + (v >= 0 ? 'up' : 'dn') + '">' + (v >= 0 ? '▲' : '▼') + ' ' + (v >= 1000 ? (v / 100 + 1).toFixed(0) + 'x' : Math.abs(v) >= 100 ? Math.round(Math.abs(v)) + '%' : Math.abs(v).toFixed(1) + '%') + '</span>' : '<span class="mu">not yet</span>';
const day = (x) => { const t = new Date(x); return !x || isNaN(t) ? '' : t.toLocaleDateString('en-ZA', { day: 'numeric', month: 'short', year: 'numeric', timeZone: TZ }); };
const clock = (t) => new Date(t).toLocaleTimeString('en-ZA', { hour: '2-digit', minute: '2-digit', timeZone: TZ });
function far(p, ref) { const v = (p / ref - 1) * 100; return v < 0 && v <= -99.5 ? 'over 99%' : Math.round(Math.abs(v)).toLocaleString('en-US') + '%'; }
const usd = (v) => '<span data-usd="' + v + '">' + money(v) + '</span>';
function repaint() { $$('[data-usd]').forEach((x) => { x.textContent = money(+x.dataset.usd); }); }
const set = (el, h) => { if (el) el.innerHTML = h; };

/* ---------- merge the live row into a coin ---------- */
function peak(c) { // the peak the page measures against: CoinGecko's ATH unless the research says why not (Zcash, Aero)
 const o = c.peak; let p = o ? o.p : c.ath, dt = o ? o.d : c.athD;
 if (o && c.live && c.ath > o.p && !o.ignore) { p = c.ath; dt = c.athD; }
 if (c.p > p) { p = c.p; dt = new Date().toISOString(); }
 return { p, d: dt };
}
function take(rows) {
 const L = {}; rows.forEach((r) => { L[r.id] = r; });
 C.forEach((c) => {
  const r = L[c.id]; if (!r || !(r.current_price > 0) || String(r.symbol).toUpperCase() !== c.sym) return;
  c.live = true; c.p = r.current_price; c.mc = r.market_cap || c.mc; if (r.total_volume > 0) c.vol = r.total_volume; c.circ = r.circulating_supply || c.circ; c.tot = r.total_supply || c.tot; if (c.burnt) c.max = c.tot;
  c.rank = r.market_cap_rank; c.ath = r.ath || c.ath; c.athD = r.ath_date || c.athD; c.atl = r.atl || c.atl; c.atlD = r.atl_date || c.atlD; c.img = r.image;
  const g = (k) => r['price_change_percentage_' + k + '_in_currency'];
  c.d1 = g('24h'); c.d7 = g('7d'); c.d30 = g('30d'); c.d365 = g('1y');
  const a = r.sparkline_in_7d && r.sparkline_in_7d.price;
  if (a && a.length > 5) { const end = Date.parse(r.last_updated) || Date.now(); c.week = a.map((v, i) => [end - (a.length - 1 - i) * 36e5, v]); }
 });
 const g = L['pax-gold']; if (g && g.current_price) S.ref.gold = g.current_price * DATA.goldOz;
 S.ref.btc = BY.BTC.mc; S.ref.eth = BY.ETH.mc; S.ref.sol = BY.SOL.mc;
}

/* ---------- cards ---------- */
function logo(box, c) {
 const l = $('.logo', box); if (!l || !/^https:\/\//.test(c.img || '')) return;
 const i = new Image(44, 44); i.alt = ''; if (c.sym === 'ONDO') i.className = 'dk'; i.loading = 'lazy'; i.src = c.img; i.onerror = () => i.replaceWith(l); l.replaceWith(i);
}
function vsBig(v) { // how big an amount is, in words anyone can picture
 const r = S.ref, T = [['all the gold in the world', r.gold], ['Bitcoin today', r.btc], ['Ethereum today', r.eth], ['Solana today', r.sol]];
 for (const [n, m] of T) if (v >= m * 0.95) { const x = v / m; return x < 1.05 ? 'about the size of ' + n : (x >= 1.95 ? 'about ' + (x >= 9.5 ? Math.round(x).toLocaleString('en-US') : +x.toFixed(1)) + ' times the size of ' : 'bigger than ') + n; }
 return 'smaller than Solana today';
}
function paintCard(c) {
 const h = c.card, k = peak(c), x = k.p / c.p;
 logo(h, c);
 set($('.price', h), usd(c.p)); $('.pnote', h).hidden = true;
 set($('.c1', h), pct(c.d1) + ' 24h'); set($('.c7', h), pct(c.d7) + ' 7d'); $('.chips', h).hidden = false;
 if (c.rank) { const r = $('.rank', h); r.hidden = false; r.textContent = '#' + c.rank; }
 set($('.need', h), x <= 1.0005 ? '<div class="n">ATH</div><p><b>At its all-time high</b> right now.</p>' : '<div class="n">' + xf(x) + 'x</div><p>The price would need to grow about <b>' + xf(x) + ' times</b> to get back to its peak of <b>' + usd(k.p) + '</b>.</p>');
 if (c.vol) set($('.vol', h), usd(c.vol)); // CoinGecko only: when the page runs on its backup source the dated or last live figure stays
 set($('.mc', h), usd(c.mc)); set($('.mca', h), usd(k.p * c.circ));
 const e = (hi) => { const v = hi ? c.ath : c.atl, dt = day(hi ? c.athD : c.atlD); return usd(v) + '<small class="mu ext-s">' + (hi ? (c.p < v ? far(c.p, v) + ' below it now' : 'New ATH today') : (c.p > v ? far(c.p, v) + ' above it now' : 'New ATL today')) + (dt ? ' · ' + dt : '') + '</small>'; };
 set($('.ath', h), e(1)); set($('.atl', h), e(0));
 if (c.max) { $('.msup', h).textContent = count(c.max); $('.supbar i', h).style.width = Math.min(100, c.circ / c.max * 100).toFixed(0) + '%'; }
 $('.out', h).textContent = count(c.circ) + ' circulating' + (c.max ? ' (' + Math.round(c.circ / c.max * 100) + (c.burnt ? '% of what is left)' : '% of max supply)') : ' today');
 $$('.dcirc', h).forEach((n) => { n.textContent = count(c.circ); });
 const t = k.p * 10 * c.circ;
 set($('.vs', h), '10x past its peak would be <b>' + usd(k.p * 10) + '</b> a coin and a market cap of <b>' + usd(t) + '</b>: ' + vsBig(t) + '.');
 if (c.range === '7') chart(c);
}

/* ---------- charts ---------- */
const cache = {};
function draw(c, pts, note) {
 const box = $('.plot', c.card), W = 300, H = 96, v = pts.map((p) => p[1]), k = peak(c).p;
 const mn = Math.min(...v), mx = Math.max(...v), r = mx - mn || mx || 1, t0 = pts[0][0], tr = pts[pts.length - 1][0] - t0 || 1;
 const X = (t) => (t - t0) / tr * W, Y = (p) => 6 + (H - 12) * (1 - (p - mn) / r);
 const line = pts.map((p, i) => (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join('');
 const up = v[v.length - 1] >= v[0], col = up ? '#46e08f' : '#ff7a6b', id = 'g' + c.sym, ch = (v[v.length - 1] / v[0] - 1) * 100;
 const near = mx >= k * 0.97 && c.range !== '7';
 box.innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none" role="img" aria-label="' + esc(c.name) + ' price, ' + esc(note) + ', ' + (up ? 'up ' : 'down ') + Math.abs(ch).toFixed(0) + '%. Low ' + money(mn) + ', high ' + money(mx) + '"><defs><linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + col + '" stop-opacity=".26"/><stop offset="1" stop-color="' + col + '" stop-opacity="0"/></linearGradient></defs><path d="' + line + 'L' + W + ' ' + H + 'L0 ' + H + 'Z" fill="url(#' + id + ')" stroke="none"/>' + (near ? '<path class="pk" d="M0 ' + Y(Math.min(k, mx)).toFixed(1) + 'H' + W + '"/>' : '') + '<path class="ln" d="' + line + '" stroke="' + col + '"/></svg><i class="cx" hidden></i><i class="cd" hidden></i><span class="tip" hidden></span>';
 box._p = { pts, X, Y, W, H };
 $('.cnote', c.card).innerHTML = pct(ch) + ' ' + esc(note);
}
function msg(c, t) { const b = $('.plot', c.card); b._p = null; b.innerHTML = '<span class="msg">' + esc(t) + '</span>'; $('.cnote', c.card).textContent = ''; }
const DUR = { 7: 7, 30: 30, 365: 365 }, NOTE = { 7: 'in 7 days', 30: 'in 30 days', 365: 'in 1 year' };
async function get(url) { const r = await fetch(url); if (!r.ok) throw new Error(r.status); return r.json(); }
async function history(c, range) {
 const key = c.sym + range; if (cache[key]) return cache[key];
 const fit = (p) => Math.abs(p[p.length - 1][1] / c.p - 1) < 0.06;
 let part = null;
 if (c.bn) {
  try {
   const q = range === 'max' ? 'interval=1w&limit=1000' : range === '365' ? 'interval=1d&limit=365' : range === '7' ? 'interval=1h&limit=168' : 'interval=4h&limit=180';
   const p = (await get('https://data-api.binance.vision/api/v3/klines?symbol=' + c.bn + 'USDT&' + q)).map((k) => [k[6] > Date.now() ? Date.now() : k[6], +k[4]]);
   if (p.length > 5 && fit(p)) { if (range === 'max' || Date.now() - p[0][0] > DUR[range] * 864e5 * 0.9) return (cache[key] = p); part = p; }
  } catch (e) { /* try CoinGecko */ }
 }
 // DefiLlama keeps the history of the coins Binance does not have (or has only had for a few weeks)
 try {
  const j = await get('https://coins.llama.fi/chart/coingecko:' + c.id + (range === '7' ? '?span=168&period=1h' : range === '30' ? '?span=180&period=4h' : '?span=365&period=1d')), k = j.coins['coingecko:' + c.id];
  const p = k ? k.prices.map((x) => [x.timestamp * 1000, x.price]) : [];
  if (p.length > 5 && fit(p) && !(part && p.length < part.length)) return (cache[key] = p);
 } catch (e) { /* try CoinGecko */ }
 try { const j = await get(CG + '/coins/' + c.id + '/market_chart?vs_currency=usd&days=' + range); if (j.prices && j.prices.length > 5) return (cache[key] = j.prices); } catch (e) { if (!part) throw e; }
 return part;
}
async function chart(c) {
 const range = c.range;
 $$('.cr button', c.card).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.r === range)));
 if (range === '7' && c.week) { draw(c, c.week, NOTE[7]); return; }
 if (!cache[c.sym + range]) msg(c, 'Loading the chart');
 try {
  const p = await history(c, range); if (c.range !== range) return;
  const short = range === 'max' || Date.now() - p[0][0] < DUR[range] * 864e5 * 0.9;
  draw(c, p, short ? 'since ' + new Date(p[0][0]).toLocaleDateString('en-ZA', { month: 'short', year: 'numeric', timeZone: TZ }) : NOTE[range]);
 } catch (e) { if (c.range === range) msg(c, 'This chart is busy right now. Try again in a minute.'); }
}
function hover(box, cx) {
 const o = box._p; if (!o) return; const b = box.getBoundingClientRect(), x = Math.max(0, Math.min(1, (cx - b.left) / b.width)) * o.W;
 let lo = 0, hi = o.pts.length - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (o.X(o.pts[m][0]) < x) lo = m; else hi = m; }
 const p = Math.abs(o.X(o.pts[lo][0]) - x) < Math.abs(o.X(o.pts[hi][0]) - x) ? o.pts[lo] : o.pts[hi], L = o.X(p[0]) / o.W * 100, T = o.Y(p[1]) / o.H * 100;
 const [a, dot, tip] = [$('.cx', box), $('.cd', box), $('.tip', box)];
 a.hidden = dot.hidden = tip.hidden = false; a.style.left = dot.style.left = L + '%'; dot.style.top = T + '%';
 const long = o.pts[o.pts.length - 1][0] - o.pts[0][0] > 60 * 864e5;
 tip.innerHTML = esc(money(p[1])) + ' <small>' + new Date(p[0]).toLocaleString('en-ZA', long ? { day: 'numeric', month: 'short', year: 'numeric', timeZone: TZ } : { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit', timeZone: TZ }) + '</small>';
 const w = tip.offsetWidth / 2, px = L / 100 * b.width; tip.style.left = Math.max(w, Math.min(b.width - w, px)) + 'px';
}
$$('.plot').forEach((b) => {
 b.addEventListener('pointermove', (e) => hover(b, e.clientX)); b.addEventListener('pointerdown', (e) => hover(b, e.clientX));
 b.addEventListener('pointerleave', () => { $$('.cx,.cd,.tip', b).forEach((n) => { n.hidden = true; }); });
});
C.forEach((c) => $('.cr', c.card).addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) { c.range = b.dataset.r; chart(c); } }));
// one control for every chart; long ranges load only when their card is near the screen
const seen = 'IntersectionObserver' in window ? new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { seen.unobserve(e.target); chart(BY[e.target.dataset.sym]); } }), { rootMargin: '300px' }) : null;
$('#allr').addEventListener('click', (e) => {
 const b = e.target.closest('button'); if (!b) return;
 $$('#allr button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
 C.forEach((c) => { c.range = $('.cr [data-r="' + b.dataset.r + '"]', c.card) ? b.dataset.r : '365'; $$('.cr button', c.card).forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.r === c.range))); if (seen && c.range !== '7') { seen.unobserve(c.card); seen.observe(c.card); } else chart(c); });
});

/* ---------- the road back to the peak ---------- */
function road() {
 const box = $('#ladder');
 C.slice().sort((a, b) => peak(a).p / a.p - peak(b).p / b.p).forEach((c) => {
  const r = c.rung, k = peak(c), x = k.p / c.p, w = Math.min(100, 100 / x).toFixed(1) + '%';
  logo(r, c); $('.fill', r).style.width = $('.dot', r).style.left = w; $('.xv', r).textContent = xf(x) + 'x';
  set($('.pr', r), usd(c.p) + ' today, peak ' + usd(k.p) + (c.live ? ' ' + pct(c.d1) : ''));
  $('.track', r).setAttribute('aria-label', c.name + ' is at ' + (100 / x).toFixed(0) + '% of its peak');
  box.appendChild(r);
 });
}

/* ---------- compare ---------- */
function compare() {
 C.forEach((c) => {
  const put = (k, v, h) => $$('[data-cmp="' + c.sym + '"] [data-k="' + k + '"]').forEach((td) => { td.dataset.v = v == null ? '' : v; td.innerHTML = h; });
  if (c.live) [['d1', c.d1], ['d7', c.d7], ['d30', c.d30], ['d365', c.d365]].forEach(([k, v]) => { if (typeof v === 'number') put(k, v, pct(v)); });
  put('circ', c.max ? c.circ / c.max : '', c.max ? Math.round(c.circ / c.max * 100) + '%' : 'No max');
 });
}
$$('.cmp thead button').forEach((b) => b.addEventListener('click', () => {
 const th = b.parentNode, tb = $('tbody', th.closest('table')), i = [...th.parentNode.children].indexOf(th), first = th.dataset.first || 'descending';
 const dir = th.getAttribute('aria-sort') === first ? (first === 'descending' ? 'ascending' : 'descending') : first;
 $$('th', th.parentNode).forEach((x) => x.removeAttribute('aria-sort')); th.setAttribute('aria-sort', dir);
 const val = (r) => { const v = r.children[i].dataset.v; return v === '' || v === undefined ? null : isNaN(+v) ? v : +v; };
 $$('tr', tb).sort((p, q) => { const a = val(p), z = val(q); if (a === null) return z === null ? 0 : 1; if (z === null) return -1; return (a < z ? -1 : a > z ? 1 : 0) * (dir === 'ascending' ? 1 : -1); }).forEach((r) => tb.appendChild(r));
}));
function view(v) { $$('#cmpv button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.v === v))); $$('.cmp').forEach((t) => { t.hidden = t.dataset.view !== v; }); }
$('#cmpv').hidden = false; view('perf');
$('#cmpv').addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) view(b.dataset.v); });

/* ---------- size check ---------- */
const LO = 8.5, HI = 15; // from about $300 million to $1,000 trillion, each step is 10 times
const at = (v) => Math.max(0, Math.min(100, (Math.log10(v) - LO) / (HI - LO) * 100)).toFixed(1) + '%';
function sizes() {
 const m = S.mult, r = S.ref, rows = C.map((c) => ({ c, v: peak(c).p * m * c.circ })).sort((a, b) => b.v - a.v);
 const over = rows.filter((x) => x.v >= r.btc && (x.c.sym !== 'BTC' || m > 1)), gold = rows.filter((x) => x.v >= r.gold);
 const nm = (a) => a.length > 4 ? a.length + ' of the 21 coins' : a.map((x) => x.c.name).join(', ').replace(/, ([^,]*)$/, ' and $1');
 set($('#sizev'), (m === 1 ? '<b>Back at the peak price</b>, with today\'s supply: ' : '<b>At ' + m + ' times the peak price</b>, with today\'s supply: ') +
  (over.length ? '<b>' + nm(over) + '</b> would be worth more than Bitcoin is worth today' + (gold.length ? ', and <b>' + nm(gold) + '</b> more than all the gold in the world.' : '.') : 'every coin except Bitcoin would still be smaller than Bitcoin is today.') +
  (m === 1 ? ' Where a coin has more supply now than it had at its peak, that is a bigger size than it has ever been.' : m === 10 ? ' The smaller coins have the most room here.' : ' The smaller a coin is today, the more room it has.'));
 $('#sizes').innerHTML = rows.map(({ c, v }) => '<div class="dotr"><div class="who">' + c.sym + '</div><div class="track" role="img" aria-label="' + esc(c.name) + ': ' + money(v) + ', ' + vsBig(v) + '"><span class="mark" style="left:' + at(r.btc) + '"></span><span class="mark g" style="left:' + at(r.gold) + '"></span><div class="dot' + (v >= r.btc ? ' big' : '') + '" style="left:' + at(v) + '"></div></div><div class="x">' + usd(v) + '</div><div class="vd">' + usd(peak(c).p * m) + ' a coin: <b>' + vsBig(v) + '</b></div></div>').join('');
 set($('#k-btc'), usd(r.btc)); set($('#k-gold'), usd(r.gold));
}
$('#sizeb').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; S.mult = +b.dataset.m; $$('#sizeb button').forEach((x) => x.setAttribute('aria-pressed', String(x === b))); sizes(); });

/* ---------- top tiles ---------- */
function tiles() {
 const b = BY.BTC, near = C.slice().sort((a, z) => peak(a).p / a.p - peak(z).p / z.p)[0];
 set($('#k-b'), usd(b.p)); if (b.live) set($('#k-bs'), pct(b.d1) + ' <span class="mu">24h</span>');
 if (S.glob) { set($('#k-m'), usd(S.glob.total_market_cap.usd)); set($('#k-ms'), pct(S.glob.market_cap_change_percentage_24h_usd) + ' <span class="mu">24h</span>'); }
 $('#k-c').textContent = near.sym + ' · ' + xf(peak(near).p / near.p) + 'x'; set($('#k-cs'), esc(near.name) + ' at ' + usd(near.p));
 const all = C.filter((c) => c.live && typeof c.d1 === 'number');
 if (all.length) { const up = all.filter((c) => c.d1 >= 0).length; $('#k-u').textContent = up + ' of ' + all.length; }
}
async function mood() {
 try {
  const v = (await get('https://api.alternative.me/fng/?limit=1')).data[0], n = +v.value;
  $('#k-f').textContent = n + ' of 100'; $('#k-fs').textContent = v.value_classification.replace(/\b\w/g, (x) => x.toUpperCase()); $('#k-fg').hidden = false; $('#k-fg i').style.left = n + '%';
 } catch (e) { /* the research figure stays */ }
}

/* ---------- sort, filter, open ---------- */
const box = $('#cards');
function order() {
 const k = $('#sort').value, x = (c) => peak(c).p / c.p, num = (v) => typeof v === 'number' ? v : -1e9;
 const f = { list: (a, b) => a.n - b.n, near: (a, b) => x(a) - x(b), far: (a, b) => x(b) - x(a), cap: (a, b) => b.mc - a.mc, d1: (a, b) => num(b.d1) - num(a.d1), d30: (a, b) => num(b.d30) - num(a.d30), d365: (a, b) => num(b.d365) - num(a.d365) }[k];
 C.slice().sort(f).forEach((c) => box.appendChild(c.card));
}
$('#sort').addEventListener('change', order);
function show(g) {
 let n = 0; C.forEach((c) => { const y = g === 'all' || c.group === g; c.card.hidden = !y; if (y) n++; });
 $$('#filters button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.g === g)));
 $('#fcount').textContent = g === 'all' ? '' : 'Showing ' + n + ' of ' + C.length + ' coins';
}
$('#ctools').hidden = false; $('#filters').hidden = false;
$('#filters').addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) show(b.dataset.g); });
const oa = $('#openall');
oa.addEventListener('click', () => { const o = oa.getAttribute('aria-pressed') !== 'true'; $$('.more1').forEach((x) => { x.open = o; }); oa.setAttribute('aria-pressed', String(o)); oa.textContent = o ? 'Close all details' : 'Open all details'; });
function toHash() { // a link straight to one coin, for example #c-sol
 const c = /^#c-/.test(location.hash) && BY[location.hash.slice(3).toUpperCase()]; if (!c) return;
 show('all'); c.card.scrollIntoView({ behavior: calm ? 'auto' : 'smooth' }); c.card.classList.remove('hit'); void c.card.offsetWidth; c.card.classList.add('hit');
}
addEventListener('hashchange', toHash);
d.addEventListener('click', (e) => { const a = e.target.closest('a[href^="#c-"]'); if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); toHash(); } });

/* ---------- dates ---------- */
let dk = 'all', allDates = false;
function dates() {
 let next = null, n = 0;
 $$('.date').forEach((x) => {
  const left = Math.ceil((new Date(x.dataset.d + 'T00:00:00+02:00') - Date.now()) / 864e5), ok = left >= 0 && (dk === 'all' || x.dataset.k === dk);
  $('.left', x).textContent = left > 0 ? (x.dataset.approx ? 'About ' : '') + left.toLocaleString('en-US') + (left === 1 ? ' day left' : ' days left') : left === 0 ? 'Today' : 'Passed';
  if (ok) n++; x.hidden = !ok || (!allDates && n > 12);
  if (left >= 0 && !next && !x.dataset.approx) next = { left, x };
 });
 $('#nodates').hidden = n > 0; $('#moredates').hidden = allDates || n <= 12; $('#moredates').textContent = 'Show all ' + n + ' dates';
 $('#k-d').textContent = next ? (next.left === 0 ? 'Today' : next.left + (next.left === 1 ? ' day' : ' days')) : 'None set';
 $('#k-ds').textContent = next ? $('h3', next.x).textContent : '';
}
$('#dfil').hidden = false;
$('#moredates').addEventListener('click', () => { allDates = true; dates(); });
$('#dfil').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; dk = b.dataset.k; $$('#dfil button').forEach((x) => x.setAttribute('aria-pressed', String(x === b))); dates(); });

/* ---------- load ---------- */
function setLive(state, text) { $('#live').className = 'live ' + state; $('#lt').textContent = text; }
function paint() { C.forEach((c) => { if (c.live) paintCard(c); }); road(); compare(); sizes(); tiles(); if ($('#sort').value !== 'list') order(); repaint(); }
// CoinGecko is busy: the prices and the 24 hour and 7 day moves from DefiLlama, so the page stays live
async function backup() {
 const u = 'https://coins.llama.fi/', ids = C.map((c) => 'coingecko:' + c.id).concat('coingecko:pax-gold').join(',');
 const [p, a, b] = await Promise.all([get(u + 'prices/current/' + ids), get(u + 'percentage/' + ids + '?period=1d').catch(() => null), get(u + 'percentage/' + ids + '?period=7d').catch(() => null)]);
 let n = 0; const G = p.coins['coingecko:pax-gold'];
 C.forEach((c) => {
  const k = 'coingecko:' + c.id, r = p.coins[k]; if (!r || !(r.price > 0) || String(r.symbol).toUpperCase() !== c.sym || Date.now() / 1000 - r.timestamp > 7200) return;
  n++; c.live = true; c.p = r.price; c.mc = r.price * c.circ; if (a) c.d1 = a.coins[k]; if (b) c.d7 = b.coins[k];
 });
 if (n < C.length / 2) throw new Error('backup'); if (G && G.price) S.ref.gold = G.price * DATA.goldOz;
 S.ref.btc = BY.BTC.mc; S.ref.eth = BY.ETH.mc; S.ref.sol = BY.SOL.mc;
}
async function load() {
 if (S.busy) return; S.busy = true; $('#rf').classList.add('spin');
 const ctl = new AbortController(), to = setTimeout(() => ctl.abort(), 12000), o = { signal: ctl.signal, cache: 'no-store' };
 try {
  const [m, g] = await Promise.all([
   fetch(CG + '/coins/markets?vs_currency=usd&ids=' + C.map((c) => c.id).concat('pax-gold').join(',') + '&sparkline=true&price_change_percentage=24h,7d,30d,1y&per_page=50', o),
   fetch(CG + '/global', o).catch(() => null)]);
  if (!m.ok) throw new Error('markets ' + m.status);
  take(await m.json());
  if (g && g.ok) { const j = await g.json(), t = j && j.data && j.data.total_market_cap; if (t && t.usd) { S.glob = j.data; if (t.zar) S.zar = t.zar / t.usd; } }
  S.t = Date.now(); paint(); setLive('on', 'Live · ' + clock(S.t));
 } catch (e) {
  try { await backup(); S.t = Date.now(); paint(); setLive('on', 'Live · ' + clock(S.t)); }
  catch (e2) { setLive('off', S.t ? 'Last live ' + clock(S.t) : 'Research figures, ' + DATA.asof); }
 }
 finally { clearTimeout(to); S.busy = false; setTimeout(() => $('#rf').classList.remove('spin'), 400); }
 if (!S.zar) { // backup rand rate from MTG's own price service
  try { const z = (await get('https://quotes.mtgtribe.com/quotes?s=ZAR=X')).q['ZAR=X']; if (z && z.p) S.zar = z.p; } catch (e) { /* stays in dollars */ }
 }
 const zb = $('.ccy [data-c=ZAR]'); zb.disabled = !S.zar; zb.title = S.zar ? '' : 'Rand rate not available right now';
 repaint();
}
const cb = $$('.ccy button'); // the same saved choice as the other two radars
function ccy(c) { S.ccy = c; cb.forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.c === c))); }
cb.forEach((b) => b.addEventListener('click', () => { if (b.disabled) return; ccy(b.dataset.c); try { localStorage.setItem('p1ccy', S.ccy); } catch (e) { /* private mode */ } repaint(); }));
try { if (localStorage.getItem('p1ccy') === 'ZAR') ccy('ZAR'); } catch (e) { /* ignore */ }
$('#rf').addEventListener('click', load);

/* ---------- light the tab of the section in view ---------- */
const nav = $('.tabs'), tabs = $$('a', nav);
if ('IntersectionObserver' in window) {
 const io = new IntersectionObserver((es) => es.forEach((en) => {
  if (!en.isIntersecting) return;
  tabs.forEach((a) => {
   const on = a.getAttribute('href') === '#' + en.target.id; a.classList.toggle('on', on);
   if (on) { a.setAttribute('aria-current', 'true'); nav.scrollTo({ left: Math.max(0, a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2), behavior: calm ? 'auto' : 'smooth' }); } else a.removeAttribute('aria-current');
  });
 }), { rootMargin: '-45% 0px -50% 0px' });
 $$('main > section').forEach((s) => io.observe(s));
}
/* the page name shrinks just enough to stay clear of the live dot when a phone's text is set very large (MTG, 22 Dec 2026) */
{
 const b = $('.brand b'), dot = $('#live i'); let was = null;
 const fit = () => {
  if (was !== null) b.style.fontSize = was;
  was = b.style.fontSize;
  const g = d.createRange(); g.selectNodeContents(b);
  for (let i = 0; i < 3; i++) {
   const n = g.getBoundingClientRect(), room = dot.getBoundingClientRect().left - 6 - n.left;
   if (n.width <= room || room < 40) break;
   b.style.fontSize = parseFloat(getComputedStyle(b).fontSize) * (room - 1) / n.width + 'px';
  }
 };
 fit(); addEventListener('resize', fit);
 if (d.fonts) d.fonts.ready.then(fit);
 if ('ResizeObserver' in window) { const ro = new ResizeObserver(fit); ro.observe($('.ccy')); ro.observe($('#live')); }
}
dates(); road(); sizes(); toHash(); load(); mood();
setInterval(() => { if (!d.hidden) { dates(); load(); } }, 60000);
d.addEventListener('visibilitychange', () => { if (!d.hidden && (!S.t || Date.now() - S.t > 55000)) load(); });
})();
