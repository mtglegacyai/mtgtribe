/* The full meetings: jump to a moment, keep the visitor's place, one laptop for the whole list. The place is kept in their own browser only. */
(function () {
  var d = document, w = window, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var KEY = 'private-alpha-meetings', S = {}, want = {}, last = 0;
  try { S = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  function keep() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function fig(k) { return $('.mt[data-m="' + k + '"]'); }
  function code(v) { var b = v.closest && v.closest('.pl'), c = b && $('.vplay', b), k = c && c.getAttribute('data-code'); return k && LEN[k] ? k : null; }
  var LEN = {}, rows = $$('.mr'); $$('.mt .vplay').forEach(function (b) { LEN[b.getAttribute('data-code')] = 1; });

  function draw() {
    var n = 0;
    rows.forEach(function (r) {
      var s = S[r.getAttribute('data-go')] || {}; if (s.w) n++;
      r.classList.toggle('done', !!s.w); $('u i', r).style.width = (s.w ? 100 : s.d ? Math.min(100, s.t / s.d * 100) : 0) + '%';
    });
    var p = $('[data-pg]'); if (p) { $('b', p).textContent = n + ' of ' + rows.length + ' watched'; $('i', p).style.width = n / rows.length * 100 + '%'; }
  }
  function show(k) {
    rows.forEach(function (r) { r.setAttribute('aria-pressed', r.getAttribute('data-go') === k); });
    $$('.show').forEach(function (s) { if (!s.hidden && s.id !== k) { var x = $('.pl.on [data-pl-x]', s); if (x) x.click(); } });
    $$('.show').forEach(function (s) { s.hidden = s.id !== k; });
  }
  function start(k, at) {                                  /* play meeting k, from a moment, or from where they stopped */
    var f = fig(k), v = f && $('video', f); if (!f) return;
    if (v && at != null) { v.currentTime = at; var p = v.play(); if (p) p.catch(function () {}); }
    else if (!v) { if (at != null) want[k] = at; $('.vplay', f).click(); }
    var b = f.getBoundingClientRect(), h = 72; if (b.top < h || b.bottom > w.innerHeight - 76) w.scrollBy({ top: b.top - h, behavior: 'smooth' });
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-at]'); if (b) return start(b.getAttribute('data-in'), +b.getAttribute('data-at'));
    if ((b = e.target.closest('[data-go]'))) { show(b.getAttribute('data-go')); start(b.getAttribute('data-go')); }
  });
  d.addEventListener('loadedmetadata', function (e) {
    var v = e.target, k = code(v), s; if (!k || v._pa) return; v._pa = 1; s = S[k] || {};
    var t = want[k] != null ? want[k] : (s.t > 20 && s.t < v.duration - 45 ? s.t - 3 : 0); delete want[k];
    if (t) v.currentTime = t;
  }, true);
  d.addEventListener('timeupdate', function (e) {
    var v = e.target, k = code(v), n = Date.now(); if (!k || !v.duration || n - last < 4000) return; last = n;
    S[k] = { t: Math.round(v.currentTime), d: Math.round(v.duration), w: (S[k] || {}).w || (v.currentTime > v.duration * .93 ? 1 : 0) }; keep(); draw();
  }, true);
  d.addEventListener('ended', function (e) {
    var k = code(e.target); if (!k) return; S[k] = { t: 0, d: Math.round(e.target.duration || 0), w: 1 }; keep(); draw();
    var i = rows.findIndex(function (r) { return r.getAttribute('data-go') === k; }), nx = rows.slice(i + 1).filter(function (r) { return !(S[r.getAttribute('data-go')] || {}).w; })[0];
    if (i >= 0 && nx) setTimeout(function () { show(nx.getAttribute('data-go')); }, 1400);      /* the next one takes the stage, it never starts by itself */
  }, true);
  if (rows.length) {                                       /* open on the one they were watching, or the first they haven't watched */
    var a = rows.map(function (r) { return r.getAttribute('data-go'); }), h = location.hash.slice(1), half = a.filter(function (k) { var s = S[k]; return s && !s.w && s.t > 20; })[0], fresh = a.filter(function (k) { return !(S[k] || {}).w; })[0];
    show(a.indexOf(h) >= 0 ? h : half || fresh || a[0]); draw();
  }
})();
