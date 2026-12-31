/* Private Alpha invite page: moving background, left and right decks, one answer open at a time, Up and Down. */
(function () {
  var d = document, w = window, h = d.documentElement, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var still = w.matchMedia('(prefers-reduced-motion: reduce)').matches, net = navigator.connection || {};
  if (!still) h.classList.add('mov');

  /* background: the light file on phones, no file at all with Data Saver, a slow line or reduced motion */
  var v = d.querySelector('.sky video');
  if (v && !still && !net.saveData && !/2g|3g/.test(net.effectiveType || '')) {
    var start = function () {
      v.src = v.getAttribute(w.innerWidth > 820 ? 'data-hd' : 'data-sd');
      v.addEventListener('playing', function () { v.classList.add('on'); });
      var go = function () { if (!d.hidden) { var p = v.play(); if (p) p.catch(function () {}); } else v.pause(); };
      go(); d.addEventListener('visibilitychange', go);
    };
    if (d.readyState === 'complete') setTimeout(start, 200); else w.addEventListener('load', function () { setTimeout(start, 200); });
  }

  /* drawings move only while they are on screen */
  var seen = 'IntersectionObserver' in w ? new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('run', e.isIntersecting); }); }, { threshold: .25 }) : null;
  $$('.sl,.end').forEach(function (e) { seen ? seen.observe(e) : e.classList.add('run'); });

  /* decks: arrows, dots, a finger, the left and right keys. One slide at a time: at(n) is where slide n starts,
     last is the furthest one the row can stop at */
  var decks = $$('.deck').map(function (k) {
    var r = k.querySelector('.rail'), s = $$('.sl', r), dots = $$('.dots button', k), a = $$('.ar', k), i = 0, last = 0, t, goal = -1;
    function end() { return Math.max(0, r.scrollWidth - r.clientWidth); }
    function at(n) { return Math.min(s[n].offsetLeft - s[0].offsetLeft, end()); }
    function mark() { dots.forEach(function (b, n) { b.setAttribute('aria-current', n === i); }); a[0].disabled = i === 0; a[1].disabled = i === last; }
    function fit() {
      last = 0; while (last < s.length - 1 && at(last) < end() - 2) last++;
      dots.forEach(function (b, n) { b.hidden = n > last; }); k.querySelector('.ctl').hidden = !last; if (i > last) i = last; mark();
    }
    function to(n) { goal = i = Math.max(0, Math.min(last, n)); r.scrollTo({ left: at(i), behavior: still ? 'auto' : 'smooth' }); mark(); }
    /* on the way to a slide, quick taps keep counting from that slide; a finger or a wheel takes over */
    ['pointerdown', 'touchstart', 'wheel'].forEach(function (e) { r.addEventListener(e, function () { goal = -1; }, { passive: true }); });
    r.addEventListener('scroll', function () {
      clearTimeout(t); t = setTimeout(function () { if (goal >= 0) { var g = goal; goal = -1; if (Math.abs(at(g) - r.scrollLeft) > 2) r.scrollTo({ left: at(g), behavior: 'auto' }); i = g; mark(); return; } var x = r.scrollLeft, n, b = 0; for (n = 1; n <= last; n++) if (Math.abs(at(n) - x) < Math.abs(at(b) - x)) b = n; i = b; mark(); }, 120);
    }, { passive: true });
    a[0].onclick = function () { to(i - 1); }; a[1].onclick = function () { to(i + 1); };
    dots.forEach(function (b, n) { b.onclick = function () { to(n); }; });
    w.addEventListener('resize', function () { fit(); r.scrollLeft = at(i); });
    fit(); return { el: k, step: function (n) { to(i + n); }, jump: function (b) { var n = s.findIndex(function (x) { return x.contains(b); }); if (n >= 0) { goal = -1; i = Math.min(n, last); r.scrollLeft = at(i); mark(); } } };
  });
  d.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey || (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') || /VIDEO|INPUT/.test((e.target || {}).tagName)) return;
    var best = null, m = w.innerHeight / 2, far = 1e9;
    decks.forEach(function (k) { var b = k.el.getBoundingClientRect(), g = Math.abs((b.top + b.bottom) / 2 - m); if (b.bottom > 80 && b.top < w.innerHeight - 80 && g < far) { far = g; best = k; } });
    if (best) { e.preventDefault(); best.step(e.key === 'ArrowLeft' ? -1 : 1); }
  });

  /* one answer open at a time */
  var q = $$('.fq details');
  q.forEach(function (x) { x.addEventListener('toggle', function () { if (x.open) q.forEach(function (y) { if (y !== x) y.open = false; }); }); });

  /* a link from an email names its video (?clip=hear-risk): bring it into view, and start it if this browser lets a video start by itself.
     Only a video of this page counts; anything else is ignored. If the browser says no, it waits right there, with its play button. */
  (function () {
    var k = '', V = w.MTGV || {}; try { k = new URLSearchParams(location.search).get('clip') || ''; } catch (e) {}
    if (!d.getElementById('hear') || !Object.prototype.hasOwnProperty.call(V, k)) return;
    var b = $$('.cb,.vplay').filter(function (x) { return (x.getAttribute('data-play') || x.getAttribute('data-code')) === k; })[0]; if (!b) return;
    var box = b.closest('.cd,.vid'), hands = false, begun = false;
    ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach(function (e) { w.addEventListener(e, function () { hands = true; }, { passive: true, capture: true, once: true }); });
    function place() { if (hands || begun) return; decks.forEach(function (x) { if (x.el.contains(b)) x.jump(b); }); var r = box.getBoundingClientRect(), t = d.querySelector('.top').offsetHeight, f = w.innerHeight - d.querySelector('.bb').offsetHeight;
      w.scrollBy({ top: r.top - Math.max(t + 10, (t + f - r.height) / 2), behavior: 'instant' }); }   /* in the middle of the room between the two bars */
    function start() {
      place(); box.classList.add('here');
      /* ask the browser with a tenth of a second of silence, so no player opens only to stand still */
      var n = 800, u = new Uint8Array(44 + n), a = new DataView(u.buffer), str = function (o, t) { for (var j = 0; j < t.length; j++) u[o + j] = t.charCodeAt(j); };
      str(0, 'RIFF'); a.setUint32(4, 36 + n, true); str(8, 'WAVEfmt '); a.setUint32(16, 16, true); a.setUint16(20, 1, true); a.setUint16(22, 1, true);
      a.setUint32(24, 8000, true); a.setUint32(28, 8000, true); a.setUint16(32, 1, true); a.setUint16(34, 8, true); str(36, 'data'); a.setUint32(40, n, true); u.fill(128, 44);
      var url = URL.createObjectURL(new Blob([u], { type: 'audio/wav' })), p = new Audio(url).play();
      if (p) p.then(function () { if (!hands && !d.hidden) { place(); begun = true; b.click(); } }, function () {}).then(function () { URL.revokeObjectURL(url); });
    }
    var gone = false, run = function () { if (!gone) { gone = true; start(); } };
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(run); setTimeout(run, 1200);
    w.addEventListener('load', function () { place(); setTimeout(place, 300); });
  })();

  /* where am I: the bottom bar, and Up and Down (they step aside for buttons and videos) */
  var secs = $$('main>section[id]'), links = $$('.bb a[data-s]'), ud = d.querySelector('.ud'), avoid = $$('.btn,.ar,.vid,.mini,.dots,.cb'), tick;
  function top(e) { return e.getBoundingClientRect().top; }
  function look() {
    tick = 0; var cur = '';
    secs.forEach(function (s) { if (top(s) < w.innerHeight * .45) cur = s.id; });
    links.forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-s').split(' ').indexOf(cur) >= 0); });
    var u = ud.getBoundingClientRect();
    ud.classList.toggle('off', w.scrollY < 120 || h.classList.contains('pl-playing') || avoid.some(function (e) { var b = e.getBoundingClientRect(); return b.width && b.right > u.left - 4 && b.left < u.right + 4 && b.bottom > u.top - 4 && b.top < u.bottom + 4; }));
  }
  function ask() { if (!tick) tick = requestAnimationFrame(look); }
  w.addEventListener('scroll', ask, { passive: true }); w.addEventListener('resize', ask); look(); setTimeout(look, 600);
  var bs = $$('button', ud), edge = 72;
  bs[0].onclick = function () { var p = null; secs.forEach(function (s) { if (top(s) < edge - 6) p = s; }); if (p) p.scrollIntoView(); else w.scrollTo(0, 0); };
  bs[1].onclick = function () { var n = secs.filter(function (s) { return top(s) > edge + 6; })[0] || d.querySelector('footer'); n.scrollIntoView(); };
})();
