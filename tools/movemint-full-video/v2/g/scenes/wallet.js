// 9. Your tokens stay in your wallet (v2, card 940 x 1175).
// Scott: "Here, you're not sending your money anywhere. ... you're going to get your own crypto wallet, Trust Wallet,
// MetaMask, Phantom Wallet, whatever wallet, decentralized wallet that you control, only you control."
// A: your money sits in a gold disc; arrows try to carry it off to A Stranger and A Platform, red crosses block both:
//    Not Sent Anywhere.
// B: the strangers fade, and your own wallet (a phone) forms around the same disc; as it moves into the phone the bag flips
//    into a MINT coin and its label swaps from Your Money to Your MINT, in one moment (what sits in the wallet is your MINT,
//    never "money"); faint dashed slots wait in the phone, and Trust Wallet, MetaMask and Phantom land in them as he names them.
// C: on "you control" a closed gold lock clicks onto your MINT and the banner lands; on "only" the word ONLY springs into it.
//    (No open padlock before that: an open lock on your money would read as unsafe.)
(() => {
  const st = (d, o, x = 0, y = 0, s = 1, r = 0) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  // entrance (spring pop, optional slide) and exit (eased fade, optional slide and shrink)
  function env(t, tin, tout, o = {}) {
    const dur = o.dur ?? 0.42, from = o.from ?? 0.6, dy = o.dy ?? 0, dx = o.dx ?? 0, od = o.od ?? 0.38, os = o.os ?? 0.94, oy = o.oy ?? 0;
    const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, x: dx, y: dy };
    const p = tout == null ? 0 : eio((t - tout) / od);
    return { o: eo(cl(q * 1.6)) * (1 - p), s: (from + (1 - from) * eb(q)) * (1 - (1 - os) * p), x: dx * (1 - eo(q)), y: dy * (1 - eo(q)) + oy * p };
  }
  const put = (d, t, tin, tout, o = {}, r = 0) => { const e = env(t, tin, tout, o); st(d, e.o, e.x, e.y, e.s, r); return e; };
  const at = (d, cx, cy, w, h) => pos(d, cx - w / 2, cy - h / 2);

  // ---- layout ----
  const CIR = { cx: 470, cy: 312, d: 240 };                     // the money disc: the same spot in both phases
  const LAB = { cx: 470, cy: 482 };                             // "Your Money" under it
  const LOCK = { cx: 584, cy: 372, d: 106 };                    // padlock badge on the disc's rim (phase C), clear of the label below
  const PH = { x: 190, y: 50, w: 560, h: 880 };                 // the phone; its screen content starts at (202, 62)
  const SX = PH.x + 12, SY = PH.y + 12;
  const ROWY = [473, 589, 705];                                 // wallet rows, in screen coordinates
  const BAN = { x: 48, y: 968, w: 844, h: 134 };
  const DY = 100;                                               // the phone sits 100 px lower (centred) until the banner needs the room
  const TIL = [{ cx: 228, cy: 758 }, { cx: 712, cy: 758 }], TW = 352, TH = 236;
  const VER = { cx: 470, cy: 988 };
  const ARC = ['M354,290 C258,290 228,372 228,470 L228,632', 'M586,290 C682,290 712,372 712,470 L712,632'];
  const XY = 542;                                               // the height at which a red cross blocks each arrow
  const MINT_ICON = true;                                       // the money bag flips into a MINT coin as the label swaps (false keeps the bag)

  S.wallet = { build(c) {
    css(`
    .wl-glow{border-radius:50%;background:radial-gradient(circle,rgba(64,228,168,.55),rgba(64,228,168,.12) 45%,rgba(64,228,168,0) 70%)}
    .wl-cir{border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 36%,#215f4e,#0a241d 72%);
      border:6px solid #ffd56b;box-shadow:0 0 0 12px rgba(255,213,107,.13),0 22px 50px rgba(0,0,0,.55),inset 0 0 44px rgba(64,228,168,.3)}
    .wl-cir .e{font-size:138px;line-height:1;display:block}
    .wl-mc{left:34px;top:34px;width:160px;height:160px;border-width:6px;font:400 52px/1 'Anton';letter-spacing:1px;color:#03251b;opacity:0;
      box-shadow:inset 0 0 0 7px rgba(255,255,255,.3),inset 0 -12px 18px rgba(11,94,67,.45),0 0 30px rgba(64,228,168,.55),0 10px 22px rgba(0,0,0,.45)}
    .wl-lab{font:700 50px/1.1 'Pop';color:#cbfb61;white-space:nowrap;text-shadow:0 4px 16px rgba(0,0,0,.6)}
    .wl-tile{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px}
    .wl-tile .ic{width:128px;height:128px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,#2a4a44,#0d1f1b 72%);border:3px solid rgba(255,255,255,.38);box-shadow:0 8px 20px rgba(0,0,0,.45)}
    .wl-tile .ic .e{font-size:78px;line-height:1}
    .wl-tile .t{font:700 46px/1 'Pop';color:#fff;white-space:nowrap}
    .wl-x{border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8794,#ff4d5e 55%,#c01f33);border:5px solid #fff;box-shadow:0 0 34px rgba(255,77,94,.65),0 10px 22px rgba(0,0,0,.5)}
    .wl-x:before,.wl-x:after{content:'';position:absolute;left:50%;top:50%;width:56px;height:13px;border-radius:7px;background:#fff;transform:translate(-50%,-50%) rotate(45deg)}
    .wl-x:after{transform:translate(-50%,-50%) rotate(-45deg)}
    .wl-ver{font-size:48px;padding:16px 38px;box-shadow:0 0 36px rgba(203,251,97,.35),0 14px 34px rgba(0,0,0,.45)}
    .wl-ver .e{font-size:50px}
    .wl-pglow{border-radius:70px;box-shadow:0 0 90px 20px rgba(255,213,107,.55)}
    .wl-ph .s{background:radial-gradient(420px 340px at 50% 30%,rgba(64,228,168,.16),transparent 70%),linear-gradient(180deg,#0b2a23,#03100c)}
    .wl-notch{position:absolute;left:198px;top:16px;width:140px;height:38px;border-radius:20px;background:#000}
    .wl-gh{position:absolute;left:26px;width:484px;height:100px;border-radius:28px;border:3px dashed rgba(64,228,168,.32)}
    .wl-home{position:absolute;left:188px;top:830px;width:160px;height:8px;border-radius:4px;background:rgba(255,255,255,.35)}
    .wl-hd{position:absolute;left:0;right:0;top:62px;text-align:center;font:700 46px/1.1 'Pop';color:#fff;white-space:nowrap}
    .wl-row{position:absolute;left:26px;width:484px;height:100px;border-radius:28px;overflow:hidden;display:flex;align-items:center;gap:20px;padding:0 22px 0 14px;
      background:linear-gradient(180deg,rgba(255,255,255,.11),rgba(255,255,255,.04));border:2px solid rgba(64,228,168,.4)}
    .wl-row .ic{width:74px;height:74px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,#1f5a4b,#0a241d 70%);border:3px solid rgba(255,213,107,.9)}
    .wl-row .ic .e{font-size:44px;line-height:1}
    .wl-row .n{font:700 44px/1 'Pop';color:#fff;white-space:nowrap}
    .wl-row .ck{margin-left:auto;width:54px;height:54px;border-radius:50%;background:#cbfb61;position:relative;flex:none;box-shadow:0 0 18px rgba(203,251,97,.45)}
    .wl-row .ck:after{content:'';position:absolute;left:19px;top:9px;width:13px;height:26px;border:solid #03110d;border-width:0 6px 6px 0;transform:rotate(45deg)}
    .wl-row .sh{position:absolute;top:0;left:0;width:130px;height:100%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.2),rgba(255,255,255,0))}
    .wl-lock{border-radius:50%;background:radial-gradient(circle at 35% 30%,#2a6b58,#0b2a22 70%);border:5px solid #ffd56b;box-shadow:0 10px 24px rgba(0,0,0,.55)}
    .wl-lock .e{position:absolute;left:0;top:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;font-size:58px;line-height:1}
    .wl-ring{border-radius:50%;border:6px solid #ffd56b;box-shadow:0 0 24px rgba(255,213,107,.6)}
    .wl-ban{display:flex;align-items:center;justify-content:center;gap:22px;border-radius:999px;overflow:hidden;
      background:linear-gradient(180deg,#14402f,#06180f);border:4px solid #ffd56b;box-shadow:0 0 44px rgba(255,213,107,.28),0 18px 40px rgba(0,0,0,.5)}
    .wl-ban .k{width:90px;height:90px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,#fff3c4,#ffd56b 55%,#c08a2c);box-shadow:0 6px 16px rgba(0,0,0,.4)}
    .wl-ban .k .e{font-size:52px;line-height:1}
    .wl-ban .tx{display:flex;align-items:center;font:400 74px/1 'Anton';letter-spacing:2px;color:#fff;white-space:nowrap;text-transform:uppercase}
    .wl-ban .ow{position:relative;display:inline-block;height:74px}
    .wl-ban .on{position:absolute;left:0;top:0;color:#ffd56b;text-shadow:0 0 22px rgba(255,213,107,.55);transform-origin:50% 60%}
    .wl-ban .bs{position:absolute;top:-10px;left:0;width:140px;height:160px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.16),rgba(255,255,255,0));transform:skewX(-18deg)}
    `);
    // phase A: arrows (svg, decorative lines), destinations, red crosses, verdict
    const svg = `<svg width="${CW}" height="${CH}" viewBox="0 0 ${CW} ${CH}" style="position:absolute;left:0;top:0;overflow:visible">
      ${ARC.map((d, i) => `<path id="wg${i}" d="${d}" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 16"/>
      <path id="wa${i}" d="${d}" fill="none" stroke="#ffd56b" stroke-width="12" stroke-linecap="round"/>
      <path id="wh${i}" d="M-6,-17 L24,0 L-6,17 Z" fill="#ffd56b" stroke="#ffd56b" stroke-width="5" stroke-linejoin="round"/>`).join('')}</svg>`;
    this.arcs = el('a', svg, { left: '0px', top: '0px', width: CW + 'px', height: CH + 'px' }); this.arcs.dataset.deco = '';
    this.A = [0, 1].map(i => { const g = this.arcs.querySelector('#wg' + i), a = this.arcs.querySelector('#wa' + i), h = this.arcs.querySelector('#wh' + i), L = a.getTotalLength();
      let lo = 0, hi = L; for (let k = 0; k < 30; k++) { const m = (lo + hi) / 2; if (a.getPointAtLength(m).y < XY) lo = m; else hi = m; }
      const P = a.getPointAtLength(lo); return { g, a, h, L, XL: lo, X: { x: P.x, y: P.y } }; });
    this.T = [['👤', 'A Stranger'], ['🏢', 'A Platform']].map(([e, n], i) => { const d = el('card wl-tile', `<div class="ic"><span class="e">${e}</span></div><div class="t">${n}</div>`, { width: TW + 'px', height: TH + 'px' });
      at(d, TIL[i].cx, TIL[i].cy, TW, TH); return d; });
    this.XB = this.A.map(A => { const d = el('a wl-ring', '', { width: '104px', height: '104px', borderColor: '#ff4d5e', boxShadow: '0 0 24px rgba(255,77,94,.7)' }); at(d, A.X.x, A.X.y, 104, 104); d.dataset.deco = ''; return d; });
    this.X = this.A.map(A => { const d = el('a wl-x', '', { width: '104px', height: '104px' }); at(d, A.X.x, A.X.y, 104, 104); return d; });
    this.ver = el('chip l wl-ver', '<span class="e">✋</span>Not Sent Anywhere'); center(this.ver, VER.cx, VER.cy);

    // phase B: gold glow and phone (behind the money disc)
    this.pglow = el('a wl-pglow', '', { width: (PH.w - 20) + 'px', height: (PH.h - 20) + 'px' }); pos(this.pglow, PH.x + 10, PH.y + 10); this.pglow.dataset.deco = '';
    this.ph = el('phone wl-ph', `<div class="s"><div class="wl-notch"></div><div class="wl-hd">Your Own Wallet</div>
      ${ROWY.map(y => `<div class="wl-gh" style="top:${y}px"></div>`).join('')}
      ${[['🛡️', 'Trust Wallet'], ['🦊', 'MetaMask'], ['👻', 'Phantom']].map(([e, n], i) => `<div class="wl-row" style="top:${ROWY[i]}px"><div class="ic"><span class="e">${e}</span></div><div class="n">${n}</div><div class="ck"></div><div class="sh"></div></div>`).join('')}
      <div class="wl-home"></div></div>`, { width: PH.w + 'px', height: PH.h + 'px' }); pos(this.ph, PH.x, PH.y); this.ph.dataset.grp = 'ph';
    this.hd = this.ph.querySelector('.wl-hd'); this.rows = [...this.ph.querySelectorAll('.wl-row')]; this.notch = this.ph.querySelector('.wl-notch'); this.gh = [...this.ph.querySelectorAll('.wl-gh')]; this.home = this.ph.querySelector('.wl-home');

    // the money disc and its label: on screen through both phases
    this.glow = el('a wl-glow', '', { width: '420px', height: '420px' }); at(this.glow, CIR.cx, CIR.cy, 420, 420); this.glow.dataset.deco = '';
    this.cir = el('a wl-cir', '<span class="e">💰</span><div class="coin m wl-mc">MINT</div>', { width: CIR.d + 'px', height: CIR.d + 'px' }); at(this.cir, CIR.cx, CIR.cy, CIR.d, CIR.d); this.cir.dataset.grp = 'ph';
    this.bag = this.cir.querySelector('.e'); this.mc = this.cir.querySelector('.wl-mc');
    this.lab = el('a wl-lab', 'Your Money'); center(this.lab, LAB.cx, LAB.cy); this.lab.dataset.grp = 'ph';
    this.lab2 = el('a wl-lab', 'Your MINT'); center(this.lab2, LAB.cx, LAB.cy); this.lab2.dataset.grp = 'ph';   // its label once it is in your own wallet
    this.ring = el('a wl-ring', '', { width: LOCK.d + 'px', height: LOCK.d + 'px' }); at(this.ring, LOCK.cx, LOCK.cy, LOCK.d, LOCK.d); this.ring.dataset.deco = '';
    this.lock = el('a wl-lock', '<span class="e">🔒</span>', { width: LOCK.d + 'px', height: LOCK.d + 'px' }); at(this.lock, LOCK.cx, LOCK.cy, LOCK.d, LOCK.d); this.lock.dataset.grp = 'ph';

    // phase C: the banner, ONLY grows into it
    this.ban = el('a wl-ban', '<div class="k"><span class="e">🔑</span></div><div class="tx"><span class="ow"><span class="on">Only&nbsp;</span></span>You Control It</div><div class="bs"></div>', { width: BAN.w + 'px', height: BAN.h + 'px' }); pos(this.ban, BAN.x, BAN.y);
    this.ow = this.ban.querySelector('.ow'); this.on = this.ban.querySelector('.on'); this.bs = this.ban.querySelector('.bs');
    this.onW = this.on.getBoundingClientRect().width;
  }, draw(t, c) {
    const OUT = c.own - 0.62;                                   // phase A leaves, phone forms at c.own
    // ---- the money disc (both phases) ----
    // the money and its wallet sit 100 px lower (centred) while the phone is alone, and rise to make room for the banner
    // (40 px higher in phase A, where the strangers need the room below); it opens the scene nearer the middle and glides up
    // to its phase A spot as he says "sending", before the arrows leave it
    const off = -40 + 170 * (1 - eio((t - (c.nowhere - 0.35)) / 0.6)) + (DY + 40) * eio((t - (c.own - 0.5)) / 0.7) - DY * eio((t - (c.control - 0.72)) / 0.55);
    // the money opens the scene: it grows in under the crossfade from burn (more than half there by t0, settled by t0+0.25),
    // so the card is never empty; a soft gold pulse marks "sending" (c.nowhere)
    const ce = env(t, c.t0 - 0.3, null, { dur: 0.55, from: 0.78 });
    const nq = (t - (c.nowhere - 0.05)) / 0.6, nb = nq > 0 && nq < 1 ? 0.045 * Math.sin(Math.PI * nq) : 0;
    st(this.cir, ce.o, 0, off, ce.s * (1 + nb)); this.glow.style.transform = `translateY(${off.toFixed(1)}px) scale(${(1 + 2 * nb).toFixed(3)})`; 
    this.glow.style.opacity = cl(ce.o * (0.7 + 0.3 * Math.sin(2 * Math.PI * t / 2.2)) + 4 * nb).toFixed(3);
    const le = env(t, c.nowhere - 0.25, null, { dur: 0.4, from: 0.85, dy: 24 });   // QA round 3: in 0.3 s sooner, so the hand-over from burn has no dead beat
    // as the disc glides into the phone, Your Money rolls up and out and Your MINT rolls up into its place (a short overlap, no ghosting)
    const sw = cl((t - (c.own - 0.2)) / 0.5), so = eio(sw / 0.6), si = eio((sw - 0.4) / 0.6), sy = 18 * eio(sw);
    st(this.lab, le.o * (1 - so), 0, le.y + off - sy, le.s); st(this.lab2, le.o * si, 0, le.y + off + 18 - sy, le.s);
    // the bag flips edge-on and the MINT coin flips in from the other side (half way at the label swap's midpoint, so they read as one moment)
    const f = MINT_ICON ? eio(sw) : 0, bb = bob(t, 6, 2.6), bs = (1 + 0.025 * Math.sin(2 * Math.PI * t / 2.6)) * (1 + 0.08 * Math.sin(Math.PI * f));
    const flip = (d, o, a) => { d.style.opacity = o; d.style.transform = `translateY(${bb.toFixed(1)}px) perspective(600px) rotateY(${a.toFixed(1)}deg) scale(${bs.toFixed(3)})`; };
    flip(this.bag, f < 0.5 ? 1 : 0, 180 * Math.min(f, 0.5)); flip(this.mc, f >= 0.5 ? 1 : 0, -180 * (1 - Math.max(f, 0.5)));

    // ---- phase A ----
    const tT = [c.nowhere + 0.12, c.nowhere + 0.24], tX = [c.nowhere + 0.62, c.nowhere + 0.76];
    this.T.forEach((d, i) => { put(d, t, tT[i], OUT + 0.06 * i, { dur: 0.45, from: 0.7, dy: 40, oy: 34 });
      const k = eo((t - tX[i] - 0.1) / 0.35); d.style.borderColor = `rgba(${Math.round(64 + 191 * k)},${Math.round(228 - 151 * k)},${Math.round(168 - 74 * k)},${(0.45 + 0.2 * k).toFixed(2)})`;
      d.querySelector('.ic').style.filter = `grayscale(${(0.85 * k).toFixed(2)}) brightness(${(1 - 0.25 * k).toFixed(2)})`; });
    const aOut = 1 - eio((t - OUT) / 0.38);
    this.A.forEach((A, i) => {
      A.g.style.opacity = (0.9 * eo((t - tT[i] - 0.1) / 0.35) * aOut * (1 - 0.6 * eo((t - tX[i]) / 0.4))).toFixed(3);
      // the gold arrow runs toward the stranger, stops at the cross and backs off a little when it is blocked
      const run = eio((t - (tT[i] + 0.16)) / (tX[i] - tT[i] - 0.12)), back = eo((t - tX[i]) / 0.3);
      const L0 = 20, stopL = A.XL - 66, l = Math.max(L0 + 0.5, L0 + (stopL - L0) * run - 22 * back);   // starts just outside the disc
      const vis = run > 0 ? aOut * (1 - 0.45 * back) * cl((l - L0) / 26) : 0;
      A.a.setAttribute('stroke-dasharray', `0 ${L0} ${(l - L0).toFixed(1)} 2000`); A.a.style.opacity = vis.toFixed(3);
      const p = A.a.getPointAtLength(l), q = A.a.getPointAtLength(Math.max(0, l - 2)), ang = Math.atan2(p.y - q.y, p.x - q.x) * 180 / Math.PI;
      A.h.setAttribute('transform', `translate(${p.x.toFixed(1)},${p.y.toFixed(1)}) rotate(${ang.toFixed(1)})`); A.h.style.opacity = vis.toFixed(3);
      const xe = env(t, tX[i] - 0.08, OUT + 0.04, { dur: 0.4, from: 0.3 }), xb = (t - tX[i]) / 0.55;   // a red shock ring as each cross lands
      st(this.XB[i], xb > 0 && xb < 1 ? 0.9 * (1 - eo(xb)) : 0, 0, 0, 1 + 0.9 * eo(xb));
      st(this.X[i], xe.o, 0, 0, xe.s * (1 + 0.035 * Math.sin(2 * Math.PI * (t - tX[i]) / 1.6)), -12 * (1 - eo((t - tX[i] + 0.08) / 0.4)));
    });
    put(this.ver, t, c.nowhere + 1.02, OUT + 0.1, { dur: 0.45, from: 0.6, dy: 30, oy: 30 });

    // ---- phase B: the phone forms around the money ----
    const pq = eo((t - (c.own - 0.12)) / 0.5);
    st(this.ph, cl(pq * 1.4), 0, 26 * (1 - pq) + off, 0.9 + 0.1 * pq);
    this.gh.forEach((g, i) => { g.style.opacity = (eo((t - (c.own + 0.3 + 0.08 * i)) / 0.4) * (1 - eo((t - (c.w[i] - 0.05)) / 0.3))).toFixed(3); });
    fade(this.hd, t, c.own + 0.22, 1e9, 0.4, 14); this.notch.style.opacity = this.home.style.opacity = 1;
    this.rows.forEach((r, i) => { const q = eo((t - (c.w[i] - 0.12)) / 0.42); r.style.opacity = cl(q * 1.5).toFixed(3); r.style.transform = `translateX(${(44 * (1 - q)).toFixed(1)}px)`;
      const ck = r.querySelector('.ck'), cq = (t - (c.w[i] + 0.12)) / 0.36; ck.style.opacity = cl(cq * 3).toFixed(3); ck.style.transform = `scale(${cq <= 0 ? 0.3 : (0.3 + 0.7 * eb(cq)).toFixed(3)})`;
      // a soft shine across each row: once as it lands, then on "whatever wallet"
      const s1 = (t - (c.w[i] + 0.15)) / 0.7, s2 = (t - (c.only - 3.62 + 0.18 * i)) / 0.8, sp = s2 > 0 && s2 < 1 ? s2 : s1;
      const sh = r.querySelector('.sh'); sh.style.opacity = sp > 0 && sp < 1 ? Math.sin(Math.PI * sp).toFixed(3) : 0; sh.style.transform = `translateX(${(-140 + 640 * cl(sp)).toFixed(1)}px)`; });

    // ---- phase C: a closed gold lock clicks onto the money (it swings level as it lands, a gold ring bursts), the banner lands, ONLY springs in ----
    const tc = c.control - 0.1, lk = env(t, tc, null, { dur: 0.45, from: 0.3 });
    st(this.lock, lk.o, 0, off, lk.s, -16 * (1 - eo((t - tc) / 0.5)));
    const rq = (t - tc - 0.24) / 0.75; st(this.ring, rq > 0 && rq < 1 ? 1 - eo(rq) : 0, 0, off, 1 + 1.5 * eo(rq));
    const gl = eo((t - tc) / 0.5); this.pglow.style.opacity = (pq * gl * (0.55 + 0.25 * Math.sin(2 * Math.PI * (t - tc) / 1.8))).toFixed(3); this.pglow.style.transform = `translateY(${off.toFixed(1)}px)`;
    this.lock.style.borderColor = '#ffd56b'; this.lock.style.boxShadow = `0 10px 24px rgba(0,0,0,.55),0 0 ${(34 * gl).toFixed(0)}px rgba(255,213,107,${(0.7 * gl).toFixed(2)})`;
    put(this.ban, t, c.control + 0.06, null, { dur: 0.48, from: 0.8, dy: 40 });
    // the words part to open a gap, then ONLY springs into it
    const wq = (t - (c.only - 0.16)) / 0.32, oq = (t - (c.only + 0.0)) / 0.4;
    this.ow.style.width = (this.onW * eio(wq)).toFixed(1) + 'px';
    this.on.style.opacity = cl(oq * 2.5).toFixed(3); this.on.style.transform = `scale(${oq <= 0 ? 0.35 : (0.35 + 0.65 * eb(oq)).toFixed(3)})`;
    const bq = (t - (c.only + 0.25)) / 0.56; this.bs.style.opacity = bq > 0 && bq < 1 ? Math.sin(Math.PI * bq).toFixed(3) : 0; this.bs.style.transform = `translateX(${(-160 + 1000 * cl(bq)).toFixed(1)}px) skewX(-18deg)`;
  } };
})();
