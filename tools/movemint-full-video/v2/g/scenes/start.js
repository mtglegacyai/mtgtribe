// 13. How to get started (v2, card 940 x 1175).
// Scott: "So how you get involved is you decide what you want to do ... You grab your wallet and you talk to your friend ...
// I got my phantom wallet ... you need this, you need to do this, you need to do that. And they're going to walk you through how to engage."
// A: a quiet three step outline appears ("how you get involved"); each step lights up on its word:
//    1 Decide Your Amount (decide), 2 Get Your Own Wallet (wallet), 3 Talk To Your Friend (friend).
//    On each "phantom" the focus goes back to the wallet step (gold rim, "Like Phantom" turns gold, the ghost waves), then returns to the friend.
// B: on "you need this / this / that" the three steps are ticked one by one.
// C: the steps rise and the payoff lands: They Walk You Through It (walk).
(() => {
  const RX = 56, RW = 828, RH = 228, ROWY = [112, 380, 648];     // the three step cards (final places)
  const OFF = 94;                                                // the steps sit 94 px lower (centred) until the banner needs the room
  const BAN = { cx: 470, cy: 998 };
  const NX = 30 + 82;                                            // node centre x inside a card (padding 30, node 164)
  const STEPS = [['🤔', 'Decide Your Amount', 'What Feels Comfortable'],
                 ['', 'Get Your Own Wallet', 'Like Phantom'],
                 ['💬', 'Talk To Your Friend', 'The One Who Shared This']];
  const st = (d, o, x = 0, y = 0, s = 1, r = 0) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  const mix = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
  const MINT = [64, 228, 168, 0.45], GOLD = [255, 213, 107, 1];

  S.start = { build(c) {
    css(`
    .st-gh{border-radius:34px;border:3px dashed rgba(64,228,168,.46);background:rgba(64,228,168,.05)}
    .st-gh .n{position:absolute;left:30px;top:32px;width:164px;height:164px;border-radius:50%;border:3px dashed rgba(64,228,168,.4);display:flex;align-items:center;justify-content:center;font:400 72px/1 'Anton';color:rgba(64,228,168,.55)}
    .st-gh b{position:absolute;left:226px;height:30px;border-radius:15px;background:rgba(255,255,255,.07)}
    .st-row{border-radius:34px;overflow:hidden;display:flex;align-items:center;gap:32px;padding:0 30px;
      background:linear-gradient(180deg,#123b32,#071a15);border:3px solid rgba(64,228,168,.45)}
    .st-node{position:relative;flex:none;width:164px;height:164px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      background:radial-gradient(circle at 50% 36%,#22644f,#0a241d 72%);border:5px solid #ffd56b;box-shadow:0 0 0 10px rgba(255,213,107,.12),inset 0 0 34px rgba(64,228,168,.3)}
    .st-node .em{font-size:90px;line-height:1;display:block}
    .st-bd{position:absolute;left:-12px;top:-12px;width:66px;height:66px}
    .st-bd i{position:absolute;inset:0;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 14px rgba(0,0,0,.5)}
    .st-bd .nb{background:radial-gradient(circle at 35% 30%,#fff3c4,#ffd56b 55%,#c08a2c);color:#03110d;font:400 42px/1 'Anton';font-style:normal}
    .st-bd .ck{background:#cbfb61;box-shadow:0 0 22px rgba(203,251,97,.7),0 6px 14px rgba(0,0,0,.5)}
    .st-bd .ck:after{content:'';position:absolute;left:24px;top:12px;width:15px;height:30px;border:solid #03110d;border-width:0 7px 7px 0;transform:rotate(45deg)}
    .st-tx{display:flex;flex-direction:column;gap:10px}
    .st-t{font:700 50px/1.08 'Pop';color:#fff;white-space:nowrap}
    .st-s{font:700 40px/1.15 'Pop','Noto Color Emoji';color:#40e4a8;white-space:nowrap}
    .st-pb{width:80px;height:128px;border-radius:20px;padding:5px;background:linear-gradient(145deg,#f3dfa6,#b98d3d 30%,#f6e4b0 52%,#a8792c 78%,#e9cf8e);box-shadow:0 8px 18px rgba(0,0,0,.5)}
    .st-pb .sc{position:relative;width:100%;height:100%;border-radius:15px;border:3px solid #000;background:linear-gradient(180deg,#14453a,#04130f);display:flex;align-items:center;justify-content:center}
    .st-pb .sc:before{content:'';position:absolute;left:50%;top:5px;width:24px;height:7px;margin-left:-12px;border-radius:4px;background:#000}
    .st-pb .sc:after{content:'';position:absolute;left:50%;bottom:6px;width:26px;height:4px;margin-left:-13px;border-radius:2px;background:rgba(255,255,255,.35)}
    .st-pb .e{font-size:54px;line-height:1;display:block;transform-origin:50% 70%}
    .st-sh{position:absolute;top:0;left:0;width:150px;height:100%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.16),rgba(255,255,255,0))}
    .st-ln{width:10px;border-radius:5px}
    .st-ln.g{border-left:4px dashed rgba(64,228,168,.35);width:4px;border-radius:0}
    .st-ln.f{background:linear-gradient(180deg,#ffd56b,#cbfb61);box-shadow:0 0 14px rgba(255,213,107,.6);transform-origin:50% 0}
    .st-ban{display:flex;align-items:center;gap:24px;height:128px;padding:0 44px 0 16px;border-radius:999px;overflow:hidden;
      background:linear-gradient(180deg,#e2ff8a,#bdf04c);color:#03110d;box-shadow:0 0 46px rgba(203,251,97,.32),0 18px 40px rgba(0,0,0,.5)}
    .st-ban .k{width:96px;height:96px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 36%,#1d5a48,#06211a 72%);border:4px solid #03110d}
    .st-ban .k .e{font-size:60px;line-height:1;display:block}
    .st-ban .tx{font:400 58px/1 'Anton';letter-spacing:1px;text-transform:uppercase;white-space:nowrap}
    .st-ban .bs{position:absolute;top:-10px;left:0;width:150px;height:160px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));transform:skewX(-18deg)}
    `);
    // links between the step nodes (behind the cards): a dashed guide, then a gold fill as the next step lights up
    this.LG = [0, 1].map(i => { const d = el('a st-ln g', '', { height: (ROWY[i + 1] - ROWY[i] - RH + 40) + 'px' }); pos(d, RX + NX - 2, ROWY[i] + RH - 20); d.dataset.deco = ''; return d; });
    this.LF = [0, 1].map(i => { const d = el('a st-ln f', '', { height: (ROWY[i + 1] - ROWY[i] - RH + 40) + 'px' }); pos(d, RX + NX - 5, ROWY[i] + RH - 20); d.dataset.deco = ''; return d; });
    // the quiet outline of the three steps
    this.G = ROWY.map((y, i) => { const d = el('a st-gh', `<div class="n">${i + 1}</div><b style="top:${78}px;width:420px"></b><b style="top:${126}px;width:300px"></b>`, { width: RW + 'px', height: RH + 'px' });
      pos(d, RX, y); d.dataset.grp = 's' + i; return d; });
    // the step cards
    this.R = STEPS.map(([e, t1, t2], i) => { const d = el('a st-row', `<div class="st-node">${e ? `<span class="em e">${e}</span>` : '<div class="em st-pb"><div class="sc"><span class="e st-ph">👻</span></div></div>'}<div class="st-bd"><i class="nb">${i + 1}</i><i class="ck"></i></div></div>
      <div class="st-tx"><div class="st-t">${t1}</div><div class="st-s">${t2}</div></div><div class="st-sh"></div>`, { width: RW + 'px', height: RH + 'px' });
      pos(d, RX, ROWY[i]); d.dataset.grp = 's' + i;
      return { d, node: d.querySelector('.st-node'), em: d.querySelector('.em'), nb: d.querySelector('.nb'), ck: d.querySelector('.ck'), t: d.querySelector('.st-t'), s: d.querySelector('.st-s'), sh: d.querySelector('.st-sh'), ph: d.querySelector('.st-ph') }; });
    // the payoff
    this.ban = el('a st-ban', '<div class="k"><span class="e">🤝</span></div><div class="tx">They Walk You Through It</div><div class="bs"></div>');
    center(this.ban, BAN.cx, BAN.cy); this.bk = this.ban.querySelector('.k'); this.bs = this.ban.querySelector('.bs');
  }, draw(t, c) {
    const on = [c.decide, c.wallet, c.friend].map(x => x - 0.1);
    const tk = [c.walk - 2.17, c.walk - 1.43, c.walk - 0.80];      // "you need this", "do this", "do that"
    const ph = [c.friend + 3.08, c.friend + 4.02];                  // "phantom" (426.72), "phantom" (427.66)
    const pe = eo((t - (ph[0] - 0.12)) / 0.32) * (1 - eio((t - (ph[1] + 0.62)) / 0.4));   // the wallet step has the focus while he names Phantom
    const rise = OFF * (1 - eio((t - (c.walk - 0.64)) / 0.5));       // the steps rise to make room for the banner
    // ---- the outline ----
    // a card lights up in the exact place of its outline (same box, so the dashed edge turns solid), with a small lift
    const lift = i => { const q = (t - on[i]) / 0.55; return q > 0 && q < 1 ? 1 + 0.024 * Math.sin(Math.PI * q) : 1; };
    this.G.forEach((g, i) => { const a = eo((t - (c.t0 + 0.22 + 0.12 * i)) / 0.45), out = eio((t - (on[i] - 0.1)) / 0.24);   // gone by on + 0.14
      st(g, a * (1 - out), 0, rise + 26 * (1 - a), lift(i)); });
    this.LG.forEach((g, i) => st(g, 0.9 * eo((t - (c.t0 + 0.4 + 0.12 * i)) / 0.45), 0, rise));
    this.LF.forEach((f, i) => { const q = eio((t - (on[i + 1] - 0.05)) / 0.4); f.style.opacity = q > 0 ? 1 : 0; f.style.transform = `translateY(${rise.toFixed(1)}px) scaleY(${q.toFixed(3)})`; });
    // ---- the steps ----
    this.R.forEach((r, i) => {
      const q = (t - on[i]) / 0.42; st(r.d, eo(cl(q * 1.5)), 0, rise, lift(i));
      const nq = (t - on[i] - 0.04) / 0.46; st(r.node, cl(nq * 2.5), 0, 0, nq <= 0 ? 0.4 : 0.4 + 0.6 * eb(nq));
      const tq = eo((t - on[i] - 0.1) / 0.4), sq = eo((t - on[i] - 0.22) / 0.4);
      st(r.t, tq, 40 * (1 - tq)); st(r.s, sq, 40 * (1 - sq));
      // focus: the step he is talking about wears the gold rim; each tick flashes it again
      const nx = i < 2 ? on[i + 1] : c.walk - 0.64, act = eo((t - on[i]) / 0.4) * (1 - eio((t - nx) / 0.4)) * (i === 2 ? 1 - pe : 1);
      const fq = (t - tk[i]) / 0.8, flash = fq > 0 && fq < 1 ? Math.sin(Math.PI * fq) : 0, g = Math.max(act, flash, i === 1 ? pe : 0);
      const bc = mix(MINT, GOLD, g); r.d.style.borderColor = `rgba(${bc[0] | 0},${bc[1] | 0},${bc[2] | 0},${bc[3].toFixed(2)})`;
      r.d.style.boxShadow = `0 0 ${(50 * g).toFixed(0)}px rgba(255,213,107,${(0.42 * g * (0.85 + 0.15 * Math.sin(2 * Math.PI * t / 1.8))).toFixed(3)}),0 18px 40px rgba(0,0,0,.5)`;
      const ag = Math.max(act, i === 1 ? pe : 0);
      st(r.em, 1, i === 1 ? 6 : 0, (i === 1 ? 4 : 0) + bob(t, 3 + 4 * ag, 2.4, i * 1.9), 1 + 0.03 * ag * Math.sin(2 * Math.PI * t / 2.4 + i), i === 1 ? 8 : 0);   // the phone leans a little, clear of the number badge
      if (i === 1) r.s.style.color = `rgb(${64 + 191 * pe | 0},${228 - 15 * pe | 0},${168 - 61 * pe | 0})`;   // "Like Phantom" turns gold while he names it
      // the number badge turns into a lime tick on "this / this / that"
      const kq = (t - (tk[i] - 0.08)) / 0.38; r.nb.style.opacity = (1 - eo((t - (tk[i] - 0.08)) / 0.22)).toFixed(3);
      st(r.ck, cl(kq * 3), 0, 0, kq <= 0 ? 0.3 : 0.3 + 0.7 * eb(kq));
      // a soft shine as the card lights up, and again as it is ticked
      const s1 = (t - on[i] - 0.18) / 0.8, s2 = (t - tk[i]) / 0.8, sp = s2 > 0 ? s2 : s1;
      r.sh.style.opacity = sp > 0 && sp < 1 ? Math.sin(Math.PI * sp).toFixed(3) : 0; r.sh.style.transform = `translateX(${(-170 + 1020 * cl(sp)).toFixed(1)}px) skewX(-18deg)`;
    });
    // the Phantom ghost waves when he names it
    let wv = 0, wsc = 0; ph.forEach(w => { const q = (t - (w - 0.08)) / 0.8; if (q > 0 && q < 1) { wv += 14 * Math.sin(q * Math.PI * 3) * (1 - q); wsc += 0.12 * Math.sin(Math.PI * q); } });
    this.R[1].ph.style.transform = `rotate(${wv.toFixed(2)}deg) scale(${(1 + wsc).toFixed(3)})`;
    // ---- the payoff ----
    const bq = (t - (c.walk - 0.12)) / 0.46;
    st(this.ban, eo(cl(bq * 1.6)), 0, 44 * (1 - eo(bq)), bq <= 0 ? 0.92 : 0.92 + 0.08 * eb(bq));
    const kq = (t - (c.walk + 0.02)) / 0.45; st(this.bk, cl(kq * 3), 0, 0, (kq <= 0 ? 0.4 : 0.4 + 0.6 * eb(kq)) * (1 + 0.04 * Math.sin(2 * Math.PI * (t - c.walk) / 1.4)), -14 * (1 - eo(kq)));
    const gl = eo((t - c.walk) / 0.5); this.ban.style.boxShadow = `0 0 ${(30 + 30 * gl).toFixed(0)}px rgba(203,251,97,${(0.22 + 0.16 * gl * (0.7 + 0.3 * Math.sin(2 * Math.PI * t / 1.6))).toFixed(3)}),0 18px 40px rgba(0,0,0,.5)`;
    const sq = (t - (c.walk + 0.4)) / 0.9; this.bs.style.opacity = sq > 0 && sq < 1 ? Math.sin(Math.PI * sq).toFixed(3) : 0; this.bs.style.transform = `translateX(${(-170 + 1000 * cl(sq)).toFixed(1)}px) skewX(-18deg)`;
  } };
})();
