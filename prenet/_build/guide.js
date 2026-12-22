/* mtgtribe.com/prenet/what-is-prenet: the page's movement and its ways around (MTG, 3 Dec 2026).
   - Key moments: a moment starts its video right there, at that second; ?t=63#v-intro (the address Google gives each key moment)
     opens the page at that video, which starts at that second when the visitor presses play. The same way as the /mint replay.
   - Cards, steps and sections rise into view as they reach the screen; numbers count up; the country bars grow.
   - Rows of cards to swipe: arrow buttons, dots, and the arrow keys.
   - The top bar: the gold line shows how far down you are; the menu's tile for the part you are reading glows (menu.js opens it).
   Nothing here hides words from anyone: without this script (or with less motion asked for) everything simply shows. */
(function () {
  'use strict';
  var d = document, w = window, html = d.documentElement;
  w.__rvok = 1;
  var RM = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function smooth() { return RM ? 'auto' : 'smooth'; }

  /* ---------------------------------------------------------------- key moments */
  function seek(pl, at, go) {
    var v = $('video', pl); if (!v) return false;
    var f = function () { try { v.currentTime = at; } catch (x) {} if (go) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } };
    if (v.readyState >= 1) f(); else v.addEventListener('loadedmetadata', f, { once: true });
    return true;
  }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-at][data-for]'); if (!a) return;
    var pl = $('#' + a.getAttribute('data-for') + ' .pl'), at = parseInt(a.getAttribute('data-at'), 10);
    if (!pl) return;
    e.preventDefault();
    if (!$('video', pl)) { var b = $('.vplay', pl); if (b) b.click(); }
    seek(pl, at, true);
    pl.scrollIntoView({ behavior: smooth(), block: 'center' });
  });
  var qt = /[?&]t=(\d+)/.exec(location.search), fig = location.hash && $(location.hash + '.vid');
  if (qt && fig) {
    var qpl = $('.pl', fig), qat = parseInt(qt[1], 10);
    qpl.addEventListener('click', function (e) { if (e.target.closest('.vplay')) setTimeout(function () { seek(qpl, qat, false); }, 0); }, { once: true });
    w.addEventListener('load', function () { qpl.scrollIntoView({ behavior: 'auto', block: 'center' }); });
  }

  /* ---------------------------------------------------------------- where the lead came from
     The capture page (/prenet/) writes the Source answer in MTG's Sheet from this visit's 'pn_src' when its own address carries no tags.
     So the guide keeps the address clean (one address per page in search) and hands the source over here instead:
     a tagged link to the guide (?utm_source=facebook) or the site that sent the visitor (Google), then "via=guide". */
  try {
    var ss = w.sessionStorage, q = new URLSearchParams(location.search), tags = [];
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'src', 'ref'].forEach(function (k) { if (q.get(k)) tags.push(k + '=' + q.get(k).slice(0, 60)); });
    if (tags.length) ss.setItem('pn_src', tags.join(' | '));
    else if (!ss.getItem('pn_src')) {
      var rh = ''; try { rh = d.referrer ? new URL(d.referrer).hostname : ''; } catch (x) {}
      if (rh && rh !== location.hostname) ss.setItem('pn_src', 'from ' + rh);
    }
    d.addEventListener('click', function (e) {
      if (!e.target.closest || !e.target.closest('a[href^="/prenet/#claim"]')) return;
      try { var s = ss.getItem('pn_src') || ''; if (!/via=guide/.test(s)) ss.setItem('pn_src', (s ? s + ' | ' : '') + 'via=guide'); } catch (x) {}
    }, true);
  } catch (x) {}

  /* ---------------------------------------------------------------- rise into view, count up */
  function count(el) {
    if (el.__c) return; el.__c = 1;
    var n = parseInt(el.getAttribute('data-n'), 10), txt = el.textContent, t0 = 0, dur = n > 1000 ? 1600 : 1100;
    if (RM || !n) return;
    el.textContent = '0';
    (function f(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = p < 1 ? Math.round(n * e).toLocaleString('en-US') : txt;
      if (p < 1) requestAnimationFrame(f);
    })(performance.now());
  }
  function show(el) {
    el.classList.add('in');
    $$('[data-n]', el).forEach(count);
  }
  var rv = $$('.rv'), solo = $$('[data-n]').filter(function (el) { return !el.closest('.rv'); });
  if (!html.classList.contains('js') || !('IntersectionObserver' in w)) { rv.forEach(show); }
  else {
    var io = new IntersectionObserver(function (es) {
      var k = 0;
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.style.setProperty('--d', Math.min(k++ * 90, 450) + 'ms');   // what comes into view together arrives one after another
        show(e.target); io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -7% 0px', threshold: 0 });
    rv.forEach(function (el) { io.observe(el); });
    var io2 = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { count(e.target); io2.unobserve(e.target); } }); });
    solo.forEach(function (el) { io2.observe(el); });
  }

  /* Down (the gold button from /assets/updown.js) measures where each heading is before it scrolls. Cards that have not risen yet
     sit 30 px lower than they will, so just before Down measures, the next screens' cards take their final place (they still
     fade in when they arrive). Runs first because it listens on the whole page while the click travels down to the button. */
  d.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('.mtg-dn')) return;
    var lim = (w.scrollY || 0) + w.innerHeight * 3.2;
    $$('.rv:not(.in):not(.snap)').forEach(function (el) { if (el.getBoundingClientRect().top + (w.scrollY || 0) < lim) el.classList.add('snap'); });
  }, true);

  /* ---------------------------------------------------------------- rows of cards: arrows, dots, keys */
  $$('.rail').forEach(function (r) {
    var id = r.id, btns = $$('[data-rail="' + id + '"]'), ctl = $$('[data-ctl="' + id + '"]'), dots = $$('[data-dots="' + id + '"] i');
    function step() {
      var it = r.children[0]; if (!it) return r.clientWidth * 0.8;
      return it.getBoundingClientRect().width + (parseFloat(getComputedStyle(r).columnGap) || 12);
    }
    function go(dir) {
      var s = step(), by = r.classList.contains('mo') ? Math.max(s, Math.floor((r.clientWidth - 24) / s) * s) : s;
      r.scrollBy({ left: dir * by, behavior: smooth() });
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { go(+b.getAttribute('data-dir')); }); });
    r.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); go(e.key === 'ArrowRight' ? 1 : -1); }
    });
    var raf = 0;
    function upd() {
      raf = 0;
      var max = r.scrollWidth - r.clientWidth, x = r.scrollLeft, over = max > 4;
      ctl.forEach(function (c) { c.style.visibility = over ? '' : 'hidden'; });
      btns.forEach(function (b) { var dir = +b.getAttribute('data-dir'); b.disabled = !over || (dir < 0 ? x < 4 : x > max - 4); });
      if (dots.length) {
        var i = x > max - 4 ? dots.length - 1 : Math.round(x / step());
        dots.forEach(function (dt, j) { dt.classList.toggle('on', j === i); });
      }
    }
    function q() { if (!raf) raf = requestAnimationFrame(upd); }
    r.addEventListener('scroll', q, { passive: true });
    w.addEventListener('resize', q);
    upd();
  });

  /* ---------------------------------------------------------------- ranks on phones: show all 13 */
  $$('.more').forEach(function (b) {
    b.addEventListener('click', function () {
      var tw = b.closest('.tw'), open = tw.classList.toggle('all');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      $('span', b).textContent = open ? 'Show Fewer Ranks' : 'Show All 13 Ranks';
      if (!open) tw.scrollIntoView({ behavior: smooth(), block: 'start' });
    });
  });

  /* ---------------------------------------------------------------- the top bar: the gold progress line, and the part you are
     reading glows in the menu (its tile, the same way as on /mint) */
  var top = $('.top'), prog = $('.prog');
  var links = $$('.drop .dt[data-s]'), secs = links.map(function (a) { return d.getElementById(a.getAttribute('data-s')); });
  var cur = -1, ticking = false;
  function frame() {
    ticking = false;
    var y = w.scrollY || html.scrollTop, max = html.scrollHeight - w.innerHeight, hh = top ? top.getBoundingClientRect().height : 60;
    if (prog) prog.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, y / max) : 0).toFixed(4) + ')';
    var line = hh + w.innerHeight * 0.3, k = 0;
    for (var i = 0; i < secs.length; i++) { if (secs[i] && secs[i].getBoundingClientRect().top <= line) k = i; }
    if (y >= max - 4) k = secs.length - 1;
    if (k !== cur && links[k]) {
      if (links[cur]) { links[cur].classList.remove('on'); links[cur].removeAttribute('aria-current'); }
      cur = k; links[k].classList.add('on'); links[k].setAttribute('aria-current', 'location');
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  w.addEventListener('scroll', onScroll, { passive: true });
  w.addEventListener('resize', onScroll);
  frame();
})();
/* the 4 Sleeping Giants: each card leans towards the pointer on a desktop (3D), and rests flat again when the pointer leaves */
(function () {
  if (!(window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.querySelectorAll('.giant').forEach(function (g) {
    var c = g.querySelector('.gin');
    g.addEventListener('pointermove', function (e) {
      var r = g.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.style.transform = 'rotateX(' + (-y * 10).toFixed(2) + 'deg) rotateY(' + (x * 12).toFixed(2) + 'deg) translateY(-8px) scale(1.015)';
    });
    g.addEventListener('pointerleave', function () { c.style.transform = ''; });
  });
})();
