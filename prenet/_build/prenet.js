/* mtgtribe.com/prenet page script: reveal, Up and Down, the phone claim bar, the claim form (sent to MTG's Google Form),
   the confirmation, and the redirect to MTG's PRENET link so the visitor registers with MTG as sponsor (MTG, 2 Dec 2026). */
(function () {
  'use strict';
  var d = document, w = window, html = d.documentElement;
  var RM = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  var CFG = w.PN || {}, FORM = CFG.form || {}, REF = CFG.ref || 'https://prenet.world/ref/mtg';
  var store = {
    get: function (k) { try { return w.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { w.localStorage.setItem(k, v); } catch (e) {} },
    del: function (k) { try { w.localStorage.removeItem(k); } catch (e) {} }
  };

  /* reveal on scroll */
  if ('IntersectionObserver' in w && !RM) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    $$('.rv').forEach(function (el) { io.observe(el); });
  }

  /* Up and Down, and the claim bar on phones */
  var secs = $$('main section[id]'), up = $('[data-up]'), dn = $('[data-down]');
  var qbar = $('.qbar'), heroCta = $('.hero-cta'), claim = $('#claim'), claimSeen = false;
  function hdr() { var t = $('.top'); return t ? t.getBoundingClientRect().height : 64; }
  function go(y) { w.scrollTo({ top: Math.max(0, y), behavior: RM ? 'auto' : 'smooth' }); }
  if (up) up.addEventListener('click', function () { go(0); });
  if (dn) dn.addEventListener('click', function () {
    var now = w.scrollY + hdr() + 12, list = secs.map(function (s) { return s.getBoundingClientRect().top + w.scrollY; });
    list.push($('.foot').getBoundingClientRect().top + w.scrollY);
    for (var i = 0; i < list.length; i++) if (list[i] > now) return go(list[i] - hdr() - 6);
    go(html.scrollHeight);
  });
  if ('IntersectionObserver' in w && claim) new IntersectionObserver(function (es) { claimSeen = es[0].isIntersecting; tick(); }, { threshold: 0.12 }).observe(claim);
  function tick() {
    var y = w.scrollY || 0, max = html.scrollHeight - w.innerHeight, long = html.scrollHeight > w.innerHeight * 2.2;
    if (up) up.classList.toggle('on', long && y > w.innerHeight * 0.6);
    if (dn) dn.classList.toggle('on', long && y < max - 40);
    if (qbar && heroCta) {
      var show = heroCta.getBoundingClientRect().bottom < 0 && !claimSeen;
      qbar.classList.toggle('on', show);
      var b = $('a', qbar); if (b) { if (show) b.removeAttribute('tabindex'); else b.setAttribute('tabindex', '-1'); }
      qbar.setAttribute('aria-hidden', show ? 'false' : 'true');
      html.classList.toggle('qbar-on', show);
    }
    html.classList.toggle('claim-on', claimSeen);
  }
  var tk = false;
  function onScroll() { if (tk) return; tk = true; requestAnimationFrame(function () { tk = false; tick(); }); }
  w.addEventListener('scroll', onScroll, { passive: true });
  w.addEventListener('resize', onScroll);
  tick();

  /* every Claim button goes to the form; on computers the first box is ready for typing */
  var card = $('#claim-card');
  $$('a[href="#claim"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (!card) return;
      e.preventDefault();
      go(card.getBoundingClientRect().top + w.scrollY - hdr() - 14);
      var first = $('#f-name');
      if (first && !$('#claim-form').hidden && w.matchMedia && w.matchMedia('(pointer: fine)').matches) {
        setTimeout(function () { try { first.focus({ preventScroll: true }); } catch (x) {} }, RM ? 0 : 700);
      }
    });
  });

  /* ------------------------------------------------------------ the form */
  var form = $('#claim-form'); if (!form) return;
  var done = $('#done'), fName = $('#f-name'), fEmail = $('#f-email'), fPhone = $('#f-phone'), sel = $('#f-cc'), show = $('#cc-show');
  var fGroup = $('#f-group'), fOk = $('#f-ok'), fWeb = $('#f-web'), send = $('#f-send'), ferr = $('#f-err');
  var CC = w.PNCC || [], byIso = {};
  function flag(iso) { try { return String.fromCodePoint.apply(null, iso.toUpperCase().split('').map(function (c) { return 127397 + c.charCodeAt(0); })); } catch (e) { return iso; } }

  /* the country of the WhatsApp number: the visitor's time zone says it best, then the browser's language, then South Africa */
  var TZ = { 'Africa/Johannesburg': 'ZA', 'Africa/Lagos': 'NG', 'Africa/Nairobi': 'KE', 'Africa/Accra': 'GH', 'Africa/Harare': 'ZW', 'Africa/Gaborone': 'BW',
    'Africa/Windhoek': 'NA', 'Africa/Maseru': 'LS', 'Africa/Mbabane': 'SZ', 'Africa/Lusaka': 'ZM', 'Africa/Blantyre': 'MW', 'Africa/Maputo': 'MZ',
    'Africa/Kampala': 'UG', 'Africa/Dar_es_Salaam': 'TZ', 'Africa/Kigali': 'RW', 'Africa/Addis_Ababa': 'ET', 'Africa/Cairo': 'EG', 'Africa/Casablanca': 'MA',
    'Africa/Douala': 'CM', 'Africa/Abidjan': 'CI', 'Africa/Dakar': 'SN', 'Africa/Kinshasa': 'CD', 'Africa/Lubumbashi': 'CD', 'Africa/Luanda': 'AO',
    'Africa/Freetown': 'SL', 'Africa/Monrovia': 'LR', 'Africa/Bamako': 'ML', 'Africa/Tunis': 'TN', 'Africa/Algiers': 'DZ', 'Indian/Mauritius': 'MU',
    'Europe/London': 'GB', 'Europe/Dublin': 'IE', 'Europe/Berlin': 'DE', 'Europe/Paris': 'FR', 'Europe/Madrid': 'ES', 'Europe/Rome': 'IT', 'Europe/Amsterdam': 'NL',
    'Europe/Brussels': 'BE', 'Europe/Lisbon': 'PT', 'Europe/Zurich': 'CH', 'Europe/Vienna': 'AT', 'Europe/Warsaw': 'PL', 'Europe/Stockholm': 'SE',
    'Asia/Kolkata': 'IN', 'Asia/Calcutta': 'IN', 'Asia/Manila': 'PH', 'Asia/Dubai': 'AE', 'Asia/Karachi': 'PK', 'Asia/Jakarta': 'ID', 'Asia/Kuala_Lumpur': 'MY',
    'Asia/Singapore': 'SG', 'Asia/Riyadh': 'SA', 'Asia/Qatar': 'QA', 'Asia/Dhaka': 'BD', 'Asia/Bangkok': 'TH', 'Asia/Ho_Chi_Minh': 'VN', 'Asia/Tokyo': 'JP',
    'Australia/Sydney': 'AU', 'Australia/Melbourne': 'AU', 'Australia/Brisbane': 'AU', 'Australia/Perth': 'AU', 'Australia/Adelaide': 'AU', 'Pacific/Auckland': 'NZ',
    'America/Toronto': 'CA', 'America/Vancouver': 'CA', 'America/Edmonton': 'CA', 'America/Sao_Paulo': 'BR', 'America/Mexico_City': 'MX', 'America/Bogota': 'CO',
    'America/Jamaica': 'JM', 'America/Port_of_Spain': 'TT', 'America/Lima': 'PE', 'America/Santiago': 'CL', 'America/Argentina/Buenos_Aires': 'AR' };
  CC.forEach(function (c) { byIso[c[0]] = c; });
  function guess() {
    var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (TZ[tz] && byIso[TZ[tz]]) return TZ[tz];
    if (/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Indiana|Kentucky|Boise)/.test(tz) || /^Pacific\/Honolulu/.test(tz)) return 'US';
    var ls = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''];
    for (var i = 0; i < ls.length; i++) { var m = /[-_]([A-Za-z]{2})$/.exec(ls[i] || ''); if (m) { var r = m[1].toUpperCase(); if (r !== 'US' && byIso[r]) return r; } }
    return 'ZA';
  }
  if (sel) {
    var frag = d.createDocumentFragment();
    CC.forEach(function (c) { var o = d.createElement('option'); o.value = c[0]; o.textContent = flag(c[0]) + '  ' + c[1] + ' (+' + c[2] + ')'; frag.appendChild(o); });
    sel.appendChild(frag);
    sel.value = guess();
    var paint = function () { var c = byIso[sel.value]; if (c && show) show.textContent = flag(c[0]) + ' +' + c[2]; if (fPhone.value) preview(); };
    sel.addEventListener('change', paint); paint();
  }
  function code() { var c = byIso[sel ? sel.value : 'ZA']; return c ? c[2] : '27'; }

  /* the WhatsApp number in full international form (+27821234567), or '' when it cannot be right */
  function phone() {
    var raw = (fPhone.value || '').trim();
    if (/^(\+|00)/.test(raw)) { var n = raw.replace(/^00/, '').replace(/\D/g, ''); return n.length >= 8 && n.length <= 15 ? '+' + n : ''; }
    var digits = raw.replace(/\D/g, ''), cc = code();
    if (digits.indexOf(cc) === 0 && digits.length - cc.length >= 9) digits = digits.slice(cc.length);   /* typed the country code without the + */
    if (cc !== '39') digits = digits.replace(/^0+/, '');                                             /* the 0 in front (082...) */
    var full = cc + digits;
    return digits.length >= 6 && full.length >= 8 && full.length <= 15 ? '+' + full : '';
  }
  var hint = $('#h-phone'), hintText = hint ? hint.innerHTML : '';
  function preview() {
    var p = phone();
    if (hint) hint.innerHTML = p ? 'MTG will message you on <b>' + p + '</b>' : hintText;
  }
  fPhone.addEventListener('input', preview);

  /* common email typos, fixed with one tap */
  var FIX = { 'gmial.com': 'gmail.com', 'gmai.com': 'gmail.com', 'gmail.co': 'gmail.com', 'gmail.con': 'gmail.com', 'gamil.com': 'gmail.com', 'gnail.com': 'gmail.com',
    'gmail.cm': 'gmail.com', 'gmaill.com': 'gmail.com', 'gmal.com': 'gmail.com', 'gmail.om': 'gmail.com', 'yahooo.com': 'yahoo.com', 'yaho.com': 'yahoo.com',
    'yahoo.con': 'yahoo.com', 'hotmial.com': 'hotmail.com', 'hotmai.com': 'hotmail.com', 'hotmail.con': 'hotmail.com', 'hotnail.com': 'hotmail.com',
    'outlok.com': 'outlook.com', 'outlook.con': 'outlook.com', 'iclod.com': 'icloud.com', 'icloud.con': 'icloud.com' };
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function setErr(input, id, msg, html_) {
    var e = $('#' + id); if (!e) return;
    if (msg) { if (html_) e.innerHTML = msg; else e.textContent = msg; e.classList.add('on'); input.setAttribute('aria-invalid', 'true'); }
    else { e.textContent = ''; e.classList.remove('on'); input.removeAttribute('aria-invalid'); }
  }
  function emailTypo() {
    var v = (fEmail.value || '').trim(), at = v.lastIndexOf('@');
    if (at < 1) return false;
    var dom = v.slice(at + 1).toLowerCase();
    if (!FIX[dom]) return false;
    var better = v.slice(0, at + 1) + FIX[dom];
    setErr(fEmail, 'e-email', 'Did you mean <button type="button" data-fix="' + better.replace(/"/g, '') + '">' + better.replace(/</g, '') + '</button>?', true);
    return true;
  }
  fEmail.addEventListener('blur', emailTypo);
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-fix]'); if (!b) return;
    fEmail.value = b.getAttribute('data-fix'); setErr(fEmail, 'e-email', ''); fEmail.focus();
  });
  [fName, fEmail, fPhone].forEach(function (i) { i.addEventListener('input', function () { if (i.getAttribute('aria-invalid')) setErr(i, 'e-' + i.id.slice(2), ''); }); });
  fOk.addEventListener('change', function () { if (fOk.checked) setErr(fOk, 'e-ok', ''); });

  /* where the visitor came from (a ClickBaitPays ad, WhatsApp, a post), kept for the whole visit */
  function source() {
    var q = {}; try { new URLSearchParams(location.search).forEach(function (v, k) { q[k] = v; }); } catch (e) {}
    var parts = [];
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'src', 'ref'].forEach(function (k) { if (q[k]) parts.push(k + '=' + String(q[k]).slice(0, 60)); });
    var s = parts.join(' | ');
    try { if (s) sessionStorage.setItem('pn_src', s); else s = sessionStorage.getItem('pn_src') || ''; } catch (e) {}
    if (!s) { var r = ''; try { r = d.referrer ? new URL(d.referrer).hostname : ''; } catch (e) {} s = r && r !== location.hostname ? 'from ' + r : 'direct'; }
    return (CFG.page || location.hostname + location.pathname) + ' | ' + s;
  }
  var SRC = source();

  /* sending: a no-cors POST to the Google Form, kept alive if the page moves on; if that fails, a beacon; if both fail, say so */
  function deliver(v, cb) {
    var a = FORM.action, f = FORM.f || {};
    if (!a) return setTimeout(function () { cb(true); }, 650);                   /* the private preview: nothing is sent */
    var body = new URLSearchParams();
    Object.keys(f).forEach(function (k) { if (f[k] && v[k] != null) body.append(f[k], v[k]); });
    var fin = false;
    function end(ok) { if (fin) return; fin = true; cb(ok); }
    function beacon() { try { return !!(navigator.sendBeacon && navigator.sendBeacon(a, body)); } catch (e) { return false; } }
    try {
      fetch(a, { method: 'POST', mode: 'no-cors', body: body, keepalive: true }).then(function () { end(true); }, function () { end(navigator.onLine === false ? false : beacon()); });
    } catch (e) { end(beacon()); }
    setTimeout(function () { end(true); }, 9000);                                  /* still on its way: keepalive finishes it */
  }

  function busy(on) {
    send.disabled = on;
    var bl = $('.bl', send), go_ = $('.go', send);
    if (on) { if (bl) bl.textContent = 'Saving Your Place...'; if (go_) { go_.style.display = 'none'; } var s = d.createElement('span'); s.className = 'spin'; s.setAttribute('aria-hidden', 'true'); send.appendChild(s); }
    else { if (bl) bl.textContent = 'Claim My Free Place'; if (go_) go_.style.display = ''; var sp = $('.spin', send); if (sp) sp.remove(); }
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (send.disabled) return;
    ferr.classList.remove('on'); ferr.textContent = '';
    var first = null, n = (fName.value || '').replace(/\s+/g, ' ').trim(), em = (fEmail.value || '').trim(), ph = phone();
    if (n.length < 2) { setErr(fName, 'e-name', 'Please type your first name.'); first = first || fName; } else setErr(fName, 'e-name', '');
    if (!EMAIL.test(em)) { setErr(fEmail, 'e-email', 'Please check your email address, for example name@gmail.com.'); first = first || fEmail; }
    else if (!emailTypo()) setErr(fEmail, 'e-email', '');
    if (!ph) { setErr(fPhone, 'e-phone', 'Please type your WhatsApp number, for example 82 123 4567.'); first = first || fPhone; } else setErr(fPhone, 'e-phone', '');
    if (!fOk.checked) { setErr(fOk, 'e-ok', 'Please tick this box, so MTG may send you the links.'); first = first || fOk; } else setErr(fOk, 'e-ok', '');
    if (first) { try { first.focus(); } catch (x) {} return; }
    if (fWeb && fWeb.value) return success(n);                                   /* a robot filled the hidden box: thank it, send nothing */
    busy(true);
    var stamp = new Date();
    deliver({
      name: n, email: em.toLowerCase(), phone: ph, group: fGroup.checked ? 'Yes' : 'No', source: SRC,
      consent: 'Yes: email and WhatsApp about PRENET (' + stamp.toISOString().slice(0, 16).replace('T', ' ') + ' UTC)'
    }, function (ok) {
      if (ok) { store.set('pn_lead', JSON.stringify({ n: n, t: +stamp })); success(n); }
      else { busy(false); ferr.textContent = 'We could not save your details. Please check your internet connection and tap the button again.'; ferr.classList.add('on'); }
    });
  });

  /* ------------------------------------------------------------ the confirmation, then MTG's PRENET link */
  var timer = null;
  function el(id) { return d.getElementById(id); }
  function success(n, back) {
    form.hidden = true; done.hidden = false; done.classList.toggle('back', !!back);
    el('d-title').textContent = back ? 'Welcome Back, ' + n + '!' : "You're In, " + n + '!';
    el('d-text').textContent = back ? 'Your details are already saved with MTG. Your next step: create your free PRENET account, with MTG as your sponsor.'
                                    : 'Your details are saved. Next: create your free PRENET account, with MTG as your sponsor.';
    el('d-again').hidden = !back;
    el('d-count').hidden = !!back; el('d-stay').hidden = !!back;
    tick();
    try { done.focus({ preventScroll: true }); } catch (x) {}
    if (!back) {
      var r = card.getBoundingClientRect();
      if (r.top < hdr() || r.top > w.innerHeight * 0.5) go(r.top + w.scrollY - hdr() - 14);
      countdown(5);
    }
  }
  function countdown(s) {
    var left = s, sec = el('d-sec'), pr = el('d-pr');
    function step() {
      sec.textContent = left;
      if (pr) pr.style.strokeDashoffset = String(100 - (left / s) * 100);
      if (left <= 0) return leave();
      left--; timer = setTimeout(step, 1000);
    }
    step();
  }
  function leave() {
    timer = null;
    if (CFG.preview) { el('d-prev').hidden = false; el('d-count').hidden = true; el('d-stay').hidden = true; return; }
    w.location.assign(REF);
  }
  el('d-stay').addEventListener('click', function () {
    if (timer) clearTimeout(timer); timer = null;
    el('d-count').hidden = true; el('d-stay').hidden = true;
    el('d-text').textContent = 'No rush. Your details are saved: when you are ready, tap the button to create your free PRENET account with MTG as your sponsor.';
  });
  el('d-again').addEventListener('click', function () {
    store.del('pn_lead'); done.hidden = true; form.hidden = false; busy(false);
    try { fName.focus(); } catch (x) {}
  });

  /* someone who already left their details sees a welcome back, not the form again */
  var saved = null; try { saved = JSON.parse(store.get('pn_lead') || 'null'); } catch (e) {}
  if (saved && saved.n && !/[?&]new\b/.test(location.search)) success(saved.n, true);
})();
