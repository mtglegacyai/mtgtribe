/* the sign-up page of the Private Alpha guide: name, email and cell number go to MTG's own Google Form (its Sheet is his list), then the main page
   opens. The checks follow the PRENET sign-up (prenet/_build/prenet.js): country of the number, email typos, the hidden box, the Sheet format. */
(function () {
  'use strict';
  var d = document, w = window, C = w.PA, F = C.form, $ = function (i) { return d.getElementById(i); };
  if (!w.matchMedia('(prefers-reduced-motion: reduce)').matches) d.documentElement.classList.add('mov');
  var form = $('sign'), done = $('done'), nm = $('f-name'), em = $('f-email'), ph = $('f-phone'), cc = $('f-cc'), web = $('f-web'), send = $('f-send'), top = $('ask'), t;

  /* moving background: the light file, after everything else, never with Data Saver or a slow line */
  var v = d.querySelector('.sky video'), net = navigator.connection || {};
  if (v && d.documentElement.classList.contains('mov') && !net.saveData && !/2g|3g/.test(net.effectiveType || '')) w.addEventListener('load', function () { setTimeout(function () {
    v.src = v.getAttribute(w.innerWidth > 820 ? 'data-hd' : 'data-sd'); v.addEventListener('playing', function () { v.classList.add('on'); });
    var go = function () { if (d.hidden) v.pause(); else { var p = v.play(); if (p) p.catch(function () {}); } }; go(); d.addEventListener('visibilitychange', go);
  }, 400); });

  /* the country of the number: time zone, then language, then South Africa */
  var by = {}; C.cc.forEach(function (c) { by[c[0]] = c; });
  function flag(i) { try { return String.fromCodePoint.apply(null, i.split('').map(function (c) { return 127397 + c.charCodeAt(0); })); } catch (e) { return i; } }
  function guess() {
    var z = ''; try { z = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (by[C.tz[z]]) return C.tz[z];
    if (/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Indiana|Kentucky|Boise)|^Pacific\/Honolulu/.test(z)) return 'US';
    var l = navigator.languages || [navigator.language || ''], i, m;
    for (i = 0; i < l.length; i++) if ((m = /[-_]([A-Za-z]{2})$/.exec(l[i])) && m[1].toUpperCase() !== 'US' && by[m[1].toUpperCase()]) return m[1].toUpperCase();
    return 'ZA';
  }
  C.cc.forEach(function (c) { var o = d.createElement('option'); o.value = c[0]; o.textContent = flag(c[0]) + '  ' + c[1] + ' (+' + c[2] + ')'; cc.appendChild(o); });
  cc.value = guess();
  function paint() { var c = by[cc.value]; $('cc-show').textContent = flag(c[0]) + ' +' + c[2]; }
  cc.addEventListener('change', function () { paint(); ph.focus(); }); paint();

  /* the number in full international form (+27821234567), or '' when it cannot be right */
  function phone() {
    var raw = ph.value.trim(), c = by[cc.value][2], n;
    if (/^(\+|00)/.test(raw)) { n = raw.replace(/^00/, '').replace(/\D/g, ''); return n.length > 7 && n.length < 16 ? '+' + n : ''; }
    n = raw.replace(/\D/g, '');
    if (n.indexOf(c) === 0 && n.length - c.length >= 9) n = n.slice(c.length);
    if (c !== '39') n = n.replace(/^0+/, '');
    return n.length > 5 && (c + n).length > 7 && (c + n).length < 16 ? '+' + c + n : '';
  }
  /* for the Sheet: country letters first (ZA +27 821234567), so it always stays text there */
  function sheet(p) {
    var n = p.slice(1), best = '', iso = 'Tel';
    C.cc.forEach(function (c) { if (n.indexOf(c[2]) === 0 && c[2].length > best.length) { best = c[2]; iso = c[0]; } });
    if (best && by[cc.value][2] === best) iso = cc.value;
    if (!best) best = n.slice(0, 3);
    return iso + ' +' + best + ' ' + n.slice(best.length);
  }
  var FIX = { 'gmial.com': 'gmail.com', 'gmai.com': 'gmail.com', 'gmail.co': 'gmail.com', 'gmail.con': 'gmail.com', 'gamil.com': 'gmail.com', 'gnail.com': 'gmail.com', 'gmail.cm': 'gmail.com', 'gmaill.com': 'gmail.com', 'gmal.com': 'gmail.com', 'gmail.om': 'gmail.com',
    'yahooo.com': 'yahoo.com', 'yaho.com': 'yahoo.com', 'yahoo.con': 'yahoo.com', 'hotmial.com': 'hotmail.com', 'hotmai.com': 'hotmail.com', 'hotmail.con': 'hotmail.com', 'outlok.com': 'outlook.com', 'outlook.con': 'outlook.com', 'iclod.com': 'icloud.com', 'icloud.con': 'icloud.com' };
  function err(i, m) { var e = $('e-' + i.id.slice(2)), b = i.closest('.f'); e.textContent = m || ''; e.classList.toggle('on', !!m); b.classList.toggle('bad', !!m); if (m) i.setAttribute('aria-invalid', 'true'); else i.removeAttribute('aria-invalid'); }
  function typo() {
    var x = em.value.trim(), a = x.lastIndexOf('@'), f = a > 0 && FIX[x.slice(a + 1).toLowerCase()]; if (!f) return false;
    var b = d.createElement('button'), e = $('e-email'); b.type = 'button'; b.textContent = x.slice(0, a + 1) + f;
    b.addEventListener('click', function () { em.value = b.textContent; err(em); em.focus(); });
    err(em, 'Did you mean '); e.appendChild(b); e.appendChild(d.createTextNode('?')); return true;
  }
  em.addEventListener('blur', typo);
  [nm, em, ph].forEach(function (i) { i.addEventListener('input', function () { if (i.hasAttribute('aria-invalid')) err(i); }); });

  /* where the visitor came from (?utm_source=...), kept while they are here */
  function from() {
    var q = new URLSearchParams(location.search), o = [], r = '';
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'src'].forEach(function (k) { if (q.get(k)) o.push(k + '=' + q.get(k).slice(0, 60)); });
    if (!o.length) { try { r = new URL(d.referrer).hostname; } catch (e) {} o.push(r && r !== location.hostname ? 'from ' + r : 'direct'); }
    return C.page + ' | ' + o.join(' | ');
  }
  var SRC = from();

  function deliver(x, cb) {
    if (!F.action) return setTimeout(function () { cb(true); }, 700);        /* the private preview: nothing is sent, nothing is kept */
    var b = new URLSearchParams(), end = function (ok) { if (cb) { var f = cb; cb = null; f(ok); } };
    Object.keys(F.f).forEach(function (k) { b.append(F.f[k], x[k]); });
    /* a second try if the first fails, then say so: never a thank you for details that did not go out */
    (function go(left) {
      fetch(F.action, { method: 'POST', mode: 'no-cors', body: b, keepalive: true }).then(function () { end(true); }, function () { if (left) setTimeout(function () { if (cb) go(left - 1); }, 1500); else end(false); });
    })(1);
    setTimeout(function () { end(false); }, 20000);
  }
  function busy(on) { send.disabled = on; send.firstChild.nodeValue = on ? 'One Moment...' : C.btn; }

  form.addEventListener('submit', function (e) {
    e.preventDefault(); if (send.disabled) return;
    var n = nm.value.replace(/\s+/g, ' ').trim(), a = em.value.trim(), p = phone(), first = null, s = new Date();
    function bad(i, m) { err(i, m); first = first || i; }
    err($('f-send-e'));
    if (n.length < 2) bad(nm, 'Please type your name.'); else err(nm);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(a)) bad(em, 'Please check your email address, for example name@gmail.com.'); else if (!typo()) err(em);
    if (!p) bad(ph, 'Please check your number, for example 82\u00a0123\u00a04567.'); else err(ph);
    if (first) { first.focus(); return; }
    if (web.value) return thanks(n);                                         /* a robot filled the hidden box: thank it, send nothing */
    busy(true);
    deliver({ name: n, email: a.toLowerCase(), phone: sheet(p), source: SRC, consent: C.yes + ' (' + s.toISOString().slice(0, 16).replace('T', ' ') + ' UTC)' }, function (ok) {
      busy(false);
      if (ok) thanks(n); else err($('f-send-e'), 'That didn\'t go through. Please check your internet and tap the button again.');
    });
  });

  function thanks(n) {
    top.hidden = true; done.hidden = false; $('d-title').textContent = 'Thank You, ' + n + '!'; w.scrollTo(0, 0); done.focus({ preventScroll: true });
    form.reset(); cc.value = guess(); paint();
    if (C.preview) return;
    var s = C.wait; (function step() { $('d-sec').textContent = s; if (!s) return w.location.assign(C.next); s--; t = setTimeout(step, 1000); })();
  }
  var tgb = done.querySelector('.tg'); if (tgb) tgb.addEventListener('click', function () { clearTimeout(t); var c = done.querySelector('.cn'); if (c) c.hidden = true; });   /* they open the channel: this page waits for them */
  w.addEventListener('pageshow', function (e) { if (e.persisted) { clearTimeout(t); done.hidden = true; top.hidden = false; var c = done.querySelector('.cn'); if (c) c.hidden = false; } });   /* the phone's Back button brings the form back */
})();
