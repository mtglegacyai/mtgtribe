/* The Parity app (parity/_build/app.py): the screens and the Back button, the path on Home, the two prices of The Gap, what was watched, the search,
   the cutoff clock, installing and sharing. Everything a visitor ticks or watches stays on their phone (localStorage). */
(function () {
  'use strict';
  var d = document, w = window, h = d.documentElement, P = w.PAPP;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function id(x) { return d.getElementById(x); }
  var RM = !h.classList.contains('js');
  function load(k) { try { return JSON.parse(localStorage.getItem(k) || '{}') || {}; } catch (e) { return {}; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  var tt; function toast(t) { var b = id('toast'); b.textContent = t; b.classList.add('on'); clearTimeout(tt); tt = setTimeout(function () { b.classList.remove('on'); }, 3200); }

  /* ------------------------------------------------------------ the screens: #/watch, #/timing ... so Back works like in any app */
  var scr = {}, cur = 'home', pos = {}, bar = $$('.dock a[data-t]'), PARENT = { terms: 'steps', timing: 'steps' }, came = null, depth = 0;
  $$('.scr').forEach(function (s) { scr[s.id.slice(2)] = s; });
  function want() { var m = /^#\/([a-z]+)/.exec(location.hash); return m && scr[m[1]] ? m[1] : 'home'; }
  function show(k, first) {
    var deep = scr[k].classList.contains('deep'), was = scr[cur].classList.contains('deep');
    if (k !== cur || first) {
      if (!first) pos[cur] = w.pageYOffset || 0;
      scr[cur].classList.remove('on', 'inr', 'inl1', 'inf'); scr[k].classList.add('on');
      if (!first && !RM) scr[k].classList.add(deep && !was ? 'inr' : was && !deep ? 'inl1' : deep ? 'inr' : 'inf');
      cur = k;
    }
    h.classList.toggle('at-home', k === 'home'); h.classList.toggle('deep', deep);
    var name = scr[k].getAttribute('data-title'); id('ttl').textContent = deep ? name : '';
    d.title = k === 'home' ? 'The Parity Arbitrage App, With MTG' : name + ' | Parity App';
    var on = deep ? (PARENT[k] || 'home') : k;
    bar.forEach(function (a) { var y = a.getAttribute('data-t') === on; a.classList.toggle('on', y); if (y) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    /* a screen opened from another starts at its top; a tab, or a screen you come Back to, is where you left it */
    w.scrollTo({ top: first || (deep && came !== 'back') ? 0 : (pos[k] || 0), behavior: 'instant' });
    came = null; bars();
    if (!first) { var f = $('h1,h2', scr[k]); if (f) { f.setAttribute('tabindex', '-1'); try { f.focus({ preventScroll: true }); } catch (e) {} } }
    w.dispatchEvent(new Event('resize'));                       /* Up and Down measure the new screen */
  }
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  var linked = 0;
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#/"]'); if (!a) return;
    var k = a.getAttribute('href').slice(2);
    if (k === cur) { e.preventDefault(); w.scrollTo({ top: 0, behavior: RM ? 'auto' : 'smooth' }); }   /* the tab you are on: back to its top */
    else linked = 1;
  });
  w.addEventListener('hashchange', function () { if (linked) depth++; else { came = 'back'; depth = Math.max(0, depth - 1); } linked = 0; show(want()); });
  id('back').addEventListener('click', function () { if (depth > 0) history.back(); else { linked = 1; location.hash = '#/' + (PARENT[cur] || 'home'); } });

  /* ------------------------------------------------------------ the top bar turns solid once you scroll; loops rest while the page moves */
  var st, tick = 0;
  function bars() { tick = 0; h.classList.toggle('scrolled', (w.pageYOffset || 0) > 8); }
  w.addEventListener('scroll', function () {
    h.classList.add('scrl'); clearTimeout(st); st = setTimeout(function () { h.classList.remove('scrl'); }, 180);
    if (!tick) { tick = 1; requestAnimationFrame(bars); }
  }, { passive: true });
  function busy() { h.classList.toggle('vid-on', $$('video').some(function (v) { return !v.paused && !v.ended; })); }
  ['play', 'playing', 'pause', 'ended', 'emptied'].forEach(function (t) { d.addEventListener(t, function (e) { if (e.target.tagName === 'VIDEO') busy(); }, true); });

  /* the parts of a screen rise in as they are reached; the figures count up once */
  function count(el) {
    var to = +el.getAttribute('data-to'), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '', t0 = 0;
    if (!to || RM) return;
    (function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / 1300), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + Math.round(to * e) + suf; if (k < 1) requestAnimationFrame(step); })(performance.now());
  }
  var rv = $$('.rv');
  if (RM || !('IntersectionObserver' in w)) rv.forEach(function (x) { x.classList.add('in'); });
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (n) { if (!n.isIntersecting) return; n.target.classList.add('in'); io.unobserve(n.target); $$('[data-to]', n.target).forEach(count); }); }, { rootMargin: '0px 0px -6% 0px', threshold: .06 });
    rv.forEach(function (x) { io.observe(x); });
    d.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.mtg-ud')) $$('.rv', scr[cur]).forEach(function (x) { x.classList.add('in'); }); }, true);
  }

  /* ------------------------------------------------------------ the path: Home's dial and the Steps screen are the same five ticks */
  var KS = 'parity-app-steps', KW = 'parity-videos-watched', S = load(KS), W = load(KW);
  function path() {
    var next = null, n = 0;
    P.steps.forEach(function (k) { if (S[k]) n++; else if (!next) next = k; });
    $$('.jn').forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-j') === (next || 'all')); });
    $$('.sg').forEach(function (x) { var k = x.getAttribute('data-j'); x.classList.toggle('done', !!S[k]); x.classList.toggle('now', k === next); });
    $$('.road li[data-j]').forEach(function (x) {
      var y = !!S[x.getAttribute('data-j')]; x.classList.toggle('done', y); x.classList.toggle('now', x.getAttribute('data-j') === next);
      $$('[data-done]', x).forEach(function (b) { b.setAttribute('aria-pressed', y ? 'true' : 'false'); });
    });
    id('sn').textContent = n; id('sbar').style.transform = 'scaleX(' + n / P.steps.length + ')'; id('sreset').hidden = !n;
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-done]'); if (!b) return;
    var k = b.getAttribute('data-done'), home = !!b.closest('.jn');
    if (S[k]) delete S[k]; else { S[k] = 1; toast(P.steps.every(function (x) { return S[x]; }) ? 'All 5 steps done. Well done!' : 'Step ' + (P.steps.indexOf(k) + 1) + ' done. Well done!'); }
    save(KS, S); path();
    if (home) { var t = $('.jn.on .jt'); if (t) { t.setAttribute('tabindex', '-1'); t.focus({ preventScroll: true }); } }
  });
  id('sreset').addEventListener('click', function () { S = {}; save(KS, S); path(); });

  /* ------------------------------------------------------------ watched, and what is up next (the video dashboard on the website keeps the same list) */
  var play = null;
  function seen() {
    var n = 0, nx = null;
    P.order.forEach(function (k) { if (W[k]) n++; else if (!nx) nx = k; });
    $$('.vr[data-k]').forEach(function (x) { var k = x.getAttribute('data-k'); x.classList.toggle('seen', !!W[k]); x.classList.toggle('next', !!n && k === nx); });
    $$('.seg small[data-sn]').forEach(function (x) { var ks = x.getAttribute('data-sn').split(','), c = ks.filter(function (k) { return W[k]; }).length; x.textContent = c ? c + '/' + ks.length : ks.length; });
    var k = nx || P.order[0], c = P.card[k];
    id('un-k').textContent = !n ? 'Start Here' : nx ? 'Up Next' : 'Watch Again'; id('un-d').textContent = c[1]; id('un-t').textContent = c[0]; id('un-l').textContent = c[2];
    var im = id('un-i'); if (im.getAttribute('src') !== c[3]) im.src = c[3];
    var b = id('un-b'); b.setAttribute('data-play', k); b.setAttribute('aria-label', 'Play: ' + c[0] + ' (' + c[1] + ')');
    id('wcount').textContent = n ? n + ' of ' + P.order.length + ' videos watched' : P.order.length + ' videos, in the order to watch them'; id('vreset').hidden = !n;
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-play]'); if (!b) return;
    if (navigator.onLine === false) { e.preventDefault(); e.stopPropagation(); toast("You're offline. Videos need internet, the rest of the app works."); return; }
    play = b.getAttribute('data-play');
  }, true);
  function mark(e) {
    var v = e.target; if (!play || !v || v.tagName !== 'VIDEO') return;
    if ((e.type === 'ended' || (v.duration && v.currentTime / v.duration > .9)) && !W[play]) {
      W[play] = 1; save(KW, W); seen();
      if (play === 'explainer' && !S.learn) { S.learn = 1; save(KS, S); path(); }
    }
  }
  d.addEventListener('timeupdate', mark, true); d.addEventListener('ended', mark, true);
  d.addEventListener('error', function (e) { if (e.target && e.target.tagName === 'VIDEO' && e.target.getAttribute('src')) toast('This video could not load. Check your connection and try again.'); }, true);
  id('vreset').addEventListener('click', function () { W = {}; save(KW, W); seen(); });

  /* ------------------------------------------------------------ The Gap: two prices and the tower, to scale (the same drawing as sections.py tower()) */
  (function () {
    var y = id('gx-y'), n = id('gx-n'), box = id('gapviz'); if (!y || !box) return;
    var cx = 112, cy = 322, A = 92, B = 46, K = 2.5, g = { b1: $('.b1', box), b2: $('.b2', box), b3: $('.b3', box) }, gw = $('.gw', box), say;
    function pt(a) { return a.map(function (p) { return p.join(','); }).join(' '); }
    function block(el, z0, z1) {
      var a = z0 * K, b = z1 * K, q = $$('polygon', el);
      q[0].setAttribute('points', pt([[cx - A, cy - a], [cx, cy + B - a], [cx, cy + B - b], [cx - A, cy - b]]));
      q[1].setAttribute('points', pt([[cx, cy + B - a], [cx + A, cy - a], [cx + A, cy - b], [cx, cy + B - b]]));
      q[2].setAttribute('points', pt([[cx, cy - B - b], [cx + A, cy - b], [cx, cy + B - b], [cx - A, cy - b]]));
    }
    function face(el, z, t) {
      var v = cy - z * K, x = $$('text', el); x[0].textContent = t;
      x[0].setAttribute('transform', 'matrix(1 .5 0 1 ' + (cx - A / 2) + ' ' + (v + B / 2 + 12) + ')'); x[1].setAttribute('transform', 'matrix(1 -.5 0 1 ' + (cx + A / 2) + ' ' + (v + B / 2 + 11) + ')');
    }
    function call(c, z, t) {
      var v = cy - z * K, el = $('.' + c, box), x = $$('text', el); $('path', el).setAttribute('d', 'M' + (cx + A + 5) + ' ' + v + 'H' + (cx + A + 26)); $('circle', el).setAttribute('cy', v);
      x[0].setAttribute('y', v - 6); x[1].setAttribute('y', v + 19); x[1].textContent = t;
    }
    function draw(quiet) {
      var a = +y.value, b = +n.value, s = a + b, gap = 100 - s, C = '\u00a2';
      block(g.b1, 0, a); face(g.b1, a / 2, a + C); block(g.b2, a, s); face(g.b2, a + b / 2, b + C);
      var on = gap > 0; g.b3.style.display = gw.style.display = $('.c3', box).style.display = on ? '' : 'none';
      if (on) { block(g.b3, s + 1.6, Math.max(s + 5.6, 101.6)); gw.setAttribute('cy', cy - (s + 2) * K); call('c3', Math.max(s + 4, 100), gap + C); }
      call('c2', a + b / 2, 'NO ' + b + C); call('c1', a / 2, 'YES ' + a + C);
      $('.tw3', box).setAttribute('aria-label', 'A tower to scale: YES at ' + a + ' cents, NO at ' + b + ' cents, together ' + s + ' cents. ' + (on ? 'The gap to $1.00 is ' + gap + ' cents, before costs.' : 'No gap.'));
      id('gx-yo').textContent = a + C; id('gx-no').textContent = b + C;
      id('gx-p').textContent = s >= 100 ? '$' + (s / 100).toFixed(2) : s + C; id('gx-g').textContent = on ? gap + C : '0' + C; box.classList.toggle('none', !on);
      [y, n].forEach(function (r) { r.style.setProperty('--f', (r.value - r.min) / (r.max - r.min)); });
      id('gx-r').hidden = a === 41 && b === 55;
      clearTimeout(say); say = setTimeout(function () {
        id('gx-s').textContent = on ? (gap < 3 ? 'A ' + gap + ' cent gap. Costs could take all of it, so it has to be checked first.' : 'A ' + gap + ' cent gap, before costs. This is what Parity looks for.')
          : 'No gap here. The two sides cost $1.00 or more, so there is nothing to act on. Parity keeps looking.';
      }, quiet ? 0 : 160);
    }
    [y, n].forEach(function (r) { r.addEventListener('input', function () { draw(); }); });
    box.addEventListener('click', function (e) { var b = e.target.closest('[data-step]'); if (!b) return; var p = b.getAttribute('data-step').split(','), r = id('gx-' + p[0]); r.value = +r.value + +p[1]; draw(); });
    id('gx-r').addEventListener('click', function () { y.value = 41; n.value = 55; draw(); y.focus({ preventScroll: true }); });
    draw(1);
  })();

  /* ------------------------------------------------------------ Answers: type a word, or choose a topic; one answer open at a time */
  (function () {
    var q = id('q'), x = id('qx'), box = id('faq'), no = id('qn'), ask = id('askwa'), base = ask.getAttribute('href').split('?text=')[0], own = ask.getAttribute('href'), qa = $$('.qa', box);
    var SAME = { withdraw: 'withdrawal', withdrawals: 'withdrawal', cost: 'fee', costs: 'fee', fees: 'fee', price: 'minimum', money: 'deposit', safe: 'protected', secure: 'protected', scam: 'legit', real: 'legit', trust: 'legit', invest: 'deposit', team: 'recruit', profit: 'returns', profits: 'returns', owner: 'founder', ceo: 'founder', login: 'log in', signup: 'join', register: 'join', start: 'start' };
    function norm(s) { return s.toLowerCase().replace(/[^a-z0-9$%. ]+/g, ' '); }
    var txt = qa.map(function (a) { return [norm($('summary', a).textContent), norm(a.textContent)]; });
    function run() {
      var v = norm(q.value).trim(), ws = v.split(/\s+/).filter(function (t) { return t.length > 1 && !/^(the|is|my|do|does|how|what|can|to|and|of|in|it|for|when|are|parity)$/.test(t); });
      x.hidden = !q.value; box.classList.toggle('all', !!v);
      if (!v) { qa.forEach(function (a) { a.hidden = false; a.style.order = ''; }); no.textContent = ''; ask.href = own; return; }
      var hits = [];
      qa.forEach(function (a, i) {
        a.open = false;
        var s = 0, ok = ws.every(function (t) { var r = [t, SAME[t], t.replace(/s$/, '')].filter(Boolean), y = 0; r.forEach(function (u) { if (txt[i][0].indexOf(u) > -1) y = Math.max(y, 5); else if (txt[i][1].indexOf(u) > -1) y = Math.max(y, Math.min(4, txt[i][1].split(u).length - 1)); }); s += y; return y; });
        if (!ws.length) { ok = txt[i][1].indexOf(v) > -1; s = 1; }
        a.hidden = !ok; if (ok) { a.style.order = 100 - s; hits.push([s, a]); }
      });
      hits.sort(function (a, b) { return b[0] - a[0]; });
      no.textContent = hits.length ? hits.length + (hits.length === 1 ? ' answer' : ' answers') : 'No answer for that yet. MTG can answer it for you.';
      ask.href = hits.length ? own : base + '?text=' + encodeURIComponent('Hi MTG, a question about Parity: ' + q.value.trim());
      if (hits.length && hits[0][0] >= 5 && hits.length < 4) hits[0][1].open = true;
    }
    var t; q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(run, 120); });
    q.form.addEventListener('submit', function (e) { e.preventDefault(); run(); q.blur(); });
    x.addEventListener('click', function () { q.value = ''; run(); q.focus(); });
    box.addEventListener('click', function (e) {
      var s = e.target.closest('summary'); if (!s || s.parentNode.open) return;
      var y0 = s.getBoundingClientRect().top, end = performance.now() + (RM ? 0 : 420);
      qa.forEach(function (a) { if (a !== s.parentNode) a.open = false; });
      h.style.scrollBehavior = 'auto';
      (function pin() { var dy = s.getBoundingClientRect().top - y0; if (Math.abs(dy) > .5) w.scrollBy(0, dy); if (performance.now() < end) requestAnimationFrame(pin); else h.style.scrollBehavior = ''; })();
    });
  })();

  /* ------------------------------------------------------------ the clock: Panama time, and how long to the next 7 PM cutoff (00:00 UTC, all year) */
  function clock() {
    var now = new Date(), next = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate() + 1)), m = Math.ceil((next - now) / 6e4), hh = Math.floor(m / 60);
    var pm = ((now.getUTCHours() + 19) % 24) * 60 + now.getUTCMinutes();
    id('pc-h').setAttribute('transform', 'rotate(' + (pm / 2) % 360 + ' 60 60)'); id('pc-m').setAttribute('transform', 'rotate(' + (pm % 60) * 6 + ' 60 60)');
    id('cut-in').textContent = 'In ' + (hh ? hh + 'h ' : '') + (m % 60) + 'm';
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone, day = function (z) { return next.toLocaleDateString('en-CA', { timeZone: z }); }, t = next.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' });
      var same = next.toLocaleTimeString('en-US', { hour: 'numeric', timeZone: 'America/Panama' }) === next.toLocaleTimeString('en-US', { hour: 'numeric' }) && day(tz) === day('America/Panama');
      id('cut-at').textContent = '7 PM Panama time' + (same ? '' : ', ' + t + ' on your clock') + '. Deposits sent before it are generally posted the same day.';
      var box = id('yourtime'); if (box && !same) { box.querySelector('[data-cut]').textContent = t + (day(tz) > day('America/Panama') ? ' (the next day)' : ''); box.hidden = false; }
    } catch (e) {}
    var g = now.getHours(); id('greet').textContent = g < 5 ? 'Good Evening' : g < 12 ? 'Good Morning' : g < 18 ? 'Good Afternoon' : 'Good Evening';
  }
  clock(); setInterval(function () { if (!d.hidden) clock(); }, 15000); d.addEventListener('visibilitychange', function () { if (!d.hidden) clock(); });

  /* ------------------------------------------------------------ installing: Chrome's own button where there is one, the three taps everywhere else */
  var ask = null, ua = navigator.userAgent || '', ios = /iP(hone|ad|od)/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var inside = (w.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  function os(k) { return $('[data-os="' + k + '"]'); }
  function inst() {
    $$('[data-install]').forEach(function (x) { x.hidden = inside; });
    os('done').hidden = !inside; os('btn').hidden = inside || !ask; os('ios').hidden = inside || (!!ask) || (/Android/.test(ua)); os('and').hidden = inside || !!ask || ios;
  }
  w.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); ask = e; inst(); });
  w.addEventListener('appinstalled', function () { ask = null; inst(); toast('Installed. Look for Parity MTG on your phone.'); });
  id('inst').addEventListener('click', function () { if (!ask) return; ask.prompt(); (ask.userChoice || Promise.resolve()).then(function () { ask = null; inst(); }); });
  inst();

  id('share').addEventListener('click', function () {
    var u = P.site, t = 'Parity Arbitrage, explained simply: how it works, the steps and the terms.';
    if (navigator.share) { navigator.share({ title: 'Parity Arbitrage', text: t, url: u }).catch(function () {}); return; }
    if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { toast('Link copied. Paste it in a message.'); }, function () { toast(u.replace('https://', '')); }); else toast(u.replace('https://', ''));
  });

  /* ------------------------------------------------------------ offline: say so calmly, and keep the app on the phone */
  function net() { id('off').hidden = navigator.onLine !== false; }
  w.addEventListener('online', net); w.addEventListener('offline', net); net();
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost'))
    w.addEventListener('load', function () { try { navigator.serviceWorker.register('/parity/app/sw.js', { scope: '/parity/app/' }).catch(function () {}); } catch (e) {} });

  path(); seen(); show(want(), true);
})();
