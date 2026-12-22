// 7. Dropped daily, shared by how much you hold (v2, card 940 x 1175).
// A: your wallet; the tokenized assets parachute into it; a 7 day strip lights day by day, each day drops more in;
//    "Shared By How Much You Hold".
// B: You (5,000 MINT) and Me (1,000 MINT); the daily drops stack up 5 to 1; "Roughly 5x More For You";
//    "More MINT, More Assets".
(() => {
  const st = (d, o, x = 0, y = 0, s = 1, r = 0) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  // entrance (spring pop with optional slide) and exit (eased fade with a slight shrink)
  function env(t, tin, tout, o = {}) {
    const dur = o.dur ?? 0.4, from = o.from ?? 0.6, dy = o.dy ?? 0, dx = o.dx ?? 0, od = o.od ?? 0.35, os = o.os ?? 0.94;
    const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, x: dx, y: dy };
    const p = tout == null ? 0 : eio((t - tout) / od);
    return { o: eo(cl(q * 1.6)) * (1 - p), s: (from + (1 - from) * eb(q)) * (1 - (1 - os) * p), x: dx * (1 - eo(q)), y: dy * (1 - eo(q)) };
  }
  const put = (d, t, tin, tout, o = {}, ax = 0, ay = 0, r = 0) => { const e = env(t, tin, tout, o); st(d, e.o, e.x + ax, e.y + ay, e.s, r); return e; };
  const bump = (x, w) => (x <= 0 || x >= w) ? 0 : Math.sin(Math.PI * x / w);

  const AS = [{ e: '📈', n: 'Tokenized Stocks', k: 'm' }, { e: '🥇', n: 'Gold', k: 'g' }, { e: '🥈', n: 'Silver', k: 's' }, { e: '💵', n: 'Stablecoins', k: 'u' }];
  // ---- layout A ----
  const CAL = { y: 58, h: 120 };
  const WAL = { x: 80, y: 424, w: 780, h: 574 };
  const ROW0 = 116, ROWH = 98, ROWG = 12;
  const HOV = { y: 214, xs: [200, 380, 560, 740] };          // first wave hover (centre x), element top
  const PCW = 110, PCH = 150, PCC = 108;                     // parachute element size, coin centre from its top
  const SLOTY = 424;                                         // coins vanish into the slot at the wallet top
  const CHIPY = 1072;
  // ---- layout B ----
  const COL = [252, 688], WHO = { w: 390, h0: 660, h1: 310 }; WHO.y0 = (CH - WHO.h0) / 2; WHO.y1 = 1000 - WHO.h1;
  // MINT coins inside the You and Me cards: big (80 px, You as 3 + 2) while Scott compares, one small row (58 px) after the cards shrink
  const MC = 80, MCS = 58 / 80, CY = { big0: 304, big1: 170, sm: 76 };
  const coinAt = (i, j, mv) => { const W = WHO.w / 2;
    const b = i ? [W, 86] : (j < 3 ? [W + (j - 1) * 94, 40] : [W + (j - 3.5) * 94, 132]);
    const s = i ? [W, 29] : [W + ([0, 2, 4, 1, 3][j] - 2) * 68, 29];   // slots kept in left to right order, so no coin crosses another
    return [b[0] + (s[0] - b[0]) * mv, b[1] + (s[1] - b[1]) * mv]; };
  const TILE = { w: 340, h: 100, g: 16, fall: 90 }, BASE = WHO.y1 - 18;
  const lerp = (a, b, s) => a + (b - a) * s;

  S.drops = { build(c) {
    css(`
    .dr-cal{position:absolute;display:flex;align-items:center;gap:16px;padding:0 28px;height:${CAL.h}px;border-radius:32px;background:linear-gradient(180deg,#0f3029,#071814);border:3px solid rgba(255,213,107,.6);box-shadow:0 18px 40px rgba(0,0,0,.5)}
    .dr-cal .ic{font:400 60px/1 'Noto Color Emoji';margin-right:6px}
    .dr-day{position:relative;width:82px;height:82px;border-radius:50%;border:3px solid rgba(64,228,168,.45);display:flex;align-items:center;justify-content:center;font:700 38px/1 'Pop';color:rgba(255,255,255,.62)}
    .dr-day .on{position:absolute;inset:-3px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f2ffc9,#cbfb61 58%,#93d12c);color:#03110d;display:flex;align-items:center;justify-content:center;box-shadow:0 0 28px rgba(203,251,97,.75)}
    .dr-coin{position:relative;border-radius:50%;display:flex;align-items:center;justify-content:center;font:400 44px/1 'Noto Color Emoji';box-shadow:inset 0 0 0 5px rgba(255,255,255,.32),inset 0 -8px 14px rgba(0,0,0,.25),0 10px 22px rgba(0,0,0,.45)}
    .dr-coin.m{background:radial-gradient(circle at 35% 30%,#d6fff0,#40e4a8 55%,#16936a);border:4px solid #0b5e43}
    .dr-coin.g{background:radial-gradient(circle at 35% 30%,#fff3c4,#ffc552 55%,#a8701a);border:4px solid #7a4f0c}
    .dr-coin.s{background:radial-gradient(circle at 35% 30%,#ffffff,#d3dbe1 55%,#7d8a93);border:4px solid #56626a}
    .dr-coin.u{background:radial-gradient(circle at 35% 30%,#e9f4ff,#79b8ff 55%,#2b62b5);border:4px solid #1c3f78}
    .dr-pc{position:absolute;z-index:1;width:${PCW}px;height:${PCH}px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 72%}
    .dr-pc .ch{font:400 62px/1 'Noto Color Emoji';height:66px}
    .dr-pc .dr-coin{width:84px;height:84px}
    .dr-wal{position:absolute;z-index:2;width:${WAL.w}px;height:${WAL.h}px;border-radius:38px;background:linear-gradient(180deg,#103429,#071814);border:3px solid rgba(255,213,107,.65);box-shadow:0 24px 54px rgba(0,0,0,.55),0 0 60px rgba(64,228,168,.12)}
    .dr-wal .slot{position:absolute;left:50%;top:-14px;width:620px;height:24px;margin-left:-310px;border-radius:12px;background:linear-gradient(180deg,#000,#0b2a23);border:3px solid rgba(203,251,97,.6);box-shadow:0 0 24px rgba(203,251,97,.35)}
    .dr-wal .hd{position:absolute;left:30px;right:30px;top:32px;height:64px;display:flex;align-items:center;gap:16px;font:700 46px/1 'Pop';white-space:nowrap}
    .dr-wal .hd .e{font-size:50px}
    .dr-held{margin-left:auto;display:flex;align-items:center;gap:12px;padding:8px 22px 8px 10px;border-radius:999px;background:rgba(64,228,168,.14);border:2px solid rgba(64,228,168,.6);font:700 38px/1 'Pop';color:#40e4a8}
    .dr-mc{width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#d6fff0,#40e4a8 55%,#16936a);border:4px solid #0b5e43;box-shadow:inset 0 0 0 4px rgba(255,255,255,.3),0 4px 10px rgba(0,0,0,.4);flex:none}
    .dr-row{position:absolute;left:28px;right:28px;height:${ROWH}px;border-radius:26px;background:rgba(255,255,255,.06);display:flex;align-items:center;gap:20px;padding:0 20px 0 18px;font:700 42px/1 'Pop';white-space:nowrap;overflow:hidden}
    .dr-row .fl{position:absolute;inset:0;border-radius:26px;background:linear-gradient(90deg,rgba(203,251,97,.30),rgba(64,228,168,.10));opacity:0}
    .dr-row .dr-coin{width:66px;height:66px;font-size:36px;flex:none}
    .dr-row .nm{position:relative}
    .dr-tick{margin-left:auto;position:relative;width:62px;height:62px;border-radius:50%;border:3px dashed rgba(255,255,255,.28);flex:none}
    .dr-tick .on{position:absolute;inset:-3px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f2ffc9,#cbfb61 60%,#93d12c);box-shadow:0 0 22px rgba(203,251,97,.6)}
    .dr-tick .on:after{content:'';position:absolute;left:23px;top:11px;width:14px;height:28px;border:solid #03110d;border-width:0 7px 7px 0;transform:rotate(45deg)}
    .dr-who{position:absolute;width:${WHO.w}px;height:${WHO.h}px;border-radius:36px;background:linear-gradient(180deg,#103429,#071814);border:3px solid rgba(255,255,255,.28);box-shadow:0 18px 40px rgba(0,0,0,.5)}
    .dr-who.you{border-color:#cbfb61}
    .dr-who .gl{position:absolute;border-radius:36px;box-shadow:0 0 46px rgba(203,251,97,.45),inset 0 0 30px rgba(203,251,97,.12)}
    .dr-who>div{position:absolute;left:0;right:0;top:0;transform-origin:50% 0;white-space:nowrap;text-align:center}
    .dr-who .nm{font:700 46px/1.15 'Pop'}
    .dr-who.you .nm{color:#cbfb61}
    .dr-who .cs{height:0}
    .dr-who .cs .dr-mc{position:absolute;width:${MC}px;height:${MC}px;left:0;top:0;border-width:5px;box-shadow:inset 0 0 0 5px rgba(255,255,255,.3),0 6px 14px rgba(0,0,0,.45)}
    .dr-who .num{font:400 92px/1 'Anton';color:#ffd56b;letter-spacing:1px;text-shadow:0 6px 18px rgba(0,0,0,.45)}
    .dr-who .unit{font:700 40px/1 'Pop';color:#40e4a8;letter-spacing:3px}
    .dr-who .gl{left:-3px;right:-3px;top:-3px;bottom:-3px}
    .dr-tile{position:absolute;width:${TILE.w}px;height:${TILE.h}px;border-radius:26px;background:linear-gradient(180deg,#17493f,#0a2620);border:3px solid rgba(255,213,107,.75);box-shadow:0 10px 24px rgba(0,0,0,.45),inset 0 0 20px rgba(255,213,107,.12);display:flex;align-items:center;justify-content:center;gap:14px;overflow:hidden}
    .dr-tile .dr-coin{width:66px;height:66px;font-size:34px;flex:none}
    .dr-tile .lf{position:absolute;inset:0;border-radius:23px;box-shadow:inset 0 0 0 4px #cbfb61,inset 0 0 34px rgba(203,251,97,.55);opacity:0}
    .dr-tile .sh{position:absolute;top:-50px;left:0;width:90px;height:200px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.32),transparent)}
    .dr-call{position:absolute;width:380px;display:flex;flex-direction:column;align-items:center}
    .dr-call .k{font:700 42px/1 'Pop';letter-spacing:7px;color:#cbfb61;text-shadow:0 0 0 rgba(203,251,97,0)}
    .dr-call .x{font:400 230px/1 'Anton';margin-top:6px;background:linear-gradient(180deg,#e6ff9a,#cbfb61 30%,#40e4a8 75%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 10px 26px rgba(0,0,0,.55))}
    .dr-call .f{margin-top:6px;font:700 44px/1.1 'Pop';display:flex;align-items:center;gap:12px;white-space:nowrap}
    .dr-call .f .e{font-size:52px}
    .dr-glow{position:absolute;border-radius:50%;pointer-events:none}
    `);
    const mk = (cls, html, at) => { const d = el(cls, html); if (at) Object.entries(at).forEach(([k, v]) => d.setAttribute(k, v)); return d; };
    const coin = (a, x = '') => `<div class="dr-coin ${a.k}${x}">${a.e}</div>`;

    // ---- A ----
    this.glA = mk('dr-glow', '', { 'data-deco': '' }); Object.assign(this.glA.style, { left: '170px', top: '470px', width: '600px', height: '480px', background: 'radial-gradient(closest-side,rgba(64,228,168,.22),transparent)' });
    this.cal = el('dr-cal', `<span class="ic">🗓️</span>${'MTWTFSS'.split('').map(l => `<div class="dr-day">${l}<div class="on">${l}</div></div>`).join('')}`);
    this.cal.style.top = CAL.y + 'px'; this.cal.style.left = ((CW - this.cal.offsetWidth) / 2) + 'px';
    this.days = [...this.cal.querySelectorAll('.dr-day')]; this.dayOn = this.days.map(d => d.querySelector('.on'));
    this.dayX = this.days.map(d => this.cal.offsetLeft + d.offsetLeft + d.offsetWidth / 2);
    this.wal = mk('dr-wal', `<div class="slot"></div><div class="hd"><span class="e">👛</span>Your Wallet<div class="dr-held"><div class="dr-mc"></div>MINT Held</div></div>` +
      AS.map((a, i) => `<div class="dr-row" style="top:${ROW0 + i * (ROWH + ROWG)}px"><div class="fl"></div>${coin(a)}<span class="nm">${a.n}</span><div class="dr-tick"><div class="on"></div></div></div>`).join(''), { 'data-grp': 'wal' });
    pos(this.wal, WAL.x, WAL.y);
    this.rows = [...this.wal.querySelectorAll('.dr-row')]; this.rowFl = this.rows.map(r => r.querySelector('.fl')); this.tickOn = this.rows.map(r => r.querySelector('.dr-tick .on'));
    this.rowCoin = this.rows.map(r => r.querySelector('.dr-coin'));
    // first wave: the four assets parachute in; then one drop per day
    this.wave = AS.map((a, i) => { const d = mk('dr-pc', `<span class="ch">🪂</span>${coin(a)}`, { 'data-grp': 'wal' }); pos(d, HOV.xs[i] - PCW / 2, HOV.y); return d; });
    this.dd = [1, 2, 3, 4, 5, 6].map(k => { const a = AS[(k - 1) % 4]; const d = mk('dr-pc', `<span class="ch">🪂</span>${coin(a)}`, { 'data-grp': 'wal' }); pos(d, 0, 0); return d; });
    this.pr = el('chip', '<span class="e">⚖️</span> Shared By How Much You Hold');
    pos(this.pr, (CW - this.pr.offsetWidth) / 2, CHIPY - this.pr.offsetHeight / 2);

    // ---- B ----
    this.glB = mk('dr-glow', '', { 'data-deco': '' }); Object.assign(this.glB.style, { left: '20px', top: '150px', width: '470px', height: '640px', background: 'radial-gradient(closest-side,rgba(203,251,97,.16),transparent)' });
    this.who = ['You', 'Me'].map((n, i) => {
      const d = el('dr-who' + (i ? '' : ' you'), `${i ? '' : '<div class="gl"></div>'}<div class="nm">${n}</div><div class="cs">${'<div class="dr-mc"></div>'.repeat(i ? 1 : 5)}</div><div class="num">${i ? '1,000' : '5,000'}</div><div class="unit">MINT</div>`);
      pos(d, COL[i] - WHO.w / 2, WHO.y0); return d; });
    this.whoCoins = this.who.map(d => [...d.querySelectorAll('.cs .dr-mc')]); this.whoCs = this.who.map(d => d.querySelector('.cs'));
    this.whoNm = this.who.map(d => d.querySelector('.nm')); this.whoNum = this.who.map(d => d.querySelector('.num')); this.whoUnit = this.who.map(d => d.querySelector('.unit'));
    this.youGl = this.who[0].querySelector('.gl');
    const bundle = '<div class="lf"></div>' + AS.map(a => coin(a)).join('');
    this.tiles = [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4], [1, 0]].map(([col, k]) => {
      const d = mk('dr-tile', `<div class="sh"></div>${bundle}`, { 'data-grp': 'tl' + col + k });
      pos(d, COL[col] - TILE.w / 2, BASE - TILE.h - k * (TILE.h + TILE.g)); d._c = col; d._k = k; d._sh = d.querySelector('.sh'); d._lf = d.querySelector('.lf'); return d; });
    this.call = el('dr-call', `<div class="k">ROUGHLY</div><div class="x">5×</div><div class="f"><span class="e">👈</span>More For You</div>`);
    this.callK = this.call.querySelector('.k'); this.callX = this.call.querySelector('.x');
    // centred between the top of the You stack and the top of Me's single tile
    pos(this.call, COL[1] - 190, 0); this.call.style.top = (((BASE - TILE.h) + (BASE - TILE.h - 4 * (TILE.h + TILE.g))) / 2 - this.call.offsetHeight / 2) + 'px';
    this.more = el('chip g', 'More MINT, More Assets <span class="e">🎁</span>');
    pos(this.more, (CW - this.more.offsetWidth) / 2, CHIPY - this.more.offsetHeight / 2);
    this.more.style.background = 'rgba(40,30,6,.95)';
  },

  draw(t, c) {
    // ================= A: dropped daily into your wallet =================
    // phase A hands over to B in a cascade, so the card never sits empty: the wallet leaves first, the You card rises into its
    // place at "you hold", and the day strip and the chip (top and bottom, clear of the cards) fade out while it arrives
    const XA = c.five - 0.55, XC = c.five - 0.33;
    const exA = 1 - eio((t - XA) / 0.35);
    const wIn = env(t, c.t0 + 0.1, XA, { dur: 0.5, from: 0.86, dy: 70 });
    st(this.wal, wIn.o, wIn.x, wIn.y + (wIn.o > 0.99 ? bob(t, 3, 4.2) : 0), wIn.s);
    this.glA.style.opacity = ((0.75 + 0.25 * Math.sin(t * 2.2)) * wIn.o).toFixed(3);
    // first wave: the four assets float in at "tokenized assets", then fall through the slot at "dropped"
    const W0 = c.daily - 1.93, DESC = c.daily - 0.45, DD = 0.62;
    const land = [];
    this.wave.forEach((d, i) => {
      const tin = W0 + i * 0.1, td = DESC + i * 0.1, q = (t - td) / DD; land[i] = td + DD;
      const e = env(t, tin, null, { dur: 0.45, from: 0.4, dy: -30 });
      if (q <= 0) { st(d, e.o, e.x, e.y + bob(t, 7, 2.6, i * 1.3), e.s, 4 * Math.sin(2 * Math.PI * t / 2.6 + i * 1.3 + 1)); return; }
      const g = eio(q), ty = SLOTY + 26 - PCC - HOV.y;          // the coin sinks behind the wallet top, through the slot
      st(d, (1 - cl((q - 0.72) / 0.28)) * e.o, 0, ty * g + bob(td, 7, 2.6, i * 1.3) * (1 - g), 1 - 0.12 * eio(q), 0);
    });
    // the 7 day strip: one day lights after another, each day drops more in
    const cIn = env(t, c.daily - 0.38, XC, { dur: 0.42, from: 0.8, dy: -24 });
    st(this.cal, cIn.o, cIn.x, cIn.y, cIn.s);
    const DAY = k => c.daily - 0.03 + k * 0.45;
    this.dayOn.forEach((d, k) => { const q = (t - DAY(k)) / 0.32; d.style.opacity = cl(eo(q * 1.4)).toFixed(3); d.style.transform = `scale(${(q <= 0 ? 0.5 : 0.5 + 0.5 * eb(q)).toFixed(3)})`;
      this.days[k].style.color = `rgba(255,255,255,${(0.62 * (1 - cl(q * 2))).toFixed(3)})`; });   // the grey letter gives way to the lit one (no double letter)
    const ddLand = [];
    this.dd.forEach((d, j) => {
      const k = j + 1, ts = DAY(k), q = (t - ts) / 0.8; ddLand[j] = ts + 0.8;
      const x0 = this.dayX[k], x1 = cl(x0, 230, 710), y0 = CAL.y + CAL.h + 20, y1 = SLOTY + 22 - PCC;
      pos(d, x0 - PCW / 2, y0);
      if (q <= 0 || q >= 1) { st(d, 0, 0, 0, 0.8); return; }
      const g = eio(q), o = Math.min(cl(q / 0.16), 1 - cl((q - 0.78) / 0.22));
      st(d, o * exA, (x1 - x0) * g, (y1 - y0) * g, 0.8 + 0.2 * eo(q / 0.3), 5 * Math.sin(q * 7));
    });
    // wallet rows: a tick in a circle when the first wave lands; on every later drop the row flashes and its coin bounces
    this.rows.forEach((r, i) => {
      const q = (t - land[i] + 0.05) / 0.35;
      this.tickOn[i].style.opacity = cl(eo(q * 1.5)).toFixed(3); this.tickOn[i].style.transform = `scale(${(q <= 0 ? 0.4 : 0.4 + 0.6 * eb(q)).toFixed(3)})`;
      let fl = bump(t - land[i] + 0.05, 0.7), cb = 0.7 * bump(t - land[i] + 0.05, 0.45);
      this.dd.forEach((d, j) => { if ((j % 4) !== i) return; const u = t - ddLand[j] + 0.08; fl = Math.max(fl, 0.85 * bump(u, 0.6)); cb = Math.max(cb, bump(u, 0.45)); });
      this.rowFl[i].style.opacity = (fl * exA).toFixed(3);
      this.rowCoin[i].style.transform = `translateY(${(-8 * cb).toFixed(1)}px) scale(${(1 + 0.16 * cb).toFixed(3)})`;
    });
    // "Shared By How Much You Hold"
    put(this.pr, t, c.prorata - 0.1, XC, { dur: 0.42, from: 0.7, dy: 12 });

    // ================= B: hold more, receive more =================
    const BIN = [c.five - 0.28, c.five + 1.18], MOVE = c.roughly - 0.66, mv = eio((t - MOVE) / 0.62);   // You at "hold", as the wallet clears; Me at "than I do"
    const MIGHT = c.more - 1.62;                               // "might not be exactly five times"
    this.who.forEach((d, i) => {
      // big and centred while Scott compares the holdings, then smaller at the bottom to make room for the drops
      const e = env(t, BIN[i], null, { dur: 0.5, from: 0.86, dy: 60 });
      d.style.height = lerp(WHO.h0, WHO.h1, mv).toFixed(1) + 'px'; d.style.top = lerp(WHO.y0, WHO.y1, mv).toFixed(1) + 'px';
      st(d, e.o, e.x, e.y, e.s);
      const tn = i ? c.ex2 - 0.1 : c.ex - 0.1, g = eio((t - tn + 0.32) / 0.4);   // the coins make room just before the number lands
      const ks = (a, b) => lerp(a, b, mv);
      this.whoNm[i].style.transform = `translateY(${ks(58, 16).toFixed(1)}px) scale(${ks(1.35, 1).toFixed(3)})`;
      const top = ks(lerp(CY.big0, CY.big1, g), CY.sm), cs = ks(1, MCS);
      // the MINT coins: five for you at "five times more tokens", one for me at "than I do"; big while Scott compares, one small row after
      this.whoCoins[i].forEach((m, j) => { const tin = i ? c.five + 1.32 : c.five + j * 0.13; const q = (t - tin) / 0.36, [x, y] = coinAt(i, j, mv);
        m.style.left = (x - MC / 2).toFixed(1) + 'px'; m.style.top = (top + y - MC / 2).toFixed(1) + 'px';
        m.style.opacity = cl(eo(q * 1.6)).toFixed(3); m.style.transform = `translateY(${(q <= 0 ? -30 : -30 * (1 - eo(q))).toFixed(1)}px) scale(${((q <= 0 ? 0.4 : 0.4 + 0.6 * eb(q)) * cs).toFixed(3)})`; });
      const n = env(t, tn, null, { dur: 0.45, from: 0.55, dy: 24 });
      st(this.whoNum[i], n.o, 0, ks(368, 146) + n.y, ks(1.55, 1) * n.s);
      const u = env(t, tn + 0.08, null, { dur: 0.42, from: 0.6, dy: 16 });
      st(this.whoUnit[i], u.o, 0, ks(540, 244) + u.y, ks(1.33, 1) * u.s);
    });
    this.youGl.style.opacity = (0.6 + 0.25 * Math.sin(t * 2.4) + 0.4 * bump(t - c.more + 0.1, 1.2)).toFixed(3);
    this.glB.style.opacity = (cl((t - c.roughly) / 0.8) * (0.75 + 0.25 * Math.sin(t * 2))).toFixed(3);
    // the daily drops stack up: five for you, one for me
    this.tiles.forEach(d => {
      const tin = c.roughly - 0.12 + d._k * 0.17, q = (t - tin) / 0.42;
      const o = q <= 0 ? 0 : cl(eo(q * 2.2));
      // a little wave up the stacks at "the more tokens you have"
      const wave = -6 * bump(t - (c.more - 0.05 + d._k * 0.09 + d._c * 0.05), 0.5);
      st(d, o, 0, (q <= 0 ? -TILE.fall : -TILE.fall * (1 - eo(q))) + wave, 1);
      d._lf.style.opacity = bump(t - tin - 0.36, 0.55).toFixed(3);   // a lime flash as it lands
      // a sheen across the tiles at "distribute" and at "more"
      const s1 = (t - (c.roughly + 3.62 + d._k * 0.07)) / 0.7, s2 = (t - (c.more + 0.15 + d._k * 0.07)) / 0.7;
      const sx = s1 > 0 && s1 < 1 ? s1 : (s2 > 0 && s2 < 1 ? s2 : -1);
      d._sh.style.transform = `translateX(${(sx < 0 ? -200 : -140 + 600 * eio(sx)).toFixed(1)}px) rotate(20deg)`;
    });
    // "ROUGHLY 5x MORE FOR YOU", the word ROUGHLY glows at "might not be exactly five times"
    const ce = env(t, c.roughly + 0.84, null, { dur: 0.48, from: 0.55, dy: 30 });
    st(this.call, ce.o, ce.x, ce.y + (ce.o > 0.99 ? bob(t, 4, 3.4) : 0), ce.s);
    const kp = bump(t - MIGHT, 1.1);
    this.callK.style.transform = `scale(${(1 + 0.14 * kp).toFixed(3)})`; this.callK.style.textShadow = `0 0 ${(26 * kp).toFixed(1)}px rgba(203,251,97,${(0.9 * kp).toFixed(2)})`;
    this.callX.style.transform = `scale(${(1 + 0.018 * Math.sin(t * 2.6)).toFixed(3)})`;
    // "More MINT, More Assets"
    put(this.more, t, c.more - 0.12, null, { dur: 0.45, from: 0.6, dy: 12 });
  } };
})();
