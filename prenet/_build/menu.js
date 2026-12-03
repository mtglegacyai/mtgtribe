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
