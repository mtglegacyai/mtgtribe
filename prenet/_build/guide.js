/* mtgtribe.com/prenet/what-is-prenet: key moments. A moment starts its video right there, at that second, and a link such as
   ?t=63#v-intro (the address Google gives each key moment) opens the page at that video, which then starts at that second
   when the visitor presses play. The same way as the /mint replay. */
(function () {
  'use strict';
  var d = document, w = window;
  var RM = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, r) { return (r || d).querySelector(s); }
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
    pl.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' });
  });
  var qt = /[?&]t=(\d+)/.exec(location.search), fig = location.hash && $(location.hash + '.vid');
  if (qt && fig) {
    var pl = $('.pl', fig), qat = parseInt(qt[1], 10);
    pl.addEventListener('click', function (e) { if (e.target.closest('.vplay')) setTimeout(function () { seek(pl, qat, false); }, 0); }, { once: true });
    w.addEventListener('load', function () { pl.scrollIntoView({ behavior: 'auto', block: 'center' }); });
  }
})();
