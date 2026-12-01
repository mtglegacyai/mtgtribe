// 10. Price up or down: trading makes fees, the fees drop to holders (v2, card 940 x 1175).
// Scott: "What if it comes down? That means people are buying and selling. He's sweeping in the gas fees,
// dropping them to those of us that own the token."
// The price chart draws up, then comes DOWN (red). Then it wiggles: every move is a trade, BUY and SELL tags pop on it,
// each carrying a fee coin. The chart rises to the top, the coins are swept into the Gas Fees funnel, and the funnel
// drops them down to three holders.
(() => {
  const st = (d, o, x = 0, y = 0, s = 1, r = 0) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  function env(t, tin, tout, o = {}) {
    const dur = o.dur ?? 0.42, from = o.from ?? 0.6, dy = o.dy ?? 0, dx = o.dx ?? 0, od = o.od ?? 0.38;
    const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, x: dx, y: dy };
    const p = tout == null ? 0 : eio((t - tout) / od);
    return { o: eo(cl(q * 1.6)) * (1 - p), s: from + (1 - from) * eb(q), x: dx * (1 - eo(q)), y: dy * (1 - eo(q)) };
  }
  const put = (d, t, tin, tout, o = {}, r = 0) => { const e = env(t, tin, tout, o); st(d, e.o, e.x, e.y, e.s, r); return e; };

  // ---- layout ----
  // the chart: big and centred while it is alone (836 x 720), then it shrinks to 836 x 420 at the top to make room
  const CH_ = { x: 52, w: 836, h0: 720, y0: 587 - 360, h1: 420, y1: 50 };
  const VY = (v, h) => (h - 34) - v * (h - 150);                   // price level (0..1) to chart y, for a chart h px tall
  const P = [[40, .30], [105, .47], [170, .66], [235, .88], [290, .58], [345, .12], [470, .58], [600, .36], [710, .58]];
  // tags: one per trade, at the turn it made: BUY above the peak it pushed up, SELL below the dip it pushed down
  // (the line runs away from each tag on both sides, so nothing touches; off = gap from the turn to the tag centre)
  const TAGS = [{ p: 6, k: 'BUY', up: 1, off: 72 }, { p: 7, k: 'SELL', up: 0, off: 66 }, { p: 8, k: 'BUY', up: 1, off: 80 }];
  const FUN = { x: 210, y: 492, w: 520, h: 288 };                  // Gas Fees funnel (svg in its own box)
  const PILE = [[231, 188], [289, 188], [260, 240]];               // coins resting in it (funnel coordinates): two in the cone, one in the neck
  const SPOUT = { x: 470, y: FUN.y + 284 };
  const HO = { y: 910, w: 256, h: 200, xs: [52, 342, 632] };       // holders
  const HE = ['👩🏾', '👨🏿', '🧑🏽'];

  S.updown = {
  // where a tag sits in the chart (left, top) for a chart h px tall. When its coin leaves, the tag narrows from the right with its
  // word held still (nothing moves under the departing coin); kc = the gentle glide that re-centres the word once the coin is away
  tagAt(g, T, h, kc) { const cx = cl(P[g.p][0], 22 + T.W / 2, CH_.w - 22 - T.W / 2), cy = VY(P[g.p][1], h) + (g.up ? -g.off : g.off);
    return { l: cx - T.W / 2 + 24 * kc, t: cy - T.H / 2 }; },
  build(c) {
    css(`
    .ud-ch{overflow:visible}
    .ud-ch svg{position:absolute;left:0;top:0;overflow:visible;filter:drop-shadow(0 0 10px rgba(64,228,168,.3))}
    .ud-pr{position:absolute;left:32px;top:24px;font:700 40px/1 'Pop';letter-spacing:6px;color:#cbfb61}
    .ud-pill{position:absolute;right:26px;top:20px;display:flex;align-items:center;gap:12px;padding:8px 24px 8px 18px;border-radius:999px;font:700 40px/1.15 'Pop';white-space:nowrap;
      color:#ff8f9a;background:rgba(40,6,10,.92);border:3px solid #ff4d5e;box-shadow:0 8px 20px rgba(0,0,0,.4);transform-origin:80% 50%}
    .ud-pill.tr{color:#cbfb61;background:rgba(10,34,20,.94);border-color:#cbfb61}
    .ud-pill .e{font-size:40px;line-height:1}
    .ud-tag{position:absolute;display:flex;align-items:center;gap:12px;padding:8px 14px 8px 24px;border-radius:999px;font:700 40px/1.15 'Pop';letter-spacing:1px;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.5);transform-origin:50% 50%}
    .ud-tag.b{background:#cbfb61;color:#03110d;border:3px solid #cbfb61}
    .ud-tag.s{background:rgba(40,30,6,.96);color:#ffd56b;border:3px solid #ffd56b}
    .ud-tag .cn{width:46px;height:46px;border-radius:50%;flex:none;background:radial-gradient(circle at 35% 30%,#fff3c4,#ffc552 55%,#a8701a);border:3px solid #7a4f0c;box-shadow:inset 0 0 0 3px rgba(255,255,255,.3)}
    .ud-coin{width:58px;height:58px;box-shadow:inset 0 0 0 4px rgba(255,255,255,.3),inset 0 -6px 10px rgba(122,79,12,.45),0 8px 18px rgba(0,0,0,.45)}
    .ud-fun{overflow:visible}
    .ud-fun svg{position:absolute;left:0;top:0;overflow:visible}
    .ud-fun{z-index:2}
    .ud-fl{position:absolute;left:0;right:0;top:0;height:66px;display:flex;justify-content:center;align-items:center;gap:14px;font:700 42px/1 'Pop';color:#2a1903;white-space:nowrap;text-shadow:0 1px 0 rgba(255,244,200,.55)}
    .ud-fl .e{font-size:46px;line-height:1;display:inline-block;transform-origin:50% 90%}
    .ud-pc{position:absolute;width:56px;height:56px;margin:-28px 0 0 -28px;box-shadow:inset 0 0 0 4px rgba(255,255,255,.3),inset 0 -6px 10px rgba(122,79,12,.45),0 6px 12px rgba(0,0,0,.45)}
    .ud-fg{border-radius:50%;background:radial-gradient(circle,rgba(255,213,107,.45),rgba(255,213,107,0) 68%)}
    .ud-ho{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;overflow:visible}
    .ud-ho .em{font:400 96px/1 'Noto Color Emoji'}
    .ud-ho .t{font:700 42px/1 'Pop';color:#fff}
    .ud-ho .bd{position:absolute;right:-6px;top:-20px;width:66px;height:66px;font:400 36px/1 'Anton';letter-spacing:0;color:#03251b;box-shadow:0 0 18px rgba(64,228,168,.6),0 6px 14px rgba(0,0,0,.45)}
    `);
    // chart (its height, grid and line are set in draw: it shrinks as it moves to the top)
    const grid = [0, 1, 2, 3].map(k => `<line id="gl${k}" x1="28" x2="808" stroke="rgba(255,255,255,.08)" stroke-width="2" stroke-dasharray="6 10"/>`).join('');
    this.ch = el('card ud-ch', `<svg width="${CH_.w}" height="${CH_.h0}"><defs><linearGradient id="udA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#40e4a8" stop-opacity=".22"/><stop offset="1" stop-color="#40e4a8" stop-opacity="0"/></linearGradient></defs>
      ${grid}<path id="ar" fill="url(#udA)"/>${P.slice(1).map((p, i) => `<path id="s${i}" fill="none" stroke-width="10" stroke-linecap="round"/>`).join('')}
      <circle id="hr" r="16" fill="none" stroke-width="4"/><circle id="hd" r="10" fill="#fff"/></svg>
      <div class="ud-pr">PRICE</div><div class="ud-pill"><span class="e">📉</span>Down</div><div class="ud-pill tr"><span class="e">🔁</span>Trading</div>`, { width: CH_.w + 'px', height: CH_.h0 + 'px' }); pos(this.ch, CH_.x, CH_.y0);
    this.svg = this.ch.querySelector('svg'); this.gl = [0, 1, 2, 3].map(k => this.ch.querySelector('#gl' + k));
    this.sg = P.slice(1).map((p, i) => this.ch.querySelector('#s' + i)); this.ar = this.ch.querySelector('#ar'); this.hd = this.ch.querySelector('#hd'); this.hr = this.ch.querySelector('#hr');
    this.pr = this.ch.querySelector('.ud-pr'); [this.pill, this.pill2] = this.ch.querySelectorAll('.ud-pill');
    // each tag: its full size (with the coin) and where its coin sits in it; placed in draw. Its coin position at the final layout feeds the sweep.
    this.tg = TAGS.map(g => { const d = document.createElement('div'); d.className = 'ud-tag ' + (g.k === 'BUY' ? 'b' : 's'); d.innerHTML = `${g.k}<span class="cn"></span>`; this.ch.appendChild(d);
      const cn = d.querySelector('.cn'), r = d.getBoundingClientRect(), q = cn.getBoundingClientRect();
      const T = { d, cn, W: r.width, H: r.height, cnx: q.left - r.left + q.width / 2, cny: q.top - r.top + q.height / 2 };
      const c1 = this.tagAt(g, T, CH_.h1, 0); T.coin = { x: c1.l + T.cnx, y: c1.t + T.cny }; return T; });

    // funnel
    this.fg = el('a ud-fg', '', { width: '520px', height: '360px' }); pos(this.fg, 470 - 260, FUN.y + 30); this.fg.dataset.deco = '';
    this.fun = el('a ud-fun', `<svg width="${FUN.w}" height="${FUN.h}"><defs>
        <linearGradient id="udG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".05"/><stop offset=".18" stop-color="#fff" stop-opacity=".18"/><stop offset=".4" stop-color="#fff" stop-opacity=".04"/><stop offset=".85" stop-color="#fff" stop-opacity=".03"/><stop offset="1" stop-color="#fff" stop-opacity=".14"/></linearGradient>
        <linearGradient id="udV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#40e4a8" stop-opacity=".26"/><stop offset="1" stop-color="#40e4a8" stop-opacity=".07"/></linearGradient>
        <linearGradient id="udL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2c6"/><stop offset=".5" stop-color="#e9b54c"/><stop offset="1" stop-color="#9c6a17"/></linearGradient></defs>
      <path d="M18,60 L502,60 L315,214 L298,228 L298,284 L222,284 L222,228 L205,214 Z" fill="url(#udV)"/>
      <path d="M18,60 L502,60 L315,214 L298,228 L298,284 L222,284 L222,228 L205,214 Z" fill="url(#udG)" stroke="#cbfb61" stroke-opacity=".85" stroke-width="5" stroke-linejoin="round"/>
      <rect x="0" y="0" width="520" height="66" rx="30" fill="url(#udL)" stroke="#7a4f0c" stroke-opacity=".55" stroke-width="2"/><rect x="26" y="6" width="468" height="9" rx="4.5" fill="rgba(255,255,255,.4)"/></svg>
      <div class="ud-fl"><span class="e">🧹</span>Gas Fees</div>
      ${PILE.map(p => `<div class="coin ud-pc" style="left:${p[0]}px;top:${p[1]}px"></div>`).join('')}`, { width: FUN.w + 'px', height: FUN.h + 'px' }); pos(this.fun, FUN.x, FUN.y);
    this.broom = this.fun.querySelector('.ud-fl .e'); this.fl = this.fun.querySelector('.ud-fl'); this.pc = [...this.fun.querySelectorAll('.ud-pc')];

    // holders
    this.H = HO.xs.map((x, i) => { const d = el('card ud-ho', `<div class="em">${HE[i]}</div><div class="t">Holder</div><div class="coin m bd">M</div>`, { width: HO.w + 'px', height: HO.h + 'px' }); pos(d, x, HO.y); return d; });

    // coins: three swept from the tags into the funnel, a pool for the drops to holders (decorative particles)
    this.sw = TAGS.map(() => { const d = el('coin ud-coin', ''); d.dataset.deco = ''; return d; });
    css(`.ud-rg{border-radius:50%;border:5px solid #ffd56b;box-shadow:0 0 22px rgba(255,213,107,.7)}.ud-sp{border-radius:50%;background:radial-gradient(circle,rgba(255,213,107,.75),rgba(255,213,107,0) 70%)}`);
    this.rg = PILE.map(p => { const d = el('a ud-rg', '', { width: '70px', height: '70px' }); pos(d, FUN.x + p[0] - 35, FUN.y + p[1] - 35); d.style.zIndex = 3; d.dataset.deco = ''; return d; });
    this.sp = el('a ud-sp', '', { width: '160px', height: '160px' }); pos(this.sp, SPOUT.x - 80, SPOUT.y - 80); this.sp.dataset.deco = '';
    this.dp = [...Array(5)].map(() => { const d = el('coin ud-coin', ''); d.dataset.deco = ''; return d; });
  }, draw(t, c) {
    // ---- chart: enters big and centred, draws up, comes down, wiggles, then shrinks to the top ----
    // the price box opens the scene with the dissolve from Scott (well in by t0); the line starts to draw up as he fades out
    const tIn = c.t0 - 0.28, tUp = c.t0 + 0.04, mv = eio((t - (c.buysell + 0.82)) / 0.5);
    const h = CH_.h0 + (CH_.h1 - CH_.h0) * mv, top = CH_.y0 + (CH_.y1 - CH_.y0) * mv, Y = v => VY(v, h);
    this.ch.style.height = h.toFixed(1) + 'px'; this.ch.style.top = top.toFixed(1) + 'px'; this.svg.setAttribute('height', h.toFixed(1));
    this.gl.forEach((g, k) => { const y = (100 + k * (h - 154) / 3).toFixed(1); g.setAttribute('y1', y); g.setAttribute('y2', y); });
    const ce = env(t, tIn, null, { dur: 0.45, from: 0.92, dy: 30 }); st(this.ch, ce.o, 0, ce.y, ce.s);
    fade(this.pr, t, tIn + 0.1, 1e9, 0.35);
    // drawing progress in segments: rise 0..3, fall 3..5, then one wiggle per trade
    const W = [[tUp, 0, 3, 0.4], [c.down + 0.04, 3, 5, 0.52], [c.buysell - 0.18, 5, 6, 0.26], [c.buysell + 0.14, 6, 7, 0.26], [c.buysell + 0.46, 7, 8, 0.26]];
    let s = 0; W.forEach(([a, s0, s1, d]) => { if (t >= a) s = s0 + (s1 - s0) * eio((t - a) / d); });
    const pt = k => { const i = Math.min(Math.floor(k), P.length - 2), f = k - i, a = P[i], b = P[i + 1]; return [a[0] + (b[0] - a[0]) * f, Y(a[1] + (b[1] - a[1]) * f)]; };
    this.sg.forEach((g, i) => { const f = cl(s - i); if (f <= 0) { g.setAttribute('d', ''); return; }
      const a = P[i], e = pt(i + f); g.setAttribute('d', `M${a[0]},${Y(a[1]).toFixed(1)} L${e[0].toFixed(1)},${e[1].toFixed(1)}`); g.setAttribute('stroke', P[i + 1][1] >= a[1] ? '#40e4a8' : '#ff4d5e'); });
    const AB = (h - 54).toFixed(1), head = pt(Math.max(s, 0.001)); let ad = `M${P[0][0]},${AB}`; for (let i = 0; i <= Math.floor(s) && i < P.length; i++) ad += ` L${P[i][0]},${Y(P[i][1]).toFixed(1)}`; ad += ` L${head[0].toFixed(1)},${head[1].toFixed(1)} L${head[0].toFixed(1)},${AB} Z`;
    this.ar.setAttribute('d', s > 0 ? ad : '');
    const si = Math.min(Math.floor(s), P.length - 2), col = P[si + 1][1] >= P[si][1] ? '#40e4a8' : '#ff4d5e';
    this.hd.setAttribute('cx', head[0].toFixed(1)); this.hd.setAttribute('cy', head[1].toFixed(1)); this.hd.style.opacity = s > 0 ? 1 : 0;
    const hp = ((t - tUp) / 1.2) % 1; this.hr.setAttribute('cx', head[0].toFixed(1)); this.hr.setAttribute('cy', head[1].toFixed(1)); this.hr.setAttribute('r', (12 + 16 * hp).toFixed(1));
    this.hr.setAttribute('stroke', col); this.hr.style.opacity = s > 0 ? (0.8 * (1 - hp)).toFixed(3) : 0; this.hd.setAttribute('fill', '#fff');
    // the price pill: Down as it comes down, then Trading once people buy and sell (Down leaves first)
    // (Down lands on "down?", as the line falls; it leaves before Trading arrives in its place)
    put(this.pill, t, c.down + 0.06, c.buysell - 0.3, { dur: 0.4, from: 0.5, od: 0.28 }); put(this.pill2, t, c.buysell - 0.04, null, { dur: 0.4, from: 0.5 });
    // trade tags, each with its fee coin, landing as the line makes that move; the coin leaves the tag when it is swept
    const tT = [c.buysell - 0.12, c.buysell + 0.24, c.buysell + 0.56], tS = TAGS.map((g, i) => c.sweep - 0.02 + 0.1 * i);
    this.tg.forEach((g, i) => { put(g.d, t, tT[i], null, { dur: 0.4, from: 0.5, dy: TAGS[i].up ? 14 : -14 });
      const cq = (t - (tT[i] + 0.16)) / 0.34, k = eio((t - tS[i] - 0.02) / 0.34);           // the coin pops into the tag, then leaves it: the tag closes up
      g.cn.style.opacity = (cl(cq * 2.5) * (1 - eo((t - tS[i]) / 0.1))).toFixed(3); g.cn.style.transform = `scale(${cq <= 0 ? 0.3 : (0.3 + 0.7 * eb(cq)).toFixed(3)})`;
      g.cn.style.width = g.cn.style.height = (46 * (1 - k)).toFixed(1) + 'px'; g.d.style.gap = (12 * (1 - k)).toFixed(1) + 'px'; g.d.style.paddingRight = (14 + 10 * k).toFixed(1) + 'px';
      const a = this.tagAt(TAGS[i], g, h, eio((t - tS[i] - 0.45) / 0.4)); g.d.style.left = a.l.toFixed(1) + 'px'; g.d.style.top = a.t.toFixed(1) + 'px'; });

    // ---- funnel: lands under the chart; the three fee coins are swept into it ----
    const fe = env(t, c.sweep - 0.14, null, { dur: 0.45, from: 0.7, dy: 30 }); st(this.fun, fe.o, 0, fe.y, fe.s);
    const wig = t > c.sweep - 0.05 && t < c.sweep + 0.85 ? Math.sin((t - c.sweep + 0.05) * 2 * Math.PI * 2.2) * 18 * (1 - (t - c.sweep + 0.05) / 0.9) : 0;
    this.broom.style.transform = `rotate(${wig.toFixed(1)}deg)`;
    const SD = 0.6;
    this.sw.forEach((k, i) => { const p = (t - tS[i]) / SD; if (p <= 0 || p >= 1) { k.style.opacity = 0; return; }
      // each coin leaves the end of its tag outward (right and down, away from its word) and curves into the funnel: the first passes left of the
      // SELL tag, the SELL coin drops down and in, the last one swings out right of the line's head before curving in (cubic paths)
      const a = { x: CH_.x + this.tg[i].coin.x, y: CH_.y1 + this.tg[i].coin.y }, b = { x: FUN.x + PILE[i][0], y: FUN.y + PILE[i][1] }, q = eio(p);
      const [m, n] = [[{ x: a.x + 62, y: a.y + 50 }, { x: 420, y: 360 }], [{ x: a.x + 40, y: a.y + 60 }, { x: 560, y: 540 }], [{ x: 880, y: 330 }, { x: 720, y: 420 }]][i];
      const u = 1 - q, x = u * u * u * a.x + 3 * u * u * q * m.x + 3 * u * q * q * n.x + q * q * q * b.x, y = u * u * u * a.y + 3 * u * u * q * m.y + 3 * u * q * q * n.y + q * q * q * b.y;
      pos(k, x - 29, y - 29); st(k, cl(p * 6) * cl((1 - p) * 8), 0, 0, 0.8 + 0.15 * Math.sin(Math.PI * p), 360 * q); k.style.zIndex = y + 26 > FUN.y + 6 ? 1 : 3; });
    this.pc.forEach((d, i) => { const q = (t - (tS[i] + SD - 0.04)) / 0.3; d.style.opacity = cl(q * 3).toFixed(3); d.style.transform = `translateY(${(bob(t, 3, 2.4, i)).toFixed(1)}px) scale(${q <= 0 ? 0.5 : (0.5 + 0.5 * eb(q)).toFixed(3)})`; });
    this.rg.forEach((d, i) => { const q = (t - (tS[i] + SD - 0.02)) / 0.5; st(d, q > 0 && q < 1 ? 0.9 * (1 - eo(q)) : 0, 0, 0, 0.7 + 1.1 * eo(q)); });   // a gold ring as each coin lands
    const glow = eo((t - (c.sweep + 0.4)) / 0.5); this.fg.style.opacity = (fe.o * glow * (0.55 + 0.3 * Math.sin(2 * Math.PI * t / 1.6))).toFixed(3);

    // ---- holders, and the funnel drops coins to them ----
    const tH = [c.drop - 0.14, c.drop - 0.04, c.drop + 0.06], L0 = c.drop + 0.12, GAP = 0.17, DD = 0.62, NL = 9, ORD = [1, 0, 2];
    const land = HO.xs.map(() => -1);
    for (let n = 0; n < NL; n++) { const tl = L0 + n * GAP + DD, hh = ORD[n % 3]; if (t >= tl) land[hh] = Math.max(land[hh], tl); }
    this.H.forEach((d, i) => { const e = env(t, tH[i], null, { dur: 0.45, from: 0.6, dy: 40 }), lp = land[i] < 0 ? 0 : Math.exp(-(t - land[i]) / 0.18);
      st(d, e.o, 0, e.y + bob(t, 3, 3, i * 2.1) * cl((t - tH[i] - 0.45) / 0.4), e.s * (1 + 0.05 * lp));
      const g = land[i] < 0 ? 0 : 1; d.style.borderColor = g ? `rgba(255,213,107,${(0.5 + 0.5 * lp).toFixed(2)})` : 'rgba(64,228,168,.45)';
      d.style.boxShadow = `0 18px 40px rgba(0,0,0,.5),0 0 ${(10 + 40 * lp).toFixed(0)}px rgba(255,213,107,${(g * (0.18 + 0.5 * lp)).toFixed(2)})`; });
    this.dp.forEach(k => { k.style.opacity = 0; });
    const spq = cl((t - (c.drop + 0.05)) / 0.35) * (1 - eio((t - (L0 + (NL - 1) * GAP + 0.25)) / 0.5));         // the spout glows while it drops
    this.sp.style.opacity = (spq * (0.75 + 0.25 * Math.sin(2 * Math.PI * t / 0.5))).toFixed(3);
    for (let n = 0; n < NL; n++) { const p = (t - (L0 + n * GAP)) / DD; if (p <= 0 || p >= 1) continue;
      // each coin lands on the top edge of a holder's card and shrinks into it (never over the face)
      const k = this.dp[n % this.dp.length], hh = ORD[n % 3], tx = HO.xs[hh] + HO.w / 2, ty = HO.y + 2;
      const x = SPOUT.x + (tx - SPOUT.x) * eo(p), y = SPOUT.y - 10 + (ty - SPOUT.y + 10) * Math.pow(p, 1.5);
      pos(k, x - 29, y - 29); st(k, cl(p * 7) * cl((1 - p) * 6), 0, 0, (0.75 + 0.25 * eo(p)) * (1 - 0.5 * cl((p - 0.78) / 0.22)), 200 * p); }
  } };
})();
