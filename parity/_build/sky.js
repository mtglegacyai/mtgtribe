/* mtgtribe.com/parity: the animated sky behind the page, the PRENET page's sky in Parity's colours (MTG, 15 Dec 2026: "that orbiting
   thing that goes around there, and then that web thing ... but in the colors of Parity"). Twinkling white, gold and teal stars, a slowly
   turning globe drawn in dots with two orbits (Parity's gold and teal: two markets, one event), and thin teal lines drifting across. One canvas, no libraries. It pauses
   when the tab is hidden, runs at half speed on small phones, and is one still picture for visitors who ask for less motion.
   Speed (MTG, 18 Dec 2026: "make sure that it loads very fast across all devices, across all connection speeds"): the first picture at once,
   the motion only after the page has loaded and the browser is idle; it moves only while the top of the page is on screen and never while
   you scroll; phones and lighter devices draw at normal resolution with fewer dots; Save-Data keeps it still. On a budget phone (CPU 4x slower)
   this took the page from about 820 ms of work every second to a small fraction of it. */
(function () {
  'use strict';
  var d = document, w = window;
  var cv = d.querySelector('.sky canvas');
  if (!cv || !cv.getContext) return;
  var cx = cv.getContext('2d');
  if (!cx) return;
  var nav = w.navigator || {}, conn = nav.connection || {};
  var still = !!(w.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) || !!conn.saveData;
  var lite = (nav.hardwareConcurrency && nav.hardwareConcurrency <= 4) || (nav.deviceMemory && nav.deviceMemory <= 4);
  var heroOn = true, scrolling = 0, ready = false;
  var W, H, DPR, small, stars, globe, nodes, sprite, amber, teal, G, last = 0, odd = false, raf = 0, t0 = performance.now();
  var TAU = Math.PI * 2;

  function rnd(a, b) { return a + Math.random() * (b - a); }
  function halo(rgb) {                                         /* a soft round glow, drawn once and reused */
    var c = d.createElement('canvas'), s = 64, g;
    c.width = c.height = s; g = c.getContext('2d');
    var r = g.createRadialGradient(s / 2, s / 2, 0, s / 2, s / 2, s / 2);
    r.addColorStop(0, 'rgba(' + rgb + ',1)'); r.addColorStop(.18, 'rgba(' + rgb + ',.55)'); r.addColorStop(1, 'rgba(' + rgb + ',0)');
    g.fillStyle = r; g.fillRect(0, 0, s, s); return c;
  }

  function setup() {
    W = w.innerWidth; small = W < 700; H = w.innerHeight + (small ? 140 : 0);   /* a little taller on phones: the address bar comes and goes */
    DPR = Math.min(w.devicePixelRatio || 1, small ? 1 : (lite ? 1.25 : 1.75));
    cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR);
    cv.style.width = W + 'px'; cv.style.height = H + 'px';
    cx.setTransform(DPR, 0, 0, DPR, 0, 0);
    sprite = sprite || halo('255,255,255'); amber = amber || halo('233,189,102'); teal = teal || halo('124,197,212');
    var area = W * H, i, n;
    /* stars: mostly white, some amber, a few blue; a handful glow */
    n = Math.max(90, Math.min(small || lite ? 190 : 420, Math.round(area / (small ? 3200 : 2700))));
    stars = [];
    for (i = 0; i < n; i++) {
      var k = Math.random();
      stars.push({ x: Math.random() * W, y: Math.random() * H, r: Math.random() < .07 ? rnd(1.3, 2.1) : rnd(.35, 1.15),
        c: k < .78 ? '255,255,255' : (k < .9 ? '233,189,102' : '124,197,212'), a: rnd(.35, .95), s: rnd(.4, 1.6), p: Math.random() * TAU,
        glow: Math.random() < .035 });
    }
    /* the globe: points spread evenly over a sphere (golden spiral) */
    var gp = small ? 620 : (lite ? 1100 : 1800), gold = Math.PI * (3 - Math.sqrt(5));
    globe = [];
    for (i = 0; i < gp; i++) {
      var y = 1 - (i / (gp - 1)) * 2, rr = Math.sqrt(1 - y * y), th = gold * i;
      globe.push([Math.cos(th) * rr, y, Math.sin(th) * rr, Math.random() < .045]);
    }
    /* where the globe sits: high on the right of the column, so the words stay clear. One column on every screen (MTG, 21 Dec 2026):
       on a computer it sits beside the column's top right corner, as it does on a phone. */
    if (W >= 980) G = { x: W * .5 + 300, y: H * .2, r: Math.min(W * .24, H * .4, 330) };
    else G = { x: W * .86, y: H * .17, r: Math.min(W * .66, 300) };
    /* constellation points */
    n = Math.max(16, Math.min(small || lite ? 26 : 50, Math.round(area / 24000)));
    nodes = [];
    for (i = 0; i < n; i++) nodes.push({ x: Math.random() * W, y: Math.random() * H, vx: rnd(-1, 1) * (small ? 7 : 10), vy: rnd(-1, 1) * (small ? 5 : 7),
      c: Math.random() < .3 ? '233,189,102' : '190,228,236' });
  }

  function frame(now) {
    var t = (now - t0) / 1000, dt = Math.min(.05, (now - (last || now)) / 1000), i, j, s, a;
    last = now;
    cx.clearRect(0, 0, W, H);
    /* stars */
    for (i = 0; i < stars.length; i++) {
      s = stars[i];
      s.x -= dt * 2.2 * s.r; if (s.x < -4) s.x = W + 4;          /* a slow drift to the left, bigger stars a little faster */
      a = s.a * (.55 + .45 * Math.sin(t * s.s + s.p));
      if (s.glow) { var g = s.r * 9; cx.globalAlpha = a * .55; cx.drawImage(s.c === '233,189,102' ? amber : (s.c === '124,197,212' ? teal : sprite), s.x - g / 2, s.y - g / 2, g, g); }
      cx.globalAlpha = a; cx.fillStyle = 'rgb(' + s.c + ')';
      cx.beginPath(); cx.arc(s.x, s.y, s.r, 0, TAU); cx.fill();
    }
    cx.globalAlpha = 1;
    /* the globe: a faint blue rim, then the dots, the near side brighter than the far side */
    var R = G.r, rot = t * .06, tilt = .38, cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(tilt), st = Math.sin(tilt);
    var rim = cx.createRadialGradient(G.x, G.y, R * .7, G.x, G.y, R * 1.25);
    rim.addColorStop(0, 'rgba(94,155,169,0)'); rim.addColorStop(.42, 'rgba(94,155,169,.13)'); rim.addColorStop(1, 'rgba(94,155,169,0)');
    cx.fillStyle = rim; cx.beginPath(); cx.arc(G.x, G.y, R * 1.25, 0, TAU); cx.fill();
    var top = small ? .7 : .95;
    for (i = 0; i < globe.length; i++) {
      var p = globe[i], x1 = p[0] * cr + p[2] * sr, z1 = -p[0] * sr + p[2] * cr, y2 = p[1] * ct - z1 * st, z2 = p[1] * st + z1 * ct;
      var depth = (z2 + 1) / 2, px = G.x + x1 * R, py = G.y + y2 * R, sz = .6 + depth * 1.5;
      cx.globalAlpha = .04 + Math.pow(depth, 1.6) * top;
      cx.fillStyle = p[3] ? '#e9bd66' : '#cfe8ee';
      cx.fillRect(px - sz / 2, py - sz / 2, sz, sz);
      if (p[3] && depth > .72) { var hs = 10 + (depth - .72) * 30; cx.globalAlpha = (depth - .72) * 1.6; cx.drawImage(amber, px - hs / 2, py - hs / 2, hs, hs); }
    }
    /* two orbits, Parity's gold and teal, each with a bright point travelling round */
    for (j = 0; j < 2; j++) {
      var ang = j ? -.42 : .3, rx = R * (j ? 1.12 : 1.02), ry = R * (j ? .3 : .44), sp = j ? -.16 : .11;
      cx.save(); cx.translate(G.x, G.y); cx.rotate(ang);
      cx.globalAlpha = .36; cx.strokeStyle = j ? '#7cc5d4' : '#e9bd66'; cx.lineWidth = 1.1;
      cx.beginPath(); cx.ellipse(0, 0, rx, ry, 0, 0, TAU); cx.stroke();
      var u = t * sp * TAU / 4 + j * 2, ox = Math.cos(u) * rx, oy = Math.sin(u) * ry, gs = small ? 26 : 34;
      cx.globalAlpha = .9; cx.drawImage(j ? teal : amber, ox - gs / 2, oy - gs / 2, gs, gs);
      cx.fillStyle = j ? '#e4f7fb' : '#ffeec4'; cx.beginPath(); cx.arc(ox, oy, 1.6, 0, TAU); cx.fill();
      cx.restore();
    }
    /* constellation lines between points that come close */
    var L = small ? 110 : 150, L2 = L * L;
    for (i = 0; i < nodes.length; i++) {
      s = nodes[i]; s.x += s.vx * dt; s.y += s.vy * dt;
      if (s.x < -20) s.x = W + 20; else if (s.x > W + 20) s.x = -20;
      if (s.y < -20) s.y = H + 20; else if (s.y > H + 20) s.y = -20;
    }
    cx.lineWidth = .7; cx.strokeStyle = 'rgb(124,197,212)';
    for (i = 0; i < nodes.length; i++) for (j = i + 1; j < nodes.length; j++) {
      var dx = nodes[i].x - nodes[j].x, dy = nodes[i].y - nodes[j].y, dd = dx * dx + dy * dy;
      if (dd < L2) { cx.globalAlpha = (1 - Math.sqrt(dd) / L) * .3; cx.beginPath(); cx.moveTo(nodes[i].x, nodes[i].y); cx.lineTo(nodes[j].x, nodes[j].y); cx.stroke(); }
    }
    for (i = 0; i < nodes.length; i++) {
      s = nodes[i]; cx.globalAlpha = .8; cx.fillStyle = 'rgb(' + s.c + ')';
      cx.beginPath(); cx.arc(s.x, s.y, 1.3, 0, TAU); cx.fill();
    }
    cx.globalAlpha = 1;
  }

  function loop(now) {
    raf = w.requestAnimationFrame(loop);
    if (scrolling) { last = 0; return; }                       /* never while scrolling: the scroll gets the whole frame */
    if (small || lite) { odd = !odd; if (odd) return; }        /* about 30 frames a second on phones and lighter devices */
    frame(now);
  }
  function start() { if (ready && !still && heroOn && !raf && !d.hidden) { last = 0; raf = w.requestAnimationFrame(loop); } }
  function stop() { if (raf) { w.cancelAnimationFrame(raf); raf = 0; } }

  setup(); frame(t0 + 4000);                                    /* the first picture at once, already twinkling */
  d.documentElement.classList.add('sky-on');
  /* the motion starts once the page has loaded and the browser is idle */
  function go() { ready = true; start(); }
  function later() { if (w.requestIdleCallback) w.requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 900); }
  if (d.readyState === 'complete') later(); else w.addEventListener('load', later, { once: true });
  /* it moves only while the top of the page is on screen; below it, the sky stays as a still picture behind the panels */
  var hero = d.getElementById('top');
  if (hero && w.IntersectionObserver) new IntersectionObserver(function (es) {
    heroOn = es[es.length - 1].isIntersecting; if (heroOn) start(); else stop();
  }, { rootMargin: '0px 0px -25% 0px' }).observe(hero);
  var st; w.addEventListener('scroll', function () { scrolling = 1; clearTimeout(st); st = setTimeout(function () { scrolling = 0; }, 160); }, { passive: true });
  d.addEventListener('visibilitychange', function () { if (d.hidden) stop(); else start(); });
  var rz; w.addEventListener('resize', function () {
    clearTimeout(rz); rz = setTimeout(function () {
      if (Math.abs(w.innerWidth - W) < 2 && w.innerHeight <= H && w.innerHeight > H - 280) return;   /* a phone's address bar sliding in or out */
      setup(); if (still) frame(t0 + 4000);
    }, 160);
  });
})();
