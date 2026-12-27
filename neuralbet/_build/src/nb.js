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
      var u = 'https://mtgtribe.com/neuralbet/', o = { title: 'Neural Bet, Explained', text: 'What Neural Bet does, where your money goes, and what is proven so far. A free, independent guide.', url: u };
      if (navigator.share) navigator.share(o).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { set($('span', b) || b, 'Link Copied'); });
    });
  });

  /* the chat with MTG: its three questions come in like messages, once, when the first of them is on screen */
  if (!RM) seen($('.rps'), function (on, i) { if (on) i.target.classList.add('go'); });

  /* Up and Down also step aside while the hero, the moving picture with its steps, the simulator or the chat with MTG fills the screen */
  var aside = []; function stepAside(e, o) { aside.push(e); seen(e, function (on) { e._on = on; d.documentElement.classList.toggle('ud-off', aside.some(function (x) { return x._on; })); }, o); }
  $$('.hm0 .acts,.tv .stg,.tv .rc,.smx,.wac').forEach(function (e) { stepAside(e, { rootMargin: '-20% 0px -20% 0px' }); });

  /* progress: a stop counts once you reach its end */
  var KEY = 'nb-pages', ORDER = (d.body.dataset.order || '').split(' '), here = d.body.dataset.stop, done = store.get(KEY, []);
  if (here) seen($('.next'), function (on) { if (on && done.indexOf(here) < 0) { done.push(here); store.set(KEY, done); } });
  /* the floating Up and Down step aside while the end of the page (its button and the back and forth bar) passes behind them */
  seen($('.next'), function (on) { d.documentElement.classList.toggle('ud-end', on); }, { rootMargin: -Math.max(0, w.innerHeight - 190) + 'px 0px -60px 0px' });
  /* the list beside the page, and the home page: what was visited, and how far along */
  var cnt = done.filter(function (s) { return ORDER.indexOf(s) > -1; }).length;
  $$('.side li[data-s],.g3 li[data-s]').forEach(function (li) { if (done.indexOf(li.dataset.s) > -1) { li.classList.add('seen'); $('a', li).insertAdjacentHTML('beforeend', '<span class="sr">, visited</span>'); } });
  $$('[data-done]').forEach(function (e) { e.textContent = cnt + ' / ' + ORDER.length; }); $$('.pb i,.hd0 u').forEach(function (e) { e.style.setProperty('--v', cnt / ORDER.length); });
  var now = $('.side [aria-current]'), sd = $('.side .slst'); if (now && sd.scrollHeight > sd.clientHeight) sd.scrollTop = now.offsetTop - sd.clientHeight / 2;
  /* See The Details: the button opens the rest of the page, and so does a link to anything inside it */
  var dt = $('#details'), db = $('[data-dt]');
  var open = function (on) { dt.classList.toggle('open', on); db.setAttribute('aria-expanded', on); set($('span', db), on ? 'Hide The Details' : 'See The Details'); };
  if (dt && db) {
    db.addEventListener('click', function () { var on = !dt.classList.contains('open'); open(on); if (on) setTimeout(function () { dt.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }); }, 30); });
    var find = function (h) { var t = null; try { t = h && h.length > 1 && d.getElementById(decodeURIComponent(h.slice(1))); } catch (e) {} if (t && dt.contains(t)) { open(true); t.scrollIntoView(); } };
    find(location.hash); w.addEventListener('hashchange', function () { find(location.hash); });
    d.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href*="#"]'); if (a && a.pathname === location.pathname) find(a.hash); });
  }
  var grid = $('#tiles'), goB = $('[data-go]');
  if (goB) {
    var nxt = ORDER.filter(function (s) { return done.indexOf(s) < 0; })[0], n = done.filter(function (s) { return ORDER.indexOf(s) > -1; }).length;
    if (grid) $$('li[data-s]', grid).forEach(function (li) {
      var s = li.dataset.s; li.classList.toggle('here', s === nxt);
      if (done.indexOf(s) > -1) { li.classList.add('seen'); $('.tn', li).innerHTML = '<svg viewBox="0 0 24 24"><path d="M5 13l4.5 4.5L19 7"/></svg>'; $('b', li).insertAdjacentHTML('beforeend', '<span class="sr"> (visited)</span>'); }
    });
    $$('.dh .seg i').forEach(function (e, i) { if (i < n) e.className = 'now'; });
    if (n) {
      var b = $('[data-go]'), li = nxt && $((grid ? '#tiles' : '.g3') + ' li[data-s="' + nxt + '"]');
      if (li) { b.href = $('a', li).getAttribute('href'); set($('span', b), 'Continue: Page ' + (ORDER.indexOf(nxt) + 1)); set($('[data-count]'), n + ' of ' + ORDER.length + ' pages visited'); }
      else { b.href = b.dataset.sim; set($('span', b), 'Try The Simulator'); set($('[data-count]'), 'All ' + ORDER.length + ' pages visited. Well done.'); }
      var r = $('[data-reset]'); if (r) r.hidden = false; if (r) r.addEventListener('click', function () { store.set(KEY, []); location.reload(); });
    }
    if (grid) stepAside($('#pages'));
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

  /* landing: the story of a 3 cent gap, told once */
  var st = $('#story');
  if (st) {
    var S = JSON.parse(st.dataset.steps), cap = $('.say', st), btn = $('[data-again]', st), T = [], rows = $$('.db-row', st);
    var show = function (i) {
      var s = S[i], B = $('.db-bar', st);
      cap.innerHTML = s; $('.y', B).style.width = '48%'; $('.n', B).style.width = i > 0 ? '49%' : '0%'; $('.n', B).textContent = i > 0 ? 'NO 49\u00a2' : ''; $('.z', B).style.width = i > 1 ? '3%' : '0%';
      rows.forEach(function (r, k) { r.style.opacity = i >= k + 2 ? 1 : .18; }); $('.db-lens', st).style.opacity = i > 1 ? 1 : 0;
    };
    var play = function () { T.forEach(clearTimeout); T = []; S.forEach(function (_, i) { T.push(setTimeout(function () { show(i); if (i === S.length - 1) btn.hidden = false; }, i * 2700)); }); };
    btn.addEventListener('click', play); btn.hidden = false;
    if (!RM) { var once = 0; seen(st, function (on) { if (on && !once) { once = 1; btn.hidden = true; play(); } }, { threshold: .45 }); }
  }

  /* stop 1: pick a ticket, send the bus */
  var g1 = $('#game1');
  if (g1) {
    var sc = $('.scene', g1), pick = '', out = $('.say', g1), sb = $('[data-bus-set]', g1), P = { y: .48, n: .53 };
    $$('[data-pick]', g1).forEach(function (b) { b.addEventListener('click', function () {
      pick = b.dataset.pick; $$('[data-pick]', g1).forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); $$('[data-bus]', g1).forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      sc.classList.remove('go', 'late', 'py', 'pn'); sc.classList.add('p' + pick); sb.hidden = false;
      out.innerHTML = 'You paid <b>' + cents(P[pick], 0) + '</b> for a <b>' + (pick === 'y' ? 'YES' : 'NO') + '</b> ticket. Now send the bus.';
    }); });
    $$('[data-bus]', g1).forEach(function (b) { b.addEventListener('click', function () {
      var late = b.dataset.bus === 'late', win = late === (pick === 'n'); $$('[data-bus]', g1).forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      sc.classList.remove('go'); void sc.getBoundingClientRect(); sc.classList.toggle('late', late); sc.classList.add('go'); set($('.stamp-t', sc), late ? '7:09, late' : '7:00, on time');
      out.innerHTML = 'The bus is <b>' + (late ? 'late' : 'on time') + '</b>, so the answer is <b>' + (late ? 'NO' : 'YES') + '</b>. ' + (win ? 'Your ticket pays <b>$1.00</b>. You paid ' + usd(P[pick]) + ', so you are up <b>' + usd(1 - P[pick]) + '</b> before fees.' : 'Your ticket pays <b>$0</b>, and the ' + usd(P[pick]) + ' you paid is gone.');
    }); });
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

  /* stop 3: move two prices */
  var g3 = $('#game3');
  if (g3) {
    var a3 = $('#p3y'), b3 = $('#p3n'), paint3 = function () {
      var y = +a3.value / 100, n = +b3.value / 100, sum = Math.round((y + n) * 100); a3.style.setProperty('--p', a3.value + '%'); b3.style.setProperty('--p', b3.value + '%');
      set($('.st-y .tk-p', g3), a3.value + '\u00a2'); set($('.st-n .tk-p', g3), b3.value + '\u00a2'); set($('[for=p3y]+output', g3), a3.value + '\u00a2'); set($('[for=p3n]+output', g3), b3.value + '\u00a2');
      var B = $('.db-bar', g3), D = Math.max(100, sum); $('.y', B).style.width = +a3.value / D * 100 + '%'; $('.n', B).style.width = +b3.value / D * 100 + '%'; $('.z', B).style.width = Math.max(0, 100 - sum) / D * 100 + '%';
      $('.y', B).textContent = +a3.value > 16 ? 'YES ' + a3.value + '\u00a2' : ''; $('.n', B).textContent = +b3.value > 16 ? 'NO ' + b3.value + '\u00a2' : ''; $('.db-one', B).hidden = sum <= 100; $('.db-one', B).style.left = 1e4 / D + '%';
      B.setAttribute('aria-label', 'YES ' + a3.value + ' cents plus NO ' + b3.value + ' cents is ' + sum + ' cents. One of them pays 100 cents.');
      $('.say', g3).innerHTML = 'The pair costs <b>' + sum + '\u00a2</b>. One of the two pays <b>100\u00a2</b>. ' + (sum < 100 ? 'That leaves a <b>' + (100 - sum) + '\u00a2</b> gap before fees.' : sum === 100 ? 'There is no gap here.' : 'You would pay <b>' + (sum - 100) + '\u00a2 more</b> than you get back, so there is nothing to do here but wait.');
    };
    [a3, b3].forEach(function (x) { x.addEventListener('input', paint3); }); paint3();
  }

  /* stop 3: read one minute of the measured gaps */
  var gp = $('#gaps');
  if (gp) {
    var M = JSON.parse(gp.dataset.m), gg = gp.dataset.g.split(',').map(Number), gs = $('svg', gp), hit = $('.hit', gs);
    var rd = function (e) { var r = gs.getBoundingClientRect(), i = Math.floor(((e.clientX - r.left) / r.width * gg[2] - gg[0]) / gg[1]); if (i < 0 || i >= M.length) return; hit.setAttribute('x', gg[0] + i * gg[1]); hit.classList.add('on');
      set($('[data-read]', gp), M[i][0] + ': at its best, ' + (M[i][1] > .0005 ? M[i][1].toFixed(2) + '\u00a2 left a pair' : 'short by ' + Math.abs(M[i][1]).toFixed(2) + '\u00a2 a pair')); };
    gs.addEventListener('pointermove', rd); gs.addEventListener('pointerdown', rd);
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

  /* what is neural bet: the gate, and the message to copy */
  var nbs = $('#nbs');
  if (nbs) $$('[data-auto]').forEach(function (b) { b.addEventListener('click', function () {
    var off = b.dataset.auto === 'off'; nbs.classList.toggle('off', off); $$('[data-auto]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
    set($('[data-autosay]'), off ? 'The gate is closed. New money stays in your wallet, and only you hold the key. Loans you already made carry on.' : 'The gate is open. Money that reaches your wallet is lent to the company without asking you again.'); }); });
  $$('[data-copy]').forEach(function (c) { var m = c.dataset.copy && $('#' + c.dataset.copy); if (m) c.addEventListener('click', function () { if (navigator.clipboard) navigator.clipboard.writeText(m.textContent).then(function () { set($('span', c), 'Copied'); setTimeout(function () { set($('span', c), 'Copy The Message'); }, 2200); }); }); });

  /* deposits: crypto or card; the split; the parts of the app */
  var io = $('#nio');
  if (io) { var pay = function (k) { io.classList.toggle('card', k === 'k'); $$('[data-pay]', io).forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.pay === k); }); $('div.only-c', io).hidden = k === 'k'; $('div.only-k', io).hidden = k !== 'k'; }; $$('[data-pay]', io).forEach(function (b) { b.addEventListener('click', function () { pay(b.dataset.pay); }); }); }
  var sp = $('#spl');
  if (sp) { var gn = $('#gain'), ps = function () { gn.style.setProperty('--p', gn.value + '%'); set($('output', sp), usd(+gn.value)); $$('[data-p]', sp).forEach(function (x) { x.textContent = usd(gn.value * x.dataset.p / 100); }); }; gn.addEventListener('input', ps); ps(); }
  var ap = $('#app3');
  if (ap) { var SAY = ['Everything together: what is still in your wallet, and what you have lent. Deposit, Receive and Send are here, and so is the Auto-deposit switch.', 'What you have lent, with the gains added to it, day by day. To ask for money back, tap Withdraw here.', 'Every movement of your own money, with its date, network and status. The trades themselves are in the menu, under Performance.'];
    $$('[data-tab]', ap).forEach(function (b) { b.addEventListener('click', function () { var k = +b.dataset.tab; $$('[data-tab]', ap).forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); $$('.v', ap).forEach(function (v, i) { v.hidden = i !== k; }); set($('[data-tabsay]', ap), SAY[k]); }); }); }
  /* the app walkthrough: the shared player (mtg-player.js) opens it in the pop-up phone. A button with data-at starts it there; with data-to the
     part closes itself where it ends. A slow line or Save-Data gets the light file, and ?t=66 in the address opens it at 1:06. */
  var T = w.MTGV, pop = $('#pl-pop');
  if (T && pop) {
    var cn = navigator.connection; if (cn && (cn.saveData || /(^|-)2g$|^3g$/.test(cn.effectiveType || ''))) Object.keys(T).forEach(function (k) { T[k].s = T[k].l; });
    var aim = function (at, to, n, v) { var o = T.now, z = T[v || 'app'], k = function (x) { x = Math.round(x); return Math.floor(x / 60) + ':' + ('0' + x % 60).slice(-2); }; o.p = z.p; o.s = z.s + '#t=' + at + (to ? ',' + to : ''); o.t = z.t + ': ' + n; o.bar = n; o.d = to ? k(to - at) : 'from ' + k(at); };
    d.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-at]'); if (b) aim(b.dataset.at, b.dataset.to, b.dataset.n, b.dataset.v); }, true);
    var was = 0;
    d.addEventListener('timeupdate', function (e) {
      var v = e.target, m = pop.contains(v) && /#t=[\d.]+,([\d.]+)/.exec(v.getAttribute('src') || ''), z = m ? +m[1] - .06 : 0, now = v.currentTime;
      if (z && now >= z && was < z && was > z - 2) { was = 0; $('[data-pl-x]', pop).click(); return; }
      was = now;
    }, true);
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
