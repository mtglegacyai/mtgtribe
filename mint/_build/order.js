
/* mtgtribe.com/mintcopy: the order form opens WhatsApp to MTG with every answer filled in; nothing is stored on the website. */
(function () {
  'use strict';
  var d = document, w = window, C = w.MINTCOPY || {}, OF = d.querySelector('[data-order]');
  if (!OF) return;
  var RM = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  var toastEl = $('#toast'), tt;
  function toast(m) { if (!toastEl) return; toastEl.textContent = m; toastEl.classList.add('on'); clearTimeout(tt); tt = setTimeout(function () { toastEl.classList.remove('on'); }, 2800); }
  var FROM = slugify((new URLSearchParams(location.search)).get('from') || '');   // which client page sent them (mint/<slug>/)
  var slugIn = $('[name="slug"]', OF), outs = $$('[data-out="addr"]'), mock = $$('[data-out="slug"]');
  function slugify(v) { return String(v || '').toLowerCase().replace(/[^a-z0-9]+/g, '').slice(0, 24); }
  function paint() { var s = slugify(slugIn.value) || 'yourname'; outs.forEach(function (o) { o.textContent = C.at + s; }); mock.forEach(function (o) { o.textContent = s; }); }
  slugIn.addEventListener('input', paint);
  $('[name="name"]', OF).addEventListener('input', function (e) { if (!slugIn.dataset.touched) { slugIn.value = slugify(e.target.value); paint(); } });
  slugIn.addEventListener('keydown', function () { slugIn.dataset.touched = '1'; });
  paint();
  OF.addEventListener('submit', function (e) {
    e.preventDefault();
    $$('.field', OF).forEach(function (f) { f.classList.remove('err'); });
    var bad = $$('[required]', OF).filter(function (x) { return !x.value.trim(); });
    var ref = $('[name="ref"]', OF), rv = ref.value.trim();
    if (rv && !/movemint\.(world|vip)\/\S+/i.test(rv)) bad.push(ref);
    var ios = $('[name="ios"]', OF), iv = ios ? ios.value.trim() : '';
    if (iv && !/^https?:\/\/\S+/i.test(iv)) bad.push(ios);                 // their MoveMint buy link: app.movemint.world/buy/theirname (an old app.movemint.vip link is accepted too)
    if (bad.length) { bad.forEach(function (x) { var f = x.closest('.field'); if (f) f.classList.add('err'); }); bad[0].focus(); toast(bad[0] === ref ? 'Please paste your MoveMint buy link (app.movemint.world/buy/yourname)' : 'Please complete the highlighted fields'); return; }
    function v(n) { var x = $('[name="' + n + '"]', OF); return x ? x.value.trim() : ''; }
    var pay = $('[name="pay"]:checked', OF);
    var lines = ['Hi MTG, I would like to order my own MoveMint website ($' + C.price + ' once-off, paid after it is built).', '',
      'Name: ' + v('name'), 'Page address: ' + C.at + (slugify(v('slug')) || '(to agree)'), 'My MoveMint buy link: ' + rv, 'My iPhone app invite link: ' + (iv || '-'),
      'My WhatsApp number: ' + v('wa'), 'My WhatsApp group link: ' + (v('group') || 'none yet'),
      'TikTok: ' + (v('tiktok') || '-'), 'Facebook: ' + (v('fb') || '-'), 'YouTube: ' + (v('yt') || '-'), 'Telegram: ' + (v('tg') || '-'), 'Instagram: ' + (v('ig') || '-'),
      'How I would like to pay: ' + (pay ? pay.value : 'to agree on WhatsApp'), 'Notes: ' + (v('notes') || '-'), '',
      ].concat(FROM ? ['Found on: ' + C.at + FROM, ''] : []).concat([
      'I will send my profile photo here on WhatsApp.']);
    var url = C.wa + '?text=' + encodeURIComponent(lines.join('\n'));
    var win = w.open(url, '_blank', 'noopener'); if (!win) location.href = url;
    var ok = $('[data-sent]'); if (ok) { ok.hidden = false; ok.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' }); }
  });
})();
