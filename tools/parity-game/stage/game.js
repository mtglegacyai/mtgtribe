/* "Everybody Sees The Game": the stage's clock. window.R(t) draws the frame at t seconds (30 fps) and resolves once every picture is
   decoded. Shots come from HeyGen (Kling 4.5: a release, c swish, d rim out; HeyGen Video 1: b suspense, e Papi with popcorn,
   f celebration), all from Parity's own picture. The music (HeyGen catalog, epic orchestral sports track b1923) starts at 13.75 s
   so its one second of silence lands on the freeze (7.0) and its big hit on "Not everybody sees the market." (8.68). */
(function () {
  'use strict';
  const $ = id => document.getElementById(id);
  const cl = (x, a, b) => Math.max(a, Math.min(b, x));
  const k = (t, a, b) => cl((t - a) / (b - a), 0, 1);               // 0..1 across [a,b]
  const eo = x => 1 - Math.pow(1 - x, 3);                            // ease out
  const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const eback = x => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };

  // the timeline (seconds); music beats at 9.33, 9.96, 10.42, 11.05, 11.68, 12.14, 12.77. Every line stays up long enough to read
  // (about 0.3 s a word); the music's calm part is extended in mix.py to the end card.
  const T = { B: 4.83, C: 6.13, FZ: 7.0, HIT: 8.68, BA: 9.33, BB: 9.96, S1: 10.42, S2: 11.05, S3: 11.68, IN: 12.77, F: 14.52,
              REW: 15.1, MISS: 15.65, SPLIT: 17.85, DIM: 19.05, M1: 22.1, M2: 25.4, E: 28.1, END: 31.8, TOTAL: 36.3 };
  const BUZZ = 4.10;                       // the shot clock turns red in shot a
  const BALL = { x: 440, y: 850 };         // the ball's centre in the freeze frame (shot c, 0.2 s), about 260 px across
  const FZSRC = 0.2;                       // shot c and d both start from Parity's hoop picture: the freeze is c at 0.2 s
  window.TL = { total: T.TOTAL };
  window.SFX = { T, BUZZ };

  /* ---------- video layers ---------- */
  const url = (c, i) => window.CLIP[c].dir + String(cl(i, 0, window.CLIP[c].n - 1) + 1).padStart(4, '0') + '.jpg';
  const pending = [];
  function setImg(img, src) { if (img.dataset.src !== src) { img.dataset.src = src; img.src = src; pending.push(img.decode().catch(() => {})); } }
  function show(layer, clip, s) {                           // blend the two frames around source time s
    const C = window.CLIP[clip], f = cl(s * C.fps, 0, C.n - 1), i = Math.floor(f), fr = f - i;
    const [a, b] = layer.querySelectorAll('img');
    setImg(a, url(clip, i)); setImg(b, url(clip, Math.min(i + 1, C.n - 1)));
    b.style.opacity = fr.toFixed(3);
  }
  function tf(el, s, tx, ty) { el.style.transform = `translate(${tx || 0}px,${ty || 0}px) scale(${s})`; }
  const vis = (el, on) => { el.style.display = on ? '' : 'none'; };
  const op = (el, o) => { el.style.opacity = (+o).toFixed(3); vis(el, o > 0.001); };

  /* ---------- words that rise in ---------- */
  function words(el, text) {
    el.innerHTML = text.split(' ').map(w => `<span class="w">${w}</span>`).join(' ');
    return [...el.querySelectorAll('.w')];
  }
  function rise(ws, t, t0, step, dur, out0, out1) {
    let any = 0;
    ws.forEach((w, i) => {
      const a = eo(k(t, t0 + i * step, t0 + i * step + dur)), o = out0 != null ? 1 - k(t, out0, out1) : 1, v = a * o;
      w.style.opacity = v.toFixed(3); w.style.transform = `translateY(${(1 - a) * 46}px)`; w.style.filter = `blur(${((1 - a) * 10).toFixed(1)}px)`;
      any = Math.max(any, v);
    });
    return any;
  }
  const t1 = $('t1'), t2 = $('t2');
  t1.innerHTML = '<span class="w">Everybody</span> <span class="w">sees</span><br><span class="w">the</span> <span class="w">game.</span>';
  t2.innerHTML = '<span class="w">Not</span> <span class="w">everybody</span><br><span class="w gold">sees</span> <span class="w gold">the</span> <span class="w gold">market.</span>';
  const W1 = [...t1.querySelectorAll('.w')], W2 = [...t2.querySelectorAll('.w')];
  function msg(id, a, b) {
    const m = $(id);
    return { el: m, a: words(m.querySelector('.l1'), a), b: words(m.querySelector('.l2'), b) };
  }
  const M1 = msg('m1', 'The opportunity isn\u2019t the score.', 'It\u2019s the gap between the prices.');
  const M2 = msg('m2', 'Gaps can close in milliseconds.', 'Parity\u2019s AI is built to spot them.');
  const M3 = msg('m3', 'Let the fans predict the outcome.', 'Let the AI find the inefficiencies.');

  /* ---------- Parity's mark for the end card: four squares fly in ---------- */
  const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
             'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
             'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
             'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
  const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'], PD = [[-1, -1], [1, -1], [-1, 1], [1, 1]];
  $('mk').innerHTML = '<svg viewBox="-4 -4 108 108" width="300" height="300">' + P.map((d, i) =>
    `<path id="q${i}" d="${d}" fill="${PC[i]}" ${i === 0 ? 'stroke="rgba(255,255,255,.3)" stroke-width="1.2"' : ''}/>`).join('') + '</svg>';

  /* ---------- film grain: four noise tiles ---------- */
  const tiles = [];
  for (let n = 0; n < 4; n++) {
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'), im = x.createImageData(256, 256);
    let seed = 1234 + n * 999; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let p = 0; p < im.data.length; p += 4) { const v = rnd() * 255; im.data[p] = im.data[p + 1] = im.data[p + 2] = v; im.data[p + 3] = 255; }
    x.putImageData(im, 0, 0); tiles.push(`url(${c.toDataURL()})`);
  }

  const main = $('main'), vtop = $('vtop'), vbot = $('vbot');
  const ring = $('ring'), ring2 = $('ring2'), la = $('la'), lb = $('lb'), pa = $('pa'), pb = $('pb');
  const ba = $('ba'), bb = $('bb'), sum = $('sum');

  /* ---------- the frame at t ---------- */
  window.R = function (t) {
    pending.length = 0;
    $('grain').style.backgroundImage = tiles[Math.floor(t * 30) % 4];
    let split = false, zoom = 1, ty = 0, tx = 0, dark = 0, tint = 0, btint = 0, flash = 0, black = 0;

    // 1. live: the release, the buzzer at 0.0 (4.10), the crowd holding its breath, the ball dropping in slow motion
    if (t < T.B) { show(main, 'a', t); zoom = 1 + 0.03 * k(t, 0, T.B); }
    else if (t < T.C) { show(main, 'b', 0.6 + (t - T.B)); zoom = 1.02 + 0.04 * k(t, T.B, T.C); }
    else if (t < T.FZ) { const u = k(t, T.C, T.FZ); show(main, 'c', FZSRC * eo(u)); zoom = 1 + 0.08 * eio(u); ty = 70 * eio(u); }
    // 2. the freeze: everybody sees the game; then the market appears over it
    else if (t < T.IN) {
      show(main, 'c', FZSRC); zoom = 1.08 + 0.1 * eio(k(t, T.FZ, T.IN)); ty = 70;
      dark = 0.18 * k(t, T.FZ, T.FZ + 0.15) + 0.22 * k(t, T.HIT - 0.2, T.HIT + 0.4); tint = k(t, T.FZ, T.FZ + 0.18); btint = k(t, T.BA - 0.3, T.BA + 0.3);
      main.style.filter = `contrast(1.06) saturate(${(1.06 - 0.5 * k(t, T.FZ, T.FZ + 0.4)).toFixed(3)})`;
    }
    // 3. the two endings: in (c, then the celebration f), rewind, miss (d)
    else if (t < T.F) { show(main, 'c', FZSRC + (t - T.IN)); zoom = 1.18 - 0.18 * eio(k(t, T.IN, T.IN + 0.7)); ty = 70 * (1 - eio(k(t, T.IN, T.IN + 0.7))); tint = 1 - k(t, T.IN, T.IN + 0.4) * 0.35; }
    else if (t < T.REW) { show(main, 'f', 0.5 + (t - T.F)); zoom = 1.02; tint = 0.65; }
    else if (t < T.MISS) {
      const u = k(t, T.REW, T.MISS);
      if (u < 0.27) show(main, 'f', 0.5 + (T.REW - T.F) * (1 - u / 0.27)); else show(main, 'c', FZSRC + (T.F - T.IN) * (1 - (u - 0.27) / 0.73));
      zoom = 1.02 + 0.06 * u; ty = 70 * u; tint = 0.65;
    }
    else if (t < T.SPLIT) { show(main, 'd', FZSRC + (t - T.MISS)); zoom = 1.08 - 0.08 * eo(k(t, T.MISS, T.MISS + 0.5)); ty = 70 * (1 - eo(k(t, T.MISS, T.MISS + 0.5))); tint = 0.65; }
    // 4. both at once
    else if (t < T.M1) {
      split = true; show(vtop, 'c', 1.0 + (t - T.SPLIT)); show(vbot, 'd', 0.7 + (t - T.SPLIT));
      dark = 0.62 * k(t, T.DIM, T.DIM + 0.35);
    }
    // 5. not the score (the fans celebrate), the gap (the wide shot's last frame, slowly closer)
    else if (t < T.M2) { show(main, 'f', 1.2 + (t - T.M1) * 0.7); zoom = 1.04 + 0.04 * k(t, T.M1, T.M2); dark = 0.6; }
    else if (t < T.E) { show(main, 'a', 4.95); zoom = 1.05 + 0.12 * k(t, T.M2, T.E); tx = (540 - 760) * 0.1 * k(t, T.M2, T.E); ty = (960 - 411) * 0.1 * k(t, T.M2, T.E); dark = 0.6; }
    // 6. Papi enjoys the game
    else if (t < T.END) { show(main, 'e', 0.3 + (t - T.E)); zoom = 1.02 + 0.05 * k(t, T.E, T.END); tint = k(t, T.E + 0.05, T.E + 0.4) * 0.9; }
    else { show(main, 'e', 0.3 + (T.END - T.E)); }

    if (!(t >= T.FZ && t < T.IN)) main.style.filter = '';
    vis(main, !split); vis($('htop'), split); vis($('hbot'), split); vis($('seam'), split);
    tf(main, zoom, tx, ty);
    if (split) { tf(vtop, 1.0); tf(vbot, 1.0); }

    // cuts and accents
    flash = Math.max(1 - k(t, T.FZ, T.FZ + 0.12), 0) * (t >= T.FZ ? 0.85 : 0) + (t >= T.HIT ? (1 - k(t, T.HIT, T.HIT + 0.1)) * 0.35 : 0)
          + (t >= T.MISS ? (1 - k(t, T.MISS, T.MISS + 0.08)) * 0.6 : 0);
    black = (t >= T.END - 0.2 && t < T.END + 0.2) ? 1 - Math.abs(t - T.END) / 0.2 : 0;
    op($('flash'), flash); op($('black'), black);
    op($('dark'), dark); op($('tint'), tint); op($('btint'), btint);

    // the live bug
    const bugO = t < T.FZ ? 1 - k(t, T.FZ - 0.15, T.FZ) : 0; op($('bug'), bugO);
    if (bugO) { $('bug').querySelector('.live i').style.opacity = (Math.floor(t * 2) % 2 ? 0.35 : 1); }

    // titles: Everybody sees the game. / Not everybody sees the market.
    const titlesOut = [T.IN - 0.25, T.IN];
    const v1 = rise(W1, t, T.FZ + 0.12, 0.09, 0.45, ...titlesOut); vis(t1, v1 > 0.001 && t < T.IN);
    const v2 = rise(W2, t, T.HIT, 0.08, 0.4, ...titlesOut); vis(t2, v2 > 0.001 && t < T.IN);
    const r1 = $('r1'); r1.style.top = '160px'; const rv = eo(k(t, T.FZ + 0.1, T.FZ + 0.5)) * (1 - k(t, ...titlesOut));
    r1.style.transform = `scaleX(${rv.toFixed(3)})`; vis(r1, rv > 0.001 && t < T.IN);

    // the ball ring and the two pointer lines
    const bx = 540 + (BALL.x - 540) * zoom + tx, by = 960 + (BALL.y - 960) * zoom + ty;
    const rgO = (t >= T.FZ && t < T.IN) ? k(t, T.FZ + 0.05, T.FZ + 0.3) * (1 - k(t, T.IN - 0.2, T.IN)) : 0;
    op(ring, rgO); op(ring2, rgO ? rgO * (1 - ((t - T.FZ) % 1.2) / 1.2) : 0);
    if (rgO) {
      const s2 = 1 + ((t - T.FZ) % 1.2) / 1.2 * 0.6;
      ring.style.left = (bx - 150) + 'px'; ring.style.top = (by - 150) + 'px';
      ring2.style.left = (bx - 150) + 'px'; ring2.style.top = (by - 150) + 'px'; ring2.style.transform = `scale(${s2.toFixed(3)})`;
    }
    const line = (ln, dot, x2, y2, t0) => {
      const u = eo(k(t, t0, t0 + 0.35)) * (1 - k(t, T.IN - 0.2, T.IN)), on = t >= t0 && t < T.IN && u > 0;
      vis(ln, on); vis(dot, on); if (!on) return;
      const sx = bx + (x2 - bx) * 0.22, sy = by + 150 * (y2 > by ? 1 : -1) * 0.88;
      ln.setAttribute('x1', sx); ln.setAttribute('y1', sy); ln.setAttribute('x2', sx + (x2 - sx) * u); ln.setAttribute('y2', sy + (y2 - sy) * u);
      dot.setAttribute('cx', x2); dot.setAttribute('cy', y2); dot.style.opacity = u;
    };
    line(la, pa, 305, 1130, T.BA - 0.05); line(lb, pb, 775, 1130, T.BB - 0.05);

    // the boards, on the beats
    const board = (el, t0) => {
      const u = k(t, t0, t0 + 0.32), out = 1 - k(t, T.IN - 0.25, T.IN), o = u * out;
      op(el, t < T.IN ? o : 0); if (o) el.style.transform = `translateY(${((1 - eback(u)) * 90).toFixed(1)}px) scale(${(0.9 + 0.1 * eback(u)).toFixed(3)})`;
    };
    board(ba, T.BA); board(bb, T.BB);
    const sO = k(t, T.S1, T.S1 + 0.25) * (1 - k(t, T.IN - 0.25, T.IN)); op(sum, t < T.IN ? sO : 0);
    if (sO) {
      sum.style.transform = `translateY(${((1 - eo(k(t, T.S1, T.S1 + 0.3))) * 60).toFixed(1)}px)`;
      $('s1').style.opacity = 1; $('s2').style.opacity = k(t, T.S2, T.S2 + 0.2); $('s3').style.opacity = k(t, T.S3, T.S3 + 0.2);
      $('s3').style.transform = `scale(${(1 + 0.12 * Math.max(0, Math.sin(Math.PI * k(t, T.S3, T.S3 + 0.35))) + (t > T.S3 + 0.4 ? 0.04 * Math.sin((t - T.S3) * 6) : 0)).toFixed(3)})`;
    }

    // the endings
    const oc = (id, pay, t0, t1) => {
      const u = eback(k(t, t0, t0 + 0.3)), o = k(t, t0, t0 + 0.15) * (1 - k(t, t1 - 0.15, t1));
      op($(id), t >= t0 && t < t1 ? o : 0); if (o) $(id).style.transform = `scale(${(0.7 + 0.3 * u).toFixed(3)})`;
      const p = k(t, t0 + 0.35, t0 + 0.6) * (1 - k(t, t1 - 0.15, t1));
      op($(pay), t >= t0 && t < t1 ? p : 0); if (p) $(pay).style.transform = `translateY(${((1 - eo(k(t, t0 + 0.35, t0 + 0.65))) * 40).toFixed(1)}px)`;
    };
    oc('ocin', 'payin', T.IN + 1.0, T.REW); oc('ocmiss', 'paymiss', T.MISS + 1.0, T.SPLIT);
    const rw = t >= T.REW && t < T.MISS; op($('rew'), rw ? 1 : 0); op($('rewic'), rw ? (Math.floor(t * 8) % 2 ? 0.55 : 1) : 0);
    if (rw) main.style.filter = 'contrast(1.2) saturate(0.4) hue-rotate(-12deg) blur(1px)';
    const tg = split ? k(t, T.SPLIT + 0.1, T.SPLIT + 0.35) * (1 - k(t, T.DIM, T.DIM + 0.3)) : 0; op($('ttop'), tg); op($('tbot'), tg);
    const eO = split ? k(t, T.DIM + 0.1, T.DIM + 0.45) * (1 - k(t, T.M1 - 0.2, T.M1)) : 0; op($('either'), eO);
    if (eO) $('either').style.transform = `translateY(${((1 - eo(k(t, T.DIM + 0.1, T.DIM + 0.5))) * 50).toFixed(1)}px)`;

    // the messages
    const showMsg = (M, t0, t1) => {
      const on = t >= t0 - 0.01 && t < t1; vis(M.el, on); if (!on) return;
      rise(M.a, t, t0 + 0.08, 0.07, 0.4, t1 - 0.22, t1); rise(M.b, t, t0 + 0.45, 0.06, 0.4, t1 - 0.22, t1);
    };
    showMsg(M1, T.M1, T.M2); showMsg(M2, T.M2, T.E); showMsg(M3, T.E, T.END);
    const gO = (t >= T.M1 && t < T.E) ? k(t, T.M1 + 1.2, T.M1 + 1.5) * (1 - k(t, T.E - 0.2, T.E)) : 0; op($('gap'), gO);
    if (gO) {
      const g = $('gap'), fill = g.querySelector('.fill'), hole = g.querySelector('.hole'), scan = g.querySelector('.scan');
      const close = eio(k(t, T.M2 + 1.75, T.M2 + 1.95));                    // the gap closes right after the scan finds it
      fill.style.width = (96 + 4 * close) + '%'; hole.style.width = (4 * (1 - close)) + '%';
      const sc = k(t, T.M2 + 0.9, T.M2 + 1.6); scan.style.opacity = (sc > 0 && sc < 1) ? 1 : 0; scan.style.left = (sc * 100) + '%';
      const found = k(t, T.M2 + 1.55, T.M2 + 1.65) * (1 - close);
      hole.style.boxShadow = `0 0 ${30 + 50 * found}px rgba(255,213,107,${0.9})`;
      g.querySelector('.gl').textContent = close > 0.5 ? 'Gap closed' : (found > 0.5 ? 'Gap spotted: 4\u00a2' : 'The gap: 4\u00a2');
    }

    // the end card
    const endO = k(t, T.END, T.END + 0.25); op($('end'), endO);
    if (endO) {
      P.forEach((d, i) => {
        const u = eback(k(t, T.END + 0.1 + i * 0.08, T.END + 0.55 + i * 0.08)), q = $('q' + i);
        q.setAttribute('transform', `translate(${(1 - u) * PD[i][0] * 60} ${(1 - u) * PD[i][1] * 60}) rotate(${(1 - u) * 25 * PD[i][0]} 50 50)`);
        q.style.opacity = k(t, T.END + 0.1 + i * 0.08, T.END + 0.3 + i * 0.08);
      });
      const e = $('end'), w = e.querySelector('.word'), tg2 = e.querySelector('.tag'), cta = e.querySelector('.cta'), rk = e.querySelector('.risk'), halo = e.querySelector('.halo');
      const wu = eo(k(t, T.END + 0.55, T.END + 0.95)); w.style.opacity = wu; w.style.transform = `translateY(${(1 - wu) * 30}px)`;
      const tu = eo(k(t, T.END + 0.85, T.END + 1.25)); tg2.style.opacity = tu; tg2.style.transform = `translateY(${(1 - tu) * 30}px)`;
      const cu = eback(k(t, T.END + 1.25, T.END + 1.6)); cta.style.opacity = k(t, T.END + 1.25, T.END + 1.4);
      cta.style.transform = `scale(${(0.85 + 0.15 * cu + (t > T.END + 1.8 ? 0.015 * Math.sin((t - T.END) * 5) : 0)).toFixed(3)})`;
      rk.style.opacity = k(t, T.END + 1.5, T.END + 1.8); halo.style.opacity = 0.6 + 0.4 * Math.sin((t - T.END) * 2.2);
    }
    return Promise.all(pending);
  };

  document.fonts.ready.then(() => { window.READY = true; });
  window.READY = document.fonts.ready.then(() => window.R(0));
})();
