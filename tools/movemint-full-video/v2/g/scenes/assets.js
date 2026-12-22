// 6. What the fees buy (v2, card 940 x 1175).
// Scott: "...are used to buy tokenized assets like stocks and bonds and gold and silver and stable coins like USDT, USDC."
// A gold GAS FEES coin sits in the middle. On "tokenized assets" six empty slots and dotted paths appear around it; as he
// names each asset the fees reach out along its path (the line draws on, the coin pumps) and the asset lands in its slot.
// Pairs sit together: stocks (top) and bonds (bottom), gold and silver (right), the two stablecoins (left).
// Once bought, small gold dots keep flowing from the fees to every asset.
(() => {
  const HUB = { cx: 470, cy: 585, d: 204 };
  // slots sit 52 px or more inside the card, so the spring overshoot and the idle bob never pass the 44 px safe line
  const NW = 252, NH = 224, RAD = 34;
  const A = [
    { n: 'Stocks', x: 470, y: 164, ic: '<span class="e as-em">📈</span>' },
    { n: 'Bonds', x: 470, y: 1008, ic: '<span class="e as-em">📜</span>' },
    { n: 'Gold', x: 760, y: 318, ic: '<div class="as-ing g"><i class="tp"></i><i class="fr"></i><i class="sp"></i></div>' },
    { n: 'Silver', x: 760, y: 852, ic: '<div class="as-ing s"><i class="tp"></i><i class="fr"></i><i class="sp"></i></div>' },
    { n: 'USDT', x: 180, y: 318, ic: '<div class="as-cn t">$</div>', sub: 'Stablecoin' },
    { n: 'USDC', x: 180, y: 852, ic: '<div class="as-cn c">$</div>', sub: 'Stablecoin' },
  ];
  // each path runs from just outside the coin to 20 px before the slot's real (rounded) border, so the corner slots
  // get the same visible gap as the top and bottom ones
  const inRR = (px, py, a) => { const qx = Math.max(Math.abs(px - a.x) - (NW / 2 - RAD), 0), qy = Math.max(Math.abs(py - a.y) - (NH / 2 - RAD), 0);
    return Math.abs(px - a.x) <= NW / 2 && Math.abs(py - a.y) <= NH / 2 && Math.hypot(qx, qy) <= RAD; };
  A.forEach(a => { const dx = a.x - HUB.cx, dy = a.y - HUB.cy, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
    let hit = 0; while (hit < L && !inRR(HUB.cx + ux * hit, HUB.cy + uy * hit, a)) hit += 0.5;
    const s0 = HUB.d / 2 + 16, s1 = hit - 20;
    Object.assign(a, { ux, uy, ang: (Math.atan2(uy, ux) * 180 / Math.PI).toFixed(2), len: s1 - s0, x0: HUB.cx + ux * s0, y0: HUB.cy + uy * s0, x1: HUB.cx + ux * s1, y1: HUB.cy + uy * s1 }); });
  const st = (d, o, x, y, s) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)})`; };
  const env = (t, tin, dur = 0.42, from = 0.55, dy = 0) => { const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, y: dy, q: 0 };
    return { o: eo(cl(q * 1.7)), s: from + (1 - from) * eb(q), y: dy * (1 - eo(q)), q: cl(q) }; };
  const rise = (t, a, d) => eio((t - a) / d);
  const hump = x => (x <= 0 || x >= 1) ? 0 : Math.sin(Math.PI * x);

  S.assets = { build(c) {
    css(`
    .as-glow{border-radius:50%;background:radial-gradient(circle,rgba(255,213,107,.34),rgba(255,213,107,.08) 45%,transparent 70%)}
    .as-ring{border-radius:50%;border:3px dashed rgba(255,213,107,.55)}
    .as-hub{border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;
      background:radial-gradient(circle at 35% 28%,#fff6d2,#ffcf5e 46%,#c88a24 78%,#9a6514);border:6px solid #7a4f0c;
      box-shadow:inset 0 0 0 12px rgba(255,255,255,.22),inset 0 0 0 15px rgba(122,79,12,.35),inset 0 -18px 28px rgba(122,79,12,.45),0 22px 44px rgba(0,0,0,.55)}
    .as-hub .s{font:400 44px/1 'Anton';letter-spacing:6px;color:#6b4508;margin-left:6px}
    .as-hub .b{font:400 78px/1 'Anton';letter-spacing:2px;color:#4f3204;margin-top:2px;text-shadow:0 2px 0 rgba(255,240,190,.55)}
    .as-gh{border-radius:34px;border:3px dashed rgba(64,228,168,.3);background:rgba(64,228,168,.04)}
    .as-n{display:flex;flex-direction:column;align-items:center;justify-content:center;overflow:hidden;border-color:rgba(64,228,168,.42)}
    .as-n .sh{position:absolute;top:-40px;left:0;width:120px;height:300px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.16),rgba(255,255,255,0))}
    .as-n .ic{position:relative;display:flex;align-items:center;justify-content:center;height:104px}
    .as-em{font-size:100px;line-height:1}
    .as-n .l{position:relative;font:700 48px/1.1 'Pop';color:#fff;margin-top:8px}
    .as-n.st .l{margin-top:4px}
    .as-n .sb{position:relative;font:700 40px/1.05 'Pop';color:#40e4a8;margin-top:0}
    .as-n.st .ic{height:96px}
    .as-ing{position:relative;width:176px;height:100px;filter:drop-shadow(0 10px 10px rgba(0,0,0,.45))}
    .as-ing i{position:absolute;display:block}
    .as-ing .tp{left:24px;top:16px;width:128px;height:24px;clip-path:polygon(8% 0,92% 0,100% 100%,0 100%)}
    .as-ing .fr{left:8px;top:40px;width:160px;height:58px;clip-path:polygon(10% 0,90% 0,100% 100%,0 100%)}
    .as-ing.g .tp{background:linear-gradient(90deg,#f3c45a,#fff6d0 35%,#ffe9a3 60%,#e2ad45)}
    .as-ing.g .fr{background:linear-gradient(100deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.5) 42%,rgba(255,255,255,0) 54%),linear-gradient(180deg,#ffd56b,#e3a93c 50%,#a8701a)}
    .as-ing.s .tp{background:linear-gradient(90deg,#c9d2d8,#ffffff 35%,#eef2f4 60%,#b8c2c9)}
    .as-ing.s .fr{background:linear-gradient(100deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.6) 42%,rgba(255,255,255,0) 54%),linear-gradient(180deg,#e8edf0,#b5bfc6 50%,#76828a)}
    .as-ing .sp{right:0;top:0;width:34px;height:34px;background:#fff;clip-path:polygon(50% 0,60% 40%,100% 50%,60% 60%,50% 100%,40% 60%,0 50%,40% 40%);filter:drop-shadow(0 0 6px #fff)}
    .as-cn{width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:400 58px/1 'Anton';color:#fff;text-shadow:0 3px 6px rgba(0,0,0,.35);
      box-shadow:inset 0 0 0 6px rgba(255,255,255,.28),inset 0 -10px 16px rgba(0,0,0,.25),0 8px 18px rgba(0,0,0,.45)}
    .as-cn.t{background:radial-gradient(circle at 35% 30%,#8ff0d0,#26a17b 55%,#11654d);border:4px solid #0b4f3b}
    .as-cn.c{background:radial-gradient(circle at 35% 30%,#a9d0ff,#2775ca 55%,#15467f);border:4px solid #0f3664}
    `);
    const deco = d => { d.setAttribute('data-deco', ''); return d; };
    this.glow = deco(el('a as-glow', '', { width: '520px', height: '520px' })); pos(this.glow, HUB.cx - 260, HUB.cy - 260);
    // the paths: dotted guide, soft glow, gold line that draws on, arrow head, flowing dots
    const sv = A.map((a, i) => `<line class="g${i}" x1="${a.x0}" y1="${a.y0}" x2="${a.x1}" y2="${a.y1}" stroke="#40e4a8" stroke-opacity=".45" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 14"/>
      <line class="w${i}" x1="${a.x0}" y1="${a.y0}" x2="${a.x1}" y2="${a.y1}" stroke="#ffd56b" stroke-opacity=".22" stroke-width="18" stroke-linecap="round" stroke-dasharray="${a.len} ${a.len}"/>
      <line class="l${i}" x1="${a.x0}" y1="${a.y0}" x2="${a.x1}" y2="${a.y1}" stroke="#ffd56b" stroke-width="6" stroke-linecap="round" stroke-dasharray="${a.len} ${a.len}"/>
      <polygon class="a${i}" points="0,-13 22,0 0,13 5,0" fill="#ffd56b"/>
      <circle class="f${i}a" r="8" fill="#fff3c4"/><circle class="f${i}b" r="8" fill="#fff3c4"/>`).join('');
    this.svg = deco(el('a', `<svg width="${CW}" height="${CH}" viewBox="0 0 ${CW} ${CH}" style="overflow:visible;filter:drop-shadow(0 0 6px rgba(255,213,107,.35))">${sv}</svg>`, { left: 0, top: 0, width: CW + 'px', height: CH + 'px' }));
    const q = s => this.svg.querySelector(s);
    this.P = A.map((a, i) => ({ g: q('.g' + i), w: q('.w' + i), l: q('.l' + i), a: q('.a' + i), f: [q(`.f${i}a`), q(`.f${i}b`)] }));
    // empty slots, waiting for each asset
    this.G = A.map(a => { const g = deco(el('a as-gh', '', { width: NW + 'px', height: NH + 'px' })); pos(g, a.x - NW / 2, a.y - NH / 2); return g; });
    this.ring = deco(el('a as-ring', '', { width: (HUB.d + 46) + 'px', height: (HUB.d + 46) + 'px' })); pos(this.ring, HUB.cx - HUB.d / 2 - 23, HUB.cy - HUB.d / 2 - 23);
    this.hub = el('a as-hub', '<span class="s">GAS</span><span class="b">FEES</span>', { width: HUB.d + 'px', height: HUB.d + 'px' }); pos(this.hub, HUB.cx - HUB.d / 2, HUB.cy - HUB.d / 2);
    this.N = A.map(a => { const d = el('card as-n' + (a.sub ? ' st' : ''), `<div class="sh"></div><div class="ic">${a.ic}</div><div class="l">${a.n}</div>${a.sub ? `<div class="sb">${a.sub}</div>` : ''}`,
      { width: NW + 'px', height: NH + 'px' }); pos(d, a.x - NW / 2, a.y - NH / 2);
      return { d, sh: d.querySelector('.sh'), sp: d.querySelector('.sp') }; });
  }, draw(t, c) {
    const cue = c.a, tin = cue.map(x => x - 0.1);
    // the coin opens the scene: it grows in with the dissolve from Scott (well in by t0), gently pumps each time it reaches out to buy something
    const he = env(t, c.t0 - 0.3, 0.5, 0.4);
    let pump = hump((t - (c.t0 + 0.28)) / 0.5); cue.forEach(x => { pump += hump((t - (x - 0.5)) / 0.42); });   // QA round 3: one pump as the dissolve completes
    st(this.hub, he.o, 0, 0, he.s * (1 + 0.05 * pump));
    const gp = 0.5 + 0.5 * Math.sin(2 * Math.PI * (t - c.t0) / 2.4);
    st(this.glow, he.o * (0.75 + 0.25 * gp + 0.25 * pump), 0, 0, 0.9 + 0.1 * he.s + 0.06 * pump);
    this.ring.style.opacity = (he.o * 0.9).toFixed(3); this.ring.style.transform = `rotate(${((t - c.t0) * 16).toFixed(2)}deg) scale(${he.s.toFixed(3)})`;
    // on "stable coins" the two empty stablecoin slots wake up
    const stw = rise(t, cue[3] + 0.85, 0.35) * (0.5 + 0.5 * Math.sin(2 * Math.PI * (t - cue[3] - 0.85) / 0.9 - Math.PI / 2));
    A.forEach((a, i) => {
      const P = this.P[i], N = this.N[i];
      const gin = eo((t - (c.t0 + 0.05 + i * 0.07)) / 0.4), wake = i >= 4 ? stw : 0;
      const p = i ? rise(t, cue[i] - 0.46, 0.36) : rise(t, cue[0] - 0.86, 0.76), e = env(t, tin[i]);   // the first line draws out slower, from earlier
      // dotted guide path and empty slot appear on "tokenized assets"
      P.g.style.opacity = (gin * (0.8 + 0.2 * wake) * (1 - cl((p - 0.9) * 10))).toFixed(3);
      this.G[i].style.opacity = (gin * (0.8 + 0.2 * wake) * (1 - e.o)).toFixed(3);
      this.G[i].style.borderColor = `rgba(64,228,168,${(0.3 + 0.45 * wake).toFixed(3)})`;
      // the gold line draws from the coin to the slot, then the asset lands
      const off = (a.len * (1 - p)).toFixed(1), lo = cl((p - 0.01) * 20).toFixed(3);
      P.l.style.strokeDashoffset = off; P.w.style.strokeDashoffset = off; P.l.style.opacity = lo; P.w.style.opacity = lo;
      // the arrow head rides the tip of the line as it draws out, and stops 8 px short of the slot
      const hx = a.x0 + (a.x1 - a.x0) * p - a.ux * 14, hy = a.y0 + (a.y1 - a.y0) * p - a.uy * 14;
      P.a.setAttribute('transform', `translate(${hx.toFixed(1)},${hy.toFixed(1)}) rotate(${a.ang})`);
      P.a.style.opacity = cl((p - 0.04) / 0.2).toFixed(3);
      const L0 = cue[i] + 0.2;
      P.f.forEach((f, k) => { if (t <= L0) { f.style.opacity = 0; return; } const u = (((t - L0) / 1.25) + k * 0.5) % 1;
        f.setAttribute('cx', (a.x0 + (a.x1 - a.x0) * u).toFixed(1)); f.setAttribute('cy', (a.y0 + (a.y1 - a.y0) * u).toFixed(1));
        f.style.opacity = (hump(u) * cl((t - L0) / 0.4)).toFixed(3); });
      st(N.d, e.o, 0, e.y + bob(t, 3, 3.6, i * 1.1) * e.q, e.s);
      const f = rise(t, tin[i], 0.4) * (i < 5 ? 1 - rise(t, tin[i + 1], 0.45) : 1);
      N.d.style.borderColor = `rgba(${(64 + 191 * f) | 0},${(228 - 15 * f) | 0},${(168 - 61 * f) | 0},${(0.42 + 0.58 * f).toFixed(3)})`;
      N.d.style.boxShadow = `0 18px 40px rgba(0,0,0,.5),0 0 ${(26 + 30 * f).toFixed(0)}px rgba(255,213,107,${(0.42 * f).toFixed(3)}),inset 0 0 34px rgba(255,213,107,${(0.16 * f).toFixed(3)})`;
      const s = (t - (tin[i] + 0.22)) / 0.7; N.sh.style.opacity = s > 0 && s < 1 ? hump(s).toFixed(3) : 0;
      N.sh.style.transform = `translateX(${(-160 + cl(s) * (NW + 280)).toFixed(1)}px) skewX(-18deg)`;
      if (N.sp) { const tw = t > cue[i] + 0.3 ? Math.pow(Math.sin(Math.PI * (t - cue[i] - 0.3) / 1.5), 2) : 0;
        N.sp.style.opacity = tw.toFixed(3); N.sp.style.transform = `scale(${(0.4 + 0.6 * tw).toFixed(3)}) rotate(${(tw * 12).toFixed(1)}deg)`; }
    });
  } };
})();
