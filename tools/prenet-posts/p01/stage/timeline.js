/* PRENET post 1 (3 Dec 2026): "11 days ago I joined something free. Since then 64,863 people joined after me."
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

  /* ---------------- scenes */
  var SC = { A: [0, 3.4], B: [3.4, 9.0], C: [9.0, 14.0], D: [14.0, 18.6], E: [18.6, 23.6], F: [23.6, 30.01] };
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

  var lineC = $('#line').getContext('2d'), qC = $('#q').getContext('2d');
  function fmt(n) { return Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ','); }

  function person(c, x, y, s, col, a, glow) {
    c.globalAlpha = a;
    if (glow) { c.drawImage(AM, x - 120 * s, y - 150 * s, 240 * s, 240 * s); }
    c.fillStyle = col;
    c.beginPath(); c.arc(x, y - 92 * s, 30 * s, 0, TAU); c.fill();
    c.beginPath(); var w = 46 * s, h = 70 * s, yy = y - 56 * s;
    c.moveTo(x - w, yy + h); c.lineTo(x - w, yy + 26 * s); c.quadraticCurveTo(x - w, yy, x - w + 26 * s, yy); c.lineTo(x + w - 26 * s, yy); c.quadraticCurveTo(x + w, yy, x + w, yy + 26 * s); c.lineTo(x + w, yy + h); c.closePath(); c.fill();
    c.globalAlpha = 1;
  }

  function seek(t) {
    drawSky(t);
    var fl = 0;
    /* A */
    if (scene('A', t)) { var since = $('#A .since'); since.style.opacity = clamp((t - 1.4) / .25); since.style.transform = 'scale(' + (.7 + .3 * eb((t - 1.4) / .45)) + ')'; }
    /* B */
    /* ME and the Global Line: on screen from the first frame (the thumbnail) until the queue */
    var me = $('#me'), meOut = clamp((t - 8.7) / .3), lc = $('#line');
    me.style.opacity = 1 - meOut; me.style.transform = 'scale(' + (1 + .04 * Math.sin(t * 3)) + ')'; lc.style.opacity = 1 - meOut;
    var k = eo((t - 3.8) / 2.8);
    if (t < 9.0) {
      var c = lineC; c.clearRect(0, 0, W, H);
      var top = 620, grow = t < 3.4 ? .22 + .1 * eo((t - 1.4) / .6) : .32 + .68 * eo((t - 3.4) / .8);
      var gr = c.createLinearGradient(0, top, 0, H); gr.addColorStop(0, 'rgba(245,192,42,.75)'); gr.addColorStop(1, 'rgba(245,192,42,0)');
      c.globalAlpha = t < 3.4 ? .35 : .55; c.strokeStyle = gr; c.lineWidth = 4; c.beginPath(); c.moveTo(540, top); c.lineTo(540, top + (H - top) * grow); c.stroke();
      if (t >= 3.4) { var speed = 180 + 520 * k, off = ((t - 3.4) * speed) % 46;
        for (var y = top + 20 + off; y < top + (H - top) * grow; y += 46) { var f = 1 - (y - top) / (H - top); c.globalAlpha = .25 + .55 * f; c.fillStyle = (Math.floor(y / 46) % 7 === 0) ? '#ffbf5e' : '#cfdcff'; c.beginPath(); c.arc(540, y, 5 + 5 * f, 0, TAU); c.fill(); } }
      c.globalAlpha = 1;
    }
    if (scene('B', t)) {
      var n = 64863 * (t < 3.8 ? 0 : k), nm = $('#B .num'); nm.textContent = fmt(Math.max(n, t < 3.8 ? 0 : 1)); nm.style.opacity = clamp((t - 3.75) / .15);
      var land = t - 6.6; $('#B .num').style.transform = 'scale(' + (land > 0 && land < .4 ? 1 + .08 * (1 - land / .4) : 1) + ')';
      if (land > 0 && land < .35) fl = .16 * (1 - land / .35);
      rise($('#B .lab'), t, 4.0, 50);
      var ch = $('#B .chip'); ch.dataset.base = 'translateX(-50%)'; rise(ch, t, 6.9, 30);
    }
    /* C: the queue grows behind ME */
    if (scene('C', t)) {
      var q = qC; q.clearRect(0, 0, W, H);
      var count = 2 + Math.floor(40 * eo((t - 9.4) / 3.0)), vx = 880, vy = 500, fx = 290, fy = 1020;
      for (var j = count - 1; j >= 0; j--) {
        var z = 1 + j * .3, s = 1 / z, py = vy + (fy - vy) / z, px = vx + (fx - vx) / z;
        var isMe = j === 1, appear = j < 2 ? 1 : clamp(((t - 9.4) * 13.3 - (j - 2)) / 1.2);
        person(q, px, py, s * 1.45, isMe ? '#f5c02a' : (j === 0 ? '#9fb3e0' : '#cfdcff'), (isMe ? 1 : (.22 + .7 * s)) * appear, isMe);
        if (isMe) { q.globalAlpha = 1; q.font = '900 34px Montserrat'; q.fillStyle = '#1b1300'; q.textAlign = 'center'; q.fillText('ME', px, py - 14 * s * 1.45); }
      }
      rise($('#C .s'), t, 10.2, 40); rise($('#C .n'), t, 11.8, 30);
    }
    /* D */
    if (scene('D', t)) { var li = document.querySelectorAll('#D li'); for (var m = 0; m < li.length; m++) { li[m].dataset.base = ''; pop(li[m], t, 15.0 + m * .6, .7); } rise($('#D .b'), t, 17.0, 40); }
    /* E */
    if (scene('E', t)) {
      var bg = $('#E .big'); bg.style.transform = 'scale(' + (.8 + .2 * eb((t - 18.75) / .5)) + ')';
      rise($('#E .sub'), t, 19.2, 30);
      var rows = document.querySelectorAll('#E .row'), W2 = [1, 8413 / 11466, 6194 / 11466];
      for (var r = 0; r < rows.length; r++) { var t0 = 19.6 + r * .3, e = eo((t - t0) / .5); rows[r].style.opacity = clamp((t - t0) / .25); rows[r].style.transform = 'translateX(' + (1 - e) * -120 + 'px)';
        rows[r].querySelector('.bar').style.width = (W2[r] * 100 * eo((t - t0 - .2) / .9)) + '%'; }
      var za = rows[1]; za.style.boxShadow = '0 0 ' + (50 + 30 * Math.sin(t * 5)) + 'px -6px rgba(245,192,42,.6)';
      rise($('#E .foot'), t, 21.4, 40);
    }
    /* F */
    if (scene('F', t)) {
      var ph = $('#phone'), e2 = eo((t - 23.8) / .7); ph.style.opacity = clamp((t - 23.8) / .3); ph.style.transform = 'translateY(' + (1 - e2) * 260 + 'px)';
      $('#pg').style.transform = 'translateY(' + (-30 * eo((t - 24.6) / 1.4)) + 'px)';
      var tp = $('#tap'), tt = t - 26.2; tp.style.left = '540px'; tp.style.top = (486 + 568 * 1.383 - 30 * eo((t - 24.6) / 1.4) * 1.383 + (1 - e2) * 260) + 'px';
      tp.style.opacity = tt > 0 && tt < .7 ? (1 - tt / .7) : 0; tp.style.transform = 'scale(' + (tt > 0 ? .5 + tt * 1.6 : .5) + ')';
      rise($('#sig'), t, 24.8, 20);
    }
    $('#logo').style.opacity = 1 - clamp((t - 23.45) / .3);
    /* the pill: always on screen; bounce, shine, a pulse on the taps */
    var pill = $('#pill'), pw = pill.firstElementChild.offsetWidth, pulse = 0;
    [6.6, 21.4, 27.2].forEach(function (x) { var d = t - x; if (d > 0 && d < .5) pulse = Math.max(pulse, .09 * (1 - d / .5)); });
    pill.style.transform = 'translate(' + (-pw / 2) + 'px,-50%) scale(' + (1 + pulse + .015 * Math.sin(t * 3.2)) + ')';
    $('#pill .fing b').style.transform = 'translateX(' + (Math.sin(t * TAU * 1.2) * 10) + 'px)';
    var sh = ((t % 2.6) / 2.6) * 2.4 - 1.2; $('#pill .shine').style.transform = 'translateX(' + sh * 100 + '%)';
    var rp = $('#ripple'), rd = t - 27.2; rp.style.opacity = rd > 0 && rd < .8 ? (1 - rd / .8) * .9 : 0; rp.style.transform = 'scale(' + (rd > 0 ? 1 + rd * 14 : 1) + ')';
    /* soft flashes on scene changes */
    [3.4, 9.0, 14.0, 18.6, 23.6].forEach(function (x) { var d = t - x; if (d >= 0 && d < .25) fl = Math.max(fl, .07 * (1 - d / .25)); });
    $('#flash').style.opacity = fl;
  }
  window.T = T; window.FPS = 30; window.seek = seek;
  window.CUES = { whoosh: [3.4, 9.0, 14.0, 18.6, 23.6], pop: [1.4, 3.5, 6.6, 10.2, 17.0, 21.4, 24.8], tick: [15.0, 15.6, 16.2, 19.6, 19.9, 20.2], click: [26.2, 27.2], impact: [6.6], rise: [3.8], cta: [23.6] };
  window.ready = (document.fonts ? document.fonts.ready : Promise.resolve()).then(function () { return Promise.all(Array.prototype.map.call(document.images, function (im) { return im.decode ? im.decode().catch(function () {}) : 0; })); }).then(function () { seek(0); return true; });
})();
