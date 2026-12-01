// 4. MoveMint gives the fees back (v2, card 940 x 1175).
// A: the fee tray and the Gas Fees chip arrive with the dissolve from Scott (the chip gives a small pulse on "gas"), and the FEE coins
//    drop into the tray's slots one by one from then until "fees", so the card is building while Scott fades out;
//    the fees could go to the developer (crossed out) or back to the community: the coins fly to the people.
// B: a global movement of people telling people (a network that lights up from the globe outwards).
// C: whether the price goes up or down, there is always movement (a price line that rises and falls).
(() => {
  const st = (d, o, x = 0, y = 0, s = 1, r = 0) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  function env(t, tin, tout, o = {}) {
    const dur = o.dur ?? 0.4, from = o.from ?? 0.6, dy = o.dy ?? 0, dx = o.dx ?? 0, od = o.od ?? 0.35, os = o.os ?? 0.92;
    const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, x: dx, y: dy };
    const p = tout == null ? 0 : eio((t - tout) / od);
    return { o: eo(cl(q * 1.6)) * (1 - p), s: (from + (1 - from) * eb(q)) * (1 - (1 - os) * p), x: dx * (1 - eo(q)), y: dy * (1 - eo(q)) };
  }
  const put = (d, t, tin, tout, o = {}, ax = 0, ay = 0, r = 0) => { const e = env(t, tin, tout, o); st(d, e.o, e.x + ax, e.y + ay, e.s, r); return e; };
  const at = (d, cx, cy, w, h) => pos(d, cx - w / 2, cy - h / 2);
  const draw = (p, f) => { p.style.strokeDasharray = '1 0'; const L = p.getTotalLength(); p.style.strokeDasharray = `${L} ${L}`; p.style.strokeDashoffset = (L * (1 - cl(f))).toFixed(1); };

  // ---- layout ----
  const ROWY = 252, ROWX = i => 470 + (i - 2.5) * 110, ROW0 = 640, CH1 = 112, CH0 = 494, TRAY = { w: 690, h: 128 };
  const DEV = { x: 64, y: 584, w: 340, h: 330 }, COM = { x: 536, y: 584, w: 340, h: 330 }, DX0 = 236;
  const NET = { cx: 470, cy: 650, r1: 214, rx: 368, ry: 308 };
  const CHART = { x: 64, y: 86, w: 812, h: 590 };   // ends 30 px above the Up and Down chips
  const PX = [50, 300, 540, 760], PY = [444, 122, 490, 210];      // price line key points (inside the chart card)
  const priceY = x => { let i = 0; while (i < 2 && x > PX[i + 1]) i++; const u = cl((x - PX[i]) / (PX[i + 1] - PX[i])), s = u * u * (3 - 2 * u);
    return PY[i] + (PY[i + 1] - PY[i]) * s + (12 * Math.sin(x * 0.07) + 7 * Math.sin(x * 0.19 + 1)) * Math.sin(Math.PI * u); };
  const FACES = ['🧑', '👩', '👨🏾', '👵', '🧔', '👩🏽'], RING1 = ['🧑🏽', '👩', '👨', '👩🏾', '🧔', '👱‍♀️'], RING2 = ['👨🏽', '👩🏻', '🧑🏾', '👴', '👩‍🦱', '🧑', '👨🏼', '👩🏿', '🧒', '👱'];

  S.comm = { build(c) {
    css(`
    .cm-box{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}
    .cm-t{font:700 46px/1.1 'Pop';color:#fff;white-space:nowrap}
    .cm-coin{font:400 38px/1 'Anton';letter-spacing:1px;color:#5a3a06;box-shadow:inset 0 0 0 5px rgba(255,255,255,.3),inset 0 -8px 12px rgba(122,79,12,.45),0 8px 18px rgba(0,0,0,.45)}
    .cm-slot{position:absolute;width:96px;height:96px;border-radius:50%;border:4px dashed rgba(255,213,107,.5)}
    .cm-tray{position:absolute;border-radius:64px;background:linear-gradient(180deg,#0f3029,#071814);border:3px solid rgba(255,213,107,.5);box-shadow:inset 0 8px 20px rgba(0,0,0,.5),0 18px 40px rgba(0,0,0,.5),0 0 40px rgba(255,213,107,.12);transform-origin:50% 50%}
    .cm-door{position:relative;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle at 38% 32%,#4f746a,#1d3d36 46%,#0b1f1a 76%);border:10px solid #e2b24f;box-shadow:0 0 0 4px #7a5512,inset 0 0 26px rgba(0,0,0,.6),0 12px 26px rgba(0,0,0,.5)}
    .cm-door .sp{position:absolute;left:24px;top:50%;width:112px;height:14px;margin-top:-7px;border-radius:7px;background:linear-gradient(180deg,#fff0bf,#d9a640 50%,#8a5c14)}
    .cm-door .hub{position:absolute;left:50%;top:50%;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#e2b24f 55%,#7a5512)}
    .cm-crowd{display:grid;grid-template-columns:repeat(3,84px);gap:10px 14px;justify-items:center}
    .cm-crowd span{font:400 70px/1 'Noto Color Emoji';display:block;transform-origin:50% 90%}
    .cm-glow{position:absolute;border-radius:50%;pointer-events:none}
    .cm-node{position:absolute;width:104px;height:104px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 40% 30%,#174a3d,#08231c);border:4px solid rgba(64,228,168,.75);box-shadow:0 10px 24px rgba(0,0,0,.5);font:400 60px/1 'Noto Color Emoji'}
    .cm-node.o{width:96px;height:96px;font-size:54px;border-color:rgba(203,251,97,.8)}
    .cm-globe{position:absolute;font:400 190px/1 'Noto Color Emoji'}
    .cm-mint{font:400 34px/1 'Anton';box-shadow:inset 0 0 0 5px rgba(255,255,255,.35),0 0 26px rgba(64,228,168,.6),0 8px 18px rgba(0,0,0,.45)}
    .cm-h2 .w{display:block;transform-origin:50% 60%}
    .cm-hd .gr,.cm-h2 .gr{text-shadow:none;filter:drop-shadow(0 8px 18px rgba(0,0,0,.55))}
    .cm-ud{display:inline-flex;align-items:center;gap:14px}
    `);
    // ---- A: the choice ----
    this.cGas = el('chip g', '<span class="e">⛽</span>Gas Fees', { fontSize: '46px' }); center(this.cGas, 470, CH1);
    // the fee tray: six slots the FEE coins drop into (the slots live inside the tray, so they move and fade with it)
    this.tray = el('cm-tray', '', { width: TRAY.w + 'px', height: TRAY.h + 'px' }); at(this.tray, 470, ROWY, TRAY.w, TRAY.h); this.tray.dataset.grp = 'com';
    this.slots = [...Array(6)].map((_, i) => { const d = document.createElement('div'); d.className = 'cm-slot'; this.tray.appendChild(d);
      pos(d, ROWX(i) - 48 - (470 - TRAY.w / 2) - 3, (TRAY.h - 96) / 2 - 3); return d; });
    this.svgA = el('a', `<svg width="940" height="1175" viewBox="0 0 940 1175">
      <path id="cmL" fill="none" stroke="#ffd56b" stroke-width="9" stroke-linecap="round"/>
      <path id="cmLH" fill="none" stroke="#ffd56b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
      <path id="cmR" d="M500 330 Q632 360 706 568" fill="none" stroke="#cbfb61" stroke-width="11" stroke-linecap="round"/>
      <path id="cmRH" d="M678.5 550.2 L707.3 571.8 L716.1 536.8" fill="none" stroke="#cbfb61" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>`, { left: 0, top: 0 });
    this.svgA.dataset.deco = 1; [this.pL, this.pLH, this.pR, this.pRH] = ['#cmL', '#cmLH', '#cmR', '#cmRH'].map(s => this.svgA.querySelector(s));
    this.dev = el('card cm-box', '<div class="cm-door"><div class="sp"></div><div class="sp" style="transform:rotate(60deg)"></div><div class="sp" style="transform:rotate(120deg)"></div><div class="hub"></div></div><div class="cm-t">Developer</div>', { width: DEV.w + 'px', height: DEV.h + 'px', borderColor: 'rgba(255,213,107,.6)' }); pos(this.dev, DEV.x, DEV.y);
    this.x = el('a', '<svg width="250" height="250" viewBox="0 0 250 250"><g fill="none" stroke="#ff4d5e" stroke-width="26" stroke-linecap="round" style="filter:drop-shadow(0 0 14px rgba(255,77,94,.7))"><path id="x1" d="M55 55 L195 195"/><path id="x2" d="M195 55 L55 195"/></g></svg>', { width: '250px', height: '250px' });
    { const r = this.dev.querySelector('.cm-door').getBoundingClientRect(); at(this.x, r.left + r.width / 2, r.top + r.height / 2, 250, 250); }   // the cross sits on the door only, clear of the label
    this.x.dataset.grp = 'dev'; this.dev.dataset.grp = 'dev'; [this.x1, this.x2] = [this.x.querySelector('#x1'), this.x.querySelector('#x2')];
    this.cglow = el('cm-glow', '', { width: '560px', height: '520px', background: 'radial-gradient(closest-side,rgba(203,251,97,.32),transparent)' }); this.cglow.dataset.deco = 1; at(this.cglow, COM.x + COM.w / 2, COM.y + COM.h / 2, 560, 520);
    this.com = el('card cm-box', `<div class="cm-crowd">${FACES.map(f => `<span>${f}</span>`).join('')}</div><div class="cm-t">Community</div>`, { width: COM.w + 'px', height: COM.h + 'px' }); pos(this.com, COM.x, COM.y); this.com.dataset.grp = 'com';
    this.faces = [...this.com.querySelectorAll('.cm-crowd span')];
    this.fpos = this.faces.map(f => { const r = f.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; });
    this.row = [...Array(6)].map(() => { const d = el('coin cm-coin', 'FEE', { width: '96px', height: '96px' }); d.dataset.grp = 'com'; return d; });
    this.cBack = el('chip l', '<span class="e">🤝</span>Back To The Community', { fontSize: '46px' }); center(this.cBack, 470, 1012);
    // ---- B: the movement ----
    this.head = el('h cm-hd', '<span class="gr">A MOVEMENT</span>', { fontSize: '128px', width: 'auto', transformOrigin: '50% 50%', whiteSpace: 'nowrap' }); center(this.head, 470, 160);
    this.n1 = RING1.map((f, k) => { const a = (-90 + 60 * k) * Math.PI / 180; return { a, x: NET.cx + NET.r1 * Math.cos(a), y: NET.cy + NET.r1 * Math.sin(a), f }; });
    this.n2 = RING2.map((f, j) => { const deg = -72 + 36 * j, a = deg * Math.PI / 180, p = ((Math.round((deg + 90) / 60) % 6) + 6) % 6; return { a, x: NET.cx + NET.rx * Math.cos(a), y: NET.cy + NET.ry * Math.sin(a), f, p }; });
    this.svgN = el('a', `<svg width="940" height="1175" viewBox="0 0 940 1175"><g stroke="#40e4a8" stroke-width="5" stroke-linecap="round" fill="none" opacity=".75">
      ${this.n1.map(n => `<path class="l1" d="M${NET.cx} ${NET.cy} L${n.x.toFixed(1)} ${n.y.toFixed(1)}"/>`).join('')}</g>
      <g stroke="#cbfb61" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7">${this.n2.map(n => { const m = this.n1[n.p]; return `<path class="l2" d="M${m.x.toFixed(1)} ${m.y.toFixed(1)} L${n.x.toFixed(1)} ${n.y.toFixed(1)}"/>`; }).join('')}</g>
      <g style="filter:drop-shadow(0 0 10px #cbfb61)">${[...Array(16)].map((_, i) => `<circle class="sig" r="${i < 6 ? 10 : 9}" fill="${i < 6 ? '#d6fff0' : '#cbfb61'}"/>`).join('')}</g></svg>`, { left: 0, top: 0 });
    this.svgN.dataset.deco = 1; this.l1 = [...this.svgN.querySelectorAll('.l1')]; this.l2 = [...this.svgN.querySelectorAll('.l2')]; this.sig = [...this.svgN.querySelectorAll('.sig')];
    this.nglow = el('cm-glow', '', { width: '640px', height: '640px', background: 'radial-gradient(closest-side,rgba(64,228,168,.34),transparent)' }); this.nglow.dataset.deco = 1; at(this.nglow, NET.cx, NET.cy, 640, 640);
    this.globe = el('cm-globe', '🌍'); { const r = this.globe.getBoundingClientRect(); this.gw = r.width; this.gh = r.height; } at(this.globe, NET.cx, NET.cy, this.gw, this.gh); this.globe.dataset.grp = 'hub';
    this.badge = el('coin m cm-mint', 'MINT', { width: '88px', height: '88px' }); at(this.badge, NET.cx, NET.cy + 74, 88, 88); this.badge.dataset.grp = 'hub';   // bottom centre of the globe, clear of every node
    this.e1 = this.n1.map(n => { const d = el('cm-node', n.f); at(d, n.x, n.y, 104, 104); return d; });
    this.e2 = this.n2.map(n => { const d = el('cm-node o', n.f); at(d, n.x, n.y, 96, 96); return d; });
    this.cPpl = el('chip', '<span class="e">💬</span>People Telling People', { fontSize: '46px' }); center(this.cPpl, 470, 1072);
    // ---- C: up or down, always movement ----
    let dP = '', dA = ''; for (let x = PX[0]; x <= PX[3] + 0.1; x += 5) { const y = priceY(x).toFixed(1); dP += (dP ? 'L' : 'M') + x + ' ' + y; } dA = dP + `L${PX[3]} 580 L${PX[0]} 580 Z`;
    const grid = [130, 240, 350, 460].map(y => `<path d="M36 ${y} L776 ${y}" stroke="rgba(255,255,255,.07)" stroke-width="2"/>`).join('');
    this.chart = el('card', `<svg width="${CHART.w - 6}" height="${CHART.h - 6}" viewBox="0 0 ${CHART.w - 6} ${CHART.h - 6}" style="position:absolute;left:0;top:0">
      <defs><linearGradient id="cmLine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="${CHART.w - 6}" y2="0">
        <stop offset="${(PX[1] - 16) / 806}" stop-color="#cbfb61"/><stop offset="${(PX[1] + 16) / 806}" stop-color="#ffd56b"/><stop offset="${(PX[2] - 16) / 806}" stop-color="#ffd56b"/><stop offset="${(PX[2] + 16) / 806}" stop-color="#cbfb61"/></linearGradient>
        <linearGradient id="cmArea" gradientUnits="userSpaceOnUse" x1="0" y1="110" x2="0" y2="580"><stop offset="0" stop-color="#40e4a8" stop-opacity=".32"/><stop offset="1" stop-color="#40e4a8" stop-opacity="0"/></linearGradient>
        <clipPath id="cmClip"><rect id="cmRect" x="0" y="0" width="0" height="640"/></clipPath></defs>
      ${grid}<g clip-path="url(#cmClip)"><path d="${dA}" fill="url(#cmArea)"/><path d="${dP}" fill="none" stroke="url(#cmLine)" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 0 10px rgba(203,251,97,.55))"/></g>
      <circle id="cmRing" r="26" fill="none" stroke="#cbfb61" stroke-width="4"/><circle id="cmDot" r="15" fill="#fff" style="filter:drop-shadow(0 0 12px #cbfb61)"/><circle id="cmShim" r="11" fill="#fff" style="filter:drop-shadow(0 0 10px #fff)"/></svg>
      <div style="position:absolute;left:36px;top:26px;font:700 40px/1 'Pop';color:rgba(255,255,255,.7)">Price</div>`, { width: CHART.w + 'px', height: CHART.h + 'px' });
    pos(this.chart, CHART.x, CHART.y); this.rect = this.chart.querySelector('#cmRect'); this.dot = this.chart.querySelector('#cmDot'); this.ring = this.chart.querySelector('#cmRing'); this.shim = this.chart.querySelector('#cmShim');
    const arrow = (up, col) => `<svg width="40" height="44" viewBox="0 0 40 44"><path d="${up ? 'M20 4 L36 24 L26 24 L26 40 L14 40 L14 24 L4 24 Z' : 'M20 40 L36 20 L26 20 L26 4 L14 4 L14 20 L4 20 Z'}" fill="${col}"/></svg>`;
    this.cUp = el('chip l', `<span class="cm-ud">${arrow(true, '#03110d')}Up</span>`, { fontSize: '50px', padding: '14px 40px' }); center(this.cUp, 290, 758);
    this.cDn = el('chip g', `<span class="cm-ud">${arrow(false, '#ffd56b')}Down</span>`, { fontSize: '50px', padding: '14px 40px' }); center(this.cDn, 650, 758);
    this.alw = el('h cm-h2', '<span class="w" style="font-size:126px">ALWAYS</span><span class="w gr" style="font-size:140px">MOVEMENT</span>', { top: '856px', lineHeight: '1.0' });
    [this.wA, this.wM] = this.alw.children;
  }, draw(t, c) {
    // Every fixed time below is a word of Scott's in this edit, anchored to the cue "back" (171.657, "rolled"),
    // so a re-cut that moves the cues moves the whole scene with them.
    const T = x => x + (c.back - 171.657);
    const tA1 = T(173.85), tA2 = T(174.28), tB = T(179.28), tP = T(179.72);   // A leaves top first, then its cards; B leaves; its chip bridges into C
    // ---------- A ----------
    const up = eio((t - T(168.15)) / 0.45), dRow = (ROW0 - ROWY) * (1 - up);
    const etr = put(this.tray, t, c.t0 - 0.2, tA1, { from: 0.85, dy: 24, dur: 0.5 }, 0, dRow);   // there as the card dissolves in
    put(this.cGas, t, c.t0 - 0.15, tA1, { from: 0.6, dy: 20 }, 0, (CH0 - CH1) * (1 - up) + bob(t, 3, 3.6));   // with the dissolve
    this.cGas.style.transform += ` scale(${(1 + 0.06 * Math.sin(Math.PI * cl((t - T(167.17)) / 0.4))).toFixed(3)})`;   // a small pulse on "gas"
    let lastLand = -9;
    this.row.forEach((d, i) => { const j = 5 - i, tin = c.t0 - 0.05 + i * 0.2, ts = T(171.82) + j * 0.32, q = cl((t - ts) / 0.6), x0 = ROWX(i), f = this.fpos[j];   // drop in one by one from the dissolve to "fees", fly on "back into the community"
      if (t >= ts + 0.6) lastLand = Math.max(lastLand, ts + 0.6);
      if (t < ts) { const e = env(t, tin, null, { from: 0.4, dy: -30 }), wv = 12 * Math.sin(Math.PI * cl((t - T(168.75) - i * 0.07) / 0.45)); pos(d, x0 - 48, ROWY + dRow - 48); st(d, e.o, 0, e.y + bob(t, 3, 2.8, i * 0.7) - wv, e.s);
        this.slots[i].style.opacity = (0.9 - 0.6 * cl(e.o)).toFixed(3); }   // a seated coin covers its slot
      else { const ex = eio(q), x = x0 + (f.x - x0) * ex, y = ROWY + (f.y - ROWY) * Math.pow(q, 1.6) - 40 * Math.sin(Math.PI * cl(q * 1.3)) * (1 - q);
        pos(d, x - 48, y - 48); st(d, 1 - eio((q - 0.7) / 0.3), 0, 0, 1 - 0.45 * q); this.slots[i].style.opacity = (0.3 + 0.6 * eo((t - ts) / 0.4)).toFixed(3); } });
    // left: the developer (status quo), crossed out on "instead of retaining them"
    const fA1 = 1 - eio((t - tA1) / 0.35), fA2 = 1 - eio((t - tA2) / 0.35), dim = 1 - 0.5 * eio((t - T(170.82)) / 0.4);
    const sl = DX0 * (1 - eio((t - T(171.2)) / 0.45));
    const ed = put(this.dev, t, T(168.65), tA2, { from: 0.7, dy: 30 }, sl); this.dev.style.opacity = (ed.o * dim).toFixed(3);
    { const sx = 470 - 30 * (1 - sl / DX0), ex = DEV.x + DEV.w / 2 + sl, ey = DEV.y - 14, cx = ex + (sx - ex) * 0.35, cy = 362;
      this.pL.setAttribute('d', `M${sx.toFixed(1)} 330 Q${cx.toFixed(1)} ${cy} ${ex.toFixed(1)} ${ey}`);
      let ux = ex - cx, uy = ey - cy; const ln = Math.hypot(ux, uy); ux /= ln; uy /= ln;
      this.pLH.setAttribute('d', `M${(ex - 26 * ux - 20 * uy).toFixed(1)} ${(ey - 26 * uy + 20 * ux).toFixed(1)} L${(ex + 4 * ux).toFixed(1)} ${(ey + 4 * uy).toFixed(1)} L${(ex - 26 * ux + 20 * uy).toFixed(1)} ${(ey - 26 * uy - 20 * ux).toFixed(1)}`); }
    { const dl = eo((t - T(168.7)) / 0.45), dm = 0.25 + 0.75 * (1 - eio((t - T(170.82)) / 0.4)); draw(this.pL, dl); this.pL.style.opacity = dl > 0 ? (fA1 * dm).toFixed(3) : 0;
      this.pLH.style.opacity = (cl((dl - 0.85) / 0.15) * fA1 * dm).toFixed(3); }
    { const a = cl((t - T(170.56)) / 0.16), b = cl((t - T(170.7)) / 0.16); draw(this.x1, eo(a)); draw(this.x2, eo(b)); this.x2.style.opacity = b > 0 ? 1 : 0;
      st(this.x, (a > 0 ? 1 : 0) * fA2, sl, 0, 1 + 0.12 * Math.sin(Math.PI * cl((t - T(170.56)) / 0.36))); }
    // right: back to the community
    const ec = put(this.com, t, c.back - 0.12, tA2, { from: 0.7, dy: 30 }, 0, bob(t, 3, 3.4, 0.6));
    { const dr = eo((t - (c.back - 0.05)) / 0.45); draw(this.pR, dr); this.pR.style.opacity = dr > 0 ? fA1 : 0; this.pRH.style.opacity = (cl((dr - 0.85) / 0.15) * fA1).toFixed(3); }
    this.faces.forEach((f, j) => { const tl = T(171.82) + j * 0.32 + 0.6, b = cl((t - tl) / 0.35), on = t >= tl;
      f.style.transform = `translateY(${(-14 * Math.sin(Math.PI * b)).toFixed(1)}px) scale(${(1 + 0.12 * Math.sin(Math.PI * b)).toFixed(3)})`; f.style.filter = on ? 'drop-shadow(0 0 10px rgba(203,251,97,.75))' : 'none'; });
    const lp = t >= lastLand ? Math.exp(-(t - lastLand) / 0.35) : 0, lit = cl((t - T(172.4)) / 0.5);
    this.com.style.borderColor = `rgba(203,251,97,${(0.45 + 0.5 * lit).toFixed(2)})`;
    st(this.cglow, Math.min(ec.o, 1) * (lit * (0.6 + 0.2 * Math.sin(2 * Math.PI * t / 2)) + 0.4 * lp));
    put(this.cBack, t, c.comm - 0.1, tA2, { from: 0.6, dy: 24 });
    // ---------- B ----------
    // the heading lands on "movement" and the globe comes with it (A's cards are gone by then); it swells on "global"
    { const q = (t - (c.move - 0.1)) / 0.36; if (q <= 0) st(this.head, 0); else { const p = eio((t - tB) / 0.35); st(this.head, cl(q * 2) * (1 - p), 0, 0, (1.35 - 0.35 * eo(q)) * (1 - 0.08 * p) * (1 + 0.012 * Math.sin(2 * Math.PI * t / 2.4))); } }
    const fB = 1 - eio((t - tB) / 0.35), gsw = Math.sin(Math.PI * cl((t - T(175.28)) / 0.5));
    put(this.globe, t, c.move - 0.05, tB, { from: 0.5, dur: 0.45 }, 0, bob(t, 5, 3.2)); this.globe.style.transform += ` scale(${(1 + 0.08 * gsw).toFixed(3)})`;
    const egl = env(t, c.move - 0.15, tB, { dur: 0.6 });
    st(this.nglow, Math.min(egl.o, 1) * (0.7 + 0.3 * Math.sin(2 * Math.PI * t / 2.2)) + (0.2 * gsw + (t > T(176.6) && t < T(177.2) ? 0.25 * Math.sin(Math.PI * (t - T(176.6)) / 0.6) : 0)) * fB);
    put(this.badge, t, T(178.7), tB, { from: 0.4, dur: 0.35 }, 0, bob(t, 5, 3.2));   // "this token"
    this.n1.forEach((n, k) => { const tin = T(175.78) + k * 0.09, pulse = t > T(176.55) ? Math.sin(Math.PI * cl((t - T(176.55) - k * 0.04) / 0.4)) : 0;
      const e = put(this.e1[k], t, tin, tB, { from: 0.4, dur: 0.35 }); this.e1[k].style.transform += ` scale(${(1 + 0.1 * pulse).toFixed(3)})`;
      this.e1[k].style.boxShadow = `0 10px 24px rgba(0,0,0,.5),0 0 ${(30 * pulse).toFixed(0)}px rgba(64,228,168,${(0.8 * pulse).toFixed(2)})`;
      const dl = eo((t - tin + 0.05) / 0.35); draw(this.l1[k], dl); this.l1[k].style.opacity = dl > 0 ? fB : 0;
      const sg = this.sig[k]; sg.setAttribute('cx', (NET.cx + (n.x - NET.cx) * dl).toFixed(1)); sg.setAttribute('cy', (NET.cy + (n.y - NET.cy) * dl).toFixed(1)); sg.style.opacity = dl > 0 && dl < 1 ? (cl((1 - dl) / 0.2) * fB).toFixed(3) : 0; });
    this.n2.forEach((n, j) => { const s0 = T(177.15) + j * 0.12, q = cl((t - s0) / 0.42), m = this.n1[n.p];
      const dl = eio(q); draw(this.l2[j], dl); this.l2[j].style.opacity = q > 0 ? fB : 0;
      const sg = this.sig[6 + j]; sg.setAttribute('cx', (m.x + (n.x - m.x) * dl).toFixed(1)); sg.setAttribute('cy', (m.y + (n.y - m.y) * dl).toFixed(1)); sg.style.opacity = q > 0 && q < 1 ? (cl((1 - q) / 0.15) * fB).toFixed(3) : 0;
      put(this.e2[j], t, s0 + 0.36, tB, { from: 0.4, dur: 0.35 }, 0, bob(t, 3, 3, j)); });
    put(this.cPpl, t, c.people - 0.1, tP, { from: 0.6, dy: 24 });   // stays a moment longer: it bridges into the chart (clear of it)
    // ---------- C ----------
    const ech = put(this.chart, t, T(179.6), null, { from: 0.92, dy: 30, dur: 0.45 });   // the network is gone by now
    { const seg = (a, b, x0, x1) => x0 + (x1 - x0) * eio((t - a) / (b - a));
      let xt = PX[0]; if (t >= T(179.95)) xt = seg(T(179.95), T(180.8), PX[0], PX[1]); if (t >= T(181.25)) xt = seg(T(181.25), T(182.05), PX[1], PX[2]); if (t >= T(182.15)) xt = seg(T(182.15), T(182.8), PX[2], PX[3]);
      const yt = priceY(xt), vis = t >= T(179.8) ? cl((t - T(179.8)) / 0.2) : 0;
      this.rect.setAttribute('width', (PX[0] - 16 + (xt + 24 - PX[0]) * vis).toFixed(1));   // the line's first stub grows in under the dot, never ahead of it
      this.dot.setAttribute('cx', xt.toFixed(1)); this.dot.setAttribute('cy', yt.toFixed(1)); this.dot.style.opacity = vis;
      const rp = ((t - T(179.8)) / 1.1) % 1; this.ring.setAttribute('cx', xt.toFixed(1)); this.ring.setAttribute('cy', yt.toFixed(1)); this.ring.setAttribute('r', (16 + 26 * rp).toFixed(1)); this.ring.style.opacity = (vis * (1 - rp)).toFixed(3);
      const sp = ((t - T(182.8)) / 1.6) % 1, sx = PX[0] + (PX[3] - PX[0]) * sp; this.shim.setAttribute('cx', sx.toFixed(1)); this.shim.setAttribute('cy', priceY(sx).toFixed(1));
      this.shim.style.opacity = t > T(182.8) ? (0.85 * Math.sin(Math.PI * sp) * cl((t - T(182.8)) / 0.3)).toFixed(3) : 0; }
    put(this.cUp, t, T(180.09), null, { from: 0.5, dy: 20 }, 0, bob(t, 3, 3.2));   // "up"
    put(this.cDn, t, T(181.35), null, { from: 0.5, dy: 20 }, 0, bob(t, 3, 3.2, 1.5));   // "down"
    { const qa = (t - (c.always - 0.1)) / 0.36, qm = (t - T(182.95)) / 0.38; this.alw.style.opacity = qa > 0 ? 1 : 0;   // "always", then "movement"
      st(this.wA, qa <= 0 ? 0 : cl(qa * 2), 0, 0, qa <= 0 ? 1.4 : 1.4 - 0.4 * eo(qa));
      st(this.wM, qm <= 0 ? 0 : cl(qm * 2), 0, 22 * (1 - eo(qm)), (qm <= 0 ? 0.6 : 0.6 + 0.4 * eb(qm)) * (1 + 0.015 * Math.sin(2 * Math.PI * t / 2))); }
  } };
})();
