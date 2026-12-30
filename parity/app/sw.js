/* The Parity app's service worker (parity/_build/app.py writes parity/app/sw.js from this file). It looks after /parity/app/ only.
   The app page: from the internet when it answers within 3.5 seconds, otherwise the copy kept on the phone, so an update is seen at once and a weak
   connection never leaves a blank screen. Pictures, scripts and the font carry their fingerprint in the address, so the kept copy is always right.
   Videos are never kept: they play from media.mtgtribe.com and need internet. A new build has a new version and clears the old one. */
'use strict';
var V = '002e5e1fd6', NAME = 'parity-app-' + V, PAGE = '/parity/app/', KEEP = ["/assets/favicon-32.png?v=2","/parity/img/app-apple-180.png","/prenet/fonts/manrope-latin.woff2?v=756049f3","/parity/img/mtg-face-96.webp?v=afae3cad","/parity/img/parity-arbitrage-explained-cover-640.webp?v=d2e29ef1","/parity/img/dash-parity-arbitrage-explained-400.webp?v=b4ad8487","/parity/img/dash-what-is-a-prediction-market-400.webp?v=8cdc9da0","/parity/img/dash-how-does-arbitrage-work-400.webp?v=32a23307","/parity/img/dash-is-parity-arbitrage-crypto-trading-400.webp?v=94f12e41","/parity/img/dash-is-parity-arbitrage-gambling-400.webp?v=6bf55da6","/parity/img/dash-everybody-sees-the-game-400.webp?v=50118c1a","/parity/img/dash-founder-ceo-jd-osorio-400.webp?v=6e6c852b","/parity/img/dash-how-to-start-parity-arbitrage-400.webp?v=0b74e2ae","/parity/img/dash-when-does-parity-start-trading-400.webp?v=5af80011","/parity/img/dash-compensation-plan-400.webp?v=26dd9dc8","/parity/img/dash-build-your-team-of-ten-400.webp?v=2f59dd98","/parity/img/dash-how-to-invite-without-chasing-400.webp?v=054cd989","/parity/img/dash-2fa-setup-400.webp?v=068c7471","/parity/img/dash-how-to-deposit-on-parity-arbitrage-400.webp?v=11f568b2","/parity/img/dash-proof-of-payment-400.webp?v=a7d3601e","/parity/img/parity-arbitrage-everybody-sees-the-game-cover-640.webp?v=c463e43d","/parity/img/parity-arbitrage-founder-ceo-jd-osorio-192.webp","/assets/tribe/mtg-player.js?v=59c92c9e","/assets/video-return.js?v=4cad359e","/assets/updown.js?v=bd29874c","/parity/img/what-is-a-prediction-market-explained-cover-640.webp?v=5f24fed8","/parity/img/how-does-arbitrage-work-cover-640.webp?v=351a2edb","/parity/img/is-parity-arbitrage-crypto-trading-explained-cover-640.webp?v=e4ab9b28","/parity/img/is-parity-arbitrage-gambling-cover-640.webp?v=71677ec1","/parity/img/parity-arbitrage-why-now-founder-ceo-jd-osorio-explained-cover-640.webp?v=3fd592cf","/parity/img/how-to-start-parity-arbitrage-explained-cover-640.webp?v=8c2feb05","/parity/img/when-does-parity-arbitrage-start-trading-cover-640.webp?v=0a3a22ce","/parity/img/parity-arbitrage-compensation-plan-3-levels-explained-cover-640.webp?v=1ec08cc3","/parity/img/how-to-build-a-parity-arbitrage-team-cover-640.webp?v=ca19fc2f","/parity/img/how-to-invite-people-without-chasing-cover-640.webp?v=bef645d6","/parity/img/parity-arbitrage-2fa-setup-tutorial-cover-640.webp?v=b11dde97","/parity/img/how-to-deposit-on-parity-arbitrage-from-binance-cover-640.webp?v=55c25d19","/parity/img/parity-arbitrage-proof-of-payment-cover-640.webp?v=746d214c"];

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
