// 3. Every trade pays a fee (v2, card 940 x 1175).
// A: crypto is traded all over the world (big globe), the globe becomes the Market; a wallet and the market trade MINT,
//    every trade drops a FEE coin into a jar (Transaction Fee, Gas Fee).
// B: just like a card payment at the grocery store, where the card company takes a fee.
// C: these gas fees (a chip and a row of FEE coins) are collected: the coins fly one by one into a ring, the developer's vault arrives
//    on "developer" behind the ring, swallows the coins, locks, and KEEPS IT AS PROFIT lands on "retained".
(() => {
  const st = (d, o, x = 0, y = 0, s = 1, r = 0, pre = '') => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `${pre}translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  // entrance (spring pop, optional slide) and exit (eased fade, slight shrink) envelope
  function env(t, tin, tout, o = {}) {
    const dur = o.dur ?? 0.4, from = o.from ?? 0.6, dy = o.dy ?? 0, dx = o.dx ?? 0, od = o.od ?? 0.35, os = o.os ?? 0.92;
    const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, x: dx, y: dy };
    const p = tout == null ? 0 : eio((t - tout) / od);
    return { o: eo(cl(q * 1.6)) * (1 - p), s: (from + (1 - from) * eb(q)) * (1 - (1 - os) * p), x: dx * (1 - eo(q)), y: dy * (1 - eo(q)) };
  }
  const put = (d, t, tin, tout, o = {}, ax = 0, ay = 0, r = 0) => { const e = env(t, tin, tout, o); st(d, e.o, e.x + ax, e.y + ay, e.s, r); return e; };
  const at = (d, cx, cy, w, h) => pos(d, cx - w / 2, cy - h / 2);

  // ---- layout ----
  const WAL = { x: 52, y: 118, w: 282, h: 318 }, MKT = { x: 606, y: 118, w: 282, h: 318 };
  const ACT = { cx: 470, w: 200, h: 80, yb: 286, ys: 390 };   // BUY and SELL chips, stacked between the two cards; the live one lights up
  const SPAWN = { y: 500, dx: 58 };                            // each FEE coin pops out under the chips, on the side of its trade
  const CD = 92, JAR = { x: 200, y: 578, w: 540, h: 320 };     // the jar holds 12 FEE coins (rows of 5, 4, 3)
  // pile slots in landing order: left-side trades fill the left, right-side trades the right, bottom row first
  const SLOTS = [[120, 208], [320, 208], [20, 208], [420, 208], [220, 208], [270, 130], [170, 130], [370, 130], [70, 130], [220, 52], [120, 52], [320, 52]];
  const GLOBE = { cx: 470, cy: 520, fs: 340 };
  const ROWX = i => 470 + (i - 3.5) * 104, ORDER = [3, 4, 2, 5, 1, 6, 0, 7];
  const ROW0 = 644, ROW1 = 252, CH0 = 512, CH1 = 128;          // coin row and its chip: centred first, then up
  const VLT = { x: 190, y: 476, w: 560, h: 604 }, DOOR = { cx: 470, cy: 476 + 40 + 180 };
  const RING = { r: 112, s: 0.84 }, RA = i => (247.5 - 45 * i) * Math.PI / 180;   // the collected coins: a ring inside the door, left coins on the left

  S.fees = { build(c) {
    css(`
    .fe-box{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}
    .fe-em{font:400 116px/1 'Noto Color Emoji'}
    .fe-t{font:700 46px/1.1 'Pop';color:#fff;white-space:nowrap}
    .fe-ac{width:${ACT.w}px;height:${ACT.h}px;justify-content:center;padding:0;font:700 46px/1 'Pop';letter-spacing:2px}
    .chip.g.fe-ac{background:rgba(40,30,6,.95)}
    .fe-coin{font:400 38px/1 'Anton';letter-spacing:1px;color:#5a3a06;box-shadow:inset 0 0 0 5px rgba(255,255,255,.3),inset 0 -8px 12px rgba(122,79,12,.45),0 8px 18px rgba(0,0,0,.45)}
    .fe-mint{font:400 36px/1 'Anton';letter-spacing:1px;box-shadow:inset 0 0 0 6px rgba(255,255,255,.35),inset 0 -8px 14px rgba(11,94,67,.5),0 0 34px rgba(64,228,168,.55),0 10px 22px rgba(0,0,0,.45)}
    .fe-orb{width:70px;height:70px;box-shadow:inset 0 0 0 4px rgba(255,255,255,.3),0 6px 14px rgba(0,0,0,.4)}
    .fe-globe{position:absolute;font:400 ${GLOBE.fs}px/1 'Noto Color Emoji';transform-origin:50% 50%}
    .fe-jar{position:absolute;border-radius:30px 30px 72px 72px;background:linear-gradient(90deg,rgba(255,255,255,.05),rgba(255,255,255,.17) 14%,rgba(255,255,255,.05) 30%,rgba(255,255,255,.02) 76%,rgba(255,255,255,.13));border:4px solid rgba(203,251,97,.65);box-shadow:inset 0 -46px 70px rgba(64,228,168,.16),0 22px 50px rgba(0,0,0,.5)}
    .fe-jar .lip{position:absolute;left:-18px;right:-18px;top:-28px;height:40px;border-radius:18px;background:linear-gradient(180deg,#fff2c6,#e9b54c 50%,#9c6a17);box-shadow:0 8px 16px rgba(0,0,0,.45)}
    .fe-jar .gl{position:absolute;left:26px;top:36px;width:28px;height:230px;border-radius:13px;background:linear-gradient(180deg,rgba(255,255,255,.38),rgba(255,255,255,0))}
    .fe-glow{position:absolute;border-radius:50%;pointer-events:none}
    .fe-cc{position:absolute;width:440px;height:278px;border-radius:30px;overflow:hidden;transform-origin:50% 50%;background:linear-gradient(135deg,#fff3c9 0%,#f4c860 26%,#dca13a 50%,#ffe8a6 72%,#c98b28 100%);box-shadow:0 28px 60px rgba(0,0,0,.6),inset 0 0 0 3px rgba(255,255,255,.45)}
    .fe-cc .emv{position:absolute;left:48px;top:92px;width:88px;height:68px;border-radius:13px;background:repeating-linear-gradient(90deg,transparent 0 26px,rgba(90,58,6,.35) 26px 28px),repeating-linear-gradient(0deg,transparent 0 21px,rgba(90,58,6,.35) 21px 23px),linear-gradient(135deg,#fff7da,#d6ab4f);border:2px solid rgba(90,58,6,.5)}
    .fe-cc .num{position:absolute;left:48px;bottom:38px;font:700 40px/1 'Pop';letter-spacing:7px;color:rgba(70,42,4,.72)}
    .fe-cc .nfc{position:absolute;left:156px;top:96px}
    .fe-cc .shine{position:absolute;top:-60px;left:0;width:130px;height:400px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent);transform:rotate(18deg)}
    .fe-pay{font:700 46px/1 'Pop';color:#cbfb61;white-space:nowrap}
    .fe-plus{font:400 62px/1 'Anton';color:#ffd56b;letter-spacing:2px;display:flex;align-items:center;gap:14px}
    .fe-door{position:absolute;width:360px;height:360px;border-radius:50%;background:radial-gradient(circle at 38% 32%,#4f746a,#1d3d36 46%,#0b1f1a 76%);border:16px solid #e2b24f;box-shadow:0 0 0 6px #7a5512,inset 0 0 0 12px rgba(0,0,0,.32),inset 0 0 44px rgba(0,0,0,.6),0 20px 44px rgba(0,0,0,.55)}
    .fe-door .bolt{position:absolute;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#c9962e 60%,#7a5512);box-shadow:0 2px 4px rgba(0,0,0,.5)}
    .fe-door .wheel{position:absolute;left:50%;top:50%;width:210px;height:210px;margin:-105px 0 0 -105px}
    .fe-door .sp{position:absolute;left:0;top:50%;width:210px;height:22px;margin-top:-11px;border-radius:11px;background:linear-gradient(180deg,#fff0bf,#d9a640 50%,#8a5c14);box-shadow:0 3px 6px rgba(0,0,0,.45)}
    .fe-door .sp:before,.fe-door .sp:after{content:'';position:absolute;top:-9px;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#e2b24f 55%,#7a5512)}
    .fe-door .sp:before{left:-12px}.fe-door .sp:after{right:-12px}
    .fe-door .hub{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#e2b24f 55%,#7a5512);box-shadow:0 4px 12px rgba(0,0,0,.55)}
    .fe-dev{position:absolute;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:16px;font:700 48px/1 'Pop';white-space:nowrap}
    .fe-slot{position:absolute;width:96px;height:96px;border-radius:50%;border:4px dashed rgba(255,213,107,.45)}
    .fe-stamp{text-align:center;padding:14px 40px 20px;transform-origin:50% 50%;background:rgba(24,3,6,.88)}
    .fe-stamp .sa{font:400 112px/1 'Anton';letter-spacing:3px}
    .fe-stamp .sb{font:400 50px/1 'Anton';letter-spacing:10px;margin-top:8px}
    `);
    // ---- A: trading ----
    this.wal = el('card fe-box', '<div class="fe-em">👛</div><div class="fe-t">Wallet</div>', { width: WAL.w + 'px', height: WAL.h + 'px' }); pos(this.wal, WAL.x, WAL.y);
    this.mkt = el('card fe-box', '<div class="fe-em" style="visibility:hidden">🌍</div><div class="fe-t">Market</div>', { width: MKT.w + 'px', height: MKT.h + 'px' }); pos(this.mkt, MKT.x, MKT.y);
    { const r = this.mkt.firstChild.getBoundingClientRect(); this.gT = { x: r.left + r.width / 2, y: r.top + r.height / 2, s: r.height / GLOBE.fs }; }
    this.orb = [0, 1, 2].map(() => { const d = document.createElement('div'); d.className = 'dot'; d.style.cssText = 'width:16px;height:16px;background:#ffd56b;box-shadow:0 0 14px #ffd56b'; this.mkt.appendChild(d); return d; });
    this.wal.dataset.grp = this.mkt.dataset.grp = 'trade';
    this.gglow = el('fe-glow', '', { width: '760px', height: '760px', background: 'radial-gradient(closest-side,rgba(64,228,168,.35),transparent)' }); this.gglow.dataset.deco = 1;
    this.globe = el('fe-globe', '🌍'); this.globe.dataset.grp = 'trade'; this.globe.style.zIndex = 2;
    { const r = this.globe.getBoundingClientRect(); this.gW = r.width; this.gH = r.height; }
    this.orbs = [...Array(6)].map((_, i) => { const d = el('coin fe-orb' + (i % 2 ? '' : ' m'), ''); d.dataset.deco = 1; return d; });
    this.cWorld = el('chip', '<span class="e">💱</span>Traded Worldwide', { fontSize: '46px' }); center(this.cWorld, 470, 880);
    this.mint = el('coin m fe-mint', 'MINT', { width: '116px', height: '116px', zIndex: 3 }); this.mint.dataset.grp = 'trade';
    this.aBuy = el('chip l fe-ac', 'BUY'); at(this.aBuy, ACT.cx, ACT.yb, ACT.w, ACT.h);
    this.aSell = el('chip g fe-ac', 'SELL'); at(this.aSell, ACT.cx, ACT.ys, ACT.w, ACT.h);
    // the MINT coin flies icon to icon: out of the market's globe into the purse (BUY) and back (SELL)
    this.walIcon = this.wal.firstChild;
    { const r = this.walIcon.getBoundingClientRect(); this.pW = { x: r.left + r.width / 2, y: r.top + r.height / 2 }; } this.pM = { x: this.gT.x, y: this.gT.y };
    this.jglow = el('fe-glow', '', { width: '640px', height: '300px', background: 'radial-gradient(closest-side,rgba(255,213,107,.38),transparent)' }); this.jglow.dataset.deco = 1; pos(this.jglow, 470 - 320, JAR.y + JAR.h - 170);
    this.jar = el('fe-jar', '<div class="lip"></div>', { width: JAR.w + 'px', height: JAR.h + 'px' }); pos(this.jar, JAR.x, JAR.y); this.jar.dataset.grp = 'jar'; this.jar.style.zIndex = 2;
    this.pile = SLOTS.map(([x, y]) => { const d = document.createElement('div'); d.className = 'coin fe-coin'; d.textContent = 'FEE'; d.style.cssText += `left:${x}px;top:${y}px;width:${CD}px;height:${CD}px`; this.jar.appendChild(d); return d; });
    { const g = document.createElement('div'); g.className = 'gl'; this.jar.appendChild(g); }
    this.fc = SLOTS.map(() => { const d = el('coin fe-coin', 'FEE', { width: CD + 'px', height: CD + 'px', zIndex: 1 }); d.dataset.grp = 'jar'; return d; });
    this.cFee = el('chip g', '<span class="e">🧾</span>Transaction Fee', { fontSize: '46px', lineHeight: '1.12' }); center(this.cFee, 470, 958);
    this.cGas = el('chip l', '<span class="e">⛽</span>Gas Fee', { fontSize: '46px', lineHeight: '1.12' }); center(this.cGas, 470, 1062);
    // ---- B: the card payment ----
    this.cc = el('fe-cc', '<div class="emv"></div><svg class="nfc" width="60" height="70" viewBox="0 0 60 70"><g fill="none" stroke="rgba(70,42,4,.7)" stroke-width="6" stroke-linecap="round"><path d="M10 20 Q20 35 10 50"/><path d="M24 12 Q38 35 24 58"/><path d="M38 4 Q56 35 38 66"/></g></svg><div class="num">•••• •••• ••••</div><div class="shine"></div>');
    pos(this.cc, 470 - 220, 540 - 139); this.shine = this.cc.querySelector('.shine'); this.cc.dataset.grp = 'jar';   // it dissolves in over the fading jar
    this.store = el('card fe-box', '<div class="fe-em" style="font-size:112px">🛒</div><div class="fe-t" style="font-size:44px">Groceries</div>', { width: '282px', height: '292px' }); pos(this.store, 565, 196);
    this.pay = el('a fe-pay', 'Pay'); center(this.pay, 474, 278);
    this.svgB = el('a', `<svg width="940" height="1175" viewBox="0 0 940 1175"><defs><linearGradient id="feB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd56b"/><stop offset="1" stop-color="#ffd56b" stop-opacity=".55"/></linearGradient></defs>
      <path id="fePay" fill="none" stroke="#cbfb61" stroke-width="10" stroke-linecap="round"/><path id="fePayH" d="M524 322 L550 342 L524 362" fill="none" stroke="#cbfb61" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <path id="feBr" fill="none" stroke="#ffd56b" stroke-opacity=".75" stroke-width="8" stroke-dasharray="6 18" stroke-linecap="round"/>
      <g id="feFlow">${[0, 1, 2].map(() => '<circle r="8" fill="#cbfb61"/>').join('')}</g></svg>`, { left: 0, top: 0 });
    this.svgB.dataset.deco = 1; this.pPay = this.svgB.querySelector('#fePay'); this.pPayH = this.svgB.querySelector('#fePayH'); this.pBr = this.svgB.querySelector('#feBr'); this.flow = [...this.svgB.querySelectorAll('#feFlow circle')];
    this.coGlow = el('fe-glow', '', { width: '700px', height: '460px', background: 'radial-gradient(closest-side,rgba(255,213,107,.42),transparent)' }); this.coGlow.dataset.deco = 1; at(this.coGlow, 470, 872, 700, 460);
    this.co = el('card fe-box', '<div class="fe-em" style="font-size:104px">🏦</div><div class="fe-t">The Card Company</div><div class="fe-plus"><span class="e" style="font-size:54px">🪙</span>+ FEE</div>', { width: '560px', height: '344px', gap: '10px', borderColor: 'rgba(255,213,107,.75)' }); at(this.co, 470, 872, 560, 344);
    this.coPlus = this.co.querySelector('.fe-plus'); this.co.dataset.grp = 'co';
    this.vc = el('coin fe-coin', 'FEE', { width: '96px', height: '96px' }); this.vc.dataset.grp = 'co';
    // ---- C: the developer keeps it ----
    this.cGas2 = el('chip g', '<span class="e">⛽</span>Gas Fees', { fontSize: '46px' }); center(this.cGas2, 470, CH1);
    this.slots = ORDER.map((_, i) => { const d = el('fe-slot'); d.dataset.deco = 1; at(d, ROWX(i), ROW1, 96, 96); return d; });
    this.row = [...Array(8)].map(() => { const d = el('coin fe-coin', 'FEE', { width: '96px', height: '96px', zIndex: 3 }); d.dataset.grp = 'vault'; return d; });
    this.dglow = el('fe-glow', '', { width: '620px', height: '620px', background: 'radial-gradient(closest-side,rgba(255,213,107,.42),transparent)' }); this.dglow.dataset.deco = 1; at(this.dglow, DOOR.cx, DOOR.cy, 620, 620);
    const bolts = [...Array(10)].map((_, i) => { const a = i / 10 * 2 * Math.PI; return `<div class="bolt" style="left:${164 + 138 * Math.cos(a) - 12}px;top:${164 + 138 * Math.sin(a) - 12}px"></div>`; }).join('');
    this.vlt = el('card', `<div class="fe-door" style="left:${(VLT.w - 360) / 2 - 3}px;top:37px">${bolts}<div class="wheel"><div class="sp"></div><div class="sp" style="transform:rotate(60deg)"></div><div class="sp" style="transform:rotate(120deg)"></div></div><div class="hub"></div></div>
      <div class="fe-dev" style="top:${VLT.h - 132}px"><span class="e" style="font-size:78px">🧑‍💻</span>The Developer</div>`, { width: VLT.w + 'px', height: VLT.h + 'px', borderColor: 'rgba(255,213,107,.75)', background: 'linear-gradient(180deg,#143a31,#071814)' });
    pos(this.vlt, VLT.x, VLT.y); this.vlt.dataset.grp = 'vault'; this.wheel = this.vlt.querySelector('.wheel');
    this.stamp = el('stamp fe-stamp', '<div class="sa">KEEPS IT</div><div class="sb">AS PROFIT</div>', { zIndex: 4 }); this.stamp.dataset.grp = 'vault';
    center(this.stamp, DOOR.cx, DOOR.cy);
    // every buy and sell Scott says (buy and sell, buy and sell, buy and sell), then the market keeps trading
    this.T = [c.buy, c.sell, c.bs[0], c.bs[0] + 0.32, c.bs[1], c.bs[1] + 0.25, c.bs[2], c.bs[2] + 0.23, c.fee - 0.7, c.fee + 0.58, c.gas + 0.59, c.gas + 1.84];
    this.H = this.T.map((tt, k) => { const s = tt - 0.06, nx = k + 1 < this.T.length ? this.T[k + 1] - 0.06 : 1e9, d = Math.min(0.45, nx - s);
      return { s, d, e: s + d, up: 112 + 18 * cl((d - 0.2) / 0.25), cont: nx - (s + d) < 0.05 }; });
  }, draw(t, c) {
    const T = this.T, H = this.H, tA = c.visa - 0.3, tB = c.dev - 3.05, tM = c.buy - 1.06, fA = 1 - eio((t - tA) / 0.35);
    let k = -1; H.forEach((h, i) => { if (t >= h.s) k = i; });
    // a soft squash on the icon that receives the coin (BUY lands in the purse, SELL in the globe)
    let bW = 0, bM = 0; H.forEach((h, i) => { if (t >= h.e && t < h.e + 0.3) { const v = Math.sin(Math.PI * (t - h.e) / 0.3); if (i % 2) bM = Math.max(bM, v); else bW = Math.max(bW, v); } });
    // ---------- A ----------
    // the globe: big for "exchanged all over the world", then it flies into the Market card
    { const e = env(t, c.t0 + 0.04, tA - 0.1, { from: 0.5, dur: 0.5 }), m = eio((t - tM) / 0.6), b = bob(t, 4, 3.4, 1.4) * m + bob(t, 10, 3.6) * (1 - m);
      const cx = GLOBE.cx + (this.gT.x - GLOBE.cx) * m, cy = GLOBE.cy + (this.gT.y - GLOBE.cy) * m + b, s = 1 + (this.gT.s - 1) * m;
      pos(this.globe, cx - this.gW / 2, cy - this.gH / 2); st(this.globe, e.o, 0, 0, s * e.s * (1 + 0.14 * bM), -6 * (1 - m) * Math.sin(t * 0.8));
      at(this.gglow, cx, cy, 760, 760); st(this.gglow, e.o * (1 - m) * (0.8 + 0.2 * Math.sin(2 * Math.PI * t / 2.4)), 0, 0, 0.4 + 0.6 * s);
      this.orbs.forEach((d, i) => { const a = 2 * Math.PI * ((t - c.t0) / 3.2 + i / 6), rx = 330 * s, ry = 100 * s, front = Math.sin(a) > 0;
        pos(d, cx + rx * Math.cos(a) - 35, cy + ry * Math.sin(a) - 35); d.style.zIndex = front ? 3 : 1;
        st(d, e.o * (1 - m) * (front ? 1 : 0.45) * cl((t - c.t0 - 0.2 - i * 0.08) / 0.3), 0, 0, (0.75 + 0.25 * Math.sin(a)) * Math.max(s, 0.3)); }); }
    put(this.cWorld, t, c.t0 + 0.92, tM - 0.05, { from: 0.6, dy: 24, od: 0.3 }, 0, bob(t, 3, 3.6, 0.5));   // on "exchanged" (t0 + 1.02)
    put(this.wal, t, tM + 0.32, tA - 0.1, { from: 0.7, dy: 30 }, 0, bob(t, 4, 3.4));   // after the globe has cleared its corner
    this.walIcon.style.transform = `scale(${(1 + 0.14 * bW).toFixed(3)})`;
    put(this.mkt, t, tM + 0.4, tA - 0.1, { from: 0.85, dy: 0 }, 0, bob(t, 4, 3.4, 1.4));
    this.orb.forEach((d, i) => { const a = 2 * Math.PI * ((t - c.t0) / 2.6 + i / 3); pos(d, 141 + 104 * Math.cos(a) - 8, 88 + 30 * Math.sin(a) - 8); d.style.opacity = (cl((t - tM - 0.55) / 0.3) * (Math.sin(a) > -0.2 ? 1 : 0.35)).toFixed(3); });
    // the MINT coin on every trade: BUY = market to wallet, SELL = wallet to market; quick trades ping-pong without a pause
    if (k >= 0 && t < tA + 0.4) { const h = H[k], buy = k % 2 === 0, A = buy ? this.pM : this.pW, B = buy ? this.pW : this.pM, q = cl((t - h.s) / h.d), e = eio(q);
      const ay = bob(t, 4, 3.4, buy ? 1.4 : 0), by = bob(t, 4, 3.4, buy ? 0 : 1.4);
      const fin = k > 0 && H[k - 1].cont ? 1 : cl(q / 0.18), fout = h.cont ? 1 : cl((1 - q) / 0.18);
      pos(this.mint, A.x + (B.x - A.x) * e - 58, A.y + ay + (B.y + by - A.y - ay) * e - h.up * Math.sin(Math.PI * e) - 58);
      st(this.mint, Math.min(fin, fout) * fA, 0, 0, 0.55 + 0.45 * Math.sin(Math.PI * e)); }
    else st(this.mint, 0);
    // BUY and SELL chips: the one Scott says lights up (glow, full colour, a small pulse), the other rests dimmed
    { const ea = env(t, H[0].s - 0.1, tA - 0.2, { from: 0.5 }); let L = 0, sw = 0;   // they leave first, so the card can dissolve in
      if (k >= 0) { const tg = k % 2, pv = k > 0 ? (k - 1) % 2 : 0; L = pv + (tg - pv) * eio((t - H[k].s) / 0.14); sw = Math.sin(Math.PI * cl((t - H[k].s) / 0.3)); }
      [[this.aBuy, 1 - L, k >= 0 && k % 2 === 0, '203,251,97'], [this.aSell, L, k % 2 === 1, '255,213,107']].forEach(([d, lit, on, rgb]) => {
        st(d, ea.o * (0.32 + 0.68 * lit), 0, 0, ea.s * (0.9 + 0.1 * lit + (on ? 0.06 * sw : 0)));
        d.style.boxShadow = `0 14px 34px rgba(0,0,0,.45),0 0 ${(34 * lit).toFixed(0)}px rgba(${rgb},${(0.55 * lit).toFixed(2)})`; }); }
    // the jar and its pile of FEE coins
    put(this.jar, t, tM + 0.45, tA, { from: 0.75, dy: 40 });
    let lastLand = -9;
    this.fc.forEach((d, i) => { const ts = T[i] + 0.08, land = ts + 0.62, [sx, sy] = SLOTS[i], x0 = 470 + (i % 2 ? SPAWN.dx : -SPAWN.dx), tx = JAR.x + 4 + sx + CD / 2, ty = JAR.y + 4 + sy + CD / 2;
      if (t >= land) lastLand = Math.max(lastLand, land);
      const pc = this.pile[i]; if (t < land) pc.style.opacity = 0; else { pc.style.opacity = 1; const b = cl((t - land) / 0.22); pc.style.transform = `scale(${(1 + 0.1 * Math.sin(Math.PI * b)).toFixed(3)},${(1 - 0.08 * Math.sin(Math.PI * b)).toFixed(3)})`; }
      if (t < ts || t >= land) { st(d, 0); return; }
      const qa = cl((t - ts) / 0.16), q2 = cl((t - ts - 0.1) / 0.52);
      pos(d, x0 + (tx - x0) * eio(q2) - CD / 2, SPAWN.y + (ty - SPAWN.y) * q2 * q2 - CD / 2); st(d, eo(qa), 0, 0, 0.5 + 0.5 * eb(qa)); });
    const pulse = t >= lastLand ? Math.exp(-(t - lastLand) / 0.25) : 0, fadeJ = Math.min(cl((t - tM - 0.45) / 0.4), fA);
    st(this.jglow, (0.4 + 0.6 * pulse) * fadeJ, 0, 0, 1 + 0.08 * pulse);
    put(this.cFee, t, c.fee - 0.1, tA, { from: 0.6, dy: 24 });
    put(this.cGas, t, c.gas - 0.1, tA, { from: 0.6, dy: 24 });
    // ---------- B ----------
    const fB = 1 - eio((t - (tB - 0.12)) / 0.35);   // the pay and fee lines leave just before the cards
    { const tin = c.visa - 0.1, q = (t - tin) / 0.5, e = env(t, tin, tB, { from: 0.7, dur: 0.5 }), m = eio((t - (c.shop - 0.35)) / 0.5);
      const flip = q <= 0 ? 75 : 75 * (1 - eo(q)), nudge = 16 * Math.sin(Math.PI * cl((t - (c.shop + 0.58)) / 0.35));
      const x = (236 - 470) * m + nudge, y = (342 - 540) * m + bob(t, 5, 3.2), s = e.s * (1.25 - 0.59 * m);
      st(this.cc, e.o, x, y, s, -4 + 4 * m, `perspective(1400px) rotateY(${flip.toFixed(1)}deg) `);
      this.shine.style.transform = `translateX(${(-200 + 820 * eio((t - (c.visa + 1.02)) / 0.7)).toFixed(0)}px) rotate(18deg)`; }
    put(this.store, t, c.shop - 0.1, tB, { from: 0.7, dx: 60 }, 0, bob(t, 4, 3.4, 0.8));
    put(this.pay, t, c.shop + 0.42, tB, { from: 0.6, dy: 14 });
    { const dp = eo((t - (c.shop + 0.35)) / 0.4); this.pPay.setAttribute('d', `M396 342 L${(396 + 148 * dp).toFixed(1)} 342`); this.pPay.style.opacity = dp > 0 ? fB : 0;
      this.pPayH.style.opacity = (cl((dp - 0.8) / 0.2) * fB).toFixed(3);
      this.flow.forEach((f, i) => { const ph = ((t - c.shop) / 0.9 + i / 3) % 1; f.setAttribute('cx', (402 + 136 * ph).toFixed(1)); f.setAttribute('cy', 342); f.style.opacity = dp >= 1 ? (Math.sin(Math.PI * ph) * fB).toFixed(3) : 0; });
      const db = eo((t - (c.vfee - 0.53)) / 0.4); this.pBr.setAttribute('d', `M474 380 L474 ${(380 + 310 * db).toFixed(1)}`); this.pBr.style.opacity = db > 0 ? fB : 0; }
    const eco = put(this.co, t, c.vfee - 0.6, tB, { from: 0.7, dy: 40 });
    const land = c.vfee + 0.37, plus = env(t, c.vfee + 0.34, null, { from: 0.5, dur: 0.35 }); st(this.coPlus, plus.o, 0, 0, plus.s);
    st(this.coGlow, (0.3 + 0.7 * (t >= land ? Math.exp(-(t - land) / 0.4) : 0)) * Math.min(eco.o, 1));
    if (t >= c.vfee - 0.23 && t < land + 0.16) { const qa = cl((t - (c.vfee - 0.23)) / 0.16), q2 = cl((t - (c.vfee - 0.08)) / 0.45), qs = cl((t - land) / 0.16);
      pos(this.vc, 474 - 48, 424 + (800 - 424) * q2 * q2 - 48); st(this.vc, eo(qa) * (1 - qs), 0, 0, (0.5 + 0.5 * eb(qa)) * (1 - 0.6 * qs)); }
    else st(this.vc, 0);
    // ---------- C ----------
    // Scott: "these gas fees (151.6) are typically (152.55) collected (153.16) by the developer (c.dev) of the currency and retained (c.keep)"
    const tG = c.dev - 2.9, tCol = c.dev - 1.43, tAbs = c.dev + 0.3, up = eio((t - tCol) / 0.5);
    put(this.cGas2, t, tG, null, { from: 0.6, dy: 20 }, 0, (CH0 - CH1) * (1 - up) + bob(t, 3, 3.6));
    const ev = put(this.vlt, t, c.dev - 0.1, null, { from: 0.8, dy: 40, dur: 0.45 });   // The Developer arrives on "developer", after the coins are collected
    let lastIn = -9;
    this.row.forEach((d, i) => { const j = ORDER.indexOf(i), tin = tG + 0.35 + i * 0.07, ts = tCol + 0.33 + j * 0.08, land = ts + 0.5, ta = tAbs + (7 - i) * 0.06;
      const x0 = ROWX(i), y0 = ROW1 + (ROW0 - ROW1) * (1 - up), by = bob(t, 3, 2.8, i * 0.7), rx = DOOR.cx + RING.r * Math.cos(RA(i)), ry = DOOR.cy + RING.r * Math.sin(RA(i));
      if (t >= ta + 0.42) lastIn = Math.max(lastIn, ta + 0.42);
      if (t < ts) { const e = env(t, tin, null, { from: 0.4, dy: -30 }), wv = 18 * Math.sin(Math.PI * cl((t - (c.dev - 2.0) - i * 0.05) / 0.45)); pos(d, x0 - 48, y0 - 48); st(d, e.o, e.x, e.y + by - wv, e.s); }
      else if (t < ta) { // "collected": one by one into the ring, a small hop, then a soft landing pop
        const q = cl((t - ts) / 0.5), x = x0 + (rx - x0) * eio(q), y = y0 + by * (1 - q) + (ry - y0) * Math.pow(q, 1.7) - 36 * Math.sin(Math.PI * cl(q * 1.4)) * (1 - q);
        const pop = 1 + 0.08 * Math.sin(Math.PI * cl((t - land) / 0.25));
        pos(d, x - 48, y - 48); st(d, 1, 0, 0, (1 - (1 - RING.s) * eio(q)) * pop); }
      else { // the ring swirls into the door: round and in, smaller, gone
        const q = eio((t - ta) / 0.42), a = RA(i) + 2.1 * q, r = RING.r * (1 - q);
        pos(d, DOOR.cx + r * Math.cos(a) - 48, DOOR.cy + r * Math.sin(a) - 48); st(d, 1 - eio((t - ta - 0.2) / 0.22), 0, 0, RING.s * (1 - 0.55 * q)); }
      st(this.slots[i], t < ts ? 0 : 0.9 * eo((t - ts) / 0.4)); });
    const dp = t >= lastIn ? Math.exp(-(t - lastIn) / 0.3) : 0;
    st(this.dglow, Math.min(ev.o, 1) * (0.32 + 0.12 * Math.sin(2 * Math.PI * t / 2.2) + 0.5 * dp), 0, 0, 1 + 0.06 * dp);
    this.wheel.style.transform = `rotate(${(150 * eio((t - (c.keep - 0.35)) / 0.7)).toFixed(1)}deg)`;   // the door locks on "retained"
    { const q = (t - (c.keep - 0.1)) / 0.24; if (q <= 0) st(this.stamp, 0, 0, 0, 1.55, -8);
      else { const s = 1.55 - 0.55 * eo(q) + 0.05 * Math.sin(Math.PI * cl((q - 1) / 1.2)); st(this.stamp, cl(q * 2.5), 0, 0, s, -8); } }
    const sh = t > c.keep + 0.14 && t < c.keep + 0.44 ? 7 * Math.sin((t - c.keep) * 70) * (1 - (t - c.keep - 0.14) / 0.3) : 0;
    if (ev.o > 0) this.vlt.style.transform += ` translateX(${sh.toFixed(1)}px)`;
  } };
})();
