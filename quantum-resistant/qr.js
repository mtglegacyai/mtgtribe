/* Quantum Resistant Coins Radar (mtgtribe.com/quantum-resistant). 22 Dec 2026: behaves like Path to $1 Radar.
   The page is complete without this file. This adds live prices, logos, 7 day charts, ranks, ATH and ATL from CoinGecko (in
   the visitor's browser, every 60 seconds), the $ and R switch, the countdowns, the coin filter and the tab highlight.
   A live figure replaces a research figure only when CoinGecko's ticker matches the coin's ticker and the price is within
   50 times of the research price, so a wrong coin with a similar name can never be shown. */
(function () {
'use strict';
const d = document, CG = 'https://api.coingecko.com/api/v3', RESEARCH = '21 Dec 2026', TZ = 'Africa/Johannesburg';
const $ = (s, r) => (r || d).querySelector(s), $$ = (s, r) => [...(r || d).querySelectorAll(s)];
const S = { ccy: 'USD', zar: null, t: null, busy: false, live: null, xrp: null };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/* ---------- numbers, written the way Path to $1 writes them ---------- */
function money(usd) {
 const z = S.ccy === 'ZAR' && S.zar, v = usd * (z ? S.zar : 1), s = z ? 'R' : '$', a = Math.abs(v);
 if (a >= 1e12) return s + (v / 1e12).toFixed(2) + 'T';
 if (a >= 1e9) return s + (v / 1e9).toFixed(a >= 1e11 ? 0 : 1) + 'B';
 if (a >= 1e6) return s + (v / 1e6).toFixed(1) + 'M';
 if (a >= 1000) return s + Math.round(v).toLocaleString('en-US');
 if (a >= 1) return s + v.toFixed(2);
 if (a >= 0.01) return s + v.toFixed(4);
 if (a >= 0.001) return s + v.toFixed(5);
 return a > 0 ? s + v.toFixed(Math.min(14, 2 - Math.floor(Math.log10(a)))) : s + '0';
}
function count(n) {
 if (n >= 1e12) return +(n / 1e12).toFixed(2) + ' trillion';
 if (n >= 999.5e6) return (n / 1e9).toFixed(n >= 1e11 ? 0 : 1) + ' billion';
 if (n >= 1e6) return (n / 1e6).toFixed(n >= 1e8 ? 0 : 1) + ' million';
 return Math.round(n).toLocaleString('en-US');
}
function times(p) { const x = 1 / p; return x >= 1e6 ? (x / 1e6).toFixed(1) + 'M' : x >= 10 ? Math.round(x).toLocaleString('en-US') : x.toFixed(1); }
const pct = (v) => typeof v === 'number' && isFinite(v) ? `<span class="${v >= 0 ? 'up' : 'dn'}">${v >= 0 ? '▲' : '▼'} ${Math.abs(v).toFixed(1)}%</span>` : '';
const pos = (p) => Math.max(0, Math.min(100, (Math.log10(p) + 3) / 3 * 100)).toFixed(1) + '%';
const day = (iso) => { const x = new Date(iso); return !iso || isNaN(x) ? '' : x.toLocaleDateString('en-ZA', { day: 'numeric', month: 'short', year: 'numeric', timeZone: TZ }); };
function far(p, ref) { const v = (p / ref - 1) * 100; return v < 0 && v <= -99.5 ? 'over 99%' : Math.round(Math.abs(v)).toLocaleString('en-US') + '%'; }
const clock = (t) => new Date(t).toLocaleTimeString('en-ZA', { hour: '2-digit', minute: '2-digit', timeZone: TZ });

/* every amount on the page is a [data-usd] element: research text stays as written until it is replaced or shown in rand */
const usd = (v) => `<span data-usd="${v}">${money(v)}</span>`;
function paintMoney() {
 $$('[data-usd]').forEach((x) => {
  if (x._t === undefined) x._t = x.textContent;
  x.textContent = S.ccy === 'ZAR' && S.zar ? money(+x.dataset.usd) : (x._live ? money(+x.dataset.usd) : x._t);
 });
 paintVols();
}
function setUsd(box, v) { if (!box) return; box.innerHTML = usd(v); box.firstChild._live = true; }

/* ---------- live figures ---------- */
const holders = $$('[data-cg]'), vols = $$('[data-vcg]');
const ids = [...new Set(holders.map((h) => h.dataset.cg).concat(vols.map((v) => v.dataset.vcg), 'ripple', 'solana', 'bitcoin'))];
function ok(h, row) {
 const p = row && row.current_price, ref = +h.dataset.p;
 if (!(p > 0) || !(ref > 0)) return false;
 if (!h.dataset.sym.toUpperCase().split('|').includes(String(row.symbol || '').toUpperCase())) return false;
 return p / ref < 50 && ref / p < 50;
}
/* 24h volume (MTG, 25 Dec 2026): the live figure takes the place of the dated one only when the ticker matches and, where the page
   has a research price, the price is within 50 times of it. No trades is said in words, never shown as a bare zero */
function paintVols() {
 if (!S.live) return;
 vols.forEach((h) => {
  const row = S.live[h.dataset.vcg], v = row && row.total_volume, ref = +h.dataset.vp, p = row && row.current_price;
  if (typeof v !== 'number' || !h.dataset.vsym.toUpperCase().split('|').includes(String(row.symbol || '').toUpperCase())) return;
  if (ref > 0 && !(p / ref < 50 && ref / p < 50)) return;
  if (v === 0 || Date.now() - Date.parse(row.last_updated) > 1296e5) h.innerHTML = '<small class="mu">No recent trades</small>';
  else h.textContent = v < 1 ? 'under ' + (S.ccy === 'ZAR' && S.zar ? 'R1' : '$1') : money(v).replace(/^(\D\d{1,3})\.\d\d$/, '$1');
 });
}
let gid = 0;
function spark(arr) {
 if (!arr || arr.length < 5) return '';
 const w = 300, h = 64, mn = Math.min(...arr), r = Math.max(...arr) - mn || 1;
 const path = arr.map((v, i) => (i ? 'L' : 'M') + (i / (arr.length - 1) * w).toFixed(1) + ' ' + (h - 4 - (v - mn) / r * (h - 8)).toFixed(1)).join('');
 const up = arr[arr.length - 1] >= arr[0], col = up ? '#46e08f' : '#ff7a6b', id = 'g' + (++gid);
 return `<svg class="spark" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" role="img" aria-label="Price over the last 7 days, ${up ? 'up' : 'down'}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${col}" stop-opacity=".28"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient></defs><path d="${path}L${w} ${h}L0 ${h}Z" fill="url(#${id})" stroke="none"/><path class="ln" d="${path}" stroke="${col}"/></svg>`;
}
function logo(h, row) {
 const l = $('.logo', h); if (!l || !/^https:\/\//.test(row.image || '')) return;
 const i = new Image(44, 44); i.alt = ''; i.loading = 'lazy'; i.src = row.image; i.onerror = () => i.replaceWith(l); l.replaceWith(i);
}
function chip(el, v, lab) { if (!el) return; const t = pct(v); el.hidden = !t; el.innerHTML = t + ' ' + lab; }
function extremes(h, row) {
 $$('[data-x]', h).forEach((t) => {
  const hi = t.dataset.x === 'ath', v = row[t.dataset.x], p = row.current_price; if (!(v > 0)) return;
  const rel = hi ? (p < v ? far(p, v) + ' below it now' : 'New ATH today') : (p > v ? far(p, v) + ' above it now' : 'New ATL today');
  const dt = day(row[t.dataset.x + '_date']), box = $('.v', t);
  setUsd(box, v);
  box.insertAdjacentHTML('beforeend', `<small class="mu ext-s">${rel}${dt ? ' · ' + dt : ''}${t.dataset.alt ? '<br>' + esc(t.dataset.alt) : ''}</small>`);
 });
}
function vsXrp(el, size) {
 if (!el || !S.xrp) return;
 const r = size / S.xrp, b = $('b', el);
 b.textContent = r < 0.01 ? 'less than 1%' : 'about ' + (r >= 100 ? Math.round(r).toLocaleString('en-US') + ' times' : r >= 0.95 ? r.toFixed(1) + ' times' : Math.round(r * 100) + '%');
}
function paintCard(h, row) {
 const p = row.current_price, wrap = h.dataset.wrap, cap = +h.dataset.cap || 0;
 const circ = wrap ? 0 : row.circulating_supply || 0, size = cap || (h.dataset.nomax ? circ : 0);
 logo(h, row);
 setUsd($('.price', h), p); $('.price', h).classList.toggle('long', p < 0.0001);
 const pn = $('.pnote', h); if (wrap) pn.textContent = 'Live price of the wrapper, WQBT'; else pn.hidden = true;
 chip($('.c24', h), row.price_change_percentage_24h_in_currency, '24h'); chip($('.c7', h), row.price_change_percentage_7d_in_currency, '7d');
 $('.sparkbox', h).innerHTML = spark(row.sparkline_in_7d && row.sparkline_in_7d.price);
 const rk = $('.rank', h); if (row.market_cap_rank && !wrap) { rk.hidden = false; rk.textContent = '#' + row.market_cap_rank; }
 const n = $('.need', h), x = times(p);
 n.innerHTML = p >= 1 ? '<div class="n">$1+</div><p>Already <b>above $1</b> today.</p>' : `<div class="n">${x}x</div><p>The price would need to grow about <b>${x.replace('M', ' million')} times</b> to reach $1.</p>`;
 if (row.market_cap > 0) setUsd($('.mc', h), row.market_cap);
 // a coin can cross $1 between the research and today: then this tile changes its meaning too
 const f = $('.fdv,.at1', h);
 if (f && size) {
  const tile = f.closest('.stat'), nm = h.dataset.nomax;
  $('.l', tile).textContent = p >= 1 ? (nm ? "Value of today's supply" : 'FDV today') : (nm ? "Market cap at $1 (today's supply)" : 'FDV at $1');
  const v = $('.v', tile); setUsd(v, p >= 1 ? size * p : size); v.firstChild.className = 'fdv';
 }
 if (circ && cap) { $('.supbar i', h).style.width = Math.min(100, circ / cap * 100).toFixed(0) + '%'; $('.out', h).textContent = count(circ) + ' circulating supply'; }
 if (circ && $('.cs', h)) $('.cs', h).textContent = count(circ);
 extremes(h, row);
 const vs = $('.vs', h); if (vs) { vs.hidden = p >= 1; vsXrp(vs, size || +vs.dataset.size); }
}
function paintRow(h, row) {
 const p = row.current_price;
 setUsd($('.lp', h), p);
 $('.lc', h).innerHTML = pct(row.price_change_percentage_24h_in_currency);
 if (h.classList.contains('rung')) {
  logo(h, row);
  $('.fill', h).style.width = $('.dot', h).style.left = pos(p);
  $('.xv', h).textContent = p >= 1 ? '$1+' : times(p) + 'x';
  $('.x small', h).textContent = p >= 1 ? 'above $1' : 'to $1';
  $('.track', h).setAttribute('aria-label', h.dataset.name + (p >= 1 ? ' is above $1' : ' needs ' + times(p) + ' times to reach $1'));
  return;
 }
 const nd = $('td[data-l=Needs]', h); nd.innerHTML = p >= 1 ? '<span class="ok1">Above $1</span>' : `<span class="xx">${times(p)}x</span>`;
 extremes(h, row);
}
function paint() {
 const L = S.live, x = L.ripple; if (x && x.market_cap) S.xrp = x.market_cap;
 holders.forEach((h) => { const row = L[h.dataset.cg]; if (ok(h, row)) { h._p = row.current_price; (h.classList.contains('card') ? paintCard : paintRow)(h, row); } });
 // the road: closest first, like the other page
 const lad = $('#ladder'), rungs = $$('.rung', lad).sort((a, b) => (b._p || +b.dataset.p) - (a._p || +a.dataset.p));
 rungs.forEach((r) => lad.appendChild(r));
 const c = rungs.find((r) => (r._p || +r.dataset.p) < 1);
 if (c) { const p = c._p || +c.dataset.p; $('#k-c').textContent = $('.who', c).lastChild.textContent.trim() + ' · ' + times(p) + 'x'; $('#k-cs').innerHTML = esc(c.dataset.name) + ' at '; $('#k-cs').insertAdjacentHTML('beforeend', usd(p)); $('#k-cs').lastChild._live = true; }
 // size check: XRP and Solana today
 $$('#sizes [data-ref]').forEach((r) => { const m = L[r.dataset.ref]; if (m && m.market_cap) { const v = $('[data-usd]', r); v.dataset.usd = m.market_cap; v._live = true; } });
 const amt = $$('#sizes [data-usd]'), mx = Math.max(...amt.map((a) => +a.dataset.usd));
 amt.forEach((a) => { $('i', a.parentNode).style.width = (+a.dataset.usd / mx * 100).toFixed(1) + '%'; });
 const b = L.bitcoin; if (b) { setUsd($('#k-b'), b.current_price); $('#k-bs').innerHTML = pct(b.price_change_percentage_24h_in_currency) + ' <span class="mu">24h</span>'; }
 if (S.glob) { setUsd($('#k-m'), S.glob.total_market_cap.usd); $('#k-ms').innerHTML = pct(S.glob.market_cap_change_percentage_24h_usd) + ' <span class="mu">24h</span>'; }
}
function setLive(state, text) { $('#live').className = 'live ' + state; $('#lt').textContent = text; }
async function load() {
 if (S.busy) return; S.busy = true; $('#rf').classList.add('spin');
 const ctl = new AbortController(), to = setTimeout(() => ctl.abort(), 12000), o = { signal: ctl.signal, cache: 'no-store' };
 try {
  const [m, g] = await Promise.all([
   fetch(`${CG}/coins/markets?vs_currency=usd&ids=${ids.join(',')}&sparkline=true&price_change_percentage=24h,7d&per_page=250`, o),
   fetch(`${CG}/global`, o).catch(() => null)
  ]);
  if (!m.ok) throw new Error('markets ' + m.status);
  const L = {}; (await m.json()).forEach((c) => { L[c.id] = c; });
  if (g && g.ok) { const j = await g.json(), t = j && j.data && j.data.total_market_cap; if (t && t.usd) { S.glob = j.data; if (t.zar) S.zar = t.zar / t.usd; } }
  S.live = L; S.t = Date.now(); paint(); setLive('on', 'Live · ' + clock(S.t));
 } catch (e) {
  setLive('off', S.live ? 'Last live ' + clock(S.t) : 'Research figures, ' + RESEARCH);
 } finally { clearTimeout(to); S.busy = false; setTimeout(() => $('#rf').classList.remove('spin'), 400); }
 if (!S.zar) { // backup rand rate from MTG's own price service
  try { const j = await (await fetch('https://quotes.mtgtribe.com/quotes?s=ZAR=X', { cache: 'no-store' })).json(), z = j.q && j.q['ZAR=X']; if (z && z.p) S.zar = z.p; } catch (e) { /* stays USD only */ }
 }
 const zb = $('.ccy [data-c=ZAR]'); zb.disabled = !S.zar; zb.title = S.zar ? '' : 'Rand rate not available right now';
 paintMoney();
}

/* ---------- $ or R: the same saved choice as Path to $1 ---------- */
const cb = $$('.ccy button');
function setCcy(c) { S.ccy = c; cb.forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.c === c))); }
cb.forEach((b) => b.addEventListener('click', () => {
 if (b.disabled) return; setCcy(b.dataset.c);
 try { localStorage.setItem('p1ccy', S.ccy); } catch (e) { /* private mode */ }
 paintMoney();
}));
try { if (localStorage.getItem('p1ccy') === 'ZAR') setCcy('ZAR'); } catch (e) { /* ignore */ }
$('#rf').addEventListener('click', load);

/* ---------- dates count down ---------- */
function dates() {
 let next = null;
 $$('.date').forEach((x) => {
  const n = Math.ceil((new Date(x.dataset.d + 'T00:00:00+02:00') - Date.now()) / 864e5);
  $('.left', x).textContent = n > 0 ? (x.dataset.approx ? 'About ' : '') + n + (n === 1 ? ' day left' : ' days left') : n === 0 ? 'Today' : 'Passed';
  if (n >= 0 && !next) next = { n, x };
 });
 $('#k-d').textContent = next ? (next.n === 0 ? 'Today' : next.n + (next.n === 1 ? ' day' : ' days')) : 'None set';
 $('#k-ds').textContent = next ? next.x.dataset.sym + ': ' + $('h3', next.x).textContent.split(':')[0] : '';
}

/* ---------- which coins are shown: the 12 by default coins first ---------- */
const cards = $$('.card'), fb = $('#filters'), nx = $('#nextset');
const want = { all: () => true, default: (c) => c.dataset.group === 'default', optin: (c) => c.dataset.group === 'optin', fixed: (c) => c.dataset.fixed === '1', newer: (c) => c.dataset.newer === '1', fit: (c) => c.dataset.fit === '1' };
function show(f) {
 let n = 0; cards.forEach((c) => { const y = want[f](c); c.hidden = !y; if (y) n++; });
 $$('button', fb).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.f === f)));
 $('#fcount').textContent = f === 'all' ? '' : 'Showing ' + n + ' of ' + cards.length + ' coins';
 nx.hidden = f !== 'default';
}
fb.hidden = false; show('default');
fb.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) show(b.dataset.f); });
nx.addEventListener('click', () => { show('optin'); $('#coins').scrollIntoView(); $('[data-f=optin]', fb).focus({ preventScroll: true }); });
$$('[data-show]').forEach((a) => a.addEventListener('click', () => show(a.dataset.show)));
function toHash() { // a link straight to one coin (#c-zec) opens its group; the old section links still work
 const h = location.hash.slice(1), c = h.startsWith('c-') && d.getElementById(h);
 if (c && c.classList.contains('card')) { show(c.dataset.group); c.scrollIntoView(); }
 else if (h === 'default' || h === 'optin') { show(h); $('#coins').scrollIntoView(); }
}
toHash(); addEventListener('hashchange', toHash);

$$('.opn').forEach((b) => b.addEventListener('click', () => {
 const open = b.getAttribute('aria-pressed') !== 'true';
 $$('details.tokd', b.closest('section')).forEach((x) => { x.open = open; });
 b.setAttribute('aria-pressed', String(open)); b.textContent = open ? 'Close all tokenomics' : 'Open all tokenomics';
}));

/* ---------- light the tab of the section in view ---------- */
const nav = $('.tabs'), tabs = $$('a', nav);
if ('IntersectionObserver' in window) {
 const io = new IntersectionObserver((es) => es.forEach((en) => {
  if (!en.isIntersecting) return;
  tabs.forEach((a) => {
   const on = a.getAttribute('href') === '#' + en.target.id;
   a.classList.toggle('on', on);
   if (on) {
    a.setAttribute('aria-current', 'true');
    nav.scrollTo({ left: Math.max(0, a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
   } else a.removeAttribute('aria-current');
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
dates(); load();
setInterval(() => { if (!d.hidden) { dates(); load(); } }, 60000);
d.addEventListener('visibilitychange', () => { if (!d.hidden && (!S.t || Date.now() - S.t > 55000)) load(); });
})();
