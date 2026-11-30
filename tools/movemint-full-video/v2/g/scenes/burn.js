// 8. "Send me $5,000, I'll send you 1% a day ... guaranteed": we got burned (v2, card 940 x 1175).
// A chat with "Some Company": typing, the pitch arrives bubble by bubble, we reply "Sounds Great!", send $5,000,
// then the whole chat chars, flames rise and a red BURNED stamp lands.
(() => {
  const st = (d, o, x = 0, y = 0, s = 1, r = 0) => { d.style.opacity = cl(o).toFixed(3); d.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${r.toFixed(2)}deg)`; };
  function env(t, tin, tout, o = {}) {
    const dur = o.dur ?? 0.4, from = o.from ?? 0.6, dy = o.dy ?? 0, dx = o.dx ?? 0, od = o.od ?? 0.3, os = o.os ?? 0.92;
    const q = (t - tin) / dur; if (q <= 0) return { o: 0, s: from, x: dx, y: dy };
    const p = tout == null ? 0 : eio((t - tout) / od);
    return { o: eo(cl(q * 1.6)) * (1 - p), s: (from + (1 - from) * eb(q)) * (1 - (1 - os) * p), x: dx * (1 - eo(q)), y: dy * (1 - eo(q)) };
  }
  const put = (d, t, tin, tout, o = {}) => { const e = env(t, tin, tout, o); st(d, e.o, e.x, e.y, e.s); return e; };
  const bump = (x, w) => (x <= 0 || x >= w) ? 0 : Math.sin(Math.PI * x / w);

  // ---- layout ----
  const P = { x: 50, w: 840, h: 918, cy: 563 }; P.y = P.cy - P.h / 2;   // the chat window (final size); it grows from the centre as messages arrive
  const H0 = 290;                                            // window height when it opens: the header and room for the first message
  const AVC = 440, RING = [155, 225], NMY = 682, TYY = 800;  // intro: avatar centre, pulse ring radii, name top, typing pill top
  const HD = 136, M0 = 158, BH = 104, BG = 18;               // header height, first message top, bubble height, gap
  const SL = [M0, M0 + 122, M0 + 244, M0 + 366, M0 + 506, M0 + 628];   // message slot tops (the 4th bubble is taller)

  S.burn = { build(c) {
    css(`
    .bu-win{position:absolute;width:${P.w}px;height:${P.h}px;border-radius:40px;overflow:hidden;background:linear-gradient(180deg,#0e2a24,#06140f);border:3px solid rgba(255,213,107,.55);box-shadow:0 26px 60px rgba(0,0,0,.6);transform-origin:50% 50%}
    .bu-win .pat{position:absolute;inset:${HD}px 0 0 0;opacity:.07;background-image:radial-gradient(circle,#40e4a8 2px,transparent 2.5px);background-size:44px 44px}
    .bu-hd{position:absolute;left:0;right:0;top:0;height:${HD}px;background:linear-gradient(180deg,#14382f,#0d2a23);border-bottom:2px solid rgba(255,255,255,.08)}
    .bu-av{position:absolute;left:28px;top:22px;width:92px;height:92px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#ffd56b 55%,#b98d3d);display:flex;align-items:center;justify-content:center;font:400 56px/1 'Noto Color Emoji';box-shadow:0 6px 16px rgba(0,0,0,.45)}
    .bu-nm{position:absolute;left:142px;top:20px;font:700 46px/1.15 'Pop';white-space:nowrap}
    .bu-on{position:absolute;left:142px;top:80px;display:flex;align-items:center;gap:12px;font:700 34px/1 'Pop';color:#40e4a8}
    .bu-on i{width:16px;height:16px;border-radius:50%;background:#40e4a8;box-shadow:0 0 12px #40e4a8}
    .bu-b{position:absolute;height:${BH}px;display:flex;align-items:center;gap:14px;padding:0 34px;border-radius:34px;font:700 50px/1 'Pop','Noto Color Emoji';white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.35)}
    .bu-b .e{font-size:54px}
    .bu-b.l{left:28px;background:linear-gradient(180deg,#21453c,#173630);border:2px solid rgba(255,255,255,.1);border-bottom-left-radius:10px;transform-origin:0% 100%}
    .bu-b.r{right:28px;background:linear-gradient(135deg,#5af0b8,#2cc48d);color:#03251b;border-bottom-right-radius:10px;transform-origin:100% 100%}
    .bu-b .g{color:#ffd56b}.bu-b .k{color:#cbfb61}
    .bu-b.gu{height:122px;background:linear-gradient(135deg,#3d2e08,#1d1604);border:3px solid #ffd56b;font:400 66px/1 'Anton','Noto Color Emoji';letter-spacing:2px;color:#ffd56b;overflow:hidden;box-shadow:0 0 34px rgba(255,213,107,.35),0 10px 24px rgba(0,0,0,.35)}
    .bu-b.gu .e{font-size:62px}
    .bu-b.gu .sh{position:absolute;top:-40px;left:0;width:120px;height:220px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.45),transparent)}
    .bu-b.ty{width:170px;gap:16px;justify-content:center;padding:0}
    .bu-b.ty i{width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,.75)}
    .bu-b.r.ty i{background:rgba(3,37,27,.7)}
    .bu-burn{position:absolute;inset:0;pointer-events:none;background:linear-gradient(0deg,rgba(255,90,30,.55),rgba(255,60,40,.18) 45%,rgba(40,4,4,.0) 80%)}
    .bu-st{position:absolute;display:flex;align-items:center;gap:18px;padding:14px 38px 14px 44px;border:12px solid #ff3b4e;border-radius:28px;font:400 140px/1 'Anton';color:#ff3b4e;letter-spacing:5px;background:rgba(24,2,5,.88);box-shadow:0 0 70px rgba(255,59,78,.55),inset 0 0 30px rgba(255,59,78,.25);white-space:nowrap;transform-origin:50% 50%}
    .bu-st .e{font-size:108px;letter-spacing:0}
    .bu-fire{position:absolute;font:400 100px/1 'Noto Color Emoji';transform-origin:50% 100%}
    .bu-emb{position:absolute;width:12px;height:12px;border-radius:50%;background:#ffb347;box-shadow:0 0 14px #ff7a1a,0 0 4px #fff3c4}
    .bu-ring{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(255,120,60,.55),rgba(255,59,78,.28) 55%,transparent)}
    .bu-bav{position:absolute;width:290px;height:290px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#ffd56b 55%,#b98d3d);display:flex;align-items:center;justify-content:center;font:400 180px/1 'Noto Color Emoji';box-shadow:0 20px 50px rgba(0,0,0,.55),0 0 0 10px rgba(255,213,107,.16);transform-origin:0 0}
    .bu-pulse{position:absolute;border-radius:50%;border:5px solid rgba(255,213,107,.7)}
    .bu-bnm{position:absolute;font:700 72px/1.15 'Pop';white-space:nowrap;transform-origin:0 0}
    .bu-bty{position:absolute;display:flex;align-items:center;gap:24px;padding:0 44px;height:112px;border-radius:56px;background:linear-gradient(180deg,#21453c,#173630);border:2px solid rgba(255,255,255,.12);font:700 46px/1 'Pop';color:rgba(255,255,255,.88);box-shadow:0 12px 28px rgba(0,0,0,.4)}
    .bu-bty i{width:22px;height:22px;border-radius:50%;background:#cbfb61;display:block}
    .bu-bty .ds{display:flex;gap:14px}
    `);
    const mk = (cls, html, at) => { const d = el(cls, html); if (at) Object.entries(at).forEach(([k, v]) => d.setAttribute(k, v)); return d; };
    // the chat window
    this.win = mk('bu-win', `<div class="pat"></div><div class="bu-hd"><div class="bu-av">🕴️</div><div class="bu-nm">Some Company</div><div class="bu-on"><i></i>Online</div></div>`, { 'data-grp': 'chat' });
    pos(this.win, P.x, P.y);
    const add = (cls, html, slot) => { const d = document.createElement('div'); d.className = 'bu-b ' + cls; d.innerHTML = html; d.style.top = SL[slot] + 'px'; this.win.appendChild(d); return d; };
    this.ty1 = add('l ty', '<i></i><i></i><i></i>', 0);   // the contact is still typing when the chat opens
    this.ty2 = add('l ty', '<i></i><i></i><i></i>', 1);
    this.ty3 = add('r ty', '<i></i><i></i><i></i>', 4);
    this.b = [
      add('l', 'Hey! <span class="e">👋</span> Send Me <span class="g">$5,000</span>', 0),
      add('l', 'I\'ll Send You <span class="k">1% A Day</span> <span class="e">📈</span>', 1),
      add('l', 'Or <span class="k">2% A Week</span> <span class="e">🗓️</span>', 2),
      add('l gu', '<div class="sh"></div>GUARANTEED RETURNS! <span class="e">🤑</span>', 3),
      add('r', 'Sounds Great! <span class="e">😍</span>', 4),
      add('r', '<span class="e">💸</span> $5,000 Sent', 5)];
    this.dots = [this.ty1, this.ty2, this.ty3].map(d => [...d.querySelectorAll('i')]);
    this.hdAv = this.win.querySelector('.bu-av'); this.hdNm = this.win.querySelector('.bu-nm');
    this.sh = this.b[3].querySelector('.sh'); this.av = this.win.querySelector('.bu-av'); this.onDot = this.win.querySelector('.bu-on i');
    this.burnOv = document.createElement('div'); this.burnOv.className = 'bu-burn'; this.win.appendChild(this.burnOv);
    // intro: the contact, big and centred, typing; then the avatar and the name fly into the chat header
    this.pulse = [0, 1].map(() => mk('bu-pulse', '', { 'data-deco': '' }));
    this.bav = mk('bu-bav', '🕴️', { 'data-grp': 'chat' }); this.bnm = mk('bu-bnm', 'Some Company', { 'data-grp': 'chat' });
    this.bty = mk('bu-bty', '<div class="ds"><i></i><i></i><i></i></div>Typing', { 'data-grp': 'chat' });
    this.bdots = [...this.bty.querySelectorAll('i')];
    this.I = { av: { x: CW / 2 - 145, y: AVC - 145 }, nm: { x: (CW - this.bnm.offsetWidth) / 2, y: NMY } };
    pos(this.bty, (CW - this.bty.offsetWidth) / 2, TYY);
    const top0 = P.cy - H0 / 2;                              // the window's top while the contact flies into its header
    // (+3: the window's border, so the flyers land exactly on the header's own avatar and name, no double image)
    this.Iav1 = { x: P.x + 3 + 28, y: top0 + 3 + 22, s: 92 / 290 }; this.Inm1 = { x: P.x + 3 + 142, y: top0 + 3 + 20, s: this.win.querySelector('.bu-nm').offsetWidth / this.bnm.offsetWidth };   // width matched, not 46 / 72: text does not scale exactly
    this.hdOn = this.win.querySelector('.bu-on');
    // burn: impact ring, flames along the bottom, embers, the stamp
    this.ring = mk('bu-ring', '', { 'data-deco': '' });
    this.fglow = mk('bu-ring', '', { 'data-deco': '' }); Object.assign(this.fglow.style, { left: '40px', top: '900px', width: '860px', height: '240px', background: 'radial-gradient(closest-side,rgba(255,130,40,.42),rgba(255,70,40,.16) 60%,transparent)' });
    // a bed of fire: a back row (smaller, dimmer) and a front row
    const FS = [0.95, 1.12, 0.86, 1.06, 0.9, 1.14, 0.94], BS = [0.78, 0.7, 0.84, 0.72, 0.8, 0.74];
    this.fire = [...Array(13)].map((_, i) => { const back = i >= 7, j = back ? i - 7 : i; const d = mk('bu-fire', '🔥', { 'data-deco': '' }); d._back = back; d._x = back ? 182 + j * 115 : 125 + j * 115; d._s = back ? BS[j] : FS[j]; d._ph = i * 1.7; return d; });
    this.emb = [...Array(16)].map((_, i) => { const d = mk('bu-emb', '', { 'data-deco': '' }); d._x = 80 + ((i * 131) % 780); d._ph = (i * 0.37) % 1; d._sp = 0.55 + 0.4 * ((i * 53) % 10) / 10; return d; });
    this.stamp = mk('bu-st', 'BURNED <span class="e">🔥</span>', { 'data-grp': 'chat' });
    this.stW = this.stamp.offsetWidth; this.stH = this.stamp.offsetHeight;
    // the largest start size that still keeps the rotated stamp inside the safe area
    const bw = this.stW * Math.cos(7 * Math.PI / 180) + this.stH * Math.sin(7 * Math.PI / 180); this.S0 = Math.min(1.4, (CW - 92) / bw);
    pos(this.stamp, (CW - this.stW) / 2, P.y + P.h * 0.47 - this.stH / 2);
  },

  draw(t, c) {
    const B = c.burned - 0.1, b = t - B;                       // the burn moment
    // the chat window, with a hit shake when the stamp lands
    // the contact flies to where the chat header will be, then the chat window materialises around it (no border crosses the big avatar)
    const FLY = c.send - 1.35, FD = 0.52, OPEN = FLY + 0.36, HO = FLY + 0.3;   // the fly starts on "some company"; HO: the Typing pill moves into the chat
    const w = env(t, OPEN, null, { dur: 0.4, from: 0.97 });
    // intro
    const ia = env(t, c.t0 - 0.12, null, { dur: 0.42, from: 0.5 }), f = eio((t - FLY) / FD);   // built while the card dissolves in: on screen by t0+0.15
    st(this.bav, ia.o * (1 - cl((t - FLY - FD) / 0.12)), this.I.av.x + (this.Iav1.x - this.I.av.x) * f + 145 * (1 - ia.s), this.I.av.y + (this.Iav1.y - this.I.av.y) * f + 145 * (1 - ia.s) + (f < 1 ? bob(t, 5, 3) * (1 - f) : 0), ia.s * (1 + (this.Iav1.s - 1) * f));
    pos(this.bav, 0, 0);
    this.pulse.forEach((d, i) => { const ph = ((t - c.t0) * 0.6 + i * 0.5) % 1, r = RING[0] + (RING[1] - RING[0]) * eo(ph); pos(d, CW / 2 - r, AVC - r); d.style.width = d.style.height = 2 * r + 'px';
      d.style.opacity = (cl((t - c.t0 - 0.05) / 0.35) * (1 - ph) * 0.8 * (1 - cl((t - FLY + 0.3) / 0.3))).toFixed(3); });
    const nn = env(t, c.t0 - 0.02, null, { dur: 0.4, from: 0.7, dy: 26 }), fn = eio((t - FLY - 0.12) / FD);   // the name trails the avatar
    st(this.bnm, nn.o * (1 - cl((t - FLY - FD - 0.12) / 0.12)), this.I.nm.x + (this.Inm1.x - this.I.nm.x) * fn + this.bnm.offsetWidth * (1 - nn.s) / 2, this.I.nm.y + (this.Inm1.y - this.I.nm.y) * fn + nn.y, nn.s * (1 + (this.Inm1.s - 1) * fn));
    pos(this.bnm, 0, 0);
    // the Typing pill rises towards the opening chat and fades as the chat's own typing bubble takes over (it stays below the window's edge)
    const pe = env(t, c.t0 + 0.06, null, { dur: 0.34, from: 0.7, dy: 20 }), hk = eo((t - HO) / 0.4), hf = 1 - eio((t - HO) / 0.34);
    st(this.bty, pe.o * hf, 0, pe.y - 64 * hk, pe.s * (1 - 0.1 * hk));
    this.bdots.forEach((x, i) => { const ph = (t * 1.7 - i * 0.18) % 1; x.style.transform = `translateY(${(-12 * bump(ph, 0.45)).toFixed(1)}px)`; x.style.opacity = (0.45 + 0.55 * bump(ph, 0.45)).toFixed(2); });
    const hv = cl((t - FLY - FD + 0.06) / 0.12), hn = cl((t - FLY - FD - 0.06) / 0.12); this.hdAv.style.opacity = hv; this.hdNm.style.opacity = hn;
    this.hdOn.style.opacity = eo(cl((t - FLY - FD) / 0.3)); this.hdOn.style.transform = `translateY(${(10 * (1 - eo(cl((t - FLY - FD) / 0.3)))).toFixed(1)}px)`;
    const shake = b > 0.16 ? 9 * Math.exp(-(b - 0.16) * 9) * Math.sin((b - 0.16) * 70) : 0;
    // the window grows from the centre as the chat fills: each step opens the room just before its message pops in
    const tins = [c.send - 0.1, c.pct - 0.1, c.wk - 0.1, c.guar - 0.1, c.great - 0.1, c.great + 0.74], tyIn = [c.send + 1.35, c.great - 1.45];
    const GROW = [[tyIn[0], SL[1] + BH + 28], [tins[2], SL[2] + BH + 28], [tins[3], SL[3] + 122 + 28], [tyIn[1], SL[4] + BH + 28], [tins[5], P.h]];
    let H = H0, hp = H0; GROW.forEach(([tg, h]) => { H += (h - hp) * eio((t - tg + 0.35) / 0.45); hp = h; });
    this.win.style.height = H.toFixed(1) + 'px'; this.win.style.top = (P.cy - H / 2).toFixed(1) + 'px';
    st(this.win, w.o, w.x + shake, w.y, w.s);
    const ch = cl(b / 0.7);
    this.win.style.filter = b > 0 ? `brightness(${(1 - 0.5 * eo(ch)).toFixed(3)}) saturate(${(1 - 0.55 * eo(ch)).toFixed(3)}) sepia(${(0.45 * eo(ch)).toFixed(3)})` : '';
    this.win.style.borderColor = b > 0 ? `rgba(255,${(213 - 136 * eo(ch)) | 0},${(107 - 13 * eo(ch)) | 0},${(0.55 + 0.4 * eo(ch)).toFixed(2)})` : '';
    this.burnOv.style.opacity = (eo(cl(b / 0.6)) * (0.85 + 0.15 * Math.sin(t * 9))).toFixed(3);
    this.onDot.style.opacity = (0.55 + 0.45 * Math.sin(t * 3.2)).toFixed(3);
    // typing dots
    const typing = (d, dots, tin, tout) => { const e = env(t, tin, tout, { dur: 0.32, from: 0.6, dy: 14, od: 0.2 }); st(d, e.o, e.x, e.y, e.s);
      dots.forEach((x, i) => { const ph = (t * 1.7 - i * 0.18) % 1; x.style.transform = `translateY(${(-12 * bump(ph, 0.45)).toFixed(1)}px)`; x.style.opacity = (0.5 + 0.5 * bump(ph, 0.45)).toFixed(2); }); };
    typing(this.ty1, this.dots[0], HO + 0.1, c.send - 0.32);   // clears just before the first message pops in its slot (no double image), like the other two
    typing(this.ty2, this.dots[1], tyIn[0], c.pct - 0.32);
    typing(this.ty3, this.dots[2], tyIn[1], c.great - 0.3);
    // the pitch, bubble by bubble, then our replies
    this.b.forEach((d, i) => put(d, t, tins[i], null, { dur: 0.42, from: 0.55, dy: 22 }));
    // a gold sheen keeps the "guaranteed" promise tempting
    const s1 = (t - (c.guar + 0.45)) / 0.8, s2 = (t - (c.guar + 2.1)) / 0.8, sx = s1 > 0 && s1 < 1 ? s1 : (s2 > 0 && s2 < 1 ? s2 : -1);
    this.sh.style.transform = `translateX(${(sx < 0 ? -200 : -160 + 900 * eio(sx)).toFixed(1)}px) rotate(20deg)`;
    // impact ring
    const rq = cl(b / 0.55); this.ring.style.opacity = b > 0 ? (bump(rq, 1) * 0.9).toFixed(3) : 0;
    const rr = 220 + 260 * eo(rq); pos(this.ring, CW / 2 - rr, P.y + P.h * 0.47 - rr); this.ring.style.width = this.ring.style.height = (2 * rr) + 'px';
    // flames rise along the bottom and keep flickering
    this.fire.forEach((f, i) => {
      const q = cl((b - i % 3 * 0.06 - (f._back ? 0.08 : 0)) / 0.45), fl = 1 + 0.08 * Math.sin(t * 13 + f._ph) + 0.05 * Math.sin(t * 7.3 + f._ph * 2);
      f.style.opacity = b > 0 ? (eo(q) * (f._back ? 0.8 : 1)).toFixed(3) : 0; pos(f, f._x - 50, CH - 46 - 100 - (f._back ? 42 : 0)); f.style.zIndex = f._back ? 0 : 1;
      f.style.transform = `scale(${(f._s * (0.4 + 0.6 * eo(q)) * fl).toFixed(3)}, ${(f._s * (0.4 + 0.6 * eo(q)) * (fl + 0.04 * Math.sin(t * 17 + f._ph))).toFixed(3)})`;
    });
    this.fglow.style.opacity = b > 0 ? (eo(cl(b / 0.5)) * (0.8 + 0.2 * Math.sin(t * 6))).toFixed(3) : 0;
    this.emb.forEach(e => { const ph = ((b > 0 ? b : 0) * e._sp + e._ph) % 1, on = cl(b / 0.3);
      e.style.opacity = b > 0 ? (on * bump(ph, 1) * 0.95).toFixed(3) : 0; pos(e, e._x + 26 * Math.sin(ph * 6 + e._ph * 9), CH - 120 - 760 * ph); });
    // the BURNED stamp slams in, a slow breath after
    const q = (t - (B - 0.04)) / 0.3;
    const S0 = this.S0, ss = (q <= 0 ? S0 : (q < 1 ? S0 - (S0 - 0.95) * eo(q) : 0.95 + 0.05 * eo((q - 1) * 1.6))) * (1 + 0.012 * Math.sin(t * 3));
    st(this.stamp, q <= 0 ? 0 : cl(eo(q * 2.2)), 0, 0, ss, -7);
  } };
})();
