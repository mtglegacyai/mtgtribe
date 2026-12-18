/* mtgtribe.com/parity page script (MTG, 15 Dec 2026): the menu, the bottom bar, parts that rise into view, the gap bar that fills,
   the figures that count up, and a key moment from search (?t=47#v-explainer) starting the explainer there. */
(function () {
  'use strict';
  var d = document, w = window, html = d.documentElement;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  var RM = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* the explainer keeps its place while it plays in full screen (as on /prenet): the browser lifts a full-screen video out of the
     page, and the centred hero would otherwise shift and leave the video off screen when it comes back */
  var vb = $('.vidbox');
  function holdBox() {
    if (!vb) return;
    var pl = $('.pl', vb);
    if (d.fullscreenElement || d.webkitFullscreenElement || (pl && pl.classList.contains('max'))) return;
    vb.style.minHeight = ''; vb.style.minHeight = Math.ceil(vb.getBoundingClientRect().height) + 'px';
  }
  var hb; function holdLater() { clearTimeout(hb); hb = setTimeout(holdBox, 150); }
  holdBox(); w.addEventListener('load', holdBox); w.addEventListener('resize', holdLater);
  ['fullscreenchange', 'webkitfullscreenchange'].forEach(function (ev) { d.addEventListener(ev, holdLater); });
  if (d.fonts && d.fonts.ready) d.fonts.ready.then(holdBox);

  /* the menu: the button opens the glass panel right under itself; any choice, a tap outside or Escape closes it */
  var b = $('.menu-b'), p = d.getElementById('drop');
  if (b && p) {
    var isOpen = function () { return html.classList.contains('menu-open'); };
    var place = function () {
      var r = b.getBoundingClientRect();
      p.style.setProperty('--mt', Math.max(8, Math.round(r.bottom + 10)) + 'px');
      p.style.setProperty('--mr', Math.max(10, Math.round(w.innerWidth - r.right)) + 'px');
    };
    var menu = function (open, back) {
      if (open) place();
      html.classList.toggle('menu-open', open);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
      b.setAttribute('aria-label', open ? 'Close the menu' : 'Menu');
      if (!open && back) b.focus();
    };
    b.addEventListener('click', function (e) {
      var open = !isOpen(); menu(open);
      if (open && e.detail === 0) { var f = p.querySelector('.dt'); if (f) setTimeout(function () { try { f.focus({ preventScroll: true }); } catch (x) { f.focus(); } }, 80); }
    });
    p.addEventListener('click', function (e) { if (e.target.closest('a,button')) menu(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) menu(false, true); });
    d.addEventListener('click', function (e) {
      if (!isOpen() || e.target.closest('#drop, .menu-b')) return;
      e.preventDefault(); e.stopPropagation(); menu(false);
    }, true);
    w.addEventListener('resize', function () { if (isOpen()) place(); });
    w.addEventListener('scroll', function () { if (isOpen()) place(); }, { passive: true });
  }

  /* the bottom bar: the tab of the part you are reading glows gold */
  var bar = $('.dock');
  if (bar) {
    var tabs = {}; $$('a[data-k]', bar).forEach(function (a) { tabs[a.getAttribute('data-k')] = a; });
    var parts = [['how', d.getElementById('how')], ['how', d.getElementById('diff')], ['how', d.getElementById('now')], ['start', d.getElementById('start')], ['start', d.getElementById('timing')], ['start', d.getElementById('plan')], ['faq', d.getElementById('faq')]];
    var tick = false;
    var paint = function () {
      tick = false; var mid = w.innerHeight * 0.45, k = 'top';
      parts.forEach(function (x) { if (x[1] && x[1].getBoundingClientRect().top <= mid) k = x[0]; });
      Object.keys(tabs).forEach(function (n) { var on = n === k; tabs[n].classList.toggle('on', on); if (on) tabs[n].setAttribute('aria-current', 'location'); else tabs[n].removeAttribute('aria-current'); });
    };
    w.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(paint); } }, { passive: true });
    w.addEventListener('resize', paint); paint();
  }
  /* the app navigation (MTG, 18 Dec 2026: "easy to navigate in all directions, up, down, left, and right, section by section"):
     the app bar turns to glass once you scroll, slides away while you read down and comes back the moment you scroll up; the section
     strip (phones and tablets) and the side rail (wide screens) light up the part you are in, and the strip slides it into view;
     the left and right arrow keys go to the previous and the next part. Up and Down stay with updown.js. */
  (function () {
    var bar = d.getElementById('appbar'), strip = d.getElementById('secnav'), hero = d.getElementById('top');
    var links = $$('[data-s]'), ids = [], seen = {};
    links.forEach(function (a) { var k = a.getAttribute('data-s'); if (!seen[k] && d.getElementById(k)) { seen[k] = 1; ids.push(k); } });
    if (!ids.length) return;
    var cur = -1, lastY = w.pageYOffset || 0, ticking = false;
    function at() {
      var mid = w.innerHeight * 0.38, k = 0;
      ids.forEach(function (id, i) { var el = d.getElementById(id); if (el && el.getBoundingClientRect().top <= mid) k = i; });
      if (w.innerHeight + (w.pageYOffset || 0) >= d.documentElement.scrollHeight - 4) k = ids.length - 1;
      return k;
    }
    function center(a) {
      if (!strip || !a || strip.offsetParent === null) return;
      var left = a.offsetLeft - (strip.clientWidth - a.offsetWidth) / 2;
      try { strip.scrollTo({ left: Math.max(0, left), behavior: RM ? 'auto' : 'smooth' }); } catch (e) { strip.scrollLeft = left; }
    }
    function paint() {
      ticking = false;
      var y = w.pageYOffset || 0, hb = hero ? hero.getBoundingClientRect().bottom : 0;
      html.classList.toggle('scrolled', y > 8);
      html.classList.toggle('past-hero', hb < 90);
      if (bar && !html.classList.contains('menu-open')) {
        if (hb > 90 || y < lastY - 6) html.classList.remove('bar-up');
        else if (y > lastY + 6) html.classList.add('bar-up');
      }
      lastY = y;
      var k = at();
      if (k !== cur) {
        cur = k;
        links.forEach(function (a) { var on = a.getAttribute('data-s') === ids[k]; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); });
        if (strip) center(strip.querySelector('[data-s="' + ids[k] + '"]'));
      }
    }
    w.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(paint); } }, { passive: true });
    w.addEventListener('resize', function () { cur = -1; paint(); });
    paint();
    function go(k) {
      k = Math.max(0, Math.min(ids.length - 1, k)); var el = d.getElementById(ids[k]); if (!el) return;
      items.forEach(function (x) { x.classList.add('in'); });
      var top = ids[k] === 'top' ? 0 : el.getBoundingClientRect().top + (w.pageYOffset || 0) - (parseInt(getComputedStyle(el).scrollMarginTop, 10) || 0);
      w.scrollTo({ top: Math.max(0, top), behavior: RM ? 'auto' : 'smooth' });
    }
    d.addEventListener('keydown', function (e) {
      if ((e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.defaultPrevented) return;
      var t = e.target, tag = t && t.tagName;
      if (/^(INPUT|TEXTAREA|SELECT|VIDEO|AUDIO)$/.test(tag || '') || (t && t.isContentEditable) || html.classList.contains('menu-open') || html.classList.contains('vid-on')) return;
      if (t && t.closest && t.closest('.pl, .sheet, .secnav')) return;
      if (d.fullscreenElement || d.webkitFullscreenElement) return;
      e.preventDefault(); go(at() + (e.key === 'ArrowRight' ? 1 : -1));
    });
    links.forEach(function (a) { a.addEventListener('click', function () { items.forEach(function (x) { x.classList.add('in'); }); }); });
  })();

  /* a playing video hides the bar (nothing may lie on the picture); pause or the end brings it back */
  var sync = function () {
    var on = $$('video').some(function (v) { return !v.paused && !v.ended; });
    html.classList.toggle('vid-on', on);
  };
  ['play', 'playing', 'pause', 'ended', 'emptied'].forEach(function (t) { d.addEventListener(t, function (e) { if (e.target.tagName === 'VIDEO') sync(); }, true); });

  /* Timing Is Everything: the 7 PM Panama cutoff (00:00 UTC every day: Panama keeps UTC-5 all year) on the visitor's own clock */
  (function () {
    var box = d.getElementById('yourtime'); if (!box || !w.Intl) return;
    try {
      var now = new Date(), cut = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate(), 0, 0)),
          tz = Intl.DateTimeFormat().resolvedOptions().timeZone, day = function (z) { return cut.toLocaleDateString('en-CA', { timeZone: z }); };
      if (tz === 'America/Panama' || /^America\/(Bogota|Lima|Guayaquil|Cancun|Jamaica)$/.test(tz)) return;
      var t = cut.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }), a = day(tz), b = day('America/Panama');
      box.querySelector('[data-cut]').textContent = t + (a > b ? ' (the next day)' : a < b ? ' (the day before)' : '');
      box.hidden = false;
    } catch (e) {}
  })();

  /* parts rise into view; the gap bar fills; the figures count up */
  function count(el) {
    var to = +el.getAttribute('data-to'), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '';
    if (!to || RM) return;
    var t0 = 0, dur = 1400;
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + Math.round(to * e) + suf; if (k < 1) requestAnimationFrame(step); }
    el.textContent = pre + '0' + suf; requestAnimationFrame(step);
  }
  var items = $$('.rv');
  if (!html.classList.contains('js') || !('IntersectionObserver' in w)) { items.forEach(function (x) { x.classList.add('in'); }); }
  else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target; el.classList.add('in'); io.unobserve(el);
        $$('[data-to]', el).forEach(count);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    items.forEach(function (x) { io.observe(x); });
    /* Down and Up (updown.js) measure where the parts are: the next screens' parts are set in place just before */
    d.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('.mtg-ud')) items.forEach(function (x) { x.classList.add('in'); });
    }, true);
  }

  /* the menu's Watch The Video starts the explainer in the hero laptop (the player brings it into view itself) */
  d.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('[data-watch]')) return;
    var go = $('#v-explainer .vplay'); if (go) go.click();
  });

  /* a key moment from search (?t=47#v-explainer): the explainer starts at that second when the visitor presses play */
  var qt = /[?&]t=(\d+)/.exec(location.search), tpl = $('#v-explainer .pl');
  if (qt && tpl) {
    var at = parseInt(qt[1], 10);
    tpl.addEventListener('click', function (e) {
      if (!e.target.closest('.vplay')) return;
      setTimeout(function () {
        var v = $('video', tpl); if (!v) return;
        var f = function () { try { v.currentTime = at; } catch (x) {} };
        if (v.readyState >= 1) f(); else v.addEventListener('loadedmetadata', f, { once: true });
      }, 0);
    }, { once: true });
  }
})();
