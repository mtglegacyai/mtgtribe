// 11. Sell any time: they're your assets (v2, card 940 x 1175).
// Scott: "...you theoretically could sell your assets like this. So these tokenized stocks and gold and bonds and stable coins
// are getting dropped into your wallet and you can sell them. They're your assets. You can do whatever you want with them."
// A gold-rimmed Your Wallet panel waits with four empty slots. As he names each asset it drops into its slot (gold flash,
// shimmer). On "dropped into your wallet" a New Drops chip lands; on "sell" the panel lifts, every row gets its own Sell
// button and a finger taps one; on "they're your assets" a gold banner rises: YOUR ASSETS, YOUR CHOICE.
(() => {
  const PW = 840, PH = 784, PX = 50, RW = 780, RH = 128, RY = [160, 312, 464, 616];   // 24 px between rows
  const Y0 = (1175 - PH) / 2, BH = 190, GAP = 40, Y1 = (1175 - PH - GAP - BH) / 2;   // panel top before / after the lift
  const A = [
    { n: 'Tokenized Stocks', ic: '<span class="e sl-em">📈</span>' },
    { n: 'Gold', ic: '<div class="sl-ing g"><i class="tp"></i><i class="fr"></i></div>' },
    { n: 'Bonds', ic: '<span class="e sl-em">📜</span>' },
    { n: 'Stablecoins', ic: '<div class="sl-cn">$</div>' },
  ];
  const st = (d, o, x, y, s) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)})`; };
  const env = (t, tin, dur = 0.42, from = 0.55, dy = 0) => { const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, y: dy, q: 0 };
    return { o: eo(cl(q * 1.7)), s: from + (1 - from) * eb(q), y: dy * (1 - eo(q)), q: cl(q) }; };
  const rise = (t, a, d) => eio((t - a) / d);
  const hump = x => (x <= 0 || x >= 1) ? 0 : Math.sin(Math.PI * x);
  const CHK = '<svg viewBox="0 0 40 40" width="40" height="40"><path d="M9 21 L17 29 L31 12" fill="none" stroke="#03110d" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  S.sell = { build(c) {
    css(`
    .sl-glow{border-radius:50%;background:radial-gradient(circle,rgba(255,213,107,.20),rgba(64,228,168,.08) 45%,transparent 70%)}
    .sl-pan{border-radius:46px;background:linear-gradient(180deg,#103229,#06140f);border:4px solid rgba(255,213,107,.8);transform-origin:50% 50%}
    .sl-hd{position:absolute;left:30px;right:30px;top:30px;height:100px;display:flex;align-items:center;gap:20px}
    .sl-ic{flex:none;width:88px;height:88px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      background:radial-gradient(circle at 35% 30%,#1d4b40,#0a221c);border:3px solid #ffd56b;box-shadow:0 0 20px rgba(255,213,107,.3)}
    .sl-hd .sl-ic .e{font-size:52px;line-height:1}
    .sl-hd .t{font:700 50px/1 'Pop';color:#fff;white-space:nowrap}
    .sl-new{margin-left:auto;display:inline-flex;align-items:center;gap:10px;padding:11px 22px;border-radius:999px;background:#cbfb61;color:#03110d;
      font:700 40px/1 'Pop';white-space:nowrap;box-shadow:0 0 26px rgba(203,251,97,.45);transform-origin:50% 50%}
    .sl-new .e{font-size:40px}
    .sl-sep{position:absolute;left:40px;right:40px;top:141px;height:3px;border-radius:2px;background:linear-gradient(90deg,transparent,rgba(255,213,107,.55),transparent)}
    .sl-slot{position:absolute;left:30px;width:${RW}px;height:${RH}px;border-radius:32px;border:3px dashed rgba(64,228,168,.34);background:rgba(64,228,168,.035)}
    .sl-slot i{position:absolute;left:24px;top:13px;width:96px;height:96px;border-radius:50%;border:3px dashed rgba(64,228,168,.26)}
    .sl-slot svg{position:absolute;left:51px;top:40px;width:42px;height:42px}
    .sl-slot b{position:absolute;left:144px;top:49px;width:300px;height:24px;border-radius:12px;background:rgba(64,228,168,.09)}
    .sl-row{position:absolute;left:30px;width:${RW}px;height:${RH}px;border-radius:32px;background:linear-gradient(180deg,#16403a,#0b231d);
      border:3px solid rgba(64,228,168,.45);display:flex;align-items:center;gap:24px;padding:0 24px;transform-origin:50% 50%}
    .sl-row .clip{position:absolute;inset:0;border-radius:29px;overflow:hidden;pointer-events:none}
    .sl-row .sh{position:absolute;top:-30px;left:0;width:130px;height:200px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.14),rgba(255,255,255,0))}
    .sl-row .ic{position:relative;flex:none;width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      background:radial-gradient(circle at 35% 30%,#1d4b40,#0a221c);border:3px solid rgba(255,213,107,.85)}
    .sl-em{font-size:56px;line-height:1}
    .sl-row .n{position:relative;font:700 46px/1.1 'Pop';color:#fff;white-space:nowrap}
    .sl-row .ok{position:absolute;right:28px;top:26px;width:70px;height:70px;border-radius:50%;background:#cbfb61;display:flex;align-items:center;justify-content:center;
      box-shadow:0 0 22px rgba(203,251,97,.45)}
    .sl-row .ok svg{width:44px;height:44px}
    .sl-row .sb{position:absolute;right:24px;top:21px;height:80px;padding:0 38px;border-radius:999px;background:linear-gradient(180deg,#dcff86,#b9f04a);color:#03110d;
      font:700 42px/80px 'Pop';white-space:nowrap;box-shadow:0 0 26px rgba(203,251,97,.5),0 8px 16px rgba(0,0,0,.35);transform-origin:50% 50%}
    .sl-ing{position:relative;width:70px;height:44px;filter:drop-shadow(0 5px 5px rgba(0,0,0,.45))}
    .sl-ing i{position:absolute;display:block}
    .sl-ing .tp{left:10px;top:4px;width:50px;height:11px;clip-path:polygon(8% 0,92% 0,100% 100%,0 100%);background:linear-gradient(90deg,#f3c45a,#fff6d0 35%,#ffe9a3 60%,#e2ad45)}
    .sl-ing .fr{left:3px;top:15px;width:64px;height:27px;clip-path:polygon(10% 0,90% 0,100% 100%,0 100%);
      background:linear-gradient(100deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.5) 42%,rgba(255,255,255,0) 54%),linear-gradient(180deg,#ffd56b,#e3a93c 50%,#a8701a)}
    .sl-cn{width:66px;height:66px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:400 42px/1 'Anton';color:#fff;text-shadow:0 2px 4px rgba(0,0,0,.35);
      background:radial-gradient(circle at 35% 30%,#8ff0d0,#26a17b 55%,#11654d);border:3px solid #0b4f3b;box-shadow:inset 0 0 0 4px rgba(255,255,255,.25)}
    .sl-tap{font:400 120px/1 'Noto Color Emoji';filter:drop-shadow(0 10px 14px rgba(0,0,0,.55))}
    .sl-rip{border-radius:999px;border:5px solid #cbfb61}
    .sl-ban{display:flex;align-items:center;justify-content:center;gap:34px;border-radius:48px;background:linear-gradient(180deg,#143d33,#071a15);
      border:4px solid #ffd56b;overflow:hidden;transform-origin:50% 50%}
    .sl-ban .clip{position:absolute;inset:0;overflow:hidden;border-radius:44px}
    .sl-ban .sh{position:absolute;top:-40px;left:0;width:160px;height:280px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.13),rgba(255,255,255,0))}
    .sl-key{position:relative;flex:none;width:128px;height:128px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      background:radial-gradient(circle at 35% 28%,#fff6d2,#ffcf5e 46%,#c88a24 78%,#9a6514);border:5px solid #7a4f0c;
      box-shadow:inset 0 0 0 8px rgba(255,255,255,.2),inset 0 -12px 18px rgba(122,79,12,.45),0 10px 24px rgba(0,0,0,.45)}
    .sl-key .e{font-size:66px;line-height:1}
    .sl-ban .tx{position:relative;font:400 80px/0.98 'Anton';letter-spacing:1.5px;color:#fff;text-shadow:0 6px 18px rgba(0,0,0,.5);white-space:nowrap}
    .sl-ban .tx span{color:#ffd56b}
    `);
    const deco = d => { d.setAttribute('data-deco', ''); return d; };
    this.glow = deco(el('a sl-glow', '', { width: '1000px', height: '1000px', left: '-30px', top: '-60px' }));
    // the wallet panel: header, separator, four slots and four asset rows (rows live inside the panel)
    this.pan = el('a sl-pan', `<div class="sl-hd"><div class="sl-ic"><span class="e">👛</span></div><div class="t">Your Wallet</div>
      <div class="sl-new"><span class="e">🪂</span>New Drops</div></div><div class="sl-sep"></div>`, { left: PX + 'px', top: Y0 + 'px', width: PW + 'px', height: PH + 'px' });
    this.pan.setAttribute('data-grp', 'tap');
    this.newc = this.pan.querySelector('.sl-new');
    this.slots = RY.map(y => { const d = document.createElement('div'); d.className = 'sl-slot'; d.innerHTML = '<i></i><svg viewBox="0 0 42 42"><path d="M21 6 V32 M10 22 L21 33 L32 22" fill="none" stroke="rgba(64,228,168,.55)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg><b></b>'; d.style.top = y + 'px'; this.pan.appendChild(d); return d; });
    this.R = A.map((a, i) => { const d = document.createElement('div'); d.className = 'sl-row';
      d.innerHTML = `<div class="clip"><div class="sh"></div></div><div class="ic">${a.ic}</div><div class="n">${a.n}</div><div class="ok">${CHK}</div><div class="sb">Sell</div>`;
      d.style.top = RY[i] + 'px'; this.pan.appendChild(d);
      return { d, sh: d.querySelector('.sh'), ok: d.querySelector('.ok'), sb: d.querySelector('.sb') }; });
    // the tap on the last row's Sell button
    this.rip = deco(el('a sl-rip', '', { width: '160px', height: '80px' }));
    this.tap = el('a sl-tap', '👆'); this.tap.setAttribute('data-grp', 'tap');
    // the payoff banner
    this.ban = el('a sl-ban', `<div class="clip"><div class="sh"></div></div><div class="sl-key"><span class="e">🔑</span></div><div class="tx"><span>YOUR ASSETS,</span><br>YOUR CHOICE</div>`,
      { left: '70px', top: (Y1 + PH + GAP) + 'px', width: '800px', height: BH + 'px' });
    this.bsh = this.ban.querySelector('.sh'); this.key = this.ban.querySelector('.sl-key');
  }, draw(t, c) {
    const T0 = c.t0, tin = c.a.map(x => x - 0.12), D = c.a[3] + 0.8;   // D: "dropped" (369.79)
    // panel: rises in at the start, lifts just before "sell" to make room for the banner (so the room below is never empty for long)
    const pe = env(t, T0 + 0.22, 0.55, 0.9, 46), lift = rise(t, c.sell - 0.75, 0.7);
    const py = (Y1 - Y0) * lift + pe.y + bob(t, 4, 4.2) * pe.q;
    st(this.pan, pe.o, 0, py, pe.s);
    const yours = rise(t, c.yours - 0.05, 0.5), drop = hump((t - D + 0.17) / 0.9);
    const gp = 0.5 + 0.5 * Math.sin(2 * Math.PI * (t - T0) / 2.6);
    this.pan.style.boxShadow = `0 26px 60px rgba(0,0,0,.6),0 0 ${(30 + 30 * yours + 20 * drop).toFixed(0)}px rgba(255,213,107,${(0.16 + 0.1 * gp + 0.2 * yours + 0.2 * drop).toFixed(3)})`;
    st(this.glow, pe.o * (0.75 + 0.25 * gp), 0, py * 0.6, 1);
    // empty slots breathe gently (a wave runs down them) until their asset lands
    this.slots.forEach((s, i) => { const w = 0.5 + 0.5 * Math.sin(2 * Math.PI * (t - T0) / 1.6 - i * 0.9), land = rise(t, tin[i] - 0.24, 0.32);   // the empty slot clears just before its asset lands
      s.style.opacity = ((0.65 + 0.35 * w) * (1 - land)).toFixed(3); s.lastChild.previousSibling.style.transform = `translateY(${(5 * Math.sin(2 * Math.PI * (t - T0) / 1.6 - i * 0.9)).toFixed(1)}px)`; });
    // the four assets drop in on his words
    this.R.forEach((r, i) => {
      const e = env(t, tin[i], 0.46, 0.88, -14);
      st(r.d, e.o, 0, e.y, e.s);
      const f = rise(t, tin[i], 0.3) * (i < 3 ? 1 - rise(t, tin[i + 1], 0.45) : 1 - rise(t, D + 0.11, 0.6));
      const g = Math.max(f, 0.75 * drop * cl((t - tin[i]) * 4));
      r.d.style.borderColor = `rgba(${(64 + 191 * g) | 0},${(228 - 15 * g) | 0},${(168 - 61 * g) | 0},${(0.45 + 0.55 * g).toFixed(3)})`;
      r.d.style.boxShadow = `0 14px 30px rgba(0,0,0,.45),0 0 ${(24 + 26 * g).toFixed(0)}px rgba(255,213,107,${(0.45 * g).toFixed(3)}),inset 0 0 30px rgba(255,213,107,${(0.12 * g).toFixed(3)})`;
      const s = (t - (tin[i] + 0.25)) / 0.75; r.sh.style.opacity = s > 0 && s < 1 ? hump(s).toFixed(3) : 0;
      r.sh.style.transform = `translateX(${(-160 + cl(s) * (RW + 300)).toFixed(1)}px) skewX(-18deg)`;
      // received check, then on "sell" it gives way to a Sell button (bottom row first, a wave up)
      const ok = env(t, tin[i] + 0.22, 0.36, 0.3), sIn = c.sell - 0.16 + 0.06 * (3 - i), out = rise(t, sIn - 0.36, 0.32);
      st(r.ok, ok.o * (1 - out), 0, 0, ok.s * (1 - 0.5 * out));
      const sb = env(t, sIn, 0.36, 0.6); st(r.sb, sb.o, 36 * (1 - eo(sb.q)), 0, sb.s);
    });
    // New Drops chip on "dropped"
    const nc = env(t, D - 0.13, 0.42, 0.6); st(this.newc, nc.o, 0, 0, nc.s);
    const np = (0.5 + 0.5 * Math.sin(2 * Math.PI * (t - D) / 1.8)) * nc.q;
    this.newc.style.boxShadow = `0 0 ${(18 + 22 * np).toFixed(0)}px rgba(203,251,97,${(0.3 + 0.35 * np).toFixed(3)})`;
    // the finger taps the bottom row's Sell button
    const b = this.R[3].sb.getBoundingClientRect(), bx = b.left + b.width / 2, by = b.top + b.height / 2;
    const ta = c.sell + 0.02, tp = c.sell + 0.26, appr = eo((t - ta) / 0.26), press = hump((t - tp) / 0.16), leave = rise(t, tp + 0.16, 0.3);
    const to = cl((t - ta) / 0.18) * (1 - leave);
    this.tap.style.opacity = to.toFixed(3);
    this.tap.style.left = (bx - 52 + 70 * (1 - appr) + 50 * leave).toFixed(1) + 'px'; this.tap.style.top = (by - 6 + 90 * (1 - appr) + 10 * press - 30 * leave).toFixed(1) + 'px';
    if (press > 0) this.R[3].sb.style.transform += ` scale(${(1 - 0.08 * press).toFixed(3)})`;
    const rq = (t - tp - 0.04) / 0.5; this.rip.style.opacity = rq > 0 && rq < 1 ? (0.9 * (1 - rq)).toFixed(3) : 0;
    this.rip.style.width = b.width + 'px'; this.rip.style.height = b.height + 'px';
    this.rip.style.left = (bx - b.width / 2).toFixed(1) + 'px'; this.rip.style.top = (by - b.height / 2).toFixed(1) + 'px';
    this.rip.style.transform = `scale(${(1 + 0.45 * eo(cl(rq))).toFixed(3)})`;
    // the payoff banner rises on "they're your assets", then breathes with a slow shimmer
    const be = env(t, c.yours - 0.12, 0.5, 0.82, 54);
    st(this.ban, be.o, 0, be.y + bob(t, 3, 3.4, 1) * be.q, be.s);
    const bp = 0.5 + 0.5 * Math.sin(2 * Math.PI * (t - c.yours) / 1.8);
    this.ban.style.boxShadow = `0 20px 44px rgba(0,0,0,.55),0 0 ${(34 + 22 * bp * be.q).toFixed(0)}px rgba(255,213,107,${(0.25 + 0.2 * bp * be.q).toFixed(3)})`;
    const ss = ((t - c.yours - 0.35) % 2.2) / 0.9; this.bsh.style.opacity = t > c.yours + 0.35 && ss < 1 ? hump(ss).toFixed(3) : 0;
    this.bsh.style.transform = `translateX(${(-200 + cl(ss) * 1100).toFixed(1)}px) skewX(-18deg)`;
    this.key.style.transform = `rotate(${(8 * Math.sin(2 * Math.PI * (t - c.yours) / 2.4) * be.q).toFixed(2)}deg)`;
  } };
})();
