// 5. Tokenized stocks (v2, card 940 x 1175).
// Scott: "You might see Nvidia stock or Coinbase stock or Meta stock or McDonald's or GameStop, whatever."
// A 2 x 3 wall of stock tiles, each lands on its name: icon, big company name, ticker, and a price line that draws on
// (a tokenized stock follows the price of the real share). The sixth tile, "+ Many More", lands on "whatever".
// The honest one-line definition sits calmly at the bottom from the start (it fades in with the dissolve from Scott); the empty
// slots are faint dashed outlines only, so the wall reads as waiting to be filled, never as a loading screen.
(() => {
  // tile grid: 2 columns x 3 rows. 54 px side margins and 56 px top so the spring overshoot (about 4%) and the idle bob stay 44 px inside the card
  const TW = 404, TH = 286, X0 = 54, Y0 = 56, GX = 24, GY = 26;
  const NOTE = { x: 54, y: 994, w: 832, h: 118 };
  const N = [
    { e: '🤖', n: 'Nvidia', tk: 'NVDA', p: [44, 36, 40, 26, 31, 18, 23, 12] },
    { e: '🪙', n: 'Coinbase', tk: 'COIN', p: [22, 34, 20, 40, 28, 36, 24, 30] },
    { e: '♾️', n: 'Meta', tk: 'META', p: [26, 34, 22, 30, 18, 32, 24, 34] },
    { e: '🍔', n: "McDonald's", tk: 'MCD', p: [30, 32, 24, 30, 20, 27, 18, 24] },
    { e: '🎮', n: 'GameStop', tk: 'GME', p: [34, 14, 42, 20, 46, 24, 38, 30] },
  ];
  // a smooth line through the points (Catmull-Rom to cubic Bezier), on a 356 x 60 box (prices move both ways: no tile promises a rise)
  const SPW = 356, SPH = 60;
  const spark = p => { const P = p.map((y, i) => [6 + i * (SPW - 12) / (p.length - 1), y]); let d = `M${P[0][0]},${P[0][1]}`;
    for (let i = 0; i < P.length - 1; i++) { const a = P[Math.max(0, i - 1)], b = P[i], q = P[i + 1], e = P[Math.min(P.length - 1, i + 2)];
      d += ` C${(b[0] + (q[0] - a[0]) / 6).toFixed(1)},${(b[1] + (q[1] - a[1]) / 6).toFixed(1)} ${(q[0] - (e[0] - b[0]) / 6).toFixed(1)},${(q[1] - (e[1] - b[1]) / 6).toFixed(1)} ${q[0].toFixed(1)},${q[1]}`; }
    return { d, end: P[P.length - 1] }; };
  const st = (d, o, x, y, s) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)})`; };
  // spring entrance: nothing before tin, then fade up fast, scale with a soft overshoot, slide up into place
  const env = (t, tin, dur = 0.42, from = 0.62, dy = 36) => { const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, y: dy, q: 0 };
    return { o: eo(cl(q * 1.7)), s: from + (1 - from) * eb(q), y: dy * (1 - eo(q)), q: cl(q) }; };
  const rise = (t, a, d) => eio((t - a) / d);

  S.tick = { build(c) {
    css(`
    .tk-t{overflow:hidden;border-color:rgba(64,228,168,.42)}
    .tk-t .sh{position:absolute;top:-40px;left:0;width:130px;height:380px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.17),rgba(255,255,255,0))}
    .tk-ic{position:absolute;left:24px;top:24px;width:108px;height:108px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      background:radial-gradient(circle at 35% 30%,#1f5a4b,#0a241d 70%);border:3px solid rgba(255,213,107,.85);box-shadow:0 8px 20px rgba(0,0,0,.45),inset 0 0 18px rgba(64,228,168,.25)}
    .tk-ic .e{font-size:62px;line-height:1}
    .tk-tk{position:absolute;right:24px;top:46px;padding:6px 22px;border-radius:999px;background:#cbfb61;color:#03110d;font:700 38px/1.15 'Pop';letter-spacing:1px;box-shadow:0 6px 16px rgba(0,0,0,.35)}
    .tk-n{position:absolute;left:28px;top:146px;font:400 72px/1 'Anton';letter-spacing:1px;color:#fff;text-transform:none;white-space:nowrap;text-shadow:0 6px 18px rgba(0,0,0,.5)}
    .tk-sp{position:absolute;left:22px;bottom:14px;overflow:visible}
    .tk-m{overflow:hidden;border:3px dashed rgba(255,213,107,.8);background:linear-gradient(180deg,rgba(255,213,107,.1),rgba(255,213,107,.03))}
    .tk-m .em{position:absolute;left:0;right:0;top:40px;display:flex;justify-content:center;gap:22px}
    .tk-m .em .e{font-size:70px;line-height:1}
    .tk-m .tt{position:absolute;left:0;right:0;top:150px;text-align:center;font:400 74px/1 'Anton';letter-spacing:1px;white-space:nowrap;
      background:linear-gradient(90deg,#ffd56b,#fff1c2 50%,#ffd56b);-webkit-background-clip:text;background-clip:text;color:transparent}
    .tk-m .tt b{font:400 1.25em/1 'Anton';vertical-align:-0.06em;margin-right:4px}
    .tk-gh{border-radius:34px;border:3px dashed rgba(64,228,168,.62);background:linear-gradient(180deg,rgba(64,228,168,.09),rgba(64,228,168,.03))}   /* QA round 3: brighter than the grid, so the waiting wall reads on a phone */
    .tk-note{display:flex;align-items:center;justify-content:center;gap:26px;border-radius:30px;overflow:hidden;background:rgba(64,228,168,.08);border:2px solid rgba(64,228,168,.34)}
    .tk-note .e{position:relative;font-size:58px;line-height:1}
    .tk-note .sh{position:absolute;top:-20px;left:0;width:130px;height:160px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.14),rgba(255,255,255,0))}
    .tk-note .tx{position:relative;font:700 40px/1.28 'Pop';color:#e3f5ee;text-align:left}
    .tk-note .tx b{color:#cbfb61;font-weight:700}
    `);
    this.note = el('a tk-note', `<div class="sh"></div><span class="e">🔗</span><div class="tx">A Tokenized Stock Follows<br>The Price Of The <b>Real Share</b></div>`, { width: NOTE.w + 'px', height: NOTE.h + 'px' }); pos(this.note, NOTE.x, NOTE.y);
    // faint dashed outlines (no fake content): the wall is there from the start and fills up as he names each company
    this.G = [0, 1, 2, 3, 4, 5].map(i => { const g = el('a tk-gh', '', { width: TW + 'px', height: TH + 'px' }); g.setAttribute('data-deco', ''); pos(g, X0 + (i % 2) * (TW + GX), Y0 + Math.floor(i / 2) * (TH + GY)); return g; });
    this.T = N.map((s, i) => { const sp = spark(s.p);
      const d = el('card tk-t', `<div class="sh"></div><div class="tk-ic"><span class="e">${s.e}</span></div><div class="tk-tk">${s.tk}</div><div class="tk-n">${s.n}</div>
        <svg class="tk-sp" width="${SPW}" height="${SPH}" viewBox="0 0 ${SPW} ${SPH}"><defs><linearGradient id="tkg${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#40e4a8" stop-opacity=".42"/><stop offset="1" stop-color="#40e4a8" stop-opacity="0"/></linearGradient></defs>
        <clipPath id="tkc${i}"><rect class="cr" x="0" y="-20" width="0" height="${SPH + 40}"/></clipPath>
        <path class="ar" d="${sp.d} L${SPW - 6},${SPH} L6,${SPH} Z" fill="url(#tkg${i})" clip-path="url(#tkc${i})"/>
        <path class="ln" d="${sp.d}" pathLength="1" fill="none" stroke="#40e4a8" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1"/>
        <circle class="hl" cx="${sp.end[0]}" cy="${sp.end[1]}" r="16" fill="#40e4a8" opacity="0"/><circle class="dt" cx="${sp.end[0]}" cy="${sp.end[1]}" r="8" fill="#eafff6"/></svg>`,
        { width: TW + 'px', height: TH + 'px' });
      pos(d, X0 + (i % 2) * (TW + GX), Y0 + Math.floor(i / 2) * (TH + GY));
      return { d, sh: d.querySelector('.sh'), ar: d.querySelector('.ar'), cr: d.querySelector('.cr'), ln: d.querySelector('.ln'), hl: d.querySelector('.hl'), dt: d.querySelector('.dt') }; });
    const m = el('card tk-m', `<div class="sh"></div><div class="em"><span class="e">🍎</span><span class="e">🥤</span><span class="e">🔍</span></div><div class="tt"><span><b>+</b> Many More</span></div>`,
      { width: TW + 'px', height: TH + 'px' });
    pos(m, X0 + TW + GX, Y0 + 2 * (TH + GY));
    this.M = { d: m, sh: m.querySelector('.sh') };
    // every name in one size that fits the longest (McDonald's), the closing line fitted to its tile
    const fit = (els, max) => { const w = Math.max(...els.map(e => e.getBoundingClientRect().width)); if (w > max) els.forEach(e => { e.style.fontSize = (parseFloat(getComputedStyle(e).fontSize) * max / w).toFixed(1) + 'px'; }); };
    fit(this.T.map(o => o.d.querySelector('.tk-n')), TW - 60); fit([m.querySelector('.tt span')], TW - 64);
  }, draw(t, c) {
    // the "+ Many More" tile lands on "whatever" (202.72) and never later than t1 - 0.6
    const tin = [...c.t.map(x => x - 0.1), Math.min(c.t[4] + 0.5, c.t1 - 0.66)];
    fade(this.note, t, c.t0 - 0.3, 1e9, 0.45, 10);   // with the dissolve (well in by t0), so the card is never bare
    { const s = (t - (c.t0 + 0.05)) / 0.9, sh = this.note.querySelector('.sh');   // one soft light sweep as Scott fades out: the first thing to read
      sh.style.opacity = s > 0 && s < 1 ? Math.sin(Math.PI * s).toFixed(3) : 0; sh.style.transform = `translateX(${(-170 + cl(s) * 1130).toFixed(1)}px) skewX(-18deg)`; }
    const tile = (o, i, after) => { const e = env(t, tin[i]); const b = bob(t, 3, 3.4, i * 1.3) * e.q;
      this.G[i].style.opacity = (0.9 * eo((t - c.t0 + 0.12 - i * 0.05) / 0.4) * (1 - e.o)).toFixed(3);
      st(o.d, e.o, 0, e.y + b, e.s);
      // focal glow: gold rim while this is the newest tile, hands over smoothly to the next one
      const f = rise(t, tin[i], 0.4) * (i < 5 ? 1 - rise(t, tin[i + 1], 0.45) : 1);
      const [r0, g0, b0, a0] = i < 5 ? [64, 228, 168, 0.42] : [255, 213, 107, 0.62];
      o.d.style.borderColor = `rgba(${(r0 + (255 - r0) * f) | 0},${(g0 + (213 - g0) * f) | 0},${(b0 + (107 - b0) * f) | 0},${(a0 + (1 - a0) * f).toFixed(3)})`;
      o.d.style.boxShadow = `0 18px 40px rgba(0,0,0,.5),0 0 ${(26 + 30 * f).toFixed(0)}px rgba(255,213,107,${(0.42 * f).toFixed(3)}),inset 0 0 34px rgba(255,213,107,${(0.18 * f).toFixed(3)})`;
      // a soft light sweep once it has landed
      const s = (t - (tin[i] + 0.22)) / Math.min(0.7, c.t1 - tin[i] - 0.24);   // the last sweep ends by t1
      o.sh.style.opacity = s > 0 && s < 1 ? Math.sin(Math.PI * s).toFixed(3) : 0;
      o.sh.style.transform = `translateX(${(-170 + cl(s) * (TW + 300)).toFixed(1)}px) skewX(-18deg)`;
      if (after) after(e); };
    this.T.forEach((o, i) => tile(o, i, () => {
      // the price line draws on after the tile lands, then its end dot breathes
      const p = rise(t, c.t[i] + 0.02, 0.7);
      o.ln.style.strokeDashoffset = (1 - p).toFixed(4); o.ln.style.opacity = cl((p - 0.01) * 20).toFixed(3); o.cr.setAttribute('width', (p * SPW).toFixed(1));
      const d = cl((p - 0.85) / 0.15), br = 0.5 + 0.5 * Math.sin(2 * Math.PI * (t - c.t[i]) / 1.6);
      o.dt.style.opacity = d.toFixed(3); o.hl.style.opacity = (d * (0.18 + 0.22 * br)).toFixed(3); o.hl.setAttribute('r', (13 + 7 * br).toFixed(1)); }));
    tile(this.M, 5);
  } };
})();
