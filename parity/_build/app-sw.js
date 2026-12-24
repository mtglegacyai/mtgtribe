/* The Parity app's service worker (parity/_build/app.py writes parity/app/sw.js from this file). It looks after /parity/app/ only.
   The app page: from the internet when it answers within 3.5 seconds, otherwise the copy kept on the phone, so an update is seen at once and a weak
   connection never leaves a blank screen. Pictures, scripts and the font carry their fingerprint in the address, so the kept copy is always right.
   Videos are never kept: they play from media.mtgtribe.com and need internet. A new build has a new version and clears the old one. */
'use strict';
var V = '__V__', NAME = 'parity-app-' + V, PAGE = '/parity/app/', KEEP = __KEEP__;

self.addEventListener('install', function (e) {
  self.skipWaiting();
  e.waitUntil(caches.open(NAME).then(function (c) {
    return c.add(new Request(PAGE, { cache: 'reload' })).then(function () {
      return Promise.all(KEEP.map(function (u) { return c.add(u).catch(function () {}); }));      /* one missing picture never stops the app */
    });
  }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('parity-app-') === 0 && k !== NAME; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function page(req) {
  return caches.open(NAME).then(function (c) {
    return c.match(PAGE).then(function (kept) {
      var net = fetch(req).then(function (r) { if (r.ok && !r.redirected) c.put(PAGE, r.clone()); return r.ok || !kept ? r : kept; });
      if (!kept) return net;
      return Promise.race([net.catch(function () { return kept; }), new Promise(function (ok) { setTimeout(function () { ok(kept); }, 3500); })]);
    });
  });
}
self.addEventListener('fetch', function (e) {
  var u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== self.location.origin) return;
  if (e.request.mode === 'navigate') { if (u.pathname === PAGE) e.respondWith(page(e.request)); return; }
  if (!/^\/(assets|prenet\/fonts|parity\/img)\//.test(u.pathname)) return;
  e.respondWith(caches.open(NAME).then(function (c) {
    return c.match(e.request).then(function (kept) {
      return kept || fetch(e.request).then(function (r) { if (r.status === 200 && r.type === 'basic') c.put(e.request, r.clone()); return r; });
    });
  }));
});
