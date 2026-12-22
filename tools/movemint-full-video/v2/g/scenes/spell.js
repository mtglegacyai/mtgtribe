// 2. M-O-V-E-M-I-N-T, letter by letter: a two row letter board, each tile flips to its letter as Scott says it.
// Row 1 MOVE in gold, row 2 MINT in mint, and a gold-to-mint "+" between the rows that arrives as Scott starts the second word,
// so the board itself reads MOVE + MINT without ever showing a letter before he says it.
// The empty board is there from the start, so nothing jumps when a letter lands.
S.spell = {
  build(c) {
    css(`.sp-lab{top:199px;font-size:42px;line-height:1.2;letter-spacing:7px}
      .sp-t{position:absolute;width:196px;height:272px;border-radius:30px;background:linear-gradient(180deg,#0d2c25,#051512);border:3px solid rgba(64,228,168,.26);box-shadow:inset 0 2px 0 rgba(255,255,255,.05),0 16px 34px rgba(0,0,0,.45);transform-origin:50% 50%}
      .sp-t:before{content:'';position:absolute;left:14px;right:14px;top:50%;height:3px;margin-top:-1px;background:rgba(0,0,0,.45);border-radius:2px}
      .sp-f{position:absolute;inset:-3px;border-radius:30px;display:flex;align-items:center;justify-content:center;font:400 212px/1 'Anton';padding-top:8px;border:4px solid;transform-origin:50% 50%;backface-visibility:hidden}
      .sp-f.g{color:#ffd56b;border-color:#ffd56b;background:radial-gradient(120% 90% at 50% 18%,#3a3416,#13200f 60%,#0a1a12);text-shadow:0 0 28px rgba(255,213,107,.55),0 8px 22px rgba(0,0,0,.6)}
      .sp-f.m{color:#40e4a8;border-color:#40e4a8;background:radial-gradient(120% 90% at 50% 18%,#123d31,#0a241d 60%,#06170f);text-shadow:0 0 28px rgba(64,228,168,.55),0 8px 22px rgba(0,0,0,.6)}
      .sp-f:after{content:'';position:absolute;left:12px;right:12px;top:50%;height:2px;margin-top:-1px;background:rgba(0,0,0,.22);border-radius:2px}
      .sp-sh{position:absolute;inset:0;border-radius:26px;pointer-events:none;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.16) 50%,transparent 65%);background-size:300% 100%}
      .sp-fl{position:absolute;inset:0;border-radius:26px;background:#fff;pointer-events:none}
      .sp-plus{position:absolute;width:104px;height:104px;border-radius:50%;border:6px solid transparent;box-shadow:0 12px 30px rgba(0,0,0,.5);transform-origin:50% 50%;
        background:radial-gradient(circle at 38% 30%,#1d4d40,#06180f 72%) padding-box,linear-gradient(180deg,#ffd56b,#40e4a8) border-box}
      .sp-x{position:absolute;inset:0;transform-origin:50% 50%}
      .sp-x:before,.sp-x:after{content:'';position:absolute;left:50%;top:50%;width:50px;height:12px;margin:-6px 0 0 -25px;border-radius:6px;background:#fff;box-shadow:0 0 14px rgba(255,255,255,.55)}
      .sp-x:after{transform:rotate(90deg)}`);
    this.lab = el('lab sp-lab', 'Letter By Letter');
    const W = 196, H = 272, G = 18, L = (940 - (4 * W + 3 * G)) / 2, T1 = 283, T2 = T1 + H + 150;
    this.T = 'MOVEMINT'.split('').map((ch, i) => {
      const t = el('sp-t', `<div class="sp-f ${i < 4 ? 'g' : 'm'}">${ch}<div class="sp-sh"></div><div class="sp-fl"></div></div>`);
      pos(t, L + (i % 4) * (W + G), i < 4 ? T1 : T2);
      return { t, f: t.querySelector('.sp-f'), sh: t.querySelector('.sp-sh'), fl: t.querySelector('.sp-fl'), cx: L + (i % 4) * (W + G) + W / 2, cy: (i < 4 ? T1 : T2) + H / 2 };
    });
    // MOVE + MINT: the plus sits in the gap between the rows
    this.plus = el('sp-plus', '<div class="sp-x"></div>'); this.px = this.plus.firstChild; this.PY = T1 + H + 75; pos(this.plus, 470 - 52, this.PY - 52);
    this.pg = el('a', '', { width: '220px', height: '220px', borderRadius: '50%', left: '360px', top: (this.PY - 110) + 'px', background: 'radial-gradient(circle,rgba(255,213,107,.30),rgba(64,228,168,.12) 45%,transparent 68%)' });
    this.pg.setAttribute('data-deco', ''); root.insertBefore(this.pg, this.plus);
    // a few sparks that fly out of each tile as it lands (kept well inside the card)
    this.sp = this.T.map((o, i) => [...Array(6)].map(() => { const d = el('dot', '', { width: '12px', height: '12px', background: i < 4 ? '#ffd56b' : '#40e4a8', boxShadow: `0 0 12px ${i < 4 ? '#ffd56b' : '#40e4a8'}` }); d.setAttribute('data-deco', ''); return d; }));
    // when each tile flips: on Scott's letter; the last one starts early enough to settle before the card hands back to Scott
    this.at = c.l.map(x => Math.min(x - 0.08, c.t1 - 0.6));
    this.plusAt = (c.l[3] + c.l[4]) / 2 - 0.08;                          // in the breath between MOVE and MINT
  },
  draw(t, c) {
    fade(this.lab, t, c.t0 + 0.2, 1e9, 0.4, 16);
    const bo = eo((t - c.t0) / 0.35), lift = bob(t, 3, 3.4, 0);           // the empty board settles in with the dissolve (no letters yet), then floats as one piece
    this.T.forEach((o, i) => {
      o.t.style.opacity = bo.toFixed(3); o.t.style.transform = `translateY(${(lift + 18 * (1 - bo)).toFixed(1)}px) scale(${(0.94 + 0.06 * bo).toFixed(3)})`;
      const q = (t - this.at[i]) / 0.34;                                 // the flip: falls forward onto the tile, a small spring at the end
      if (q <= 0) { o.f.style.opacity = 0; o.f.style.transform = 'perspective(900px) rotateX(-96deg)'; o.f.style.filter = ''; o.fl.style.opacity = 0; }
      else { const a = -96 * (1 - eb(q)); o.f.style.opacity = cl(q * 3).toFixed(3);
        o.f.style.transform = `perspective(900px) rotateX(${a.toFixed(1)}deg)`; o.f.style.filter = `brightness(${(0.55 + 0.45 * Math.cos(a * Math.PI / 180)).toFixed(3)})`;
        o.fl.style.opacity = (0.22 * Math.max(0, 1 - Math.abs(q - 0.5) / 0.3)).toFixed(3); }
      const glow = q > 0 ? (0.75 + 0.25 * Math.sin(t * 3 + i)) * cl(q) : 0, col = i < 4 ? '255,213,107' : '64,228,168';
      o.t.style.boxShadow = `inset 0 2px 0 rgba(255,255,255,.05),0 16px 34px rgba(0,0,0,.45),0 0 ${Math.round(46 * glow)}px rgba(${col},${(0.4 * glow).toFixed(3)})`;
      const sw = ((t - this.at[i] - 0.5) / 2.2 + 1) % 1;                 // a slow shine across each lit letter (enters off the tile, so it never pops)
      o.sh.style.backgroundPosition = `${(150 - 200 * sw).toFixed(1)}% 0`; o.sh.style.opacity = q > 1.2 ? 1 : 0;
      const k = (t - this.at[i] - 0.08) / 0.45;                          // sparks: a soft burst
      this.sp[i].forEach((d, j) => { const ang = j / 6 * Math.PI * 2 + i * 0.7, r = 36 + 66 * eo(k);
        d.style.opacity = k > 0 && k < 1 ? Math.min(k * 4, 1 - k).toFixed(3) : 0; pos(d, o.cx + r * Math.cos(ang) - 6, o.cy + r * Math.sin(ang) * 1.2 - 6 + lift); });
    });
    // the plus: springs in between the rows as Scott moves on to the second word, then floats with the board and breathes
    { const q = (t - this.plusAt) / 0.42, s = q <= 0 ? 0.4 : 0.4 + 0.6 * eb(q), sp = 90 * (1 - eo(q)), br = 1 + 0.03 * Math.sin(t * 3.2) * eio((t - this.plusAt - 0.5) / 0.5);
      this.plus.style.opacity = q <= 0 ? 0 : cl(q * 3).toFixed(3);
      this.plus.style.transform = `translateY(${lift.toFixed(1)}px) scale(${(s * br).toFixed(3)})`; this.px.style.transform = `rotate(${(-sp).toFixed(1)}deg)`;
      this.pg.style.opacity = (q <= 0 ? 0 : cl(q * 2) * (0.8 + 0.2 * Math.sin(t * 3.2))).toFixed(3); this.pg.style.transform = `translateY(${lift.toFixed(1)}px)`; }
  } };
