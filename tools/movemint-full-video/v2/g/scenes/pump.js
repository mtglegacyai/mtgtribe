// 1. Most tokens: built on hype, cute puppies or whatever. Up, up, up, pump, pump, pump. Somebody sells. Dumped, dumped, dumped.
// A puppy coin rides its own price line: a calm restless base, a three step pump, a peak where somebody sells, a three step dump.
// The line is drawn in card pixels (the svg viewBox is the card), and every label is placed from the same geometry,
// beside the line at the spot where the coin is when Scott says the word.
S.pump = {
  Y0: 980 + 9 * Math.sin(170 / 17), YP: 444, YB: 1080,                                     // base level (meets the wobble), peak level, bottom of the crash
  yOf(x) {                                                           // the price line, y for any x (card px)
    const st = u => u - Math.sin(6 * Math.PI * u) / (6 * Math.PI);   // three smooth steps, flat at both ends
    if (x <= 250) return 980 + 9 * Math.sin((x - 80) / 17);          // restless, going nowhere
    if (x <= 306) { const w = (x - 250) / 56; return this.Y0 - 110 * w * w * (3 - 2 * w); }       // up, up, up
    if (x <= 470) return this.Y0 - 110 - (this.Y0 - 110 - this.YP) * st((x - 306) / 164);        // pump, pump, pump
    if (x <= 510) return this.YP - 14 * Math.sin(Math.PI * (x - 470) / 40);              // the top
    const v = Math.min(1, (x - 510) / 340);
    const f = v < .38 ? .42 * (1 - Math.cos(Math.PI * v / .38)) / 2 : .42 + .58 * st((v - .38) / .62);   // falls, then dumped x3
    return this.YP + (this.YB - this.YP) * f;
  },
  headX(t) {                                                          // where the coin is (x) at time t: smooth monotone keyframes
    const K = this.K, n = K.length; if (t <= K[0][0]) return K[0][1]; if (t >= K[n - 1][0]) return K[n - 1][1];
    let k = 0; while (t > K[k + 1][0]) k++;
    const h = K[k + 1][0] - K[k][0], s = (t - K[k][0]) / h, s2 = s * s, s3 = s2 * s, m = this.M;
    return (2 * s3 - 3 * s2 + 1) * K[k][1] + (s3 - 2 * s2 + s) * h * m[k] + (-2 * s3 + 3 * s2) * K[k + 1][1] + (s3 - s2) * h * m[k + 1];
  },
  linePts(t) {                                                        // the drawn part of the line at time t
    const hx = this.headX(t), P = []; if (t < this.K[0][0]) return P;
    for (let x = 96; x < hx; x += 3) P.push([x, this.yOf(x)]); P.push([hx, this.yOf(hx)]); return P;
  },
  build(c) {
    css(`.pp-lab{top:46px;font-size:40px;line-height:1.2;letter-spacing:5px}
      .pp-big{font-size:62px;padding:18px 40px;gap:18px;border-width:4px;box-shadow:0 0 34px rgba(255,213,107,.18),0 16px 38px rgba(0,0,0,.5)}
      .pp-big .e{font-size:64px}
      .pp-wh{font-size:52px;padding:16px 36px;border-color:rgba(255,255,255,.55);color:#fff;background:rgba(10,34,30,.94)}
      .pp-sell{background:linear-gradient(180deg,#ff5a6a,#e23347);border-color:#ff8f9a;color:#fff;font-size:42px;padding:14px 32px;box-shadow:0 0 0 6px rgba(255,77,94,.18),0 16px 40px rgba(0,0,0,.5)}
      .pp-sell:after{content:'';position:absolute;left:50%;bottom:-19px;margin-left:-17px;border:17px solid transparent;border-top-color:#e8394c;border-bottom:0}
      .pp-pump{font-family:'Anton';font-weight:400;letter-spacing:2px;padding:10px 30px;box-shadow:0 0 26px rgba(203,251,97,.35),0 12px 30px rgba(0,0,0,.45)}
      .pp-dump{font-family:'Anton';font-weight:400;letter-spacing:2px;padding:10px 30px;color:#ffb3bb;box-shadow:0 0 26px rgba(255,77,94,.3),0 12px 30px rgba(0,0,0,.45)}
      .pp-coin{width:90px;height:90px;border-width:4px;transform-origin:50% 50%}
      .pp-coin .e{font-size:52px;line-height:1}
      .pp-oth{width:140px;height:140px;border-width:5px}.pp-oth .e{font-size:80px}
      .pp-glow{position:absolute;width:190px;height:190px;border-radius:50%;pointer-events:none}`);
    // head keyframes (time, x): the steps of the line land on Scott's words
    this.T0 = c.hype - 0.53; this.TD = 0.95; this.K = [[this.T0 + this.TD, 96], [c.up - 0.2, 250], [c.up + 0.45, 300], [c.p1, 333], [c.p2, 388], [c.p3, 443], [c.p3 + 0.42, 470], [c.sell, 493],
      [c.sell + 0.4, 512], [c.sell + 2.388, 600], [c.d1, 674], [c.d2, 745], [c.d3, 815], [c.d3 + 0.55, 842]];
    { const K = this.K, n = K.length, d = [], m = [];                  // Fritsch-Carlson tangents: smooth, never overshooting
      for (let k = 0; k < n - 1; k++) d.push((K[k + 1][1] - K[k][1]) / (K[k + 1][0] - K[k][0]));
      m[0] = 0; m[n - 1] = 0; for (let k = 1; k < n - 1; k++) m[k] = d[k - 1] * d[k] <= 0 ? 0 : (d[k - 1] + d[k]) / 2;
      for (let k = 0; k < n - 1; k++) { if (!d[k]) { m[k] = m[k + 1] = 0; continue; } const a = m[k] / d[k], b = m[k + 1] / d[k], q = a * a + b * b; if (q > 9) { const s = 3 / Math.sqrt(q); m[k] = s * a * d[k]; m[k + 1] = s * b * d[k]; } }
      this.M = m; }
    // the chart: its box spans the whole chart area by nature, the labels sit in its empty space (checked against the line itself in testing)
    this.svg = el('a', `<svg width="852" height="895" viewBox="44 236 852 895"><defs>
      <linearGradient id="ppS" gradientUnits="userSpaceOnUse" x1="44" y1="0" x2="896" y2="0"><stop offset="0" stop-color="#40e4a8"/><stop offset=".44" stop-color="#cbfb61"/><stop offset=".549" stop-color="#cbfb61"/><stop offset=".567" stop-color="#ff4d5e"/><stop offset="1" stop-color="#ff4d5e"/></linearGradient>
      <linearGradient id="ppA" gradientUnits="userSpaceOnUse" x1="44" y1="0" x2="896" y2="0"><stop offset="0" stop-color="#40e4a8"/><stop offset=".44" stop-color="#cbfb61"/><stop offset=".53" stop-color="#cbfb61"/><stop offset=".64" stop-color="#ff4d5e"/><stop offset="1" stop-color="#ff4d5e"/></linearGradient>
      <linearGradient id="ppV" gradientUnits="userSpaceOnUse" x1="0" y1="400" x2="0" y2="1125"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
      <linearGradient id="ppHG" gradientUnits="userSpaceOnUse" x1="90" y1="0" x2="900" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".1" stop-color="#fff"/><stop offset=".9" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
      <mask id="ppM"><rect x="44" y="236" width="852" height="895" fill="url(#ppV)"/></mask>
      <mask id="ppH" maskUnits="userSpaceOnUse" x="44" y="236" width="852" height="895"><rect x="44" y="236" width="852" height="895" fill="url(#ppHG)"/></mask>
      <filter id="ppB" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9"/></filter></defs>
      <g id="ppGrid" stroke="rgba(255,255,255,.07)" stroke-width="2" stroke-dasharray="6 12"><line x1="64" y1="420" x2="876" y2="420"/><line x1="64" y1="640" x2="876" y2="640"/><line x1="64" y1="860" x2="876" y2="860"/></g>
      <g mask="url(#ppM)"><path id="ppArea" fill="url(#ppA)" mask="url(#ppH)"/></g>
      <path id="ppGlow" fill="none" stroke="url(#ppS)" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" opacity=".5" filter="url(#ppB)"/>
      <path id="ppLine" fill="none" stroke="url(#ppS)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>`, { left: '44px', top: '236px' });
    this.svg.setAttribute('data-deco', '');
    this.area = this.svg.querySelector('#ppArea'); this.gl = this.svg.querySelector('#ppGlow'); this.ln = this.svg.querySelector('#ppLine'); this.grid = this.svg.querySelector('#ppGrid'); this.hg = this.svg.querySelector('#ppHG');

    this.lab = el('lab pp-lab', 'Most Tokens Are Built On');
    // the causes: big in the middle first, then they glide up into one row above the chart
    this.hype = el('chip g pp-big', '<span class="e">🔥</span>HYPE'); this.pup = el('chip g pp-big', '<span class="e">🐶</span>CUTE PUPPIES');
    this.wh = el('chip pp-wh', '<span class="e">🤷</span>OR WHATEVER');
    this.A = { hype: [470, 410], pup: [470, 572], wh: [470, 730] }; this.SC = 0.72;
    const wH = this.hype.offsetWidth * this.SC, wP = this.pup.offsetWidth * this.SC, g = 30, L = 470 - (wH + wP + g) / 2;
    this.B = { hype: [L + wH / 2, 170], pup: [L + wH + g + wP / 2, 170] };
    [['hype', this.hype], ['pup', this.pup], ['wh', this.wh]].forEach(([k, d]) => center(d, ...this.A[k]));

    // the coin that rides the line, with its glow
    this.cg = el('pp-glow', ''); this.cg.setAttribute('data-deco', '');
    this.coin = el('coin pp-coin', '<span class="e">🐶</span>'); this.coin.setAttribute('data-grp', 'coin');
    // "most of them": a ring of meme coins around the big puppy coin, then the crowd leaves and the puppy coin drops onto its chart
    this.oth = [['🐸', -90], ['🐱', -30], ['🦊', 30], ['🐵', 90], ['🐹', 150], ['🐼', 210]].map(([e, a]) => { const d = el('coin pp-coin pp-oth', `<span class="e">${e}</span>`);
      const r = a * Math.PI / 180; d.dx = Math.cos(r); d.dy = Math.sin(r); center(d, 470 + 300 * d.dx, 600 + 330 * d.dy); return d; });

    // pump and dump labels, each placed left of the line where the coin is at its word
    const at = tt => { const x = this.headX(tt); return [x, this.yOf(x)]; };
    this.pumps = [[40, 'PUMP!'], [46, 'PUMP!!'], [52, 'PUMP!!!']].map(([fs, s]) => el('chip l pp-pump', s, { fontSize: fs + 'px' }));
    this.dumps = [[40, 'DUMP!'], [46, 'DUMP!!'], [52, 'DUMP!!!']].map(([fs, s]) => el('chip r pp-dump', s, { fontSize: fs + 'px' }));
    const solve = (a, b, y, up) => { for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if ((this.yOf(m) > y) === up) a = m; else b = m; } return (a + b) / 2; };
    const riseX = y => solve(250, 470, y, true), fallX = y => solve(510, 850, y, false);
    [c.p1, c.p2, c.p3].forEach((tt, i) => { const d = this.pumps[i], w = d.offsetWidth, h = d.offsetHeight, [x, y] = at(tt), bot = y + h / 2;
      const R = Math.min(x - 74, bot < this.Y0 - 4 ? riseX(bot) - 46 : 1e9); pos(d, R - w, y - h / 2); });
    [c.d1, c.d2, c.d3].forEach((tt, i) => { const d = this.dumps[i], w = d.offsetWidth, h = d.offsetHeight, [x, y] = at(tt), top = y - h / 2;
      const R = Math.min(x - 80, fallX(top) - 46), L = top < this.Y0 - 4 ? riseX(top) + 46 : 60; pos(d, R - w >= L ? R - w : (L + R - w) / 2, top); });

    // somebody sells: a red callout pointing down at the top of the line
    this.sell = el('chip pp-sell', '<span class="e">🤑</span>SOMEBODY SELLS'); center(this.sell, 490, 294);
    this.burst = [...Array(10)].map(() => el('dot', '', { width: '12px', height: '12px', background: '#ff4d5e', boxShadow: '0 0 12px #ff4d5e' }));
    this.burst.forEach(d => d.setAttribute('data-deco', ''));
  },
  ent(t, t0, dur = 0.38, from = 0.45) {                                // spring entrance: [opacity, scale]
    const q = (t - t0) / dur; if (q <= 0) return [0, from]; return [cl(q * 2.6), from + (1 - from) * eb(q)];
  },
  draw(t, c) {
    // the line, its glow and the area under it
    const P = this.linePts(t), d = P.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' ');
    this.ln.setAttribute('d', d || 'M0 0'); this.gl.setAttribute('d', d || 'M0 0');
    this.area.setAttribute('d', P.length > 1 ? d + ` L ${P[P.length - 1][0].toFixed(1)} 1125 L 96 1125 Z` : 'M0 0');
    if (P.length) { const L = P[P.length - 1][0] + 2 - 90, st = this.hg.children; this.hg.setAttribute('x2', (90 + L).toFixed(1));
      st[1].setAttribute('offset', Math.min(90 / L, .5).toFixed(4)); st[2].setAttribute('offset', Math.max(1 - 75 / L, .5).toFixed(4)); }
    const lo = eo((t - c.t0 + 0.3) / 0.45); this.ln.style.opacity = lo; this.gl.style.opacity = 0.5 * lo; this.area.style.opacity = lo; this.grid.style.opacity = lo;

    // label (the opening builds with the dissolve from Scott: label, grid, coin and crowd are well in by t0)
    fade(this.lab, t, c.t0 - 0.3, 1e9, 0.4, 18);

    // causes: pop in big and centred, then glide up into the row (the third one bows out first)
    const glide = (d, k, tIn, tG) => {
      const [o, s] = this.ent(t, tIn, 0.42, 0.5), q = (t - tG) / 0.9, g = eio(q), gx = eio(q / 0.8), gy = eio((q - 0.2) / 0.8), [ax, ay] = this.A[k], [bx, by] = this.B[k];   // sideways first, then up
      const dim = 1 - 0.45 * eio((t - c.sell - 0.2) / 0.4), sc = s * (1 + (this.SC - 1) * g), bb = bob(t, 4, 3.2, k === 'hype' ? 0 : 1.7) * (1 - g * 0.6);
      d.style.opacity = (o * dim).toFixed(3); d.style.transform = `translate(${((bx - ax) * gx).toFixed(1)}px,${((by - ay) * gy + bb).toFixed(1)}px) scale(${sc.toFixed(3)})`; };
    glide(this.hype, 'hype', c.hype - 0.1, c.up - 0.4); glide(this.pup, 'pup', c.pup - 0.1, c.up - 0.22);
    { const [o, s] = this.ent(t, c.pup + 0.5, 0.42, 0.5), x = eio((t - (c.up - 0.55)) / 0.4);
      this.wh.style.opacity = (o * (1 - x)).toFixed(3); this.wh.style.transform = `translateY(${(bob(t, 4, 3.2, 3.1) + 26 * x).toFixed(1)}px) scale(${(s * (1 - 0.15 * x)).toFixed(3)})`; }

    // the coin rides the head of the line; it tumbles on the way down
    const hx = this.headX(t), hy = this.yOf(hx), [co, cs] = this.ent(t, c.t0 - 0.28, 0.45, 0.3), u = cl((t - this.T0) / this.TD);
    const ex = eio((u - 0.15) / 0.85), ey = eio(u / 0.85), cx = 470 + (hx - 470) * ex, cy = 600 + (hy - 600) * ey, big = 1 + 1.6 * (1 - eio(u));   // drops, then slides onto the chart
    const fall = cl((hx - 512) / 330), spin = -180 * eio(fall) + 7 * Math.sin(t * 2.4) * (1 - cl(fall * 6));
    this.coin.style.left = (cx - 45) + 'px'; this.coin.style.top = (cy - 45) + 'px'; this.coin.style.opacity = co;
    this.coin.style.transform = `scale(${(cs * big).toFixed(3)}) rotate(${spin.toFixed(1)}deg)`;
    const red = cl((hx - 516) / 30), pulse = 0.85 + 0.15 * Math.sin(t * 5);
    this.cg.style.left = (cx - 95) + 'px'; this.cg.style.top = (cy - 95) + 'px'; this.cg.style.opacity = (co * pulse).toFixed(3); this.cg.style.transform = `scale(${big.toFixed(3)})`;
    this.oth.forEach((d, i) => { const [o, s] = this.ent(t, c.t0 - 0.16 + i * 0.06, 0.42, 0.4), x = eio((t - this.T0 + 0.1 - i * 0.02) / 0.4), out = 40 * x;   // the crowd drifts outwards as it leaves
      d.style.opacity = (o * (1 - x)).toFixed(3); d.style.transform = `translate(${(out * d.dx).toFixed(1)}px,${(out * d.dy + bob(t, 5, 2.8, i * 1.6)).toFixed(1)}px) scale(${(s * (1 - 0.3 * x)).toFixed(3)})`; });
    this.cg.style.background = `radial-gradient(circle, rgba(${Math.round(64 + 191 * red)},${Math.round(228 - 151 * red)},${Math.round(168 - 74 * red)},.55), transparent 65%)`;

    // pump x3 on the way up, dimmed once somebody sells
    const dq = eio((t - c.sell - 0.2) / 0.4), dimP = 1 - 0.24 * dq;
    [c.p1, c.p2, c.p3].forEach((tt, i) => { const [o, s] = this.ent(t, tt - 0.1, 0.36, 0.4), b = bob(t, 3, 2.6, i * 1.3) * eio((t - tt - 0.3) / 0.6);
      this.pumps[i].style.opacity = (o * dimP).toFixed(3); this.pumps[i].style.filter = dq > 0 ? `saturate(${(1 - 0.45 * dq).toFixed(2)})` : ''; this.pumps[i].style.transform = `translateY(${b.toFixed(1)}px) scale(${s.toFixed(3)})`; });

    // somebody sells: the callout drops in over the top, a small red burst at the peak
    { const [o, s] = this.ent(t, c.sell - 0.12, 0.42, 0.55), q = eo((t - c.sell + 0.12) / 0.42), b = bob(t, 3, 3, 0.5) * eio((t - c.sell - 0.3) / 0.6);
      this.sell.style.opacity = o.toFixed(3); this.sell.style.transform = `translateY(${(-16 * (1 - q) + b).toFixed(1)}px) scale(${s.toFixed(3)})`; }
    const bq = (t - c.sell) / 0.7; this.burst.forEach((p, i) => { const a = i / 10 * Math.PI * 2 + 0.3, r = 30 + 70 * eo(bq);
      p.style.opacity = bq > 0 && bq < 1 ? Math.min(bq * 6, 1 - bq).toFixed(3) : 0; pos(p, 490 + r * Math.cos(a) - 6, this.YP - 14 + r * Math.sin(a) * 0.8 - 6); });

    // dump x3 on the way down
    [c.d1, c.d2, c.d3].forEach((tt, i) => { const [o, s] = this.ent(t, tt - 0.1, 0.36, 0.4), b = bob(t, 3, 2.6, i * 1.3 + 0.6) * eio((t - tt - 0.3) / 0.6);
      this.dumps[i].style.opacity = o.toFixed(3); this.dumps[i].style.transform = `translateY(${b.toFixed(1)}px) scale(${s.toFixed(3)})`; });
  } };
