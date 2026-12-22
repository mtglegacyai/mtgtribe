// 14. 10 tell 10 tell 10 (v2, card 940 x 1175).
// Scott: "if 10 people can tell 10 people, they can tell 10 people, then you've got thousands of people participating in a movement,
// buying, selling, breathing, blowing into the fire."
// A network grows from one megaphone: 10 people (first "10"), each tells 10 (100), each of those tells 10 (1,000), and the
// camera pulls back with each ring so every stage fills the card; the
// count under it rolls with every ring; on "thousands" a light wave runs through the crowd and the count says THOUSANDS.
// On "movement" the banner lands: A MOVEMENT, while light keeps moving through the network (buying, selling).
// On "blowing into the fire" the megaphone becomes a fire and the light flows inward, feeding it.
(() => {
  const CX = 470, CY = 478, HUB = 172, R1 = 170, N1R = 38, R2 = [250, 280], R3 = [328, 410];
  const D2R = Math.PI / 180, TAU = Math.PI * 2;
  const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const N1 = [...Array(10)].map((_, j) => ({ a: (-90 + j * 36) * D2R }));
  const N2 = []; N1.forEach((p, j) => { for (let m = 0; m < 10; m++) N2.push({ p: j, m, a: p.a + (m - 4.5) * 3.6 * D2R, r: R2[m % 2] }); });
  const COL3 = [[64, 228, 168], [203, 251, 97], [255, 213, 107]];
  const N3 = []; N2.forEach((p, k) => { const perm = [...Array(10).keys()].sort((a, b) => rnd(k * 10 + a + 40000) - rnd(k * 10 + b + 40000));
    for (let q = 0; q < 10; q++) {
    const u = (q + 0.15 + 0.7 * rnd(k * 10 + q + 5000)) / 10, v = (perm[q] + 0.1 + 0.8 * rnd(k * 10 + q + 9000)) / 10, cr = rnd(k * 10 + q + 13000);
    N3.push({ p: k, a: p.a + (u - 0.5) * 3.6 * D2R, r: R3[0] + (R3[1] - R3[0]) * v, c: COL3[cr < 0.74 ? 0 : cr < 0.9 ? 1 : 2], ph: rnd(k * 10 + q + 17000) * TAU, d: rnd(k * 10 + q + 21000) }); } });
  const PT = (a, r) => [CX + r * Math.cos(a), CY + r * Math.sin(a)];

  S.tell = { build(c) {
    css(`
    .tl-hub{border-radius:50%;background:radial-gradient(circle at 50% 36%,#22644f,#0a241d 72%);border:6px solid #ffd56b;
      box-shadow:0 0 0 12px rgba(255,213,107,.13),0 22px 50px rgba(0,0,0,.55),inset 0 0 40px rgba(64,228,168,.3)}
    .tl-hub .e{position:absolute;left:0;top:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;font-size:96px;line-height:1}
    .tl-cnt{display:flex;align-items:baseline;gap:22px;white-space:nowrap;transform-origin:50% 60%}
    .tl-cnt .nm{font:400 132px/1 'Anton';letter-spacing:2px;background:linear-gradient(90deg,#40e4a8,#cbfb61 55%,#ffd56b);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 8px 20px rgba(0,0,0,.55))}
    .tl-cnt .nw{display:inline-block;text-align:right;white-space:nowrap}
    .tl-cnt .nm{font-variant-numeric:tabular-nums}
    .tl-cnt .un{font:700 54px/1 'Pop';color:#fff;text-shadow:0 6px 18px rgba(0,0,0,.6)}
    .tl-th .nm{font-size:106px;text-transform:uppercase}
    .tl-ban{display:flex;align-items:center;gap:26px;height:144px;padding:0 54px 0 20px;border-radius:999px;overflow:hidden;
      background:linear-gradient(180deg,#e2ff8a,#bdf04c);color:#03110d;box-shadow:0 0 50px rgba(203,251,97,.35),0 18px 40px rgba(0,0,0,.5)}
    .tl-ban .k{width:106px;height:106px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 36%,#1d5a48,#06211a 72%);border:4px solid #03110d}
    .tl-ban .k .e{font-size:64px;line-height:1;display:block}
    .tl-ban .tx{font:400 88px/1 'Anton';letter-spacing:2px;text-transform:uppercase;white-space:nowrap}
    .tl-ban .bs{position:absolute;top:-10px;left:0;width:150px;height:170px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));transform:skewX(-18deg)}
    `);
    const cv = el('a', `<canvas width="${CW}" height="${CH}"></canvas>`, { left: '0px', top: '0px', width: CW + 'px', height: CH + 'px' }); cv.dataset.deco = '';
    this.cv = cv.querySelector('canvas'); this.x = this.cv.getContext('2d');
    this.hub = el('a tl-hub', '<span class="e m">📣</span><span class="e f">🔥</span>', { width: HUB + 'px', height: HUB + 'px' }); pos(this.hub, CX - HUB / 2, CY - HUB / 2);
    this.hm = this.hub.querySelector('.m'); this.hf = this.hub.querySelector('.f');
    this.cA = el('a tl-cnt', '<span class="nw"><span class="nm">1,000</span></span><span class="un">People</span>'); this.nm = this.cA.querySelector('.nm');
    // QA round 3: the whole label (number + People) is centred on the megaphone; its width eases between 10, 100 and 1,000 with the count
    this.WA = ['10', '100', '1,000'].map(v => { this.nm.textContent = v; return this.cA.offsetWidth; }); this.nm.textContent = '10';
    this.cB = el('a tl-cnt tl-th', '<span class="nm">Thousands</span><span class="un">Of People</span>');
    this.ban = el('a tl-ban', '<div class="k"><span class="e">✊</span></div><div class="tx">A Movement</div><div class="bs"></div>');
    this.bk = this.ban.querySelector('.k'); this.bs = this.ban.querySelector('.bs');
    this.LY = 1018;                                               // the count and the banner share this line under the network
    center(this.cB, CX, this.LY); center(this.ban, CX, this.LY);
  }, draw(t, c) {
    const [n0, n1, n2, n3] = c.n, mv = c.move, tf = c.move + 3.22;   // tf: "blowing into the fire"
    const x = this.x; x.clearRect(0, 0, CW, CH);
    const rot = 0.03 * (t - c.t0), br = 1 + 0.01 * Math.sin(TAU * t / 3.2);
    const P = (a, r) => PT(a + rot, r * br);
    const fire = eio((t - tf) / 0.8);
    // the camera pulls back as the movement grows: close on the first 10, wider for the 100, the whole crowd for the 1,000
    const Z = 1.5 - 0.3 * eio((t - (n1 - 0.25)) / 0.6) - 0.2 * eio((t - (n2 - 0.3)) / 0.55);
    // ---- soft glow behind the network (turns warm with the fire) ----
    const g0 = eo((t - c.t0 + 0.3) / 0.6) * (0.75 + 0.25 * eo((t - n2) / 0.8));
    const gc = [64 + 191 * fire, 228 - 78 * fire, 168 - 108 * fire].map(v => v | 0);
    let gr = x.createRadialGradient(CX, CY, 40, CX, CY, 430);
    gr.addColorStop(0, `rgba(${gc},${(0.34 * g0).toFixed(3)})`); gr.addColorStop(0.55, `rgba(${gc},${(0.1 * g0).toFixed(3)})`); gr.addColorStop(1, `rgba(${gc},0)`);
    x.fillStyle = gr; x.fillRect(0, 0, CW, CH);
    x.setTransform(Z, 0, 0, Z, CX * (1 - Z), CY * (1 - Z));
    // ---- light waves through the crowd ("thousands", "movement") ----
    const waves = [n3 - 0.05, mv - 0.05].map(w => (t - w) / 1.1).filter(q => q > 0 && q < 1).map(q => 90 + 330 * eo(q));
    const waveA = [n3 - 0.05, mv - 0.05].map(w => (t - w) / 1.1).filter(q => q > 0 && q < 1).map(q => Math.pow(1 - q, 1.6));
    waves.forEach((wr, i) => { x.beginPath(); x.arc(CX, CY, wr, 0, TAU); x.strokeStyle = `rgba(203,251,97,${(0.5 * waveA[i]).toFixed(3)})`; x.lineWidth = 6; x.stroke(); });
    const boost = r => { let b = 0; waves.forEach((wr, i) => { b = Math.max(b, waveA[i] * Math.exp(-Math.pow((r - wr) / 34, 2))); }); return b; };
    // ---- positions of everyone at time t ----
    const p1 = N1.map((n, j) => { const q = (t - (n0 - 0.08 + j * 0.035)) / 0.42; const k = eo(q); return { q, k, s: q <= 0 ? 0 : 0.3 + 0.7 * eb(q), xy: P(n.a, 90 + (R1 - 90) * k) }; });
    const p2 = N2.map((n, i) => { const q = (t - (n1 - 0.1 + n.p * 0.022 + n.m * 0.012)) / 0.5, k = eo(q), a = N1[n.p].a + (n.a - N1[n.p].a) * k; return { q, k, xy: P(a, R1 + (n.r - R1) * k) }; });
    const p3 = N3.map((n, i) => { const q = (t - (n2 - 0.1 + n.d * 0.36)) / 0.55, k = eo(q), pa = N2[n.p], a = pa.a + (n.a - pa.a) * k; return { q, k, xy: P(a, pa.r + (n.r - pa.r) * k) }; });
    // ---- links ----
    x.lineCap = 'round';
    x.lineWidth = 1.1; x.strokeStyle = 'rgba(64,228,168,.09)'; x.beginPath();
    p3.forEach((d, i) => { if (d.q <= 0) return; const a = p2[N3[i].p].xy; x.moveTo(a[0], a[1]); x.lineTo(d.xy[0], d.xy[1]); }); x.stroke();
    x.lineWidth = 2.2; x.strokeStyle = 'rgba(64,228,168,.42)'; x.beginPath();
    p2.forEach((d, i) => { if (d.q <= 0) return; const a = p1[N2[i].p].xy; x.moveTo(a[0], a[1]); x.lineTo(d.xy[0], d.xy[1]); }); x.stroke();
    x.lineWidth = 5; x.strokeStyle = 'rgba(255,213,107,.8)'; x.beginPath();
    p1.forEach((d, j) => { if (d.q <= 0) return; const a = P(N1[j].a, HUB / 2 - 2); x.moveTo(a[0], a[1]); x.lineTo(d.xy[0], d.xy[1]); }); x.stroke();
    // ---- the crowd (1,000) ----
    p3.forEach((d, i) => { if (d.q <= 0) return; const n = N3[i], b = boost(n.r), tw = 0.6 + 0.4 * (0.5 + 0.5 * Math.sin(2.3 * t + n.ph));
      x.fillStyle = `rgba(${n.c},${(cl(d.q * 3) * Math.min(1, tw + b)).toFixed(3)})`; x.beginPath(); x.arc(d.xy[0], d.xy[1], 3.3 * (1 + 0.7 * b) * (0.5 + 0.5 * d.k), 0, TAU); x.fill(); });
    // ---- the 100 ----
    p2.forEach((d, i) => { if (d.q <= 0) return; const b = boost(N2[i].r), a = cl(d.q * 3);
      x.fillStyle = `rgba(64,228,168,${(0.22 * a).toFixed(3)})`; x.beginPath(); x.arc(d.xy[0], d.xy[1], 13 * (1 + 0.5 * b), 0, TAU); x.fill();
      x.fillStyle = `rgba(${b > 0.05 ? '203,251,97' : '64,228,168'},${a.toFixed(3)})`; x.beginPath(); x.arc(d.xy[0], d.xy[1], 7.5 * (1 + 0.4 * b), 0, TAU); x.fill(); });
    // ---- the 10: gold rimmed people ----
    const lime = Math.max(...[n3, mv].map(w => { const q = (t - w) / 0.9; return q > 0 && q < 1 ? Math.sin(Math.PI * q) : 0; }));
    p1.forEach((d, j) => { if (d.q <= 0) return; const [px, py] = d.xy, r = N1R * d.s * (1 + 0.04 * Math.sin(TAU * t / 2.4 + j));
      x.save(); x.globalAlpha = cl(d.q * 3); x.translate(px, py);
      const fg = x.createRadialGradient(0, -r * 0.3, 2, 0, 0, r); fg.addColorStop(0, '#22644f'); fg.addColorStop(1, '#0a241d');
      x.fillStyle = fg; x.beginPath(); x.arc(0, 0, r, 0, TAU); x.fill();
      x.save(); x.clip(); x.fillStyle = '#e6fff4'; const u = r / N1R;
      x.beginPath(); x.arc(0, -8 * u, 10 * u, 0, TAU); x.fill(); x.beginPath(); x.arc(0, 24 * u, 18 * u, Math.PI, TAU); x.fill(); x.restore();
      x.lineWidth = 4.5; x.strokeStyle = lime > 0.02 ? `rgb(${255 - 52 * lime | 0},${213 + 38 * lime | 0},${107 - 10 * lime | 0})` : '#ffd56b'; x.beginPath(); x.arc(0, 0, r, 0, TAU); x.stroke();
      x.restore(); });
    // ---- light moving through the network: outward while it spreads, inward once it feeds the fire ----
    const PD = 0.085, LIFE = 0.95, k0 = Math.max(0, Math.floor((t - LIFE - (n3 + 0.3)) / PD)), k1 = Math.floor((t - (n3 + 0.3)) / PD);
    for (let k = k0; k <= k1; k++) { const b = n3 + 0.3 + k * PD, q = (t - b) / LIFE; if (q < 0 || q > 1) continue;
      const j = Math.floor(rnd(k + 300) * 10), m = Math.floor(rnd(k + 700) * 10), n2i = j * 10 + m, inw = b >= tf - 0.2;
      const pts = [P(N1[j].a, HUB / 2), P(N1[j].a, R1), P(N2[n2i].a, N2[n2i].r), P(N2[n2i].a, R3[0] + 30)];
      let s = eio(q) * 3; if (inw) s = 3 - s; const si = Math.min(2, Math.floor(s)), f = s - si;
      const px = pts[si][0] + (pts[si + 1][0] - pts[si][0]) * f, py = pts[si][1] + (pts[si + 1][1] - pts[si][1]) * f;
      const a = Math.sin(Math.PI * q) * eo((t - n3 - 0.3) / 0.6), col = inw ? '255,170,70' : '255,226,140';
      x.fillStyle = `rgba(${col},${(0.25 * a).toFixed(3)})`; x.beginPath(); x.arc(px, py, 16, 0, TAU); x.fill();
      x.fillStyle = `rgba(${col},${a.toFixed(3)})`; x.beginPath(); x.arc(px, py, 7, 0, TAU); x.fill(); }
    x.setTransform(1, 0, 0, 1, 0, 0);

    // ---- the megaphone in the middle (it opens the scene with the dissolve from Scott, well in by t0), then the fire ----
    const hq = (t - (c.t0 - 0.3)) / 0.42;
    this.hub.style.opacity = cl(hq * 2.5).toFixed(3);
    this.hub.style.transform = `scale(${(((hq <= 0 ? 0.4 : 0.4 + 0.6 * eb(hq)) * (1 + 0.025 * Math.sin(TAU * t / 2.2)) + 0.08 * lime) * Z).toFixed(4)})`;
    const fq = (t - (tf - 0.1)) / 0.45;
    this.hm.style.opacity = (1 - eo((t - (tf - 0.1)) / 0.3)).toFixed(3); this.hm.style.transform = `translateY(${bob(t, 4, 2.6).toFixed(1)}px) rotate(${(-8 + 6 * Math.sin(TAU * t / 1.3)).toFixed(1)}deg)`;
    this.hf.style.opacity = cl(fq * 3).toFixed(3); this.hf.style.transform = `scale(${(fq <= 0 ? 0.3 : (0.3 + 0.7 * eb(fq)) * (1 + 0.05 * Math.sin(TAU * t / 0.9))).toFixed(3)})`;
    this.hub.style.borderColor = `rgb(255,${213 - 60 * fire | 0},${107 - 50 * fire | 0})`;
    this.hub.style.boxShadow = `0 0 0 12px rgba(255,213,107,.13),0 0 ${(60 * fire).toFixed(0)}px rgba(255,140,50,${(0.6 * fire).toFixed(2)}),0 22px 50px rgba(0,0,0,.55),inset 0 0 40px rgba(64,228,168,${(0.3 * (1 - fire)).toFixed(2)})`;

    // ---- the count under the network: 10, 100, 1,000, then THOUSANDS ----
    const v = t < n1 - 0.1 ? 10 : t < n2 - 0.1 ? Math.round(10 + 90 * eo((t - (n1 - 0.1)) / 0.55)) : Math.round(100 + 900 * eo((t - (n2 - 0.1)) / 0.65));
    this.nm.textContent = v.toLocaleString('en-US');
    const e1 = t < n1 - 0.1 ? 0 : eo((t - (n1 - 0.1)) / 0.55), e2 = t < n2 - 0.1 ? 0 : eo((t - (n2 - 0.1)) / 0.65);
    const wE = this.WA[0] + (this.WA[1] - this.WA[0]) * e1 + (this.WA[2] - this.WA[1]) * e2;
    this.cA.style.left = (CX - wE / 2).toFixed(1) + 'px'; this.cA.style.top = (this.LY - this.cA.offsetHeight / 2).toFixed(1) + 'px';
    const aq = (t - (n0 - 0.1)) / 0.42, aOut = eio((t - (n3 - 0.38)) / 0.28);
    const punch = [n1, n2].reduce((s, w) => { const q = (t - w) / 0.4; return s + (q > 0 && q < 1 ? 0.07 * Math.sin(Math.PI * q) : 0); }, 0);
    this.cA.style.opacity = (cl(aq * 2.5) * (1 - aOut)).toFixed(3);
    this.cA.style.transform = `translateY(${(-30 * aOut).toFixed(1)}px) scale(${((aq <= 0 ? 0.6 : 0.6 + 0.4 * eb(aq)) + punch).toFixed(3)})`;
    const bq = (t - (n3 - 0.1)) / 0.45, bOut = eio((t - (mv - 0.46)) / 0.3);
    this.cB.style.opacity = (cl(bq * 2.2) * (1 - bOut)).toFixed(3);
    this.cB.style.transform = `translateY(${(34 * (1 - eo(bq)) - 30 * bOut).toFixed(1)}px) scale(${(bq <= 0 ? 0.85 : 0.85 + 0.15 * eb(bq)).toFixed(3)})`;
    // ---- the banner ----
    const nq = (t - (mv - 0.12)) / 0.46;
    this.ban.style.opacity = eo(cl(nq * 1.6)).toFixed(3);
    this.ban.style.transform = `translateY(${(40 * (1 - eo(nq))).toFixed(1)}px) scale(${(nq <= 0 ? 0.85 : 0.85 + 0.15 * eb(nq)).toFixed(3)})`;
    const kq = (t - (mv + 0.02)) / 0.45; this.bk.style.opacity = cl(kq * 3).toFixed(3);
    this.bk.style.transform = `scale(${((kq <= 0 ? 0.4 : 0.4 + 0.6 * eb(kq)) * (1 + 0.05 * Math.sin(TAU * (t - mv) / 1.2))).toFixed(3)}) rotate(${(-16 * (1 - eo(kq))).toFixed(1)}deg)`;
    const gl = eo((t - mv) / 0.5); this.ban.style.boxShadow = `0 0 ${(34 + 30 * gl).toFixed(0)}px rgba(203,251,97,${(0.24 + 0.16 * gl * (0.7 + 0.3 * Math.sin(TAU * t / 1.6))).toFixed(3)}),0 18px 40px rgba(0,0,0,.5)`;
    const sq = (t - (mv + 0.4)) / 0.9; this.bs.style.opacity = sq > 0 && sq < 1 ? Math.sin(Math.PI * sq).toFixed(3) : 0; this.bs.style.transform = `translateX(${(-170 + 900 * cl(sq)).toFixed(1)}px) skewX(-18deg)`;
  } };
})();
