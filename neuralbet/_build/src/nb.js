/* Neural Bet guide: menu, progress, the dollar bar, the small demos and the simulator. Nothing is sent anywhere:
   progress and checklist answers stay in this browser. The only outside call is Polymarket's public prices on the "How Do You Read A Price?" page. */
(function () {
  'use strict';
  var d = document, w = window, $ = function (s, e) { return (e || d).querySelector(s); }, $$ = function (s, e) { return [].slice.call((e || d).querySelectorAll(s)); };
  var RM = w.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  var store = { get: function (k, z) { try { return JSON.parse(localStorage.getItem(k)) || z; } catch (e) { return z; } }, set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  var fee = function (rate, p) { return rate * p * (1 - p); };                       // both exchanges: rate x price x (1 - price), in dollars per ticket
  var cents = function (v, dp) { var s = Math.abs(v * 100).toFixed(dp == null ? 2 : dp); return (v * 100 <= -0.005 ? '\u2212' : '') + s + '\u00a2'; };
  var usd = function (v) { var a = Math.abs(v), s = a.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); return (v <= -0.005 ? '\u2212' : '') + '$' + s; };
  var set = function (e, t) { if (e) e.textContent = t; };
  function seen(el, fn, o) { if (!el) return; if (!('IntersectionObserver' in w)) { fn(true); return; } new IntersectionObserver(function (x) { x.forEach(function (i) { fn(i.isIntersecting, i); }); }, o || {}).observe(el); }

  /* menu */
  var menu = $('#menu');
  if (menu && menu.showModal) {
    $$('[data-menu]').forEach(function (b) { b.addEventListener('click', function () { menu.showModal(); d.documentElement.style.overflow = 'hidden'; }); });
    menu.addEventListener('close', function () { d.documentElement.style.overflow = ''; });
    menu.addEventListener('click', function (e) { if (e.target === menu || e.target.closest('[data-close]') || e.target.closest('a')) menu.close(); });
  }
  $$('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      var u = 'https://mtgtribe.com/neuralbet/', o = { title: 'Neural Bet, Explained', text: 'What Neural Bet does, how it works and where your money goes, in moving pictures. A free, independent guide.', url: u };
      if (navigator.share) navigator.share(o).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { set($('span', b) || b, 'Link Copied'); });
    });
  });

  /* Up and Down also step aside while the hero, the moving picture with its steps, the simulator or the chat with MTG fills the screen */
  var aside = []; function stepAside(e, o) { aside.push(e); seen(e, function (on) { e._on = on; d.documentElement.classList.toggle('ud-off', aside.some(function (x) { return x._on; })); }, o); }
  $$('.hm0 .acts,.tv .stg,.flm,.tv .rc,.tv .nv,.smx,.wac,.fv').forEach(function (e) { stepAside(e, { rootMargin: '-20% 0px -20% 0px' }); });

  /* the voice has finished: the button to the next page lights up */
  d.addEventListener('told', function () { var n = $('.nv'); if (n) { n.classList.remove('go'); void n.offsetWidth; n.classList.add('go'); } });

  /* progress: a stop counts once you reach its end */
  var KEY = 'nb-pages', ORDER = (d.body.dataset.order || '').split(' '), here = d.body.dataset.stop, done = store.get(KEY, []);
  if (here) seen($('.next'), function (on) { if (on && done.indexOf(here) < 0) { done.push(here); store.set(KEY, done); } });
  /* the floating Up and Down step aside while the end of the page (its button and the back and forth bar) passes behind them */
  seen($('.next'), function (on) { d.documentElement.classList.toggle('ud-end', on); }, { rootMargin: -Math.max(0, w.innerHeight - 190) + 'px 0px -60px 0px' });
  /* the list beside the page, and the home page: what was visited, and how far along */
  var cnt = done.filter(function (s) { return ORDER.indexOf(s) > -1; }).length;
  /* a tick stands at a page you have visited; on a page of the guide only at those before it, so the ticks and the number beside "Your progress" (written by build.py) say the same */
  var hi = here ? ORDER.indexOf(here) : ORDER.length;
  $$('.side li[data-s]').forEach(function (li) { if (done.indexOf(li.dataset.s) > -1 && ORDER.indexOf(li.dataset.s) < hi) { li.classList.add('seen'); $('a', li).insertAdjacentHTML('beforeend', '<span class="sr">, visited</span>'); } });
  $$('[data-done]').forEach(function (e) { e.textContent = cnt + ' / ' + ORDER.length; }); if (!here) $$('.pb i').forEach(function (e) { e.style.setProperty('--v', cnt / ORDER.length); });
  var now = $('.side [aria-current]'), sd = $('.side .slst'); if (now && sd.scrollHeight > sd.clientHeight) sd.scrollTop = now.offsetTop - sd.clientHeight / 2;
  var grid = $('#tiles');                                                             // the dashboard: what was visited, and which page comes next. Its bright button always starts at page 1
  if (grid) {
    var nxt = ORDER.filter(function (s) { return done.indexOf(s) < 0; })[0], n = done.filter(function (s) { return ORDER.indexOf(s) > -1; }).length;
    $$('li[data-s]', grid).forEach(function (li) {
      var s = li.dataset.s; li.classList.toggle('here', s === nxt);
      if (done.indexOf(s) > -1) { li.classList.add('seen'); $('.tn', li).innerHTML = '<svg viewBox="0 0 24 24"><path d="M5 13l4.5 4.5L19 7"/></svg>'; $('b', li).insertAdjacentHTML('beforeend', '<span class="sr"> (visited)</span>'); }
    });
    $$('.dh .seg i').forEach(function (e, i) { if (i < n) e.className = 'now'; });
    if (n) {
      set($('[data-count]'), nxt ? n + ' of ' + ORDER.length + ' pages visited' : 'All ' + ORDER.length + ' pages visited. Well done.');
      var r = $('[data-reset]'); if (r) r.hidden = false; if (r) r.addEventListener('click', function () { store.set(KEY, []); location.reload(); });
    }
    stepAside($('#pages'));
  }
  /* arrow keys move between the tiles, up, down, left and right */
  d.addEventListener('keydown', function (e) {
    var D = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key], a = d.activeElement; if (!D || e.altKey || e.ctrlKey || e.metaKey) return;
    var box = a && a.closest && a.closest('.gp');
    if (!box || !a.closest('.tls')) { if (grid && e.key === 'ArrowRight' && (a === d.body || !a)) { e.preventDefault(); $('a', grid).focus(); } return; }
    var A = a.getBoundingClientRect(), best, bd = 1e9;
    $$('.tls a', box).forEach(function (t) { if (t === a) return; var R = t.getBoundingClientRect(), dx = R.left - A.left, dy = R.top - A.top, on = D[0] ? dx * D[0] : dy * D[1], off = Math.abs(D[0] ? dy : dx); if (on > 4 && on + off * 6 < bd) { bd = on + off * 6; best = t; } });
    if (best) { e.preventDefault(); e.stopImmediatePropagation(); best.focus(); }
  });

  /* left and right arrow keys: the stop before, the stop after */
  d.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || (menu && menu.open) || /^(INPUT|SELECT|TEXTAREA)$/.test((d.activeElement || {}).tagName)) return;
    var l = e.key === 'ArrowRight' ? $('[rel=next]') : e.key === 'ArrowLeft' ? $('[rel=prev]') : null; if (l && l.href) location.href = l.href;
  });

  /* ---------------- the dollar bar ---------------- */
  function bar(el, v) {                                                              // v: y, n (prices), fy, fn (fees), all in dollars per pair
    if (!el) return;
    var sum = v.y + v.n, gap = 1 - sum, f = v.fy + v.fn, left = gap - f, dom = Math.max(1, sum), q = function (s) { return $(s, el); };
    var set1 = function (s, x) { var e = q(s); if (e) e.style.width = (x * 100).toFixed(3) + '%'; };
    set1('.db-bar .y', v.y / dom); set1('.db-bar .n', v.n / dom); set1('.db-bar .z', Math.max(0, gap) / dom);
    q('.db-bar .y').textContent = v.y / dom > .15 ? 'YES ' + Math.round(v.y * 100) + '\u00a2' : ''; q('.db-bar .n').textContent = v.n / dom > .15 ? 'NO ' + Math.round(v.n * 100) + '\u00a2' : '';
    var one = q('.db-one'); one.style.left = (100 / dom) + '%'; one.hidden = sum <= 1.0001;
    var a = Math.min(100, sum * 100); q('.db-lens path').setAttribute('d', gap > .0001 ? 'M' + a + ',0 H100 V26 H0Z' : 'M0,0'); 
    var m = Math.max(Math.abs(gap), f, .0001);
    set1('.r-gap i', Math.max(0, gap) / m); set1('.r-fee .f', v.fy / m); set1('.r-fee .f2', v.fn / m); set1('.r-left i', Math.abs(left) / m);
    set(q('.r-gap b'), gap >= -.00001 ? cents(gap) : 'None'); set(q('.r-gap>span'), gap >= -.00001 ? 'The gap' : 'No gap: the pair costs ' + cents(sum, 0));
    set(q('.r-fee b'), cents(f)); set(q('[data-fy]'), cents(v.fy)); set(q('[data-fn]'), cents(v.fn));
    var L = q('.r-left'); L.classList.toggle('neg', left < -.00005); set($('b', L), cents(left)); set($('span', L), left < -.00005 ? 'Short by, per pair' : 'Left, per pair');
    q('.db-bar').setAttribute('aria-label', 'YES ' + cents(v.y, 0) + ' plus NO ' + cents(v.n, 0) + ' is ' + cents(sum, 0) + '. The winning ticket pays 100 cents. Fees are ' + cents(f) + '. ' + (left < 0 ? 'Short by ' : 'Left: ') + cents(Math.abs(left)) + ' a pair.');
    return left;
  }

  /* stop 2: 100 people, and one live question */
  var cr = $('.crowd');
  if (cr) {
    var ppl = $$('svg', cr), sl = $('#chance'), last = +sl.value;
    var paint = function () { var v = +sl.value; sl.style.setProperty('--p', v + '%'); ppl.forEach(function (p, i) { var on = i < v; if (on !== p.classList.contains('on')) { p.classList.toggle('on', on); if (!RM && Math.abs(v - last) < 12) { p.classList.remove('pop'); void p.getBoundingClientRect(); p.classList.add('pop'); } } });
      set($('[data-y]'), v + '\u00a2'); set($('[data-n]'), (100 - v) + '\u00a2'); set($('[data-words]'), v < 15 ? 'Most of the crowd says no. A YES ticket is cheap because few expect it to pay.' : v < 45 ? 'More people say no than yes.' : v < 56 ? 'The crowd is split, close to a coin toss.' : v < 86 ? 'More people say yes than no.' : 'Nearly everyone says yes, so a YES ticket costs almost the full $1.00 it can pay.'); last = v; };
    sl.addEventListener('input', paint); paint();
  }
  var lv = $('#live');
  if (lv && w.fetch) {
    var ids = {}, vis = false, tm = 0, J = function (u) { return fetch(u, { credentials: 'omit', referrerPolicy: 'no-referrer' }).then(function (r) { if (!r.ok) throw 0; return r.json(); }); };
    var hm = function (s) { return new Date(s * 1000).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }); };
    var ask = function (b) { var m = 9; (b.asks || []).forEach(function (a) { m = Math.min(m, +a.price); }); if (m > 1) throw 0; return m; };
    var tick = function () {
      clearTimeout(tm); if (!vis || d.hidden) return;
      var s = Math.floor(Date.now() / 9e5) * 900;
      (ids[s] ? Promise.resolve(ids[s]) : J('https://gamma-api.polymarket.com/events?slug=btc-updown-15m-' + s).then(function (e) { var m = e[0].markets[0], o = JSON.parse(m.outcomes), t = JSON.parse(m.clobTokenIds), z = {}; o.forEach(function (k, i) { z[k] = t[i]; }); return (ids[s] = z); }))
        .then(function (t) { return Promise.all([J('https://clob.polymarket.com/book?token_id=' + t.Up), J('https://clob.polymarket.com/book?token_id=' + t.Down)]); })
        .then(function (b) { var u = ask(b[0]), n = ask(b[1]), c = function (x) { return (x * 100).toFixed(1).replace('.0', '') + '\u00a2'; };
          set($('[data-lq]', lv), 'Will Bitcoin be higher at ' + hm(s + 900) + ' than it was at ' + hm(s) + '?'); set($('[data-lu]', lv), c(u)); set($('[data-ld]', lv), c(n)); set($('[data-ls]', lv), c(u + n));
          set($('.st span', lv), 'Live from Polymarket, read at ' + new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }) + ' your time'); lv.classList.add('on'); })
        .catch(function () { lv.classList.remove('on'); if (!$('[data-lq]', lv).dataset.k) return; })
        .then(function () { tm = setTimeout(tick, 15000); });
    };
    seen(lv, function (on) { vis = on; if (on) tick(); }); d.addEventListener('visibilitychange', tick);
  }

  /* stop 4: the fee curve */
  var ch = $('#fees');
  if (ch) {
    var sv = $('svg', ch), cx = $('.cx', sv), dots = $$('.dt', sv), rg = $('#feep'), G = JSON.parse(ch.dataset.g), R = [.07, .05, .01];
    var at = function (p) { p = Math.max(1, Math.min(99, Math.round(p))); var x = G.x0 + (G.x1 - G.x0) * p / 100; cx.setAttribute('x1', x); cx.setAttribute('x2', x); rg.value = p; rg.style.setProperty('--p', p + '%');
      dots.forEach(function (c, i) { c.setAttribute('cx', x); c.setAttribute('cy', G.y0 - (G.y0 - G.y1) * R[i] * 100 * (p / 100) * (1 - p / 100) / G.max); });
      set($('[data-tp]'), '100 tickets at ' + p + '\u00a2 each'); R.forEach(function (r, i) { set($('[data-t' + i + ']'), usd(100 * fee(r, p / 100))); }); };
    sv.addEventListener('pointermove', function (e) { var r = sv.getBoundingClientRect(); at(((e.clientX - r.left) / r.width * G.w - G.x0) / (G.x1 - G.x0) * 100); }); sv.addEventListener('pointerdown', function (e) { var r = sv.getBoundingClientRect(); at(((e.clientX - r.left) / r.width * G.w - G.x0) / (G.x1 - G.x0) * 100); });
    rg.addEventListener('input', function () { at(+rg.value); }); at(48);
  }

  /* the app walkthrough: the shared player (mtg-player.js) opens it in the pop-up phone. A button with data-at starts it there. A slow line or Save-Data gets the light file, and ?t=66 in the address opens it at 1:06. */
  var T = w.MTGV, pop = $('#pl-pop');
  if (T && pop) {
    var cn = navigator.connection; if (cn && (cn.saveData || /(^|-)2g$|^3g$/.test(cn.effectiveType || ''))) Object.keys(T).forEach(function (k) { T[k].s = T[k].l; });
    var aim = function (at, n, v) { var o = T.now, z = T[v || 'app'], k = function (x) { x = Math.round(x); return Math.floor(x / 60) + ':' + ('0' + x % 60).slice(-2); }; o.p = z.p; o.s = z.s + '#t=' + at; o.t = z.t + ': ' + n; o.bar = n; o.d = 'from ' + k(at); };
    d.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-at]'); if (b) aim(b.dataset.at, b.dataset.n, b.dataset.v); }, true);
    var tq = /[?&]t=(\d+)/.exec(location.search), sec = $('#watch,#tutorial');
    if (tq && sec) w.addEventListener('load', function () { sec.scrollIntoView(); var b = d.createElement('button'); b.hidden = true; b.dataset.play = 'now'; b.dataset.at = tq[1]; b.dataset.n = 'the part you chose'; if (sec.id === 'tutorial') b.dataset.v = 'tut'; sec.appendChild(b); b.click(); b.remove(); });
  }
  /* a link to one answer opens it */
  if (/^#q\d+$/.test(location.hash)) { var fq = $(location.hash); if (fq) { fq.open = true; fq.scrollIntoView({ block: 'center' }); } }

  /* two prices, both fees */
  var sim = $('#sim');
  if (sim) {
    var F = JSON.parse(sim.dataset.topics), PRE = JSON.parse(sim.dataset.pre), yOnK = false, el = function (i) { return $('#' + i, sim) || $('#' + i); };
    var I = { y: el('sy'), n: el('sn'), t: el('st'), q: el('sq'), oy: el('oy'), on: el('on'), sh: el('ssh'), mv: el('smv') };
    var rate = function (k, wait) { var t = F[I.t.value]; return k ? (wait ? t.kw : .07) : (wait ? 0 : t.p); };
    var num = function (e, lo, hi, z) { var v = parseFloat(String(e.value).replace(',', '.')); return isFinite(v) ? Math.min(hi, Math.max(lo, v)) : z; };
    var run = function () {
      var y = +I.y.value / 100, n = +I.n.value / 100, N = Math.round(num(I.q, 1, 1e6, 1)), sh = num(I.sh, 0, 100, 0) / 100, mv = num(I.mv, 0, 1e6, 0);
      I.y.style.setProperty('--p', I.y.value + '%'); I.n.style.setProperty('--p', I.n.value + '%');
      set($('[for=sy]+output', sim), I.y.value + '\u00a2'); set($('[for=sn]+output', sim), I.n.value + '\u00a2');
      var ky = yOnK ? 'Kalshi' : 'Polymarket', kn = yOnK ? 'Polymarket' : 'Kalshi'; $$('[data-ky]').forEach(function (x) { x.textContent = ky; }); $$('[data-kn]').forEach(function (x) { x.textContent = kn; });
      var fy = fee(rate(yOnK, I.oy.value === 'w'), y), fn = fee(rate(!yOnK, I.on.value === 'w'), n); bar($('.db', sim), { y: y, n: n, fy: fy, fn: fn });
      var cy = N * y, cn = N * n, ty = N * fy, tn = N * fn, trade = N - cy - cn - ty - tn, cut = Math.max(0, trade) * sh, left = trade - cut - mv, tot = cy + cn + ty + tn + mv;
      var R = { cy: cy, cn: cn, ty: ty, tn: tn, cut: cut, mv: mv, back: N }; Object.keys(R).forEach(function (k) { set($('[data-r=' + k + ']'), (k === 'back' || R[k] < .005 ? '' : '\u2212') + usd(R[k])); });
      $('[data-row=cut]').hidden = !sh; $('[data-row=mv]').hidden = !mv; $$('[data-r=left]').forEach(function (x) { x.textContent = usd(left); }); $$('[data-pairs]').forEach(function (x) { x.textContent = N.toLocaleString('en-US') + (N === 1 ? ' pair' : ' pairs'); });
      set($('[data-per]'), 'For every $100 you put in, ' + usd(left / tot * 100) + ' is left when both tickets are bought and both exchanges agree.');
      set($('[data-be]'), (1 - fy - fn - (mv / N)) * 100 > 0 ? cents(1 - fy - fn - mv / N) : '0\u00a2'); set($('[data-sum]'), cents(y + n, 0));
      var end = function (v) { return (v > 0 ? v * (1 - sh) : v) - mv; };                     // a gain is shared, a loss is yours
      var E = { ok: left, y1: end(N - cy - ty), y0: end(-(cy + ty)), n1: end(N - cn - tn), n0: end(-(cn + tn)), b0: end(-(cy + cn + ty + tn)), b2: end(2 * N - (cy + cn + ty + tn)) };
      Object.keys(E).forEach(function (k) { set($('[data-e=' + k + ']'), (E[k] > .005 ? '+' : '') + usd(E[k])); });
      $$('.pre .opt').forEach(function (b, i) { var p = PRE[i]; b.setAttribute('aria-pressed', p.y === +I.y.value && p.n === +I.n.value && p.t === I.t.value && !yOnK && I.oy.value === 't' && I.on.value === 't' && sh === .5 && !mv); });
    };
    Object.keys(I).forEach(function (k) { I[k].addEventListener('input', run); I[k].addEventListener('change', run); });
    $$('.pre .opt').forEach(function (b, i) { b.addEventListener('click', function () { var p = PRE[i]; I.y.value = p.y; I.n.value = p.n; I.t.value = p.t; I.oy.value = I.on.value = 't'; I.mv.value = 0; I.sh.value = 50; yOnK = false; run(); }); });
    $('[data-swap]').addEventListener('click', function () { yOnK = !yOnK; run(); });
    var hq = {}; location.hash.slice(1).split('&').forEach(function (x) { var k = x.split('='); hq[k[0]] = +k[1]; });       // a page can open it with its own prices: #y=48&n=49&q=300
    if (hq.y > 0 && hq.y < 100 && hq.n > 0 && hq.n < 100) { I.y.value = hq.y; I.n.value = hq.n; if (hq.q > 0) I.q.value = hq.q; }
    run();
  }
  /* the simulator: four choices, one picture */
  var sx = $('#smx');
  if (sx) {
    var Z0 = { amt: 100, pct: 10, mon: 12, keep: 1 }, A1 = $('#amt'), P1 = $('#pct'), O = function (k) { return $('[data-o=' + k + ']'); };
    var sums = function () { var L = Z0.amt, r = Z0.pct / 100, paid = 0, a = [], i; for (i = 0; i < Z0.mon; i++) { var g = L * r; if (Z0.keep || g < 0) L += g; else paid += g; a.push([L, paid]); } return a; };
    var bars = null, show = function () {
      var a = sums(), z = a[a.length - 1], tot = z[0] + z[1], gain = tot - Z0.amt, sg = function (v) { return (v > .004 ? '+' : '') + usd(v); };
      ['amt', 'mon', 'keep'].forEach(function (k) { $$('[data-' + k + ']', sx).forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset[k] === Z0[k]); }); });
      set(O('pct'), (Z0.pct > 0 ? '+' : Z0.pct < 0 ? '\u2212' : '') + Math.abs(Z0.pct) + '%'); P1.style.setProperty('--p', (Z0.pct + 10) / .3 + '%');
      set(O('tot'), usd(tot)); set(O('tl'), (Z0.keep ? '' : 'in total, ') + Z0.mon + (Z0.mon === 1 ? ' month' : ' months') + ' at ' + (Z0.pct > 0 ? '+' : Z0.pct < 0 ? '\u2212' : '') + Math.abs(Z0.pct) + '%' + (Z0.mon === 1 ? '' : ' each')); set(O('in'), usd(Z0.amt)); set(O('gl'), gain < 0 ? 'Loss' : 'Gain'); set(O('gain'), sg(gain));
      set(O('el'), Z0.keep ? 'In the loan' : 'Withdrawn'); set(O('end'), usd(Z0.keep ? z[0] : z[1]));
      set(O('kw'), Z0.keep ? 'Kept: next month works on the larger amount. That is compounding.' : 'Withdrawn: each gain is paid out, so every month works on the same amount.'); if (bars) bars(a);
    };
    $$('.opt', sx).forEach(function (b) { b.addEventListener('click', function () { ['amt', 'mon', 'keep'].forEach(function (k) { if (b.dataset[k] != null) { Z0[k] = +b.dataset[k]; if (k === 'amt') A1.value = Z0.amt; } }); show(); }); });
    A1.addEventListener('input', function () { var v = parseFloat(A1.value); if (v >= 100 && v <= 1e6) { Z0.amt = v; show(); } }); A1.addEventListener('change', function () { var v = Math.min(1e6, Math.max(100, parseFloat(A1.value) || 100)); A1.value = v; Z0.amt = v; show(); });
    P1.addEventListener('input', function () { Z0.pct = +P1.value; show(); });
    /* the bars: one a month, in 3D, on the engine's own canvas helpers (stage.js) */
    var N3 = w.NBG, bx = $('#smst');
    if (N3 && bx) {
      var cv = d.createElement('canvas'), c = cv.getContext('2d'), W = 0, H = 0, cur = [], goal = [], t0 = 0, raf = 0, vis = false; bx.prepend(cv);
      var size = function () { W = bx.clientWidth; H = bx.clientHeight; cv.width = W * N3.DPR; cv.height = H * N3.DPR; if (!raf) paint(performance.now()); };
      bars = function (a) { goal = a.map(function (x) { return [Math.min(x[0], Z0.amt), Math.max(0, x[0] - Z0.amt), x[1], x[0] < Z0.amt]; }); while (cur.length < goal.length) cur.push([0, 0, 0, false]); cur.length = goal.length; kick(); };
      var kick = function () { if (!raf && vis) { raf = requestAnimationFrame(tick); } else if (!vis) { cur = goal.map(function (x) { return x.slice(); }); } };
      var tick = function (n) { raf = 0; var mv = 0; cur.forEach(function (x, i) { for (var k = 0; k < 3; k++) { var e = goal[i][k] - x[k]; x[k] += RM ? e : e * .16; if (Math.abs(e) > Z0.amt * .002) mv = 1; else x[k] = goal[i][k]; } x[3] = goal[i][3]; }); paint(n); if (vis && !d.hidden && (mv || !RM)) raf = requestAnimationFrame(tick); };
      var paint = function (n) {
        if (!W || !cur.length) return; var t = RM ? 0 : n / 1000, s = Math.min(W / 370, H / 330) * N3.DPR, m = cur.length, top = Math.max.apply(null, goal.map(function (x) { return x[0] + x[1] + x[2]; }).concat([Z0.amt])), h = 168 / top, wd = m > 6 ? 19 : m > 1 ? 34 : 70, gp = m > 6 ? 26 : m > 1 ? 50 : 0;
        c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, cv.width, cv.height); c.setTransform(s, 0, 0, s, cv.width / 2, cv.height * .56);
        var P = N3.G.cam(-.42 + Math.sin(t * .35) * .09, .34, 1100, 1, 70);
        for (var g = -1; g <= 1; g++) { var p = P(-175, 0, g * 34), q = P(175, 0, g * 34); c.strokeStyle = 'rgba(110,150,255,.16)'; c.lineWidth = 1; c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]); c.stroke(); }
        cur.forEach(function (x, i) { var X = (i - (m - 1) / 2) * gp, y = 0; [[x[0], x[3] ? '255,126,102' : '95,150,255'], [x[1], '62,230,165'], [x[2], '178,140,255']].forEach(function (b) { if (b[0] * h > .4) { var y0 = y; N3.G.bar(c, function (a, b, z) { return P(a, b + y0, z); }, X, 0, wd, wd, b[0] * h, b[1]); y += b[0] * h; } });
          var l = P(X, 0, wd * .9); if (m <= 6 || i % 2) { c.fillStyle = 'rgba(200,214,245,.9)'; c.font = '600 12.5px Manrope,sans-serif'; c.textAlign = 'center'; c.fillText(m > 6 ? i + 1 : 'Month ' + (i + 1), l[0], l[1] + 20); } });
      };
      new ResizeObserver(size).observe(bx); seen(bx, function (on) { vis = on; if (on) kick(); });
    }
    show();
  }
  w.PM = { fee: fee };
})();
