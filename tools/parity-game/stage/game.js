/* "Everybody Sees The Game", narrated: the stage's clock. window.R(t) draws the frame at t seconds (30 fps) and resolves once every
   picture is decoded. The cues (window.TT) come from timeline.py: the first 9.4 s are locked to the music (the freeze on its silence,
   the big hit on "But not everybody sees the market"), then each board, ending, message and the call to action appears on its word.
   Five sizes (stage.html?f=916|45|23|11|169): the titles and boards live on one 1080x1920 plane (#ui) that FMT scales and places;
   the footage is framed per size around its subject (fy), and the gold ring follows the ball in every size. window.QA() lists any
   text that leaves its box or the frame. Shots: Kling 4.5 (a release, c swish, d rim out), HeyGen Video 1 (b suspense, e Papi, f fans). */
(function () {
  'use strict';
  const $ = id => document.getElementById(id);
  const cl = (x, a, b) => Math.max(a, Math.min(b, x));
  const k = (t, a, b) => cl((t - a) / (b - a), 0, 1);
  const eo = x => 1 - Math.pow(1 - x, 3);
  const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const eback = x => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  const lerp = (a, b, u) => a + (b - a) * u;

  const VARIANT = new URLSearchParams(location.search).get('v') || '';   // 'mtg': MTG's own cut, his address on the button (timeline-mtg.js)
  const OWN = VARIANT === 'mtg' || VARIANT === 'site';   // 'site': the cut on MTG's page itself (no address: the viewer is there)   // MTG's own end card; 'tiktok': Link In Bio instead of his address (TikTok's rules)
  const T = new Proxy(VARIANT === 'mtg' ? window.TT_MTG : VARIANT === 'site' ? window.TT_SITE : window.TT, { get: (o, k) => {        // a missing cue stops the render (18 Dec: a lost T2B hid a title line silently)
    if (typeof k === 'string' && /^[A-Z]/.test(k) && !(k in o)) throw new Error('timeline.js has no cue ' + k); return o[k]; } });
  const FZSRC = 0.2, BALL = { x: 440, y: 850 }, BALLD = 260;
  const CROP = { a: 820, b: 760, c: 1000, d: 1000, e: 1150, f: 800, a2: 700, s1: 700 };
  const FMTS = {
    // fz: the freeze's slow push-in, ring: the ring's size against the ball, over: the plane's positions that differ in a size
    916: { W: 1080, H: 1920, view: [0, 0, 1080, 1920], ui: [1, 0, 0], end: [1, 0, 0], endm: [1, 0, -33], split: 'v', bug: [56, 96, 1], ballY: 882, fz: [1.08, 1.18], ring: 1.15 },
    45:  { W: 1080, H: 1350, view: [0, 0, 1080, 1350], ui: [0.8, 108, 0], end: [1, 0, -310], endm: [0.95, 27, -268], split: 'v', bug: [40, 40, 0.85], fy: CROP, ballY: 752, fz: [1.0, 1.06], ring: 1.06,
           over: { ba: 1160, bb: 1160, sum: 1455, m3: 1130, m4: 1130 }, msgLow: true },
    23:  { W: 1000, H: 1500, view: [0, 0, 1000, 1500], ui: [0.8, 68, 0], end: [0.92, 3, -156], endm: [0.92, 3.2, -163.6], split: 'v', bug: [36, 40, 0.82], fy: CROP, ballY: 752, fz: [1.0, 1.06], ring: 1.06,
           over: { ba: 1160, bb: 1160, sum: 1455, m3: 1130, m4: 1130 }, msgLow: true },
    11:  { W: 1080, H: 1080, view: [0, 0, 1080, 1080], ui: [0.66, 183.6, 0], end: [0.86, 76, -307], endm: [0.76, 129.6, -214.7], split: 'v', bug: [34, 34, 0.75], fy: Object.assign({}, CROP, { a: 760 }), ballY: 612,
           fz: [1.0, 1.04], ring: 1.04, over: { t1: 150, r1: 118, t2: 410, ba: 1185, bb: 1185, sum: 1478, m3: 1120, m4: 1120 }, msgLow: true },
    169: { W: 1920, H: 1080, view: [150, 0, 607.5, 1080], ui: [0.7, 960, 0], end: [0.86, 496, -307], endm: [1, 0, 0], endWide: true, split: 'h', bug: [174, 26, 0.75], ballY: 600, bg: true, fz: [1.08, 1.18], ring: 1.15 },
  };
  const F = new URLSearchParams(location.search).get('f') || '916', FM = FMTS[F];
  window.FMT = { f: F, W: FM.W, H: FM.H };
  window.TL = { total: T.TOTAL };
  window.SFX = { T };
  const V = { x: FM.view[0], y: FM.view[1], w: FM.view[2], h: FM.view[3] };
  const [UK, UX, UY] = FM.ui;
  const px = (el, x, y, w, h) => { el.style.left = x + 'px'; el.style.top = y + 'px'; if (w != null) { el.style.width = w + 'px'; el.style.height = h + 'px'; } };
  document.body.style.width = FM.W + 'px'; document.body.style.height = FM.H + 'px';
  px($('stage'), 0, 0, FM.W, FM.H); px($('view'), V.x, V.y, V.w, V.h); px($('panel'), V.x, V.y, V.w, V.h);
  $('ui').style.transform = `translate(${UX}px,${UY}px) scale(${UK})`;
  const EP = OWN ? FM.endm : FM.end;   // MTG's end card is taller (four fingers around the button): its own fit per size
  $('endui').style.transform = `translate(${EP[1]}px,${EP[2]}px) scale(${EP[0]})`;
  const bug = $('bug'); px(bug, FM.bug[0], FM.bug[1]); bug.style.transform = `scale(${FM.bug[2]})`;
  const HALF = FM.split === 'v'
    ? [{ x: V.x, y: V.y, w: V.w, h: V.h / 2 }, { x: V.x, y: V.y + V.h / 2, w: V.w, h: V.h / 2 }]
    : [{ x: 0, y: 0, w: FM.W / 2, h: FM.H }, { x: FM.W / 2, y: 0, w: FM.W / 2, h: FM.H }];
  px($('htop'), HALF[0].x, HALF[0].y, HALF[0].w, HALF[0].h); px($('hbot'), HALF[1].x, HALF[1].y, HALF[1].w, HALF[1].h);
  if (FM.split === 'v') px($('seam'), V.x, V.y + V.h / 2 - 8, V.w, 16); else px($('seam'), FM.W / 2 - 8, 0, 16, FM.H);
  [['ttop', 0], ['tbot', 1]].forEach(([id, i]) => { const el = $(id); px(el, HALF[i].x + 36, HALF[i].y + 36); el.style.transform = `scale(${FM.bug[2]})`; });

  /* ---------- footage ---------- */
  const url = (c, i) => window.CLIP[c].dir + String(cl(i, 0, window.CLIP[c].n - 1) + 1).padStart(4, '0') + '.jpg';
  const pending = [];
  function setImg(img, src) { if (img.dataset.src !== src) { img.dataset.src = src; img.src = src; pending.push(img.decode().catch(() => {})); } }
  function show(layer, clip, s) {
    const C = window.CLIP[clip], f = cl(s * C.fps, 0, C.n - 1), i = Math.floor(f), fr = f - i;
    const [a, b] = layer.querySelectorAll('img');
    setImg(a, url(clip, i)); setImg(b, url(clip, Math.min(i + 1, C.n - 1))); b.style.opacity = fr.toFixed(3);
  }
  const cover = r => Math.max(r.w / 1080, r.h / 1920);
  function place(r, zoom, fx, fy, sx, sy) {               // footage point (fx,fy) at screen (sx,sy), kept covering the box r
    const S = cover(r) * zoom;
    return { S, X: cl(sx - S * fx, r.x + r.w - 1080 * S, r.x), Y: cl(sy - S * fy, r.y + r.h - 1920 * S, r.y) };
  }
  const mix = (p, q, u) => ({ S: lerp(p.S, q.S, u), X: lerp(p.X, q.X, u), Y: lerp(p.Y, q.Y, u) });
  const apply = (el, r, p) => { el.style.transform = `translate(${(p.X - r.x).toFixed(2)}px,${(p.Y - r.y).toFixed(2)}px) scale(${p.S.toFixed(5)})`; };
  let vcx = V.x + V.w / 2; const vcy = V.y + V.h / 2;
  const VX0 = V.x, VXC = (FM.W - V.w) / 2;                  // 16:9: the picture sits in the middle while the right side has no words, then glides left at the freeze
  function slide(t) {
    if (!FM.bg) return;
    V.x = lerp(VXC, VX0, eio(k(t, T.FZ - 0.7, T.FZ + 0.1))); vcx = V.x + V.w / 2;
    px($('view'), V.x, V.y, V.w, V.h); px($('panel'), V.x, V.y, V.w, V.h); px(bug, V.x + FM.bug[0] - VX0, FM.bug[1]);
  }
  const dflt = (clip, z) => place(V, z, 540, FM.fy ? FM.fy[clip] : 960, vcx, vcy);
  const frz = z => place(V, z, 540, BALL.y, vcx, FM.ballY);
  const [Z0, Z1] = FM.fz;
  Object.entries(FM.over || {}).forEach(([id, top]) => { $(id).style.top = top + 'px'; });

  /* ---------- words ---------- */
  const vis = (el, on) => { el.style.display = on ? '' : 'none'; };
  const op = (el, o) => { el.style.opacity = (+o).toFixed(3); vis(el, o > 0.001); };
  function words(el, text) { el.innerHTML = text.split(' ').map(w => `<span class="w">${w}</span>`).join(' '); return [...el.querySelectorAll('.w')]; }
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
  const msg = (id, a, b) => { const m = $(id); return { el: m, a: words(m.querySelector('.l1'), a), b: words(m.querySelector('.l2'), b) }; };
  const M1 = msg('m1', 'The opportunity is the gap between the prices.', 'Not the outcome of the game.');
  const M2 = msg('m2', 'Gaps can close in milliseconds.', 'That\u2019s where Parity comes in.');
  const M3 = msg('m3', 'Let the fans predict the outcome.', 'Let the AI find the inefficiencies.');
  const M4 = msg('m4', 'And Papi?', 'Papi can enjoy the game.');
  ['st1', 'st2', 'st3'].forEach((id, i) => { $(id).querySelector('i').dataset.n = String(i + 1); });
  const PAPI_B = { x: 200, y: 650 }, PAPI_E = { x: 300, y: 800 };   // Papi's head in shot b (top) and shot e (centre)

  /* ---------- Parity's mark ---------- */
  const P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
             'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
             'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
             'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z'];
  const PC = ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'], PD = [[-1, -1], [1, -1], [-1, 1], [1, 1]];
  $('mk').innerHTML = '<svg viewBox="-4 -4 108 108" width="300" height="300">' + P.map((d, i) =>
    `<path id="q${i}" d="${d}" fill="${PC[i]}" ${i === 0 ? 'stroke="rgba(255,255,255,.3)" stroke-width="1.2"' : ''}/>`).join('') + '</svg>';

  /* ---------- film grain ---------- */
  const tiles = [];
  for (let n = 0; n < 4; n++) {
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'), im = x.createImageData(256, 256);
    let seed = 1234 + n * 999; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let p = 0; p < im.data.length; p += 4) { const v = rnd() * 255; im.data[p] = im.data[p + 1] = im.data[p + 2] = v; im.data[p + 3] = 255; }
    x.putImageData(im, 0, 0); tiles.push(`url(${c.toDataURL()})`);
  }

  const main = $('main'), vtop = $('vtop'), vbot = $('vbot'), vbg = $('vbg');
  const ring = $('ring'), ring2 = $('ring2'), la = $('la'), lb = $('lb'), pa = $('pa'), pb = $('pb');
  const ba = $('ba'), bb = $('bb'), sum = $('sum'), gap = $('gap');
  const ED = $('endui'), tagE = ED.querySelector('.tag'), finE = ED.querySelector('.fin');
  const FG = [...ED.querySelectorAll('.fg')].map(el => ({ el, d: { up: [0, 1], dn: [0, -1], lt: [1, 0], rt: [-1, 0] }[el.classList[1]] }));   // each one's way to the button
  if (OWN) {                                        // MTG, 18 Dec 2026: "put my URL mtgtribe.com/parity ... on the CTA button"
    ED.classList.add('mtg'); if (FM.endWide) ED.classList.add('wide');   // 16:9: the landscape card (stage.html), not the tall one scaled down
    ED.querySelector('.cta').lastChild.textContent = 'mtgtribe.com/parity';   // never 'Link In Bio' (MTG, 19 Dec 2026)
    ED.querySelector('.who').textContent = 'Claim your invitation today';
    if (VARIANT === 'site') {                       // MTG, 19 Dec 2026: the viewer is already on his page: the page's own Join button, register, the minimum
      ED.classList.add('site'); ED.querySelector('.cta').lastChild.textContent = 'Join Parity Now';
      ED.querySelector('.who').textContent = 'Register and create your account';
      ED.querySelector('.inv span').textContent = 'YOUR INVITATION IS RIGHT HERE';
    }
  }

  window.R = function (t) {
    pending.length = 0; slide(t);
    $('grain').style.backgroundImage = tiles[Math.floor(t * 30) % 4];
    let split = false, p = null, clip = null, src = 0, dark = 0, tint = 0, btint = 0;
    main.style.filter = 'contrast(1.06) saturate(1.06)';

    // 1. live: the release (gentle slow motion), the buzzer, the crowd holding its breath, the ball slowing into the freeze
    if (t < T.B) { clip = 'a'; src = t * T.A_RATE; p = dflt('a', 1 + 0.03 * k(t, 0, T.B)); }
    else if (t < T.BC) { clip = 's1'; src = (t - T.B) * 0.75; p = dflt('s1', 1.02 + 0.03 * k(t, T.B, T.BC)); }
    else if (t < T.C) { clip = 'b'; src = 0.4 + (t - T.BC) * 0.7; p = dflt('b', 1.02 + 0.05 * k(t, T.BC, T.C)); }
    else if (t < T.FZ) { const u = k(t, T.C, T.FZ); clip = 'c'; src = FZSRC * eo(u); p = mix(dflt('c', 1), frz(Z0), eio(u)); }
    // 2. the freeze, then the market over it
    else if (t < T.IN) {
      clip = 'c'; src = FZSRC; p = frz(Z0 + (Z1 - Z0) * eio(k(t, T.FZ, T.IN)));
      dark = 0.18 * k(t, T.FZ, T.FZ + 0.15) + 0.22 * k(t, T.HIT - 0.2, T.HIT + 0.4); tint = k(t, T.FZ, T.FZ + 0.18); btint = k(t, T.PM - 0.3, T.PM + 0.3);
      main.style.filter = `contrast(1.06) saturate(${(1.06 - 0.5 * k(t, T.FZ, T.FZ + 0.4)).toFixed(3)})`;
    }
    // 3. the two endings
    else if (t < T.F) { clip = 'c'; src = FZSRC + (t - T.IN); p = mix(frz(Z1), dflt('c', 1), eio(k(t, T.IN, T.IN + 0.7))); tint = 1 - k(t, T.IN, T.IN + 0.4) * 0.35; }
    else if (t < T.REW) { clip = 'f'; src = 0.5 + (t - T.F); p = dflt('f', 1.02); tint = 0.65; }
    else if (t < T.MISS) {
      const u = k(t, T.REW, T.MISS);
      if (u < 0.27) { clip = 'f'; src = 0.5 + (T.REW - T.F) * (1 - u / 0.27); } else { clip = 'c'; src = FZSRC + (T.F - T.IN) * (1 - (u - 0.27) / 0.73); }
      p = mix(dflt(clip, 1.02), frz(Z0), u); tint = 0.65;
      main.style.filter = 'contrast(1.2) saturate(0.4) hue-rotate(-12deg) blur(1px)';
    }
    else if (t < T.SPLIT) { clip = 'd'; src = FZSRC + (t - T.MISS); p = mix(frz(Z0), dflt('d', 1), eo(k(t, T.MISS, T.MISS + 0.5))); tint = 0.65; }
    // 4. both at once
    else if (t < T.M1) {
      split = true;
      const s = Math.min(t - T.SPLIT, T.DIM - T.SPLIT) + Math.max(0, t - T.DIM) * 0.45;
      show(vtop, 'c', 1.0 + s); show(vbot, 'd', 0.7 + s);
      HALF.forEach((r, i) => apply(i ? vbot : vtop, r, place(r, 1, 540, 1000, r.x + r.w / 2, r.y + r.h / 2)));
      dark = 0.62 * k(t, T.DIM, T.DIM + 0.35);
    }
    // 5. not the score (the fans), the gap (the wide shot's last frame, slowly closer to the ball)
    else if (t < T.M2) { clip = 'f'; src = 1.2 + (t - T.M1) * 0.7; p = dflt('f', 1.04 + 0.04 * k(t, T.M1, T.M2)); dark = 0.6; }
    else if (t < T.E) {
      const u = k(t, T.M2, T.E), fy0 = FM.fy ? FM.fy.a2 : 960; clip = 'a'; src = 4.95;
      p = place(V, 1.05 + 0.12 * u, 540 + 66 * u, fy0 + (411 - fy0) * 0.3 * u, vcx, vcy); dark = 0.6;
    }
    // 6. Papi enjoys the game
    else { clip = 'e'; src = 0.1 + (Math.min(t, T.END) - T.E) * Math.min(1, 4.9 / (T.END - T.E)); p = dflt('e', 1.02 + 0.05 * k(t, T.E, T.END)); const sh = t < T.END ? k(t, T.E + 0.05, T.E + 0.4) * 0.9 : 0; if (FM.msgLow) btint = sh; else tint = sh; }

    if (!split) { show(main, clip, src); apply(main, V, p); }
    vis($('view'), !split); vis($('htop'), split); vis($('hbot'), split); vis($('seam'), split);
    vis($('bgv'), !!FM.bg && !split); vis($('panel'), !!FM.bg && !split && t < T.END);
    if (FM.bg && !split) { show(vbg, clip, src); apply(vbg, { x: 0, y: 0, w: FM.W, h: FM.H }, place({ x: 0, y: 0, w: FM.W, h: FM.H }, 1.1, 540, 960, FM.W / 2, FM.H / 2)); }

    const flash = (t >= T.FZ ? (1 - k(t, T.FZ, T.FZ + 0.12)) * 0.85 : 0) + (t >= T.HIT ? (1 - k(t, T.HIT, T.HIT + 0.1)) * 0.35 : 0)
                + (t >= T.MISS ? (1 - k(t, T.MISS, T.MISS + 0.08)) * 0.6 : 0);
    const black = (t >= T.END - 0.2 && t < T.END + 0.2) ? 1 - Math.abs(t - T.END) / 0.2 : 0;
    op($('flash'), flash); op($('black'), black); op($('dark'), dark); op($('tint'), tint); op($('btint'), btint);

    const bugO = t < T.FZ ? 1 - k(t, T.FZ - 0.15, T.FZ) : 0; op(bug, bugO);
    if (bugO) bug.querySelector('.live i').style.opacity = (Math.floor(t * 2) % 2 ? 0.35 : 1);

    // titles: Everybody sees the game. / Not everybody sees the market. (line two on the spoken "sees")
    const out = [T.IN - 0.25, T.IN];
    const v1 = rise(W1, t, T.FZ + 0.12, 0.09, 0.45, ...out); vis(t1, v1 > 0.001 && t < T.IN);
    const v2a = rise(W2.slice(0, 2), t, T.T2A, 0.12, 0.4, ...out), v2b = rise(W2.slice(2), t, T.T2B, 0.08, 0.4, ...out);
    vis(t2, Math.max(v2a, v2b) > 0.001 && t < T.IN);
    const rv = eo(k(t, T.FZ + 0.1, T.FZ + 0.5)) * (1 - k(t, ...out)); $('r1').style.transform = `scaleX(${rv.toFixed(3)})`; vis($('r1'), rv > 0.001 && t < T.IN);

    // the ring follows the ball in every size; the lines run from it to the boards
    const pmGap = t < T.PM ? 1 - k(t, T.PM - 0.25, T.PM) : k(t, T.BD - 0.3, T.BD);   // the ring steps aside for the prediction market card
    const rgO = (t >= T.FZ && t < T.IN) ? k(t, T.FZ + 0.05, T.FZ + 0.3) * (1 - k(t, T.IN - 0.2, T.IN)) * pmGap : 0;
    op(ring, rgO); op(ring2, rgO ? rgO * (1 - ((t - T.FZ) % 1.2) / 1.2) : 0);
    let bu = null;
    if (rgO) {
      const bx = (p.X + p.S * BALL.x - UX) / UK, by = (p.Y + p.S * BALL.y - UY) / UK, d = FM.ring * BALLD * p.S / UK;
      bu = { x: bx, y: by, r: d / 2 };
      [ring, ring2].forEach(el => px(el, bx - d / 2, by - d / 2, d, d));
      ring2.style.transform = `scale(${(1 + ((t - T.FZ) % 1.2) / 1.2 * 0.6).toFixed(3)})`;
    }
    const line = (ln, dot, el, t0) => {
      const u = eo(k(t, t0, t0 + 0.35)) * (1 - k(t, T.IN - 0.2, T.IN)), on = !!bu && t >= t0 && t < T.IN && u > 0;
      vis(ln, on); vis(dot, on); if (!on) return;
      const cs = getComputedStyle(el), x2 = parseFloat(cs.left) + parseFloat(cs.width) / 2, y2 = parseFloat(cs.top), dx = x2 - bu.x, dy = y2 - bu.y, L = Math.hypot(dx, dy);  // the layout's own numbers: right even before the board shows
      const sx = bu.x + dx / L * bu.r * 1.04, sy = bu.y + dy / L * bu.r * 1.04;
      ln.setAttribute('x1', sx); ln.setAttribute('y1', sy); ln.setAttribute('x2', sx + (x2 - sx) * u); ln.setAttribute('y2', sy + (y2 - sy) * u);
      dot.setAttribute('cx', x2); dot.setAttribute('cy', y2); dot.style.opacity = u;
    };
    line(la, pa, ba, T.BA - 0.05); line(lb, pb, bb, T.BB - 0.05);

    // the boards and the total, on the spoken words
    const board = (el, t0) => {
      const u = k(t, t0, t0 + 0.32), o = u * (1 - k(t, T.IN - 0.25, T.IN));
      op(el, t < T.IN ? o : 0); if (o) el.style.transform = `translateY(${((1 - eback(u)) * 90).toFixed(1)}px) scale(${(0.9 + 0.1 * eback(u)).toFixed(3)})`;
    };
    board(ba, T.BA); board(bb, T.BB);
    const sO = k(t, T.S1, T.S1 + 0.25) * (1 - k(t, T.IN - 0.25, T.IN)); op(sum, t < T.IN ? sO : 0);
    if (sO) {
      sum.style.transform = `translateY(${((1 - eo(k(t, T.S1, T.S1 + 0.3))) * 60).toFixed(1)}px)`;
      $('s2').style.opacity = k(t, T.S2, T.S2 + 0.2); $('s3').style.opacity = k(t, T.S3, T.S3 + 0.2);
      $('s3').style.transform = `scale(${(1 + 0.12 * Math.max(0, Math.sin(Math.PI * k(t, T.S3, T.S3 + 0.35))) + (t > T.S3 + 0.4 ? 0.04 * Math.sin((t - T.S3) * 6) : 0)).toFixed(3)})`;
    }

    // what a prediction market is (three lines, each on its word)
    const pmO = (t >= T.PM - 0.05 && t < T.BD) ? k(t, T.PM - 0.05, T.PM + 0.3) * (1 - k(t, T.BD - 0.3, T.BD)) : 0; op($('pm'), pmO);
    if (pmO) {
      $('pm').style.transform = `translateY(${((1 - eo(k(t, T.PM - 0.05, T.PM + 0.35))) * 60).toFixed(1)}px)`;
      [['pm1', T.PM1], ['pm2', T.PM2], ['pm3', T.PM3]].forEach(([id, t0]) => { const u = k(t, t0 - 0.1, t0 + 0.25), el = $(id);
        el.style.opacity = (0.22 + 0.78 * u).toFixed(3); el.style.transform = `translateX(${((1 - eo(u)) * 24).toFixed(1)}px)`; });
    }
    // Papi's name tags, pointing at him (shot b: above his head; shot e: below it, clear of the words at the top)
    const tagAt = (el, on, head, below) => {
      if (!on || !p) { vis(el, false); return null; }
      const hx = (p.X + p.S * head.x - UX) / UK, hy = (p.Y + p.S * head.y - UY) / UK;
      el.style.left = (below ? hx - 330 : hx - 40) + 'px'; el.style.top = (below ? hy + 170 : hy - 70 - 134) + 'px';
      return { hx, hy, ax: below ? hx - 330 + 150 : hx, ay: below ? hy + 170 : hy - 70 };
    };
    const p1 = (t >= T.PAPI1 - 0.05 && t < T.C) ? k(t, T.PAPI1 - 0.05, T.PAPI1 + 0.25) * (1 - k(t, T.C - 0.25, T.C)) : 0;
    const p2 = 0;   // in shot e the words "And Papi? Papi can enjoy the game." name him: no second tag over his face
    const g1 = tagAt($('papi1'), p1 > 0, PAPI_B, false), g2 = tagAt($('papi2'), p2 > 0, PAPI_E, true), g = g1 || g2, po = Math.max(p1, p2);
    op($('papi1'), p1); op($('papi2'), p2);
    vis($('lp'), !!g); vis($('pp'), !!g);
    if (g) {
      $('lp').setAttribute('x1', g.ax); $('lp').setAttribute('y1', g.ay); $('lp').setAttribute('x2', g.hx); $('lp').setAttribute('y2', g.hy + (g2 ? 60 : -10));
      $('pp').setAttribute('cx', g.hx); $('pp').setAttribute('cy', g.hy + (g2 ? 60 : -10)); $('lp').style.opacity = po; $('pp').style.opacity = po;
    }

    // the endings
    const oc = (id, t0, t1) => {
      const u = eback(k(t, t0, t0 + 0.3)), o = k(t, t0, t0 + 0.15) * (1 - k(t, t1 - 0.15, t1));
      op($(id), t >= t0 && t < t1 ? o : 0); if (o) $(id).style.transform = `scale(${(0.7 + 0.3 * u).toFixed(3)})`;
    };
    const pay = (id, t0, t1) => {
      const o = k(t, t0, t0 + 0.25) * (1 - k(t, t1 - 0.15, t1));
      op($(id), t >= t0 && t < t1 ? o : 0); if (o) $(id).style.transform = `translateY(${((1 - eo(k(t, t0, t0 + 0.3))) * 40).toFixed(1)}px)`;
    };
    oc('ocin', T.IN + 1.0, T.REW); pay('payin', T.PAYIN - 0.05, T.REW);
    oc('ocmiss', T.MISS + 1.0, T.SPLIT); pay('paymiss', T.PAYMISS - 0.05, T.SPLIT);
    const rw = t >= T.REW && t < T.MISS; op($('rew'), rw ? 1 : 0); op($('rewic'), rw ? (Math.floor(t * 8) % 2 ? 0.55 : 1) : 0);
    const tg = split ? k(t, T.SPLIT + 0.1, T.SPLIT + 0.35) * (1 - k(t, T.DIM, T.DIM + 0.3)) : 0; op($('ttop'), tg); op($('tbot'), tg);
    const eO = split ? k(t, T.DIM + 0.1, T.DIM + 0.45) * (1 - k(t, T.M1 - 0.2, T.M1)) : 0; op($('either'), eO);
    if (eO) $('either').style.transform = `translateY(${((1 - eo(k(t, T.DIM + 0.1, T.DIM + 0.5))) * 50).toFixed(1)}px)`;

    // the messages: line two on its spoken word
    const showMsg = (M, t0, t1, tb) => {
      const on = t >= t0 - 0.01 && t < t1; vis(M.el, on); if (!on) return;
      rise(M.a, t, t0 + 0.12, 0.07, 0.4, t1 - 0.22, t1); rise(M.b, t, tb, 0.06, 0.4, t1 - 0.22, t1);
    };
    showMsg(M1, T.M1, T.M2, T.M1B); showMsg(M2, T.M2, T.E, T.M2B); showMsg(M3, T.E, T.M4, T.M3B); showMsg(M4, T.M4, T.END, T.PAPI2 - 0.2);
    // Parity's three steps, each on its word
    const stO = (t >= T.M2 && t < T.E) ? k(t, T.STEP1 - 0.45, T.STEP1 - 0.15) * (1 - k(t, T.E - 0.2, T.E)) : 0; op($('steps'), stO);
    if (stO) [['st1', T.STEP1], ['st2', T.STEP2], ['st3', T.STEP3]].forEach(([id, t0]) => {
      const u = k(t, t0 - 0.05, t0 + 0.2), el = $(id), ic = el.querySelector('i');
      el.style.opacity = (0.3 + 0.7 * u).toFixed(3); el.classList.toggle('on', u > 0.5); ic.textContent = u > 0.5 ? '\u2713' : ic.dataset.n;
    });
    const gO = (t >= T.M1 && t < T.E) ? k(t, T.M1B, T.M1B + 0.3) * (1 - k(t, T.E - 0.2, T.E)) : 0; op(gap, gO);
    if (gO) {
      const fill = gap.querySelector('.fill'), hole = gap.querySelector('.hole'), scan = gap.querySelector('.scan'), chip = gap.querySelector('.chip');
      const close = eio(k(t, T.CLOSE, T.CLOSE + 0.22)), sc = k(t, T.SCAN, T.FOUND), found = k(t, T.FOUND, T.FOUND + 0.1) * (1 - k(t, T.STEP3, T.STEP3 + 0.3));
      fill.style.width = (96 + 4 * close) + '%'; hole.style.width = (4 * (1 - close)) + '%';
      scan.style.opacity = (sc > 0 && sc < 1) ? 1 : 0; scan.style.left = (sc * 100) + '%';
      hole.style.boxShadow = `0 0 ${20 + 50 * found}px rgba(255,213,107,.9)`;
      chip.textContent = close > 0.5 ? 'Gap closed' : t >= T.STEP3 ? 'Both sides in \u2713' : t >= T.STEP2 ? 'Checked: it\u2019s real' : t >= T.FOUND ? 'Gap found: 4\u00a2' : 'The gap: 4\u00a2';
      chip.style.right = (58 - 34 * close) + 'px';
      chip.style.boxShadow = `inset 0 0 0 2px rgba(255,213,107,.85),0 0 ${30 * found}px rgba(255,213,107,.8)`;
    }

    // the end card: the tag on "Same event", the button on "Ask", the last line on "Everybody sees the game. Now you see the market."
    const endO = k(t, T.END, T.END + 0.25); op($('end'), endO);
    if (endO) {
      P.forEach((d, i) => {
        const u = eback(k(t, T.END + 0.1 + i * 0.08, T.END + 0.55 + i * 0.08)), q = $('q' + i);
        q.setAttribute('transform', `translate(${(1 - u) * PD[i][0] * 60} ${(1 - u) * PD[i][1] * 60}) rotate(${(1 - u) * 25 * PD[i][0]} 50 50)`);
        q.style.opacity = k(t, T.END + 0.1 + i * 0.08, T.END + 0.3 + i * 0.08);
      });
      const w = ED.querySelector('.word'), cta = ED.querySelector('.cta'), rk = ED.querySelector('.risk'), halo = ED.querySelector('.halo');
      const wu = eo(k(t, T.END + 0.55, T.END + 0.95)); w.style.opacity = wu; w.style.transform = `translateY(${(1 - wu) * 30}px)`;
      const tu = eo(k(t, T.TAG - 0.05, T.TAG + 0.35)) * (1 - k(t, T.FIN - 0.3, T.FIN - 0.05));
      tagE.style.opacity = tu; tagE.style.transform = `translateY(${(1 - eo(k(t, T.TAG - 0.05, T.TAG + 0.35))) * 30}px)`;
      tagE.querySelector('b').style.opacity = k(t, T.TAG2 - 0.05, T.TAG2 + 0.25);
      const fu = eo(k(t, T.FIN - 0.05, T.FIN + 0.35)); finE.style.opacity = fu; vis(finE, fu > 0.001);
      finE.style.transform = `translateY(${(1 - fu) * 30}px) scale(${(1 + 0.05 * Math.sin(Math.PI * k(t, T.NOW, T.NOW + 0.5))).toFixed(3)})`;
      finE.querySelector('b').style.opacity = k(t, T.NOW - 0.05, T.NOW + 0.25);
      const cu = eback(k(t, T.CTA - 0.05, T.CTA + 0.3)); cta.style.opacity = k(t, T.CTA - 0.05, T.CTA + 0.1);
      const punch = OWN ? 0.12 * Math.sin(Math.PI * k(t, T.URL - 0.05, T.URL + 0.4)) : 0;   // his address, on the spoken "MTG"
      cta.style.transform = `scale(${(0.85 + 0.15 * cu + punch + (t > T.CTA + 0.5 ? 0.015 * Math.sin((t - T.CTA) * 5) : 0)).toFixed(3)})`;
      rk.style.opacity = k(t, T.CTA + 0.4, T.CTA + 0.7);
      if (VARIANT === 'site') { const mn = ED.querySelector('.min'), mu = eback(k(t, T.MIN - 0.05, T.MIN + 0.3));   // the minimum, on "minimum"
        mn.style.opacity = k(t, T.MIN - 0.05, T.MIN + 0.1); mn.style.transform = `scale(${(0.8 + 0.2 * mu).toFixed(3)})`; }
      // under the button, on "person"; the BY INVITATION ONLY pill stamps in on "invitation"; a shine crosses the button every 2.4 s
      const who = ED.querySelector('.who'), inv = ED.querySelector('.inv'), sh = cta.querySelector('.sheen');
      const hu = eo(k(t, T.WHO - 0.05, T.WHO + 0.3)); who.style.opacity = hu; who.style.transform = `translateY(${(1 - hu) * 24}px)`;
      const iu = eback(k(t, T.INV - 0.05, T.INV + 0.28)); inv.style.opacity = k(t, T.INV - 0.05, T.INV + 0.08);
      inv.style.transform = `scale(${(1.35 - 0.35 * iu).toFixed(3)})`;
      const ph = OWN && t > T.GO ? ((t - T.GO) % 1.6) / 0.7 : t > T.CTA + 0.7 ? ((t - T.CTA - 0.7) % 2.4) / 0.85 : 2;
      // the four fingers (MTG: "pointing fingers from all directions, from above, below, left and right"): in on "Go", one after the other,
      // then a steady tap toward the button, a harder one on "MTG"
      FG.forEach(({ el, d }, i) => {
        if (!OWN) return;
        const t0 = T.GO + i * 0.07, u = eback(k(t, t0, t0 + 0.45)), away = (1 - u) * 420;
        const tap = t > t0 + 0.45 ? 12 * Math.max(0, Math.sin((t - t0 - 0.45) * Math.PI * 2 * 1.6)) : 0, hit = 16 * Math.sin(Math.PI * k(t, T.URL - 0.05, T.URL + 0.4));
        const m = tap + hit - away;
        el.style.opacity = k(t, t0, t0 + 0.12); el.style.transform = `translate(${(d[0] * m).toFixed(1)}px,${(d[1] * m).toFixed(1)}px) scale(${(0.6 + 0.4 * Math.min(1, u)).toFixed(3)})`;
      });
      sh.style.opacity = ph < 1 ? 1 : 0; sh.style.transform = `translateX(${(-220 + ph * 1120).toFixed(1)}px) skewX(-18deg)`; halo.style.opacity = 0.6 + 0.4 * Math.sin((t - T.END) * 2.2) + 0.4 * k(t, T.NOW, T.NOW + 0.3);
    }
    return Promise.all(pending);
  };

  /* every visible text must stay inside its box (left to right) and inside the frame, and no two text blocks may overlap */
  window.QA = function () {
    const bad = [], W = FM.W, H = FM.H;
    const shown = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || +s.opacity < 0.05) return false; } return true; };
    const textRects = el => {
      const out = [], tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      for (let n; (n = tw.nextNode());) { if (!n.textContent.trim() || !shown(n.parentElement)) continue; const r = document.createRange(); r.selectNodeContents(n); out.push(...[...r.getClientRects()].filter(q => q.width >= 1)); }
      return out;
    };
    const boxes = ['.board', '#sum', '#gap .bar', '#gap .lab', '.pay', '.oc', '#either', '.msg', '.title', '#endui .cta', '#endui .tag', '#endui .fin',
                   '#endui .risk', '#endui .word', '#endui .inv', '#endui .who', '.htag', '#bug', '#rewic', '#gap .chip', '#pm', '#pm li', '#steps', '#steps li', '.ptag'];
    const blocks = [];
    boxes.forEach(sel => document.querySelectorAll(sel).forEach(el => {
      if (!shown(el)) return;
      const b = el.getBoundingClientRect(), qs = textRects(el); if (!qs.length) return;
      qs.forEach(q => {
        if (q.left < b.left - 2 || q.right > b.right + 2) bad.push(`${sel}: text runs out of its box sideways (${el.textContent.trim().slice(0, 30)})`);
        const pad = q.height * 0.18;
        if (q.left < -1 || q.right > W + 1 || q.top < -pad || q.bottom > H + pad) bad.push(`${sel}: text leaves the frame (${el.textContent.trim().slice(0, 30)})`);
      });
      if (!el.closest('.board, #sum, #gap, #either, #endui .cta, #pm, #steps')) blocks.push({ sel, r: qs.reduce((a, q) => ({ l: Math.min(a.l, q.left), t: Math.min(a.t, q.top + q.height * .15), r: Math.max(a.r, q.right), b: Math.max(a.b, q.bottom - q.height * .15) }), { l: 1e9, t: 1e9, r: -1e9, b: -1e9 }) });
    }));
    ['.board', '#sum', '#gap', '#either', '#endui .cta', '#ring', '#pm', '#steps'].forEach(sel => document.querySelectorAll(sel).forEach(el => {
      if (!shown(el)) return; const b = el.getBoundingClientRect(); blocks.push({ sel, r: { l: b.left, t: b.top, r: b.right, b: b.bottom } });
    }));
    for (let i = 0; i < blocks.length; i++) for (let j = i + 1; j < blocks.length; j++) {
      const a = blocks[i].r, c = blocks[j].r, ox = Math.min(a.r, c.r) - Math.max(a.l, c.l), oy = Math.min(a.b, c.b) - Math.max(a.t, c.t);
      if (ox > 4 && oy > 4) bad.push(`overlap: ${blocks[i].sel} and ${blocks[j].sel} (${Math.round(ox)}x${Math.round(oy)})`);
    }
    const bar = gap.querySelector('.bar').getBoundingClientRect(), chip = gap.querySelector('.chip').getBoundingClientRect();
    if (shown(gap) && (chip.left < bar.left || chip.right > bar.right || chip.top < bar.top || chip.bottom > bar.bottom)) bad.push('#gap .chip leaves the bar');
    return [...new Set(bad)];
  };

  window.READY = document.fonts.ready.then(() => window.R(0));
})();
