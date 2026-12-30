/* The Parity dashboard (parity/_build/board.py): the menu, the topics and the Back button, what was read, finding a topic. What a visitor reads or watches
   stays in their own browser (localStorage). SHARED is filled in by board.py with the parts of app.js that are the same here. */
(function () {
  'use strict';
  var d = document, w = window, h = d.documentElement, P = w.PAPP;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function id(x) { return d.getElementById(x); }
  var RM = !h.classList.contains('js'), WIDE = w.matchMedia('(min-width:1024px)');
  function load(k) { try { return JSON.parse(localStorage.getItem(k) || '{}') || {}; } catch (e) { return {}; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  var tt; function toast(t) { var b = id('toast'); b.textContent = t; b.classList.add('on'); clearTimeout(tt); tt = setTimeout(function () { b.classList.remove('on'); }, 3200); }

  /* ------------------------------------------------------------ the topics: #/how, #/timing ... one on screen at a time */
  var T = P.topics, keys = T.map(function (t) { return t[0]; }), scr = {}, cur = 'home', pos = {}, came = 0, KR = 'parity-dash-read', R = load(KR);
  $$('.scr').forEach(function (s) { scr[s.id.slice(2)] = s; });
  function want() { var m = /^#\/([a-z]+)/.exec(location.hash); return m && scr[m[1]] ? m[1] : 'home'; }
  function show(k, first) {
    var s = scr[k], home = k === 'home', i = keys.indexOf(k), was = cur === 'home' ? -1 : keys.indexOf(cur);
    if (k !== cur || first) {
      if (!first) pos[cur] = w.pageYOffset || 0;
      $$('video', scr[cur]).forEach(function (v) { var x = $('[data-pl-x]', v.closest('.pl')); if (x) x.click(); else v.pause(); });      /* a video never plays on behind another topic */
      scr[cur].classList.remove('on', 'inr', 'inl1', 'inf'); s.classList.add('on');
      if (!first && !RM) s.classList.add(home ? 'inf' : i > was ? 'inr' : 'inl1');
      cur = k;
    }
    var name = s.getAttribute('data-title'), g = s.getAttribute('data-group');
    h.classList.toggle('at-home', home); h.classList.toggle('deep', !home);
    d.title = home ? 'Parity Arbitrage Dashboard: Every Topic, In Order' : name + ' | Parity Dashboard';
    id('cg').textContent = g; id('ct').textContent = name; id('chip').textContent = g; id('cn').textContent = i + 1 + ' / ' + keys.length;
    var pv = keys[i - 1] || 'home', nx = keys[i + 1] || 'home';
    id('prev').href = '#/' + pv; id('next').href = '#/' + nx;
    $$('.topics a').forEach(function (a) {
      var y = a.getAttribute('data-t') === k; a.classList.toggle('on', y);
      if (!y) return a.removeAttribute('aria-current');
      a.setAttribute('aria-current', 'page');
      var b = a.closest('.mg'); if (b) fold(b.querySelector('.mgh'), true);
      var box = id('sscr'), r = a.getBoundingClientRect(), c = box.getBoundingClientRect();
      if (r.top < c.top + 44 || r.bottom > c.bottom - 44) box.scrollTop += r.top - c.top - c.height / 2 + r.height / 2;
    });
    $$('.dock [data-k]').forEach(function (a) { var y = a.getAttribute('data-k') === k; a.classList.toggle('on', y); if (y) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    w.scrollTo({ top: came ? (pos[k] || 0) : 0, behavior: 'instant' }); came = 0;
    if (!home && !R[k]) { R[k] = 1; save(KR, R); }
    read();
    if (!first) { var f = $('h1,h2', s) || id('main'); f.setAttribute('tabindex', '-1'); try { f.focus({ preventScroll: true }); } catch (e) {} }
    w.dispatchEvent(new Event('resize'));                       /* Up and Down measure the new topic */
  }
  function read() {
    var n = 0, nx = null;
    T.forEach(function (t) { if (R[t[0]]) n++; else if (!nx) nx = t; });
    $$('.topics a,.cards a').forEach(function (a) { a.classList.toggle('read', !!R[a.getAttribute('data-t') || a.getAttribute('data-c')]); });
    id('rn').textContent = n; id('rbar').style.transform = 'scaleX(' + n / T.length + ')'; id('rreset').hidden = !n;
    var t = nx || T[0];
    id('nx-k').textContent = !n ? 'Start Here' : nx ? 'Next For You' : 'You\'ve Read Every Topic'; id('nx-t').textContent = t[1]; id('nx-l').textContent = t[2]; id('nxt').href = '#/' + t[0];
    var im = id('nx-i'); if (im.getAttribute('src') !== t[3]) im.src = t[3];
  }
  id('rreset').addEventListener('click', function () { R = {}; save(KR, R); read(); });
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  var linked = 0;
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#/"]'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if (a.getAttribute('href').slice(2) === cur) { e.preventDefault(); w.scrollTo({ top: 0, behavior: RM ? 'auto' : 'smooth' }); } else linked = 1;
    if (a.closest('.side')) menu(false);
  });
  w.addEventListener('hashchange', function () { if (!linked) came = 1; linked = 0; menu(false); show(want()); });
  d.addEventListener('keydown', function (e) {                    /* the left and right arrow keys, and / to find */
    if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.defaultPrevented) return;
    var t = e.target; if (/^(INPUT|TEXTAREA|SELECT|VIDEO)$/.test(t.tagName) || h.classList.contains('vid-on') || h.classList.contains('side-open') || (t.closest && t.closest('.pl,.sheet'))) return;
    if ($('.sheet.on')) return;
    if (e.key === '/') { e.preventDefault(); find(); }
    if (e.key === 'ArrowRight' && cur !== keys[keys.length - 1]) { linked = 1; location.hash = cur === 'home' ? '#/' + keys[0] : id('next').getAttribute('href'); }
    if (e.key === 'ArrowLeft' && cur !== 'home') { linked = 1; location.hash = id('prev').getAttribute('href'); }
  });

  /* ------------------------------------------------------------ the menu: it folds to its icons on a computer, and slides in on a phone */
  var side = id('side'), hnd = id('hnd'), opener = null;
  function menu(open) {
    if (WIDE.matches) open = false;
    if (open === h.classList.contains('side-open')) return;
    if (open) opener = d.activeElement;
    h.classList.toggle('side-open', open); id('work').inert = open; $('.dock').inert = open;
    [hnd, id('mb'), id('dmenu')].forEach(function (b) { b.setAttribute('aria-expanded', open ? 'true' : 'false'); });
    hnd.setAttribute('aria-label', open ? 'Close the menu' : 'Open the menu');
    if (open) setTimeout(function () { ($('.topics a.on') || hnd).focus({ preventScroll: true }); }, 60); else { clear(); if (opener && opener.focus) opener.focus({ preventScroll: true }); }
  }
  function rail(y) {
    h.classList.toggle('rail', y); hnd.setAttribute('aria-expanded', y ? 'false' : 'true'); hnd.setAttribute('aria-label', y ? 'Open the menu' : 'Fold the menu');
    try { localStorage.setItem('parity-dash-menu', y ? 'rail' : 'open'); } catch (e) {}
    if (y) clear();
    setTimeout(function () { w.dispatchEvent(new Event('resize')); }, 380);
  }
  function hand() { if (WIDE.matches) rail(h.classList.contains('rail')); else { hnd.setAttribute('aria-expanded', 'false'); hnd.setAttribute('aria-label', 'Open the menu'); } }
  hand();
  hnd.addEventListener('click', function () { if (WIDE.matches) rail(!h.classList.contains('rail')); else menu(!h.classList.contains('side-open')); tip(); });
  var tx = null, ty = 0;                                         /* a swipe to the left puts it away */
  side.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; ty = e.touches[0].clientY; }, { passive: true });
  side.addEventListener('touchend', function (e) { var t = e.changedTouches[0]; if (tx !== null && tx - t.clientX > 56 && Math.abs(t.clientY - ty) < 46) menu(false); tx = null; }, { passive: true });
  id('mb').addEventListener('click', function () { menu(true); }); id('dmenu').addEventListener('click', function () { menu(true); });
  id('shade').addEventListener('click', function () { menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') { if (fq.value) clear(); else menu(false); } });
  WIDE.addEventListener('change', function () { h.classList.remove('side-open'); id('work').inert = $('.dock').inert = false; hand(); });
  function fold(b, open) { b.setAttribute('aria-expanded', open ? 'true' : 'false'); }
  $$('.mgh').forEach(function (b) { b.addEventListener('click', function () { fold(b, b.getAttribute('aria-expanded') !== 'true'); }); });
  /* folded, the name of a topic shows beside its icon */
  var tp = id('tip');
  function tip(el) {
    var t = el && h.classList.contains('rail') && WIDE.matches && ((el.querySelector('.mt b') || el).textContent || el.getAttribute('aria-label') || '').trim(); if (el === hnd) t = '';
    tp.classList.toggle('on', !!t); if (!t) return;
    tp.textContent = el.id === 'fic' ? 'Find' : t.replace(/ \(opens.*$/, ''); var r = el.getBoundingClientRect();
    tp.style.transform = 'translate(' + Math.round(r.right + 12) + 'px,' + Math.round(r.top + r.height / 2 - 17) + 'px)';
  }
  ['mouseover', 'focusin'].forEach(function (ev) { side.addEventListener(ev, function (e) { tip(e.target.closest('a,.fic')); }); });
  ['mouseleave', 'focusout', 'click'].forEach(function (ev) { side.addEventListener(ev, function () { tip(); }); });

  /* ------------------------------------------------------------ find: the topics and the answers that have the word */
  var fq = id('fq'), res = id('res'), rl = id('rl'), idx = null;
  function low(s) { return s.toLowerCase().replace(/\s+/g, ' '); }
  function index() {
    if (idx) return; idx = [];
    T.forEach(function (t) { var g = scr[t[0]].getAttribute('data-group'), c = scr[t[0]].cloneNode(true); $$('.qa,.pager,svg', c).forEach(function (x) { x.remove(); }); idx.push({ t: t[1], s: g, k: t[0], a: low(t[1] + ' ' + t[2]), b: low(c.textContent) }); });
    (P.doors || []).forEach(function (x) { idx.push({ t: x[1], s: x[4], h: x[0], a: low(x[1] + ' ' + x[2]), b: low(x[3]) }); });      /* pages of their own: the Team Room */
    $$('#faq .qa').forEach(function (q, i) { var s = $('summary', q).textContent.trim(); idx.push({ t: s, s: 'Answer', k: 'answers', q: i, a: low(s), b: low(q.textContent) }); });
  }
  function find() { if (WIDE.matches) { if (h.classList.contains('rail')) rail(false); } else menu(true); setTimeout(function () { fq.focus(); }, 90); }
  function clear() { if (!fq) return; fq.value = ''; res.hidden = true; id('topics').hidden = false; }
  function run() {
    var v = low(fq.value).trim(); if (v.length < 2) { res.hidden = true; id('topics').hidden = false; return; }
    index(); var ws = v.split(' ').filter(function (x) { return x.length > 1; }), hits = [];
    idx.forEach(function (o) { var s = 0, ok = ws.every(function (x) { var y = o.a.indexOf(x) > -1 ? 8 : o.b.indexOf(x) > -1 ? Math.min(3, o.b.split(x).length - 1) : 0; s += y; return y; }); if (ok) hits.push([s + (o.q == null ? .5 : 0), o]); });
    hits.sort(function (a, b) { return b[0] - a[0]; }); hits = hits.slice(0, 9);
    rl.textContent = '';
    hits.forEach(function (x) {
      var o = x[1], li = d.createElement('li'), a = d.createElement('a'), b = d.createElement('span'), m = d.createElement('small'), p = o.t.toLowerCase().indexOf(ws[0]);
      a.href = o.h || '#/' + o.k; if (p > -1) { var k = d.createElement('mark'); k.textContent = o.t.substr(p, ws[0].length); b.append(o.t.slice(0, p), k, o.t.slice(p + ws[0].length)); } else b.textContent = o.t;
      m.textContent = o.s; a.append(b, m); if (o.q != null) a.addEventListener('click', function () { setTimeout(function () { answer(o.q); }, 60); }); li.append(a); rl.append(li);
    });
    id('rc').textContent = hits.length ? hits.length + (hits.length === 1 ? ' result' : ' results') : 'Nothing with that word yet. Try another one.';
    res.hidden = false; id('topics').hidden = true; id('sscr').scrollTop = 0;
  }
  function answer(i) {                                           /* the question itself, open, on Quick Answers */
    clear(); var q = $$('#faq .qa')[i], p = q.closest('.qp'), n = /qp(\d)/.exec(p.className); if (n) id('tq' + n[1]).checked = true;
    $$('#faq .qa').forEach(function (x) { x.open = x === q; }); var y = q.getBoundingClientRect().top + w.pageYOffset - 110; w.scrollTo({ top: Math.max(0, y), behavior: 'instant' });
  }
  fq.addEventListener('input', run); id('fic').addEventListener('click', find);
  fq.form.addEventListener('submit', function (e) { e.preventDefault(); var a = $('a', rl); if (!res.hidden && a) a.click(); });

  /* ------------------------------------------------------------ the page: loops rest while it moves, a playing video clears the bars, parts rise in */
  var st, tick = 0;
  function bars() { tick = 0; h.classList.toggle('scrolled', (w.pageYOffset || 0) > 8); }
  w.addEventListener('scroll', function () { h.classList.add('scrl'); clearTimeout(st); st = setTimeout(function () { h.classList.remove('scrl'); }, 180); if (!tick) { tick = 1; requestAnimationFrame(bars); } }, { passive: true });
  function busy() { h.classList.toggle('vid-on', $$('video').some(function (v) { return !v.paused && !v.ended; })); }
  ['play', 'playing', 'pause', 'ended', 'emptied'].forEach(function (t) { d.addEventListener(t, function (e) { if (e.target.tagName === 'VIDEO') busy(); }, true); });
  function count(el) {
    var to = +el.getAttribute('data-to'), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '', t0 = 0; if (!to || RM) return;
    (function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / 1300), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + Math.round(to * e) + suf; if (k < 1) requestAnimationFrame(step); })(performance.now());
  }
  var rv = $$('.rv');
  if (RM || !('IntersectionObserver' in w)) rv.forEach(function (x) { x.classList.add('in'); });
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (n) { if (!n.isIntersecting) return; n.target.classList.add('in'); io.unobserve(n.target); $$('[data-to]', n.target).forEach(count); }); }, { rootMargin: '0px 0px -6% 0px', threshold: .06 });
    rv.forEach(function (x) { io.observe(x); });
    d.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.mtg-ud')) $$('.rv', scr[cur]).forEach(function (x) { x.classList.add('in'); }); }, true);
  }
  /* a moment of a tutorial starts its video there */
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-at]'); if (!b) return; var at = +b.getAttribute('data-at'), n = 0;
    (function f() { var v = $('#player video'); if (!v) { if (n++ < 60) setTimeout(f, 100); return; } var g = function () { try { v.currentTime = at; } catch (x) {} }; if (v.readyState >= 1) g(); else v.addEventListener('loadedmetadata', g, { once: true }); })();
  });

  var KS = '', KW = 'parity-videos-watched', S = { learn: 1 }, W = load(KW); function path() {}
/*SHARED*/
  seen(); show(want(), true);
})();
