/* Quantum Resistant Coins Radar (mtgtribe.com/quantum-resistant). 21 Dec 2026.
   The page is complete without this file. This only adds: live prices from CoinGecko (in the visitor's browser, every 60
   seconds), the filter over the coin cards, and the highlight on the section tabs.
   A live price replaces the research price only when CoinGecko's ticker matches the coin's ticker and the price is within
   50 times of the research price, so a wrong coin with a similar name can never be shown. */
(function () {
'use strict';
var d = document;
var CG = 'https://api.coingecko.com/api/v3';
var $ = function (s, r) { return (r || d).querySelector(s); };
var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };

/* ---------- numbers ---------- */
function usd(p) {
  if (!isFinite(p) || p <= 0) return '';
  if (p >= 1000) return '$' + p.toLocaleString('en-US', { maximumFractionDigits: 2, minimumFractionDigits: 2 });
  if (p >= 1) return '$' + p.toFixed(2);
  var dec = Math.min(12, 2 - Math.floor(Math.log10(p)));
  return '$' + p.toFixed(dec);
}
function big(n) {
  if (!isFinite(n) || n <= 0) return '';
  if (n >= 1e12) return '$' + (n / 1e12).toFixed(2) + 'T';
  if (n >= 1e9) return '$' + (n / 1e9).toFixed(2) + 'B';
  if (n >= 1e6) return '$' + (n / 1e6).toFixed(1) + 'M';
  if (n >= 1e3) return '$' + Math.round(n / 1e3) + 'K';
  return '$' + Math.round(n);
}
function times(p) { var x = 1 / p; return (x < 10 ? x.toFixed(1) : String(Math.round(x))) + 'x'; }
function pos(p) { return Math.max(0, Math.min(100, (Math.log10(p) + 3) / 3 * 100)); }

/* ---------- live prices ---------- */
var live = $('#live'), lt = $('#lt'), rf = $('#rf');
var holders = $$('[data-cg]');
var ids = [];
holders.forEach(function (h) { var id = h.getAttribute('data-cg'); if (ids.indexOf(id) < 0) ids.push(id); });

function setLive(state, text) {
  if (!live) return;
  live.className = 'live' + (state ? ' ' + state : '');
  lt.textContent = text;
}
function ok(h, row) {
  var p = row && row.current_price, ref = parseFloat(h.getAttribute('data-p'));
  if (!(p > 0) || !(ref > 0)) return false;
  var syms = (h.getAttribute('data-sym') || '').toUpperCase().split('|');
  if (syms.indexOf(String(row.symbol || '').toUpperCase()) < 0) return false;
  return p / ref < 50 && ref / p < 50;
}
function paint(map) {
  var shown = 0;
  holders.forEach(function (h) {
    var row = map[h.getAttribute('data-cg')];
    if (!ok(h, row)) return;
    shown++;
    var p = row.current_price, ch = row.price_change_percentage_24h;
    if (h.classList.contains('card')) {
      var pe = $('.price', h), pn = $('.pnote', h), ce = $('.chg', h), mc = $('.mc .v', h);
      var isWrap = /WQBT/.test(h.getAttribute('data-sym'));
      if (pe) pe.textContent = usd(p) + (isWrap ? ' (wrapper WQBT)' : '');
      if (pn) pn.textContent = 'Live price from CoinGecko';
      if (ce && typeof ch === 'number') {
        ce.hidden = false;
        ce.textContent = '24h ' + (ch >= 0 ? '+' : '') + ch.toFixed(1) + '%';
        ce.className = 'chip chg ' + (ch >= 0 ? 'up' : 'dn');
      }
      if (mc && row.market_cap > 0) mc.textContent = big(row.market_cap) + (isWrap ? ' (wrapper)' : '');
    } else if (h.classList.contains('lp')) {
      h.textContent = usd(p);
      h.classList.add('live');
      h.title = 'Live price from CoinGecko';
    } else if (h.classList.contains('rung')) {
      var w = pos(p) + '%';
      var f = $('.fill', h), dot = $('.dot', h), xv = $('.xv', h), l2 = $('.lp2', h);
      if (f) f.style.width = w;
      if (dot) dot.style.left = w;
      if (xv) xv.textContent = p >= 1 ? 'Above $1' : times(p);
      if (l2) l2.textContent = usd(p);
    }
  });
  return shown;
}
var busy = false;
function load() {
  if (busy || !ids.length || !window.fetch) return;
  busy = true;
  if (rf) rf.classList.add('spin');
  var url = CG + '/coins/markets?vs_currency=usd&ids=' + encodeURIComponent(ids.join(',')) + '&per_page=250&page=1&price_change_percentage=24h';
  fetch(url, { headers: { accept: 'application/json' } })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (rows) {
      var map = {};
      (rows || []).forEach(function (r) { map[r.id] = r; });
      var n = paint(map);
      if (n) {
        var t = new Date();
        setLive('on', 'Live ' + ('0' + t.getHours()).slice(-2) + ':' + ('0' + t.getMinutes()).slice(-2));
      } else setLive('off', 'Research prices');
    })
    .catch(function () { setLive('off', 'Research prices'); })
    .then(function () { busy = false; if (rf) setTimeout(function () { rf.classList.remove('spin'); }, 800); });
}
if (rf) rf.addEventListener('click', load);
setLive('', 'Connecting');
load();
setInterval(function () { if (!d.hidden) load(); }, 60000);
d.addEventListener('visibilitychange', function () { if (!d.hidden) load(); });

/* ---------- filter over the coin cards ---------- */
var fb = $('#filters'), cards = $$('.card'), fc = $('#fcount');
if (fb && cards.length) {
  fb.hidden = false;
  var apply = function (f) {
    var n = 0;
    cards.forEach(function (c) {
      var show = f === 'all' || c.getAttribute('data-' + f) === '1';
      c.hidden = !show;
      if (show) n++;
    });
    $$('.cards').forEach(function (g) {
      var any = $$('.card', g).some(function (c) { return !c.hidden; });
      var em = $('.empty', g);
      if (!any && !em) { em = d.createElement('p'); em.className = 'empty'; em.textContent = 'No coins in this group match this filter.'; g.appendChild(em); }
      if (em) em.hidden = any;
    });
    if (fc) fc.textContent = f === 'all' ? '' : 'Showing ' + n + ' of ' + cards.length;
    $$('button', fb).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-f') === f)); });
  };
  fb.addEventListener('click', function (ev) {
    var b = ev.target.closest('button[data-f]');
    if (b) apply(b.getAttribute('data-f'));
  });
}

/* ---------- section tabs: highlight where you are ---------- */
var tabs = $$('.tabs a');
if (tabs.length && 'IntersectionObserver' in window) {
  var byId = {};
  tabs.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (!en.isIntersecting) return;
      tabs.forEach(function (a) { a.classList.remove('on'); a.removeAttribute('aria-current'); });
      var a = byId[en.target.id];
      if (a) {
        a.classList.add('on'); a.setAttribute('aria-current', 'true');
        var bar = a.parentNode;
        if (bar.scrollWidth > bar.clientWidth) bar.scrollLeft = a.offsetLeft - 16;
      }
    });
  }, { rootMargin: '-130px 0px -70% 0px' });
  Object.keys(byId).forEach(function (id) { var s = d.getElementById(id); if (s) io.observe(s); });
}
})();
