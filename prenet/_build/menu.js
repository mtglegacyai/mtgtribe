/* The PRENET menu (MTG, 3 Dec 2026, like /mint, on every screen size): the menu button opens the glass panel right under itself.
   Any choice, a tap outside (which only closes the menu) or Escape closes it. Keyboard users land on the first tile and go back
   to the button after Escape. */
(function () {
  'use strict';
  var d = document, w = window, html = d.documentElement, b = d.querySelector('.menu-b'), p = d.getElementById('drop');
  if (!b || !p) return;
  function isOpen() { return html.classList.contains('menu-open'); }
  function place() {
    var r = b.getBoundingClientRect();
    p.style.setProperty('--mt', Math.max(8, Math.round(r.bottom + 10)) + 'px');
    p.style.setProperty('--mr', Math.max(10, Math.round(w.innerWidth - r.right)) + 'px');
  }
  function menu(open, back) {
    if (open) place();
    html.classList.toggle('menu-open', open);
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
    b.setAttribute('aria-label', open ? 'Close the menu' : 'Menu');
    if (!open && back) b.focus();
  }
  b.addEventListener('click', function (e) {
    var open = !isOpen(); menu(open);
    if (open && e.detail === 0) {                       /* opened with the keyboard: start on the part you are reading */
      var f = p.querySelector('.dt.on') || p.querySelector('.dt');
      if (f) setTimeout(function () { try { f.focus({ preventScroll: true }); } catch (x) { f.focus(); } }, 80);
    }
  });
  p.addEventListener('click', function (e) { if (e.target.closest('a,button')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) menu(false, true); });
  d.addEventListener('click', function (e) {
    if (!isOpen() || e.target.closest('#drop, .menu-b')) return;
    e.preventDefault(); e.stopPropagation(); menu(false);
  }, true);
  w.addEventListener('resize', function () { if (isOpen()) place(); });
  w.addEventListener('scroll', function () { if (isOpen()) place(); }, { passive: true });
})();
/* The bottom bar's tabs (MTG, 6 Dec 2026): on the guide, the tab of the part you are reading glows gold (Guide, then Roadmap at the
   4 Sleeping Giants, FAQ at the questions); the capture page keeps Home. */
(function () {
  'use strict';
  var d = document, bar = d.querySelector('.dock'); if (!bar || !d.querySelector('#next')) return;
  var tabs = {}; Array.prototype.forEach.call(bar.querySelectorAll('a[data-k]'), function (a) { tabs[a.getAttribute('data-k')] = a; });
  function set(k) {
    Object.keys(tabs).forEach(function (n) { var on = n === k; tabs[n].classList.toggle('on', on); if (on) tabs[n].setAttribute('aria-current', 'location'); else tabs[n].removeAttribute('aria-current'); });
  }
  var parts = [['next', d.getElementById('next')], ['guide', d.getElementById('presentation')], ['faq', d.getElementById('faq')], ['guide', d.getElementById('start')]];
  var tick = false;
  function paint() {
    tick = false; var mid = window.innerHeight * 0.4, k = 'guide';
    parts.forEach(function (p) { if (p[1] && p[1].getBoundingClientRect().top <= mid) k = p[0]; });
    set(k);
  }
  window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(paint); } }, { passive: true });
  window.addEventListener('resize', paint); paint();
})();
/* A playing video hides the bar (html.vid-on); pause or the end brings it back. */
(function () {
  'use strict';
  var d = document, html = d.documentElement; if (!d.querySelector('.dock')) return;
  function sync() {
    var on = Array.prototype.some.call(d.querySelectorAll('video'), function (v) { return !v.paused && !v.ended && !(v.loop && v.muted && !v.controls); });
    html.classList.toggle('vid-on', on);
  }
  ['play', 'playing', 'pause', 'ended', 'emptied'].forEach(function (t) { d.addEventListener(t, function (e) { if (e.target.tagName === 'VIDEO') sync(); }, true); });
})();
