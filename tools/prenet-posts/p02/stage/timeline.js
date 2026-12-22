/* PRENET post 2 (9 Dec 2026): "17 days in. Level 4 unlocked." MTG reached Leader, level 4 of 13. No voice.
   seek(t) draws the exact frame at t seconds, so the renderer can step through it frame by frame. CUES lists the sound effects. */
(function () {
  'use strict';
  var T = 30, W = 1080, H = 1920, TAU = Math.PI * 2;
  var $ = function (s) { return document.querySelector(s); };
  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function eo(x) { x = clamp(x); return 1 - Math.pow(1 - x, 3); }
  function eb(x) { x = clamp(x); var c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }
  function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

  /* ---------------- the sky (the page's sky.js, made deterministic) */
  var sky = $('#sky').getContext('2d'), R = rng(11), stars = [], globe = [], nodes = [], i;
  for (i = 0; i < 520; i++) { var k = R(); stars.push({ x: R() * W, y: R() * H, r: R() < .07 ? 1.6 + R() * 1.4 : .5 + R() * 1.1, c: k < .8 ? '255,255,255' : k < .93 ? '255,196,110' : '160,196,255', a: .35 + R() * .6, s: .5 + R() * 1.6, p: R() * TAU }); }
  var gold = Math.PI * (3 - Math.sqrt(5)), GP = 1800;
  for (i = 0; i < GP; i++) { var y = 1 - (i / (GP - 1)) * 2, rr = Math.sqrt(1 - y * y), th = gold * i; globe.push([Math.cos(th) * rr, y, Math.sin(th) * rr, R() < .045]); }
  for (i = 0; i < 46; i++) nodes.push({ x: R() * W, y: R() * H, vx: (R() * 2 - 1) * 16, vy: (R() * 2 - 1) * 12, c: R() < .3 ? '255,190,96' : '200,215,255' });
  function halo(rgb) { var c = document.createElement('canvas'); c.width = c.height = 64; var g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    r.addColorStop(0, 'rgba(' + rgb + ',1)'); r.addColorStop(.18, 'rgba(' + rgb + ',.55)'); r.addColorStop(1, 'rgba(' + rgb + ',0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return c; }
  var WH = halo('255,255,255'), AM = halo('255,176,72');
  var G = { x: 905, y: 360, r: 400 };
  function drawSky(t) {
    var c = sky, s, a, j;
    c.clearRect(0, 0, W, H);
    for (i = 0; i < stars.length; i++) { s = stars[i]; var x = ((s.x - t * 4 * s.r) % W + W) % W; a = s.a * (.55 + .45 * Math.sin(t * s.s + s.p));
      c.globalAlpha = a; c.fillStyle = 'rgb(' + s.c + ')'; c.beginPath(); c.arc(x, s.y, s.r, 0, TAU); c.fill();
      if (s.r > 1.9) { c.globalAlpha = a * .5; c.drawImage(s.c === '255,196,110' ? AM : WH, x - 14, s.y - 14, 28, 28); } }
    var rot = t * .09, tilt = .38, cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(tilt), st = Math.sin(tilt), Rg = G.r;
    var rim = c.createRadialGradient(G.x, G.y, Rg * .7, G.x, G.y, Rg * 1.25); rim.addColorStop(0, 'rgba(60,90,200,0)'); rim.addColorStop(.42, 'rgba(70,110,230,.12)'); rim.addColorStop(1, 'rgba(70,110,230,0)');
    c.globalAlpha = 1; c.fillStyle = rim; c.beginPath(); c.arc(G.x, G.y, Rg * 1.25, 0, TAU); c.fill();
    for (i = 0; i < globe.length; i++) { var p = globe[i], x1 = p[0] * cr + p[2] * sr, z1 = -p[0] * sr + p[2] * cr, y2 = p[1] * ct - z1 * st, z2 = p[1] * st + z1 * ct;
      var d = (z2 + 1) / 2, px = G.x + x1 * Rg, py = G.y + y2 * Rg, sz = .8 + d * 2.2; c.globalAlpha = .04 + Math.pow(d, 1.6) * .8; c.fillStyle = p[3] ? '#ffbf5e' : '#cfdcff'; c.fillRect(px - sz / 2, py - sz / 2, sz, sz);
      if (p[3] && d > .72) { var hs = 14 + (d - .72) * 44; c.globalAlpha = (d - .72) * 1.6; c.drawImage(AM, px - hs / 2, py - hs / 2, hs, hs); } }
    for (j = 0; j < 2; j++) { var ang = j ? -.42 : .3, rx = Rg * (j ? 1.12 : 1.02), ry = Rg * (j ? .3 : .44), sp = j ? -.16 : .11;
      c.save(); c.translate(G.x, G.y); c.rotate(ang); c.globalAlpha = .36; c.strokeStyle = '#ff9a2e'; c.lineWidth = 2; c.beginPath(); c.ellipse(0, 0, rx, ry, 0, 0, TAU); c.stroke();
      var u = t * sp * TAU / 4 + j * 2, ox = Math.cos(u) * rx, oy = Math.sin(u) * ry; c.globalAlpha = .9; c.drawImage(AM, ox - 26, oy - 26, 52, 52); c.fillStyle = '#ffe0a8'; c.beginPath(); c.arc(ox, oy, 3, 0, TAU); c.fill(); c.restore(); }
    var pts = nodes.map(function (n) { return [((n.x + n.vx * t) % (W + 40) + W + 40) % (W + 40) - 20, ((n.y + n.vy * t) % (H + 40) + H + 40) % (H + 40) - 20, n.c]; });
    c.lineWidth = 1.2; c.strokeStyle = 'rgb(150,176,255)'; var L = 220, L2 = L * L;
    for (i = 0; i < pts.length; i++) for (j = i + 1; j < pts.length; j++) { var dx = pts[i][0] - pts[j][0], dy = pts[i][1] - pts[j][1], dd = dx * dx + dy * dy;
      if (dd < L2) { c.globalAlpha = (1 - Math.sqrt(dd) / L) * .3; c.beginPath(); c.moveTo(pts[i][0], pts[i][1]); c.lineTo(pts[j][0], pts[j][1]); c.stroke(); } }
    for (i = 0; i < pts.length; i++) { c.globalAlpha = .8; c.fillStyle = 'rgb(' + pts[i][2] + ')'; c.beginPath(); c.arc(pts[i][0], pts[i][1], 2.4, 0, TAU); c.fill(); }
    c.globalAlpha = 1;
  }


  /* ---------------- scenes (post 2, 9 Dec 2026: "17 days in. Level 4 unlocked.") */
  var SC = { A: [0, 3.6], B: [3.6, 10.2], C: [10.2, 15.0], D: [15.0, 20.6], E: [20.6, 24.6], F: [24.6, 30.01] };
  function scene(id, t) {
    var a = SC[id][0], b = SC[id][1], el = $('#' + id);
    var ein = id === 'A' ? 1 : eo((t - a) / .42), eout = clamp((t - (b - .3)) / .3);
    var on = t >= a - .001 && t < b;
    el.style.opacity = on ? ein * (1 - eout) : 0;
    el.style.transform = 'translateY(' + ((1 - ein) * 70 - eout * 50) + 'px) scale(' + (.965 + .035 * ein) + ')';
    return on;
  }
  function pop(el, t, t0, from) { var e = eb((t - t0) / .45); el.style.opacity = clamp((t - t0) / .18); el.style.transform = (el.dataset.base || '') + ' scale(' + ((from || .6) + (1 - (from || .6)) * e) + ')'; }
  function rise(el, t, t0, dy) { var e = eo((t - t0) / .5); el.style.opacity = clamp((t - t0) / .3); el.style.transform = (el.dataset.base || '') + ' translateY(' + (1 - e) * (dy || 40) + 'px)'; }
  var STEP = [[80, 1130, 4.1], [187, 925, 4.9], [293, 720, 5.7], [400, 515, 6.6]];

  function seek(t) {
    drawSky(t);
    var fl = 0;
    /* A: the medal, then the hook */
    if (scene('A', t)) {
      var md = $('#medal'); md.style.transform = 'scale(' + (1 + .025 * Math.sin(t * 3)) + ')';
      md.style.boxShadow = '0 0 0 14px rgba(245,192,42,.16),0 0 0 30px rgba(245,192,42,.07),0 0 ' + (120 + 40 * Math.sin(t * 3)) + 'px rgba(245,192,42,.6)';
      pop($('#A .h2'), t, 1.1, .7); rise($('#A .h3'), t, 2.0, 30);
    }
    /* B: the climb, step by step */
    if (scene('B', t)) {
      for (var s = 0; s < 4; s++) { var el = $('#s' + (s + 1)); el.style.left = STEP[s][0] + 'px'; el.style.top = STEP[s][1] + 'px';
        var e = eb((t - STEP[s][2]) / .45); el.style.opacity = clamp((t - STEP[s][2]) / .18); el.style.transform = 'translateY(' + (1 - eo((t - STEP[s][2]) / .4)) * 60 + 'px) scale(' + (.8 + .2 * e) + ')';
        el.className = 'st' + (t >= STEP[s][2] ? ' on' : '') + (s === 3 ? ' top' : ''); }
      var s4 = $('#s4'), ld = t - 6.6; s4.style.boxShadow = t > 6.6 ? '0 0 ' + (60 + 25 * Math.sin(t * 5)) + 'px -4px rgba(245,192,42,.75)' : 'none';
      if (ld > 0 && ld < .35) fl = .14 * (1 - ld / .35);
      var hr = $('#B .here'); hr.style.left = '78px'; hr.style.top = '566px'; pop(hr, t, 7.2, .5);
      rise($('#B .free'), t, 8.4, 40);
    }
    /* C: the proof */
    if (scene('C', t)) {
      var cd = $('#card'); pop(cd, t, 10.8, .85);
      var ch = $('#C .chip'); ch.dataset.base = 'translateX(-50%)'; rise(ch, t, 12.0, 30);
      var g = clamp((t - 12.8) / 1.2); cd.style.boxShadow = '0 40px 120px -20px rgba(0,0,0,.8),0 0 0 6px rgba(245,192,42,.55),0 0 ' + (110 + 60 * Math.sin(g * Math.PI)) + 'px -10px rgba(245,192,42,.65)';
    }
    /* D: the 13 levels, from the bottom up */
    if (scene('D', t)) {
      var rows = document.querySelectorAll('#lad .r');
      for (var r = 0; r < rows.length; r++) { var k = +rows[r].dataset.k, t0 = k <= 4 ? 15.3 + (k - 1) * .2 : k === 5 ? 16.6 : 17.0 + (k - 6) * .11;
        rows[r].style.opacity = clamp((t - t0) / .2); rows[r].style.transform = 'translateX(' + (1 - eo((t - t0) / .4)) * (k % 2 ? -80 : 80) + 'px)'; }
      var nx = document.querySelector('#lad .r.next'); if (t > 16.6) nx.style.boxShadow = '0 0 ' + (30 + 20 * Math.sin(t * 6)) + 'px -4px rgba(255,154,46,.8)';
      rise($('#D .q'), t, 18.6, 30);
    }
    /* E: start early */
    if (scene('E', t)) {
      $('#E .big').style.transform = 'scale(' + (.8 + .2 * eb((t - 20.75) / .5)) + ')';
      rise($('#E .sub'), t, 21.2, 30); rise($('#E .one'), t, 21.9, 40); pop($('#E .gl'), t, 22.8, .8);
    }
    /* F: the call to action */
    if (scene('F', t)) {
      var ph = $('#phone'), e2 = eo((t - 24.8) / .7); ph.style.opacity = clamp((t - 24.8) / .3); ph.style.transform = 'translateY(' + (1 - e2) * 260 + 'px)';
      var sc = 30 * eo((t - 25.6) / 1.4); $('#pg').style.transform = 'translateY(' + (-sc) + 'px)';
      var tp = $('#tap'), tt = t - 27.0; tp.style.left = '540px'; tp.style.top = (486 + 622 - sc + (1 - e2) * 260) + 'px';
      tp.style.opacity = tt > 0 && tt < .7 ? (1 - tt / .7) : 0; tp.style.transform = 'scale(' + (tt > 0 ? .5 + tt * 1.6 : .5) + ')';
      rise($('#sig'), t, 25.8, 20);
    }
    $('#logo').style.opacity = 1 - clamp((t - 24.45) / .3);
    /* the pill: always on screen; bounce, shine, a pulse on the key moments */
    var pill = $('#pill'), pw = pill.firstElementChild.offsetWidth, pulse = 0;
    [6.6, 12.0, 22.8, 28.0].forEach(function (x) { var d = t - x; if (d > 0 && d < .5) pulse = Math.max(pulse, .09 * (1 - d / .5)); });
    pill.style.transform = 'translate(' + (-pw / 2) + 'px,-50%) scale(' + (1 + pulse + .015 * Math.sin(t * 3.2)) + ')';
    $('#pill .fing b').style.transform = 'translateX(' + (Math.sin(t * TAU * 1.2) * 10) + 'px)';
    var sh = ((t % 2.6) / 2.6) * 2.4 - 1.2; $('#pill .shine').style.transform = 'translateX(' + sh * 100 + '%)';
    var rp = $('#ripple'), rd = t - 28.0; rp.style.opacity = rd > 0 && rd < .8 ? (1 - rd / .8) * .9 : 0; rp.style.transform = 'scale(' + (rd > 0 ? 1 + rd * 14 : 1) + ')';
    [3.6, 10.2, 15.0, 20.6, 24.6].forEach(function (x) { var d = t - x; if (d >= 0 && d < .25) fl = Math.max(fl, .07 * (1 - d / .25)); });
    $('#flash').style.opacity = fl;
  }
  window.T = T; window.FPS = 30; window.seek = seek;
  window.CUES = { impact: [6.6], rise: [4.1], cta: [24.6] };
  window.ready = (document.fonts ? document.fonts.ready : Promise.resolve()).then(function () { return Promise.all(Array.prototype.map.call(document.images, function (im) { return im.decode ? im.decode().catch(function () {}) : 0; })); }).then(function () { seek(0); return true; });
})();
