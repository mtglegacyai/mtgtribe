/* "The Gap" (22 Dec 2026, a third look for MTG to judge): the background tells the story. Two markets (Platform A and B), each a turning
   network, joined by two price streams. The prices drift apart, a scanning light finds the spot, the gap locks in gold, then it closes.
   Drawn in code, sharp on every screen; the same manners as sky.js: still for reduced motion or Data Saver, resting while you scroll,
   when the top is out of view and when the tab is hidden, and never labelled where it could sit on the page's words. */
(function () {
  'use strict';
  var d = document, w = window, cv = d.querySelector('.sky canvas');
  if (!cv || !cv.getContext) return;
  var cx = cv.getContext('2d'); if (!cx) return;
  var nav = w.navigator || {}, conn = nav.connection || {};
  var still = !!(w.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) || !!conn.saveData;
  var lite = (nav.hardwareConcurrency && nav.hardwareConcurrency <= 4) || (nav.deviceMemory && nav.deviceMemory <= 4);
  var TAU = Math.PI * 2, TEAL = '124,197,212', SAGE = '153,183,157', GOLD = '233,189,102', CYCLE = 7;
  var W, H, DPR, wide, A, B, pts, links, dust, glow = {}, heroOn = true, scrolling = 0, ready = false, raf = 0, odd = 0, sparks = [], lastSide = -1;
  var t0 = performance.now();

  function halo(rgb) {
    var c = d.createElement('canvas'), g; c.width = c.height = 64; g = c.getContext('2d');
    var r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    r.addColorStop(0, 'rgba(' + rgb + ',1)'); r.addColorStop(.22, 'rgba(' + rgb + ',.45)'); r.addColorStop(1, 'rgba(' + rgb + ',0)');
    g.fillStyle = r; g.fillRect(0, 0, 64, 64); return c;
  }
  function put(rgb, x, y, s, a) { cx.globalAlpha = a; cx.drawImage(glow[rgb] || (glow[rgb] = halo(rgb)), x - s / 2, y - s / 2, s, s); }
  function ease(u) { u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); }
  function pop(u) { u = u < 0 ? 0 : u > 1 ? 1 : u; var k = u - 1; return 1 + 2.7 * k * k * k + 1.7 * k * k; }

  function setup() {
    W = w.innerWidth; var small = W < 700; H = w.innerHeight + (small ? 140 : 0);
    DPR = Math.min(w.devicePixelRatio || 1, lite ? 1.25 : (small ? 1.5 : 1.75));
    cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR); cv.style.width = W + 'px'; cv.style.height = H + 'px';
    cx.setTransform(DPR, 0, 0, DPR, 0, 0);
    var margin = (W - 720) / 2; wide = margin >= 220;                      /* room beside the column for the story, with its words */
    if (wide) {
      var R = Math.min(margin * .3, H * .17, 130);
      A = { x: Math.max(R * 1.15, margin * .36), y: H * .34, r: R, c: TEAL, name: 'PLATFORM A' };
      B = { x: W - A.x, y: H * .6, r: R, c: SAGE, name: 'PLATFORM B' };
    } else {                                                                /* a phone: the story runs level, just under the top bar */
      var r = Math.min(W * .19, 84);
      A = { x: -r * .3, y: 118, r: r, c: TEAL, name: '' };
      B = { x: W + r * .3, y: 118, r: r, c: SAGE, name: '' };
    }
    pts = []; var n = lite || small ? 26 : 46, gold = Math.PI * (3 - Math.sqrt(5)), i, j;
    for (i = 0; i < n; i++) { var y = 1 - (i / (n - 1)) * 2, q = Math.sqrt(1 - y * y), th = gold * i; pts.push([Math.cos(th) * q, y, Math.sin(th) * q]); }
    links = [];
    for (i = 0; i < n; i++) for (j = i + 1; j < n; j++) {
      var dx = pts[i][0] - pts[j][0], dy = pts[i][1] - pts[j][1], dz = pts[i][2] - pts[j][2];
      if (dx * dx + dy * dy + dz * dz < (n < 40 ? .72 : .42)) links.push([i, j]);
    }
    dust = []; n = Math.round(Math.min(small ? 36 : 120, W * H / 9000));
    for (i = 0; i < n; i++) dust.push([Math.random() * W, Math.random() * H, .4 + Math.random() * .9, Math.random() * TAU]);
  }

  function market(M, t, dir) {
    var rot = t * .12 * dir, cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(.42), st = Math.sin(.42), P = [], i, p;
    put(M.c, M.x, M.y, M.r * 3.1, .16);
    for (i = 0; i < pts.length; i++) {
      p = pts[i]; var x = p[0] * cr + p[2] * sr, z = -p[0] * sr + p[2] * cr, y = p[1] * ct - z * st, z2 = p[1] * st + z * ct;
      var f = 1 + z2 * .16; P.push([M.x + x * M.r * f, M.y + y * M.r * f, (z2 + 1) / 2]);
    }
    cx.lineWidth = .8; cx.strokeStyle = 'rgb(' + M.c + ')';
    for (var q = 0; q < 3; q++) {                                             /* far, middle, near: three strokes instead of one per line */
      cx.globalAlpha = [.1, .2, .34][q]; cx.beginPath();
      for (i = 0; i < links.length; i++) {
        var a = P[links[i][0]], b = P[links[i][1]], dq = a[2] + b[2]; if ((dq < .7 ? 0 : dq < 1.3 ? 1 : 2) !== q) continue;
        cx.moveTo(a[0], a[1]); cx.lineTo(b[0], b[1]);
      }
      cx.stroke();
    }
    for (i = 0; i < P.length; i++) {
      p = P[i]; cx.globalAlpha = .2 + p[2] * .75; cx.fillStyle = i % 9 ? '#dcf2f6' : '#ffe08a';
      cx.beginPath(); cx.arc(p[0], p[1], .7 + p[2] * 1.7, 0, TAU); cx.fill();
      if (i % 9 === 0 && p[2] > .6) put(GOLD, p[0], p[1], 16, (p[2] - .6) * 2);
    }
    put(M.c, M.x, M.y, M.r * .9, .65);
    cx.globalAlpha = .75; cx.strokeStyle = 'rgb(' + M.c + ')'; cx.lineWidth = 1.2;
    cx.beginPath(); cx.arc(M.x, M.y, M.r * .15, 0, TAU); cx.stroke();
    cx.globalAlpha = .35; cx.setLineDash([3, 7]); cx.lineDashOffset = -t * 14 * dir;
    cx.beginPath(); cx.ellipse(M.x, M.y, M.r * 1.34, M.r * .42, -.3 * dir, 0, TAU); cx.stroke(); cx.setLineDash([]);
    cx.globalAlpha = .95; cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(M.x, M.y, 2.4, 0, TAU); cx.fill();
    if (M.name) { cx.globalAlpha = .72; cx.font = '800 10px Manrope,sans-serif'; cx.textAlign = 'center'; cx.fillStyle = 'rgb(' + M.c + ')';
      cx.fillText(M.name.split('').join('\u200a\u200a'), M.x, M.y + M.r * 1.34 + 14); }
  }

  /* the two price streams between the markets; gx is where this round's gap opens, open is how wide (0 to 1) */
  function stream(x, side, t, gx, open) {
    var u = Math.min(1, Math.max(0, (x - A.x) / (B.x - A.x))), mid = A.y + (B.y - A.y) * ease(u);
    var wave = (Math.sin(x * .012 - t * 1.25) * 11 + Math.sin(x * .031 + t * .8) * 5) * Math.sin(Math.PI * u);
    var s = wide ? 62 : 34, big = wide ? 62 : 26, near = Math.exp(-Math.pow((x - gx) / s, 2));
    var sep = (9 + Math.sin(x * .021 + t * 1.7 + side) * 3 + open * big * near) * Math.min(1, Math.sin(Math.PI * u) * 3);
    return mid + wave + side * sep / 2;
  }

  function chip(x, y, text, k, fill, ink, size) {
    if (k <= 0) return;
    cx.save(); cx.translate(x, y); cx.scale(k, k); cx.globalAlpha = Math.min(1, k);
    cx.font = '800 ' + size + 'px Manrope,sans-serif'; var tw = cx.measureText(text).width + 20, th = size + 12;
    cx.fillStyle = fill; cx.beginPath(); if (cx.roundRect) cx.roundRect(-tw / 2, -th / 2, tw, th, th / 2); else cx.rect(-tw / 2, -th / 2, tw, th); cx.fill();
    cx.strokeStyle = 'rgba(255,255,255,.28)'; cx.lineWidth = 1; cx.stroke();
    cx.fillStyle = ink; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(text, 0, .5); cx.restore(); cx.textBaseline = 'alphabetic';
  }

  function burst(x, y) { for (var i = 0; i < 16; i++) { var a = i / 16 * TAU + Math.random() * .3, v = 40 + Math.random() * 70; sparks.push([x, y, Math.cos(a) * v, Math.sin(a) * v, 1]); } }

  function frame(now) {
    var t = (now - t0) / 1000, round = Math.floor(t / CYCLE), p = t - round * CYCLE, side = round % 2, i, x, s;
    var span = B.x - A.x, short = !wide && w.innerHeight < 720, edge = short ? 22 : 34;            /* a small phone: nearer the edge, no third chip */
    var gx = wide ? (side ? W - (W - 720) / 4 - 22 : (W - 720) / 4 + 22) : (side ? W - edge : edge);
    var open = ease(p / 1.7) * (1 - ease((p - 4.9) / .45));                 /* drifts apart slowly, snaps shut fast */
    cx.clearRect(0, 0, W, H);
    cx.fillStyle = '#bfe3ea';
    for (i = 0; i < dust.length; i++) { s = dust[i]; cx.globalAlpha = .12 + .2 * (.5 + .5 * Math.sin(t * .9 + s[3])); cx.fillRect(s[0], s[1], s[2], s[2]); }

    /* the gap itself: gold light between the two prices */
    var from = Math.max(A.x, gx - 130), to = Math.min(B.x, gx + 130);
    if (open > .02 && to > from) {
      cx.beginPath();
      for (x = from; x <= to; x += 4) cx[x === from ? 'moveTo' : 'lineTo'](x, stream(x, -1, t, gx, open));
      for (x = to; x >= from; x -= 4) cx.lineTo(x, stream(x, 1, t, gx, open));
      cx.closePath(); var g = cx.createLinearGradient(from, 0, to, 0);
      g.addColorStop(0, 'rgba(' + GOLD + ',0)'); g.addColorStop(.5, 'rgba(' + GOLD + ',.42)'); g.addColorStop(1, 'rgba(' + GOLD + ',0)');
      cx.globalAlpha = open * (wide ? 1 : .7); cx.fillStyle = g; cx.fill();
    }
    for (var k = -1; k <= 1; k += 2) {
      var col = k < 0 ? TEAL : SAGE;
      cx.beginPath();
      for (x = A.x; x <= B.x; x += wide ? 6 : 8) cx[x === A.x ? 'moveTo' : 'lineTo'](x, stream(x, k, t, gx, open));
      cx.lineTo(B.x, B.y);
      if (wide) cx.strokeStyle = 'rgb(' + col + ')';
      else {                                                                 /* on a phone the headline sits over the middle: faint there */
        var lg = cx.createLinearGradient(0, 0, W, 0);
        lg.addColorStop(0, 'rgba(' + col + ',1)'); lg.addColorStop(.24, 'rgba(' + col + ',.22)');
        lg.addColorStop(.76, 'rgba(' + col + ',.22)'); lg.addColorStop(1, 'rgba(' + col + ',1)'); cx.strokeStyle = lg;
      }
      cx.globalAlpha = .13; cx.lineWidth = 7; cx.stroke(); cx.globalAlpha = wide ? .85 : .55; cx.lineWidth = 1.5; cx.stroke();
      for (i = 0; i < 5; i++) {                                              /* price ticks running between the markets */
        var u = ((t * .09 + i / 5 + (k > 0 ? .1 : 0)) % 1); if (k > 0) u = 1 - u;
        x = A.x + span * u; put(col, x, stream(x, k, t, gx, open), 20, !wide && x > W * .2 && x < W * .8 ? .25 : .85);
      }
    }
    /* the scanning light, then the lock */
    var scan = ease((p - .5) / 1.6), locked = p - 2.1, fade = 1 - ease((p - 4.9) / .4);
    var yA = stream(gx, -1, t, gx, open), yB = stream(gx, 1, t, gx, open);
    if (p > .5 && p < 2.2) {
      var sx = side ? B.x - (B.x - gx) * scan : A.x + (gx - A.x) * scan, mid = (yA + yB) / 2, sh = wide ? 120 : 74;
      var bg = cx.createLinearGradient(0, mid - sh, 0, mid + sh);
      bg.addColorStop(0, 'rgba(' + TEAL + ',0)'); bg.addColorStop(.5, 'rgba(230,250,255,.9)'); bg.addColorStop(1, 'rgba(' + TEAL + ',0)');
      cx.globalAlpha = .9; cx.fillStyle = bg; cx.fillRect(sx - 1, mid - sh, 2, sh * 2); put(TEAL, sx, mid, 70, .55);
    }
    if (locked > 0 && fade > 0) {
      var z = pop(locked / .45), bw = (wide ? 30 : 20) * (2 - Math.min(1, locked / .3)), top = yA - 9, bot = yB + 9;
      cx.globalAlpha = fade; cx.strokeStyle = 'rgb(' + GOLD + ')'; cx.lineWidth = 2.2;
      for (var sx2 = -1; sx2 <= 1; sx2 += 2) {                                /* gold corner brackets close on the spot */
        cx.beginPath(); cx.moveTo(gx + sx2 * (bw - 9), top); cx.lineTo(gx + sx2 * bw, top); cx.lineTo(gx + sx2 * bw, top + 9);
        cx.moveTo(gx + sx2 * bw, bot - 9); cx.lineTo(gx + sx2 * bw, bot); cx.lineTo(gx + sx2 * (bw - 9), bot); cx.stroke();
      }
      put(GOLD, gx, (yA + yB) / 2, 90, fade * .5);
      if (wide) {
        chip(gx, top - 22, 'YES 41\u00a2', z * fade, 'rgba(12,34,52,.94)', '#bfe9f1', 12);
        chip(gx, bot + 22, 'NO 55\u00a2', z * fade, 'rgba(14,36,38,.94)', '#cfe5d3', 12);
        chip(gx, bot + 56, 'THE GAP 4\u00a2', pop((locked - .25) / .5) * fade, '#e9bd66', '#1d1400', 13);
      } else {
        chip(gx, top - 13, '41\u00a2', z * fade, 'rgba(12,34,52,.94)', '#bfe9f1', 11);
        chip(gx, bot + 13, '55\u00a2', z * fade, 'rgba(14,36,38,.94)', '#cfe5d3', 11);
        if (!short) chip(gx, bot + 40, 'GAP 4\u00a2', pop((locked - .25) / .5) * fade, '#e9bd66', '#1d1400', 10);
      }
    }
    if (lastSide !== round && locked > 0 && locked < .3) { lastSide = round; burst(gx, (yA + yB) / 2); }
    for (i = sparks.length - 1; i >= 0; i--) {
      s = sparks[i]; s[0] += s[2] / 40; s[1] += s[3] / 40; s[4] -= .03;
      if (s[4] <= 0) sparks.splice(i, 1); else { cx.globalAlpha = s[4]; cx.fillStyle = '#ffe08a'; cx.fillRect(s[0] - 1, s[1] - 1, 2.2, 2.2); }
    }
    market(A, t, 1); market(B, t, -1);
    cx.globalAlpha = 1;
  }

  function loop(now) {
    raf = w.requestAnimationFrame(loop);
    if (scrolling) return;
    odd = (odd + 1) % (lite || W < 700 ? 3 : 2); if (odd) return;                /* 20 drawings a second on phones, 30 on computers: calm, and light */
    frame(now);
  }
  function start() { if (ready && !still && heroOn && !raf && !d.hidden) raf = w.requestAnimationFrame(loop); }
  function stop() { if (raf) { w.cancelAnimationFrame(raf); raf = 0; } }

  setup(); frame(t0 + 3400);                                                   /* the first picture: the gap, found */
  d.documentElement.classList.add('sky-on');
  function go() { ready = true; t0 = performance.now() - 3400; start(); }
  function later() { if (w.requestIdleCallback) w.requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 900); }
  if (d.readyState === 'complete') later(); else w.addEventListener('load', later, { once: true });
  var hero = d.getElementById('top');
  if (hero && w.IntersectionObserver) new IntersectionObserver(function (es) {
    heroOn = es[es.length - 1].isIntersecting; if (heroOn) start(); else stop();
  }, { rootMargin: '0px 0px -25% 0px' }).observe(hero);
  var st; w.addEventListener('scroll', function () { scrolling = 1; clearTimeout(st); st = setTimeout(function () { scrolling = 0; }, 160); }, { passive: true });
  d.addEventListener('visibilitychange', function () { if (d.hidden) stop(); else start(); });
  var rz; w.addEventListener('resize', function () {
    clearTimeout(rz); rz = setTimeout(function () {
      if (Math.abs(w.innerWidth - W) < 2 && w.innerHeight <= H && w.innerHeight > H - 280) return;
      setup(); if (still || !raf) frame(t0 + 3400);
    }, 160);
  });
})();
