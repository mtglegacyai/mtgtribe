// 12. Everything is on the blockchain (v2, card 940 x 1175).
// Scott: "...he's showing every transaction ledgered on the blockchain. There's a telegram group ... you put your Solana address
// ... it'll show you what you've made and you can see what the whole blockchain is doing. Who's getting what, which wallet
// addresses ... own more, which are less, which are selling. Everything is transparency."
// Act 1: a tower of four 3D blocks; four transactions (Buy, Sell, Drop, Swap) slide into them from both sides, each block fills
// and gets its check, the chain links draw and a light runs down it. The blocks then swing up into a row at the top, where the
// chain stays live for the rest of the scene.
// Act 2: a Telegram group on a phone: the bot asks for your Solana address, it is typed and sent, the bot types and replies
// with your drops. Act 3: the whole blockchain: every wallet, receiving, holding more, holding less, selling.
(() => {
  const W = 156, H = 186, XS = [137, 359, 581, 803], YD = 128, SD = 0.7;          // docked row (acts 2 and 3)
  const XA = 470, YA = [182, 452, 722, 992], TXX = [200, 740, 200, 740], SA = 1.12;          // act 1: a tower in the middle, transactions left and right
  const TX = [['🛒', 'Buy'], ['💰', 'Sell'], ['🎁', 'Drop'], ['🔁', 'Swap']];
  const PH = { x: 170, y: 245, w: 600, h: 860 };
  const EX = { x: 60, y: 236, w: 820, h: 744 };
  const WAL = [
    { a: '7xQm…4Fp2', p: 0.92, g: 'linear-gradient(135deg,#ffd56b,#ff9f43)' },
    { a: '3FpL…9cKd', p: 0.62, g: 'linear-gradient(135deg,#40e4a8,#2a8cff)' },
    { a: '9LmR…2wQx', p: 0.24, g: 'linear-gradient(135deg,#cbfb61,#40e4a8)' },
    { a: 'B4tN…7hZe', p: 0.46, g: 'linear-gradient(135deg,#b78cff,#ff6fb5)' },
  ];
  const BAR = 270, ADDR = '8fZq…K3wP';
  const WICON = '<svg viewBox="0 0 48 48" width="50" height="50" style="position:absolute;left:20px;top:20px"><path d="M10 17 L32 9 L34 15" fill="none" stroke="rgba(3,17,13,.55)" stroke-width="3.5" stroke-linejoin="round"/><rect x="7" y="15" width="34" height="24" rx="6" fill="rgba(255,255,255,.92)"/><rect x="27" y="22" width="16" height="10" rx="4" fill="rgba(3,17,13,.28)"/><circle cx="33" cy="27" r="2.6" fill="#fff"/></svg>';
  const st = (d, o, x, y, s) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)})`; };
  const env = (t, tin, dur = 0.42, from = 0.55, dy = 0) => { const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, y: dy, q: 0 };
    return { o: eo(cl(q * 1.7)), s: from + (1 - from) * eb(q), y: dy * (1 - eo(q)), q: cl(q) }; };
  const rise = (t, a, d) => eio((t - a) / d);
  const sine = x => 0.5 - 0.5 * Math.cos(Math.PI * cl(x));   // a calm ease for long moves (half the peak speed of eio)
  const hump = x => (x <= 0 || x >= 1) ? 0 : Math.sin(Math.PI * x);
  const CHK = (c, w = 5) => `<svg viewBox="0 0 40 40"><path d="M10 21 L17.5 28.5 L31 13" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const cube = i => `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="overflow:visible">
    <defs><linearGradient id="ct${i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7cf5c9"/><stop offset="1" stop-color="#2fbf8c"/></linearGradient>
    <linearGradient id="cl${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14775b"/><stop offset="1" stop-color="#0a4434"/></linearGradient>
    <linearGradient id="cr${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d4a3a"/><stop offset="1" stop-color="#062a20"/></linearGradient></defs>
    <polygon points="0,39 78,78 78,186 0,147" fill="url(#cl${i})" stroke="#cbfb61" stroke-opacity=".55" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon points="78,78 156,39 156,147 78,186" fill="url(#cr${i})" stroke="#cbfb61" stroke-opacity=".55" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon points="0,39 78,0 156,39 78,78" fill="url(#ct${i})" stroke="#cbfb61" stroke-opacity=".8" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon class="fl" points="0,39 78,0 156,39 78,78" fill="#f4ffd9" opacity="0"/>
    ${[22, 44, 66, 88].map(h => `<line x1="14" y1="${46 + h}" x2="64" y2="${71 + h}" stroke="rgba(255,255,255,.13)" stroke-width="9" stroke-linecap="round"/>`).join('')}
    ${[22, 44, 66, 88].map(h => `<line class="tl" x1="14" y1="${46 + h}" x2="64" y2="${71 + h}" stroke="#cbfb61" stroke-width="9" stroke-linecap="round" stroke-dasharray="56 56" stroke-dashoffset="56"/>`).join('')}
    <g class="ck" transform="translate(117 112)"><circle r="24" fill="#cbfb61"/><path d="M-11 1 L-3.5 8.5 L11 -7" fill="none" stroke="#03110d" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>
    </svg>`;
  const ing = k => `<div class="ch-ing ${k}"><i class="tp"></i><i class="fr"></i></div>`;
  const DROPS = [['<span class="e ch-em">📈</span>', 'Stocks'], [ing('gd'), 'Gold'], [ing('sv'), 'Silver'], ['<div class="ch-cn">$</div>', 'Stablecoins']];
  const PLANE = '<svg viewBox="0 0 100 100" width="50" height="50"><path d="M17 48 L81 23 L69 80 L49 66 L39 77 L38 62 L71 32 L33 57 Z" fill="#fff"/><path d="M38 62 L39 77 L49 66 Z" fill="#cfe9f7"/></svg>';
  const SEND = '<svg viewBox="0 0 40 40" width="40" height="40"><path d="M9 8 L34 20 L9 32 L13 20 Z" fill="#03110d"/></svg>';

  S.chain = { build(c) {
    css(`
    .ch-glow{border-radius:50%;background:radial-gradient(circle,rgba(64,228,168,.22),rgba(64,228,168,.06) 45%,transparent 70%)}
    .ch-cube{z-index:2;transform-origin:50% 50%}
    .ch-cube svg{display:block;filter:drop-shadow(0 14px 20px rgba(0,0,0,.5)) drop-shadow(0 0 14px rgba(64,228,168,.28))}
    .ch-links{z-index:1}
    .ch-tx{z-index:1;width:228px;height:184px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;transform-origin:50% 50%}
    .ch-tx .e{font-size:76px;line-height:1}
    .ch-tx .l{font:700 46px/1.1 'Pop';color:#fff}
    .ch-ph{z-index:3;transform-origin:50% 60%}
    .ch-ph .s>*{position:absolute}
    .ch-isl{top:16px;left:228px;width:120px;height:34px;border-radius:20px;background:#000}
    .ch-hd{top:62px;left:26px;right:26px;height:92px;display:flex;align-items:center;gap:20px}
    .ch-av{position:relative;flex:none;width:84px;height:84px;border-radius:50%;background:linear-gradient(180deg,#3cc0ff,#0a84c6);display:flex;align-items:center;justify-content:center;
      box-shadow:0 6px 16px rgba(0,0,0,.4)}
    .ch-av i{position:absolute;right:0;bottom:2px;width:22px;height:22px;border-radius:50%;background:#cbfb61;border:4px solid #08201a}
    .ch-hd .t{font:700 40px/1.1 'Pop';color:#fff;white-space:nowrap}
    .ch-sep{top:172px;left:0;right:0;height:2px;background:rgba(255,255,255,.08)}
    .ch-chat{top:182px;left:0;right:0;bottom:124px;overflow:hidden}
    .ch-feed{position:absolute;left:0;right:0;top:0;height:800px}
    .ch-feed>*{position:absolute}
    .ch-b{border-radius:30px 30px 30px 10px;background:#173a32;border:2px solid rgba(64,228,168,.35);padding:16px 26px;font:700 38px/1.3 'Pop';color:#fff;transform-origin:0 0}
    .ch-intro{left:38px;width:500px;top:16px;padding:20px 24px 24px;border-radius:34px;background:linear-gradient(180deg,#173a32,#0f2a24);border:2px solid rgba(64,228,168,.35);
      display:flex;flex-direction:column;align-items:center;text-align:center;transform-origin:50% 0;box-shadow:0 10px 24px rgba(0,0,0,.35)}
    .ch-intro>.e{font-size:76px;line-height:1.05}
    .ch-intro .t1{font:700 44px/1.2 'Pop';color:#cbfb61;margin-top:8px}
    .ch-intro .t2{font:700 40px/1.25 'Pop';color:#fff;margin-top:6px}
    .ch-intro .t2 .e{font-size:40px}
    .ch-me{right:22px;border-radius:30px 30px 10px 30px;background:linear-gradient(180deg,#dcff86,#b9f04a);color:#03110d;padding:16px 26px;font:700 40px/1.3 'Pop';
      display:flex;align-items:center;gap:14px;transform-origin:100% 100%;box-shadow:0 0 22px rgba(203,251,97,.35)}
    .ch-me svg{width:34px;height:34px}
    .ch-dots{display:flex;gap:12px;padding:26px 30px}
    .ch-dots i{width:16px;height:16px;border-radius:50%;background:#40e4a8}
    .ch-rp{width:532px;padding:20px 22px 22px}
    .ch-rp .tt{font:700 40px/1.2 'Pop';color:#cbfb61;margin-bottom:12px;display:flex;align-items:center;gap:12px}
    .ch-rp .tt .e{font-size:40px}
    .ch-rr{position:relative;height:62px;margin-top:6px;border-radius:20px;background:rgba(255,255,255,.06);display:flex;align-items:center;gap:16px;padding:0 14px;font:700 40px/1 'Pop';color:#fff}
    .ch-rr .ic{flex:none;width:48px;height:48px;display:flex;align-items:center;justify-content:center}
    .ch-rr .ok{position:absolute;right:12px;top:9px;width:44px;height:44px;border-radius:50%;background:#cbfb61;display:flex;align-items:center;justify-content:center}
    .ch-rr .ok svg{width:30px;height:30px}
    .ch-em{font-size:40px;line-height:1}
    .ch-ing{position:relative;width:48px;height:32px;filter:drop-shadow(0 4px 4px rgba(0,0,0,.45))}
    .ch-ing i{position:absolute;display:block}
    .ch-ing .tp{left:7px;top:3px;width:34px;height:8px;clip-path:polygon(8% 0,92% 0,100% 100%,0 100%)}
    .ch-ing .fr{left:2px;top:11px;width:44px;height:20px;clip-path:polygon(10% 0,90% 0,100% 100%,0 100%)}
    .ch-ing.gd .tp{background:linear-gradient(90deg,#f3c45a,#fff6d0 35%,#ffe9a3 60%,#e2ad45)}
    .ch-ing.gd .fr{background:linear-gradient(180deg,#ffd56b,#e3a93c 50%,#a8701a)}
    .ch-ing.sv .tp{background:linear-gradient(90deg,#c9d2d8,#ffffff 35%,#eef2f4 60%,#b8c2c9)}
    .ch-ing.sv .fr{background:linear-gradient(180deg,#e8edf0,#b5bfc6 50%,#76828a)}
    .ch-cn{width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:400 34px/1 'Anton';color:#fff;
      background:radial-gradient(circle at 35% 30%,#8ff0d0,#26a17b 55%,#11654d);border:3px solid #0b4f3b}
    .ch-in{left:22px;right:22px;bottom:22px;height:92px;display:flex;align-items:center;gap:14px}
    .ch-fd{flex:1;height:84px;border-radius:42px;background:#0c1d19;border:3px solid rgba(64,228,168,.35);display:flex;align-items:center;padding:0 26px;
      font:700 40px/1 'Pop';color:#6f8a83;white-space:nowrap;overflow:hidden}
    .ch-fd .cr{display:inline-block;width:4px;height:44px;margin-left:4px;background:#cbfb61;border-radius:2px}
    .ch-sd{flex:none;width:84px;height:84px;border-radius:50%;background:linear-gradient(180deg,#dcff86,#b9f04a);display:flex;align-items:center;justify-content:center;
      box-shadow:0 0 20px rgba(203,251,97,.4)}
    .ch-ex{border-radius:44px;background:linear-gradient(180deg,#103229,#06140f);border:4px solid rgba(64,228,168,.6);transform-origin:50% 40%;overflow:hidden}
    .ch-ex>*{position:absolute}
    .ch-exh{left:30px;right:30px;top:24px;height:88px;display:flex;align-items:center;gap:16px}
    .ch-exh .e{font-size:50px;line-height:1}
    .ch-exh .t{font:700 44px/1 'Pop';color:#fff;white-space:nowrap}
    .ch-live{margin-left:auto;display:flex;align-items:center;gap:12px;font:700 36px/1 'Pop';color:#cbfb61}
    .ch-live i{width:18px;height:18px;border-radius:50%;background:#cbfb61}
    .ch-exs{left:36px;right:36px;top:124px;height:3px;border-radius:2px;background:linear-gradient(90deg,transparent,rgba(64,228,168,.5),transparent)}
    .ch-scan{left:0;right:0;height:130px;background:linear-gradient(180deg,rgba(64,228,168,0),rgba(64,228,168,.16),rgba(64,228,168,0))}
    .ch-w{left:26px;width:760px;height:130px;border-radius:30px;background:linear-gradient(180deg,#16403a,#0b231d);border:3px solid rgba(64,228,168,.35);transform-origin:50% 50%}
    .ch-w>*{position:absolute}
    .ch-w .av{left:20px;top:17px;width:90px;height:90px;border-radius:50%;box-shadow:inset 0 0 0 5px rgba(255,255,255,.25),0 6px 14px rgba(0,0,0,.4)}
    .ch-w .ad{left:134px;top:14px;font:700 42px/1.2 'Pop';color:#eef6f3;white-space:nowrap}
    .ch-w .tr{left:136px;top:88px;width:${BAR}px;height:16px;border-radius:8px;background:rgba(255,255,255,.1)}
    .ch-w .fi{left:136px;top:88px;height:16px;border-radius:8px;background:linear-gradient(90deg,#40e4a8,#cbfb61)}
    .ch-w .tg{right:20px;top:28px;height:68px;padding:0 24px;border-radius:999px;border:3px solid;display:flex;align-items:center;font:700 40px/1 'Pop';white-space:nowrap;transform-origin:100% 50%}
    .ch-w .tg.rc{color:#cbfb61;border-color:#cbfb61;background:rgba(203,251,97,.10)}
    .ch-w .tg.mo{color:#03110d;border-color:#ffd56b;background:linear-gradient(180deg,#ffe49a,#ffc84a);box-shadow:0 0 22px rgba(255,213,107,.5)}
    .ch-w .tg.le{color:#40e4a8;border-color:#40e4a8;background:rgba(64,228,168,.10)}
    .ch-w .tg.se{color:#fff;border-color:#fff;background:rgba(255,255,255,.10)}
    `);
    const deco = d => { d.setAttribute('data-deco', ''); return d; };
    this.glow = deco(el('a ch-glow', '', { width: '980px', height: '980px', left: '-20px', top: '200px' }));
    // links layer (under the blocks): glow line, core line, two link rings per gap, and the light that runs through the chain
    this.links = deco(el('a ch-links', `<svg width="${CW}" height="${CH}" viewBox="0 0 ${CW} ${CH}" style="overflow:visible">
      ${[0, 1, 2].map(i => `<line class="lg${i}" stroke="#40e4a8" stroke-opacity=".25" stroke-width="16" stroke-linecap="round"/>
        <line class="lc${i}" stroke="#40e4a8" stroke-width="6" stroke-linecap="round"/>
        <g class="rg${i}"><ellipse cx="-10" rx="16" ry="10" fill="none" stroke="#cbfb61" stroke-width="5"/><ellipse cx="10" rx="16" ry="10" fill="none" stroke="#cbfb61" stroke-width="5"/></g>`).join('')}
      <circle class="pt" r="22" fill="#cbfb61" opacity=".25"/><circle class="pc" r="10" fill="#f4ffd9"/></svg>`, { left: 0, top: 0, width: CW + 'px', height: CH + 'px' }));
    const q = s => this.links.querySelector(s);
    this.L = [0, 1, 2].map(i => ({ g: q('.lg' + i), c: q('.lc' + i), r: q('.rg' + i) }));
    this.pt = q('.pt'); this.pc = q('.pc');
    // the four transactions
    this.T = TX.map(([e, n]) => { const d = el('card ch-tx', `<span class="e">${e}</span><div class="l">${n}</div>`); d.setAttribute('data-grp', 'tx'); return d; });
    // the four blocks
    this.B = YA.map((y, i) => { const d = el('a ch-cube', cube(i), { left: (XA - W / 2) + 'px', top: (y - H / 2) + 'px', width: W + 'px', height: H + 'px' });
      d.setAttribute('data-grp', 'tx');
      return { d, fl: d.querySelector('.fl'), tl: [...d.querySelectorAll('.tl')], ck: d.querySelector('.ck') }; });
    // act 2: the Telegram group on a phone
    this.ph = el('phone ch-ph', `<div class="s"><div class="ch-isl"></div>
      <div class="ch-hd"><div class="ch-av">${PLANE}<i></i></div><div class="t">Telegram Group</div></div><div class="ch-sep"></div>
      <div class="ch-chat"><div class="ch-feed">
        <div class="ch-intro m1"><span class="e">🤖</span><div class="t1">Check Your Drops</div><div class="t2">Send Your Solana Address <span class="e">👇</span></div></div>
        <div class="ch-me m2" style="top:334px">${ADDR}${CHK('#0b5e43', 4.5)}</div>
        <div class="ch-b ch-dots m3" style="left:22px;top:440px"><i></i><i></i><i></i></div>
        <div class="ch-b ch-rp m4" style="left:22px;top:440px"><div class="tt"><span class="e">🎁</span>Your Drops</div>
          ${DROPS.map(([ic, n]) => `<div class="ch-rr"><div class="ic">${ic}</div>${n}<div class="ok">${CHK('#03110d', 5.5)}</div></div>`).join('')}</div>
      </div></div>
      <div class="ch-in"><div class="ch-fd"><span class="tx"></span><span class="cr"></span></div><div class="ch-sd">${SEND}</div></div></div>`,
      { left: PH.x + 'px', top: PH.y + 'px', width: PH.w + 'px', height: PH.h + 'px' });
    const p = s => this.ph.querySelector(s);
    Object.assign(this, { feed: p('.ch-feed'), m1: p('.m1'), m2: p('.m2'), m3: p('.m3'), m4: p('.m4'), dots: [...p('.m3').children], rr: [...p('.m4').querySelectorAll('.ch-rr')], oks: [...p('.m4').querySelectorAll('.ch-rr .ok')],
      fd: p('.ch-fd'), ftx: p('.ch-fd .tx'), cr: p('.ch-fd .cr'), sd: p('.ch-sd') });
    // act 3: the whole blockchain, every wallet
    this.ex = el('a ch-ex', `<div class="ch-scan"></div><div class="ch-exh"><span class="e">🌐</span><div class="t">Whole Blockchain</div><div class="ch-live"><i></i>Live</div></div><div class="ch-exs"></div>
      ${WAL.map((w, i) => `<div class="ch-w" style="top:${146 + i * 148}px"><div class="av" style="background:${w.g}">${WICON}</div><div class="ad">${w.a}</div><div class="tr"></div><div class="fi"></div>
        <div class="tg rc">Receiving</div>${i === 0 ? '<div class="tg mo">Holds More</div>' : i === 2 ? '<div class="tg le">Holds Less</div>' : i === 3 ? '<div class="tg se">Selling</div>' : ''}</div>`).join('')}`,
      { left: EX.x + 'px', top: EX.y + 'px', width: EX.w + 'px', height: EX.h + 'px' });
    this.scan = this.ex.querySelector('.ch-scan'); this.liv = this.ex.querySelector('.ch-live i');
    this.W = [...this.ex.querySelectorAll('.ch-w')].map(d => ({ d, fi: d.querySelector('.fi'), rc: d.querySelector('.tg.rc'), nw: d.querySelector('.tg:not(.rc)') }));
    this.tr = el('chip l', '<span class="e">👀</span>Everything Is Transparent', { font: "700 44px 'Pop','Noto Color Emoji'", padding: '18px 38px' });
    pos(this.tr, 470 - this.tr.offsetWidth / 2, 1060 - this.tr.offsetHeight / 2);   // layout size: not changed by the pop transform
  }, draw(t, c) {
    const T0 = c.t0;
    // ---------- act 1: the chain ----------
    const D0 = c.tg - 1.2, K = YA.map((_, i) => sine((t - D0 - 0.12 * i) / 0.8));   // each block swings from the tower into the row
    const CX = K.map((k, i) => XA + (XS[i] - XA) * k), CY = K.map((k, i) => YA[i] + (YD - YA[i]) * k), SC = K.map(k => SA + (SD - SA) * k);
    const dock = K[3], gp = 0.5 + 0.5 * Math.sin(2 * Math.PI * (t - T0) / 2.6);
    st(this.glow, (0.6 + 0.4 * gp) * cl((t - T0 - 0.05) / 0.5) * (1 - 0.5 * dock), 0, -480 * K[0], 1);
    const land = YA.map((_, i) => c.ledger - 0.15 + 0.12 * i + 0.5);
    this.B.forEach((b, i) => {
      const e = env(t, T0 + 0.1 + 0.09 * i, 0.45, 0.55, 30), L = land[i];   // first block from t0+0.10: on screen as the dissolve reaches ~60%
      const bump = 0.07 * hump((t - L) / 0.35);
      st(b.d, e.o, CX[i] - XA, e.y + CY[i] - YA[i] + bob(t, 3, 3.2, i * 0.8) * e.q * (1 - K[i] * 0.4), e.s * SC[i] * (1 + bump));
      b.fl.setAttribute('opacity', (0.75 * hump((t - L + 0.05) / 0.45)).toFixed(3));
      // the transaction lines fill on landing, then keep cycling gently (new transactions keep coming):
      // each cycle the full lines fade out, then refill one by one, then hold (never a jump between two frames)
      const u = (t - L - 1.6 - 0.55 * i) / 2.4, fr = u > 0 ? u % 1 : 0.99, lo = fr < 0.16 ? 1 - eio(fr / 0.16) : 1;
      b.tl.forEach((l, k) => { const f0 = cl((t - L - 0.05 - 0.1 * k) / 0.25);
        const again = fr >= 0.16 ? eo((fr - 0.16 - 0.09 * k) / 0.12) : 1;
        l.setAttribute('stroke-dashoffset', (56 * (1 - f0 * again)).toFixed(1)); l.style.opacity = lo.toFixed(3); });
      const ck = env(t, L + 0.18, 0.36, 0.3); b.ck.style.opacity = ck.o.toFixed(3);
      b.ck.setAttribute('transform', `translate(117 112) scale(${ck.s.toFixed(3)})`);
    });
    // the transactions arrive on "every transaction" and slide into the blocks on "ledgered"
    this.T.forEach((d, i) => {
      const sd = i % 2 ? 1 : -1, e = env(t, c.every - 0.12 + 0.12 * i, 0.42, 0.6), f0 = c.ledger - 0.15 + 0.12 * i, f = eio((t - f0) / 0.6);
      d.style.left = (TXX[i] - 114) + 'px'; d.style.top = (YA[i] - 92) + 'px';
      const xx = (XA - TXX[i]) * f + sd * 40 * (1 - eo(e.q)), ss = 1 - 0.7 * f, oo = e.o * (1 - eio((t - f0 - 0.18) / 0.4));   // fades as it slides under the block
      st(d, oo, xx, bob(t, 4, 2.6, i) * e.q * (1 - f), e.s * ss);
    });
    // the links draw on "ledgered" (they follow the blocks into the row), then a light runs through the chain
    this.L.forEach((l, i) => { const dx = CX[i + 1] - CX[i], dy = CY[i + 1] - CY[i], dl = Math.hypot(dx, dy), ux = dx / dl, uy = dy / dl;
      const r = j => Math.min(ux ? (W / 2) / Math.abs(ux) : 1e9, uy ? (H / 2) / Math.abs(uy) : 1e9) * SC[j];
      const x1 = CX[i] + ux * (r(i) - 4), y1 = CY[i] + uy * (r(i) - 4), x2 = CX[i + 1] - ux * (r(i + 1) - 4), y2 = CY[i + 1] - uy * (r(i + 1) - 4);
      const len = Math.max(1, Math.hypot(x2 - x1, y2 - y1)), p = eio((t - (c.ledger + 0.1 + 0.12 * i)) / 0.45);
      [l.g, l.c].forEach(n => { n.setAttribute('x1', x1.toFixed(1)); n.setAttribute('x2', x2.toFixed(1)); n.setAttribute('y1', y1.toFixed(1)); n.setAttribute('y2', y2.toFixed(1));
        n.setAttribute('stroke-dasharray', `${len.toFixed(1)} ${len.toFixed(1)}`); n.setAttribute('stroke-dashoffset', (len * (1 - p)).toFixed(1)); n.style.opacity = cl(p * 8).toFixed(3); });
      const rs = (SC[i] + SC[i + 1]) / 2 * eb(cl((p - 0.45) / 0.55)), ro = cl((p - 0.45) / 0.3);
      l.r.setAttribute('transform', `translate(${((x1 + x2) / 2).toFixed(1)} ${((y1 + y2) / 2).toFixed(1)}) rotate(${(Math.atan2(uy, ux) * 180 / Math.PI).toFixed(1)}) scale(${Math.max(0.001, rs).toFixed(3)})`);
      l.r.style.opacity = ro.toFixed(3); });
    const P0 = c.ledger + 0.7, pu = t > P0 ? ((t - P0) / 2.4) % 1 : -1, pk = pu >= 0 && pu < 0.5 ? pu / 0.5 : -1;
    const pe0 = eio(cl(pk)) * 3, sg = Math.min(2, Math.floor(pe0)), fr = pe0 - sg;
    const px = CX[sg] + (CX[sg + 1] - CX[sg]) * fr, py = CY[sg] + (CY[sg + 1] - CY[sg]) * fr, po = pk >= 0 ? Math.min(1, pk * 6, (1 - pk) * 6) : 0, ps = SC[sg] + (SC[sg + 1] - SC[sg]) * fr;
    [this.pt, this.pc].forEach(n => { n.setAttribute('cx', px.toFixed(1)); n.setAttribute('cy', py.toFixed(1)); });
    this.pc.style.opacity = po.toFixed(3); this.pt.style.opacity = (0.3 * po).toFixed(3); this.pt.setAttribute('r', (22 * ps).toFixed(1)); this.pc.setAttribute('r', (10 * ps).toFixed(1));
    // ---------- act 2: the Telegram group ----------
    const pe = env(t, c.tg - 0.14, 0.55, 0.88, 50), pout = rise(t, c.whole - 0.5, 0.38);
    st(this.ph, pe.o * (1 - pout), 0, pe.y + 30 * pout + bob(t, 4, 4, 0.5) * pe.q, pe.s * (1 - 0.04 * pout));
    const m1 = env(t, c.tg + 0.4, 0.45, 0.75, 20), scroll = sine((t - c.made + 0.72) / 0.6), m1out = rise(t, c.made - 0.9, 0.32);
    st(this.m1, m1.o * (1 - m1out), 0, m1.y, m1.s);
    this.feed.style.transform = `translateY(${(-310 * scroll).toFixed(1)}px)`;
    // the address is typed on "Solana", and sent when he says it again
    const focus = rise(t, c.sol - 0.32, 0.3), sent = c.sol + 1.95, typ = cl((t - c.sol + 0.08) / 0.75), gone = rise(t, sent, 0.3);
    const nch = Math.round(ADDR.length * typ);
    if (t < c.sol - 0.08 || t >= sent + 0.3) { this.ftx.textContent = 'Solana Address'; this.ftx.style.color = '#6f8a83'; this.ftx.style.opacity = (t >= sent + 0.3 ? cl((t - sent - 0.3) / 0.3) : 1 - focus).toFixed(3); }
    else { this.ftx.textContent = ADDR.slice(0, nch); this.ftx.style.color = '#eef6f3'; this.ftx.style.opacity = (1 - gone).toFixed(3); }
    const caretOn = t > c.sol - 0.25 && t < sent; this.cr.style.opacity = caretOn ? (Math.floor((t - c.sol) * 3.2) % 2 === 0 || typ < 1 ? 1 : 0.15) : 0;
    this.fd.style.borderColor = `rgba(${(64 + 139 * focus * (1 - gone)) | 0},${(228 + 23 * focus * (1 - gone)) | 0},${(168 - 71 * focus * (1 - gone)) | 0},${(0.35 + 0.5 * focus * (1 - gone)).toFixed(3)})`;
    const sp = hump((t - sent + 0.08) / 0.3); this.sd.style.transform = `scale(${(1 - 0.12 * sp).toFixed(3)})`;
    this.sd.style.boxShadow = `0 0 ${(20 + 30 * sp).toFixed(0)}px rgba(203,251,97,${(0.4 + 0.4 * sp).toFixed(3)})`;
    const m2 = env(t, sent + 0.04, 0.4, 0.6, 40); st(this.m2, m2.o, 0, m2.y, m2.s);
    // the bot types, then replies with your drops on "show you what you've made"
    const m3 = env(t, sent + 0.65, 0.35, 0.6), m3out = rise(t, c.made - 0.46, 0.3);
    st(this.m3, m3.o * (1 - m3out), 0, 0, m3.s);
    this.dots.forEach((d, k) => { const b = Math.max(0, Math.sin(2 * Math.PI * ((t - sent) / 0.9 - k * 0.16))); d.style.transform = `translateY(${(-10 * b).toFixed(1)}px)`; d.style.opacity = (0.55 + 0.45 * b).toFixed(3); });
    const m4 = env(t, c.made - 0.12, 0.45, 0.82); st(this.m4, m4.o, 0, 0, m4.s);
    this.rr.forEach((r, k) => { const e = env(t, c.made + 0.0 + 0.08 * k, 0.36, 0.9); st(r, e.o, -22 * (1 - eo(e.q)), 0, 1);
      const ok = env(t, c.made + 0.3 + 0.24 * k, 0.32, 0.3); st(this.oks[k], ok.o, 0, 0, ok.s); });
    // ---------- act 3: the whole blockchain ----------
    const xe = env(t, c.whole - 0.08, 0.55, 0.9, 40), exl = 32 * (1 - rise(t, c.trans - 0.3, 0.45));   // lifts to make room for the chip as it arrives
    st(this.ex, xe.o, 0, xe.y + exl + bob(t, 3, 4.4, 2) * xe.q, xe.s);
    const trn = rise(t, c.trans - 0.04, 0.6);
    this.ex.style.boxShadow = `0 26px 60px rgba(0,0,0,.6),0 0 ${(26 + 30 * trn).toFixed(0)}px rgba(64,228,168,${(0.2 + 0.25 * trn).toFixed(3)})`;
    this.ex.style.borderColor = `rgba(${(64 + 139 * trn) | 0},${(228 + 23 * trn) | 0},${(168 - 71 * trn) | 0},${(0.6 + 0.4 * trn).toFixed(3)})`;
    this.liv.style.opacity = (0.45 + 0.55 * (0.5 + 0.5 * Math.sin(2 * Math.PI * t / 1.1))).toFixed(3);
    this.liv.style.boxShadow = `0 0 ${(6 + 10 * (0.5 + 0.5 * Math.sin(2 * Math.PI * t / 1.1))).toFixed(0)}px #cbfb61`;
    const sw = [c.whole + 0.45, c.who + 1.8, c.trans + 0.95].map(a => (t - a) / 1.0).find(x => x > 0 && x < 1);   // the last one on "transparency"
    this.scan.style.opacity = sw != null ? hump(sw).toFixed(3) : 0; this.scan.style.top = (120 + 640 * (sw != null ? sw : 0) - 65).toFixed(1) + 'px';
    const more = c.sellg - 1.235, less = c.sellg - 0.575, AT = [more, null, less, c.sellg];
    this.W.forEach((w, i) => {
      const r0 = c.whole + 0.3 + 0.15 * i, e = env(t, r0, 0.42, 0.9); st(w.d, e.o, 40 * (1 - eo(e.q)), 0, e.s);
      const sell = i === 3 ? 0.16 * rise(t, c.sellg, 0.6) : 0;
      w.fi.style.width = (BAR * (WAL[i].p - sell) * eio((t - (r0 + 0.25)) / 0.8)).toFixed(1) + 'px';
      const pulse = hump((t - (c.who + 1.85 + 0.12 * i)) / 0.5);
      const rc = env(t, c.who - 0.1 + 0.15 * i, 0.36, 0.5), sw2 = AT[i] ? rise(t, AT[i] - 0.42, 0.3) : 0;
      st(w.rc, rc.o * (1 - sw2), 0, 0, rc.s * (1 + 0.06 * pulse) * (1 - 0.3 * sw2));
      w.rc.style.boxShadow = `0 0 ${(18 * pulse).toFixed(0)}px rgba(203,251,97,${(0.6 * pulse).toFixed(3)})`;
      if (w.nw) { const ne = env(t, AT[i] - 0.1, 0.38, 0.5); st(w.nw, ne.o, 0, 0, ne.s); }
      const hi = AT[i] ? rise(t, AT[i] - 0.1, 0.3) : 0, col = i === 0 ? [255, 213, 107] : i === 2 ? [64, 228, 168] : [255, 255, 255];
      w.d.style.borderColor = hi ? `rgba(${col.join(',')},${(0.35 + 0.6 * hi).toFixed(3)})` : 'rgba(64,228,168,.35)';
      w.d.style.boxShadow = `0 12px 26px rgba(0,0,0,.4),0 0 ${(26 * hi).toFixed(0)}px rgba(${col.join(',')},${(0.35 * hi).toFixed(3)})`;
      if (i === 0) w.fi.style.background = `linear-gradient(90deg,#40e4a8,${hi > 0.5 ? '#ffd56b' : '#cbfb61'})`;
    });
    // the closing chip on "Everything" (c.trans), then a calm hold until t1: it never leaves before the dissolve out
    const ce = env(t, c.trans - 0.04, 0.45, 0.6, 30); st(this.tr, ce.o, 0, ce.y + bob(t, 3, 3, 1) * ce.q, ce.s);
  } };
})();
