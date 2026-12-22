/* mtgtribe.com/prenet page script (MTG, 2 Dec 2026): the button opens the small form card; the card sends first name, email and
   WhatsApp number to MTG's Google Form, says "You're In" and opens MTG's PRENET link, so the visitor registers with MTG as sponsor. */
(function () {
  'use strict';
  var d = document, w = window, html = d.documentElement;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function el(id) { return d.getElementById(id); }
  var CFG = w.PN || {}, FORM = CFG.form || {}, REF = CFG.ref || 'https://prenet.world/ref/mtg';
  var store = {
    get: function (k) { try { return w.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { w.localStorage.setItem(k, v); } catch (e) {} },
    del: function (k) { try { w.localStorage.removeItem(k); } catch (e) {} }
  };
  /* the teaser keeps its place while it plays in full screen: the browser lifts a full-screen video out of the page, and on this
     short centred page that would shift everything and leave the video off screen when it comes back */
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

  var mod = el('claim'), card = $('.mod-card', mod), form = el('claim-form'), done = el('done');
  if (!mod || !form) return;
  var fName = el('f-name'), fEmail = el('f-email'), fPhone = el('f-phone'), sel = el('f-cc'), show = el('cc-show'), fWeb = el('f-web');
  var send = el('f-send'), ferr = el('f-err');

  /* ------------------------------------------------------------ the card: opens from any Claim button, closes with X, Escape, a tap outside or Back */
  var lastFocus = null, pushed = false, timer = null;
  function focusables() { return $$('a[href], button:not([disabled]), input:not([tabindex="-1"]), select', card).filter(function (x) { return !x.closest('[hidden]') && x.offsetParent !== null; }); }
  function open() {
    if (!mod.hidden) return;
    lastFocus = d.activeElement;
    mod.hidden = false; html.classList.add('mod-open');
    try { history.pushState({ pnClaim: 1 }, '', '#claim'); pushed = true; } catch (e) {}
    var saved = lead();
    if (saved && form.hidden === false && !/[?&]new\b/.test(location.search)) welcomeBack(saved.n);
    var first = form.hidden ? el('d-go') : fName;
    /* on a computer the first box is ready for typing; on a phone the visitor taps it, so the keyboard does not hide the card */
    if (first && (form.hidden || (w.matchMedia && w.matchMedia('(pointer: fine)').matches))) { try { first.focus({ preventScroll: true }); } catch (x) {} }
    else { try { card.setAttribute('tabindex', '-1'); card.focus({ preventScroll: true }); } catch (x) {} }
  }
  function close(fromPop) {
    if (mod.hidden) return;
    if (timer) { clearTimeout(timer); timer = null; }
    mod.hidden = true; html.classList.remove('mod-open');
    if (pushed && !fromPop) { pushed = false; try { history.back(); } catch (e) {} }
    pushed = false;
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus({ preventScroll: true }); } catch (x) {} }
  }
  $$('[data-claim]').forEach(function (b) { b.addEventListener('click', open); });
  $$('[data-close]', mod).forEach(function (b) { b.addEventListener('click', function () { close(false); }); });
  w.addEventListener('popstate', function () { if (!mod.hidden) close(true); });
  d.addEventListener('keydown', function (e) {
    if (mod.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); close(false); return; }
    if (e.key === 'Tab') {                                       /* keep the keyboard inside the card */
      var f = focusables(); if (!f.length) return;
      var i = f.indexOf(d.activeElement);
      if (e.shiftKey && (i <= 0)) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
    }
  });
  if (location.hash === '#claim') { try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} setTimeout(open, 250); }

  /* ------------------------------------------------------------ the country of the WhatsApp number: time zone, then language, then South Africa */
  var CC = w.PNCC || [], byIso = {};
  CC.forEach(function (c) { byIso[c[0]] = c; });
  function flag(iso) { try { return String.fromCodePoint.apply(null, iso.toUpperCase().split('').map(function (c) { return 127397 + c.charCodeAt(0); })); } catch (e) { return iso; } }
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
  function guess() {
    var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (TZ[tz] && byIso[TZ[tz]]) return TZ[tz];
    if (/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Indiana|Kentucky|Boise)/.test(tz) || /^Pacific\/Honolulu/.test(tz)) return 'US';
    var ls = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''];
    for (var i = 0; i < ls.length; i++) { var m = /[-_]([A-Za-z]{2})$/.exec(ls[i] || ''); if (m) { var r = m[1].toUpperCase(); if (r !== 'US' && byIso[r]) return r; } }
    return 'ZA';
  }
  var hint = el('h-phone'), hintText = hint ? hint.innerHTML : '';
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
  /* for the Sheet: the country letters first (ZA +27 821234567), so Google Sheets always keeps it as text, never a formula or a number */
  function sheetPhone(p) {
    var n = p.replace(/\D/g, ''), best = '', iso = '', mine = byIso[sel ? sel.value : ''];
    CC.forEach(function (c) { var k = String(c[2]).replace(/\D/g, ''); if (k && n.indexOf(k) === 0 && k.length > best.length) { best = k; iso = c[0]; } });
    if (mine && best && String(mine[2]).replace(/\D/g, '') === best) iso = mine[0];
    if (!best) { best = n.slice(0, Math.min(3, n.length - 6)); iso = 'Tel'; }
    return iso + ' +' + best + ' ' + n.slice(best.length);
  }
  function preview() { var p = phone(); if (hint) hint.innerHTML = p ? 'MTG will message you on <b>' + p + '</b>' : hintText; }
  fPhone.addEventListener('input', preview);

  /* common email typos, fixed with one tap */
  var FIX = { 'gmial.com': 'gmail.com', 'gmai.com': 'gmail.com', 'gmail.co': 'gmail.com', 'gmail.con': 'gmail.com', 'gamil.com': 'gmail.com', 'gnail.com': 'gmail.com',
    'gmail.cm': 'gmail.com', 'gmaill.com': 'gmail.com', 'gmal.com': 'gmail.com', 'gmail.om': 'gmail.com', 'yahooo.com': 'yahoo.com', 'yaho.com': 'yahoo.com',
    'yahoo.con': 'yahoo.com', 'hotmial.com': 'hotmail.com', 'hotmai.com': 'hotmail.com', 'hotmail.con': 'hotmail.com', 'hotnail.com': 'hotmail.com',
    'outlok.com': 'outlook.com', 'outlook.con': 'outlook.com', 'iclod.com': 'icloud.com', 'icloud.con': 'icloud.com' };
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function setErr(input, id, msg, rich) {
    var e = el(id); if (!e) return;
    if (msg) { if (rich) e.innerHTML = msg; else e.textContent = msg; e.classList.add('on'); input.setAttribute('aria-invalid', 'true'); }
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
  card.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-fix]'); if (!b) return;
    fEmail.value = b.getAttribute('data-fix'); setErr(fEmail, 'e-email', ''); fEmail.focus();
  });
  [fName, fEmail, fPhone].forEach(function (i) { i.addEventListener('input', function () { if (i.getAttribute('aria-invalid')) setErr(i, 'e-' + i.id.slice(2), ''); }); });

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
    var bl = $('.bl', send), go = $('.go', send);
    if (on) { if (bl) bl.textContent = 'Saving Your Place...'; if (go) go.style.display = 'none'; var s = d.createElement('span'); s.className = 'spin'; s.setAttribute('aria-hidden', 'true'); send.appendChild(s); }
    else { if (bl) bl.textContent = 'Get My Free Place'; if (go) go.style.display = ''; var sp = $('.spin', send); if (sp) sp.remove(); }
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (send.disabled) return;
    ferr.classList.remove('on'); ferr.textContent = '';
    var first = null, n = (fName.value || '').replace(/\s+/g, ' ').trim(), em = (fEmail.value || '').trim(), ph = phone();
    if (n.length < 2) { setErr(fName, 'e-name', 'Please type your first name.'); first = first || fName; } else setErr(fName, 'e-name', '');
    if (!EMAIL.test(em)) { setErr(fEmail, 'e-email', 'Please check your email, for example name@gmail.com.'); first = first || fEmail; }
    else if (!emailTypo()) setErr(fEmail, 'e-email', '');
    if (!ph) { setErr(fPhone, 'e-phone', 'Please type your WhatsApp number, for example 82 123 4567.'); first = first || fPhone; } else setErr(fPhone, 'e-phone', '');
    if (first) { try { first.focus(); } catch (x) {} return; }
    if (fWeb && fWeb.value) return success(n);                                   /* a robot filled the hidden box: thank it, send nothing */
    busy(true);
    var stamp = new Date();
    deliver({
      name: n, email: em.toLowerCase(), phone: sheetPhone(ph), source: SRC,
      consent: 'Yes, by tapping the button: email and WhatsApp about PRENET (' + stamp.toISOString().slice(0, 16).replace('T', ' ') + ' UTC)'
    }, function (ok) {
      if (ok) { store.set('pn_lead', JSON.stringify({ n: n, t: +stamp })); success(n); }
      else { busy(false); ferr.textContent = 'We could not save your details. Please check your internet connection and tap the button again.'; ferr.classList.add('on'); }
    });
  });

  /* ------------------------------------------------------------ sent: "You're In", then MTG's PRENET link */
  function success(n) {
    form.hidden = true; done.hidden = false; done.classList.remove('back');
    el('d-title').textContent = "You're In, " + n + '!';
    el('d-text').textContent = 'Your place is saved. Now create your free PRENET account, with MTG as your sponsor.';
    el('d-again').hidden = true; el('d-count').hidden = false; el('d-stay').hidden = false; el('d-prev').hidden = true;
    try { done.focus({ preventScroll: true }); } catch (x) {}
    countdown(3);
  }
  function welcomeBack(n) {
    form.hidden = true; done.hidden = false; done.classList.add('back');
    el('d-title').textContent = 'Welcome Back, ' + n + '!';
    el('d-text').textContent = 'Your details are already saved with MTG. Your next step: create your free PRENET account, with MTG as your sponsor.';
    el('d-again').hidden = false; el('d-count').hidden = true; el('d-stay').hidden = true; el('d-prev').hidden = true;
  }
  function countdown(s) {
    var left = s, sec = el('d-sec'), pr = el('d-pr');
    function step() {
      sec.textContent = left;
      if (pr) pr.style.strokeDashoffset = String(100 - (left / s) * 100);
      if (left <= 0) { timer = null; return leave(); }
      left--; timer = setTimeout(step, 1000);
    }
    step();
  }
  function leave() {
    if (CFG.preview) { el('d-prev').hidden = false; el('d-count').hidden = true; el('d-stay').hidden = true; return; }
    w.location.assign(REF);
  }
  el('d-stay').addEventListener('click', function () {
    if (timer) clearTimeout(timer); timer = null;
    el('d-count').hidden = true; el('d-stay').hidden = true;
    el('d-text').textContent = 'No rush. Your place is saved: when you are ready, tap the button to create your free PRENET account with MTG as your sponsor.';
  });
  el('d-again').addEventListener('click', function () {
    store.del('pn_lead'); done.hidden = true; form.hidden = false; busy(false);
    try { fName.focus(); } catch (x) {}
  });
  function lead() { try { var s = JSON.parse(store.get('pn_lead') || 'null'); return s && s.n ? s : null; } catch (e) { return null; } }
  /* a visitor who already left their details: the button says so, and the card welcomes them back */
  if (lead() && !/[?&]new\b/.test(location.search)) {
    var b = $('.act .cta'); if (b) b.firstChild.nodeValue = 'Continue To PRENET Registration ';
  }
  /* a key moment from search (?t=43#v-teaser): the teaser starts at that second when the visitor presses play */
  var qt = /[?&]t=(\d+)/.exec(location.search), tpl = $('#v-teaser .pl');
  if (qt && tpl) {
    var qat = parseInt(qt[1], 10);
    tpl.addEventListener('click', function (e) {
      if (!e.target.closest('.vplay')) return;
      setTimeout(function () {
        var v = $('video', tpl); if (!v) return;
        var f = function () { try { v.currentTime = qat; } catch (x) {} };
        if (v.readyState >= 1) f(); else v.addEventListener('loadedmetadata', f, { once: true });
      }, 0);
    }, { once: true });
  }
})();
