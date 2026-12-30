/* The films of this guide, told by a voice (tools/neuralbet-film), in the pop-up smartphone (MTG, 30 Dec 2026: "make sure all the videos play inside a smartphone frame").
   The frame, Close, Full Screen, Back and the way home are the shared player's (assets/tribe/mtg-player.js): it opens the phone and starts the film. This file adds what is under the picture:
   her words as subtitles (NBV, written by build.py), play and pause, the line you can drag, the sound. Nothing lies on the picture. A film, or one extra answer, closes the phone when it is over.
   Full Screen on a wide screen plays the wide picture. If a film cannot be loaded, its cover stays and her voice and words go on. */
(() => {
  'use strict';
  const d = document, w = window, N = w.NBV, T = w.MTGV, pop = d.getElementById('pl-pop'); if (!N || !T || !pop) return;
  const scr = pop.querySelector('.pl-scr'), I = p => `<svg viewBox="0 0 24 24" aria-hidden="true">${p}</svg>`, net = navigator.connection || {}, slow = net.saveData || /2g|3g/.test(net.effectiveType || '');
  const F = N.f, KEY = 'nb-sound', LAND = w.matchMedia('(min-aspect-ratio:1/1)'), clock = s => { s = Math.max(0, Math.floor(s)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); };
  if (!slow && Math.min(400, w.innerWidth) * (w.devicePixelRatio || 1) <= F.tall.s) Object.keys(T).forEach(k => { if (/^film/.test(k)) T[k].s = T[k].l; });   // a small screen gets the light film (nb.js does the same on a slow line)
  let v = null, L = [], A = 0, B = 0, cue = -2, wi = -1, raf = 0, shape = 'tall', dead = false, done = false, snd = true; try { snd = localStorage.getItem(KEY) !== 'off'; } catch (e) {}

  /* ---- under the picture */
  const box = d.createElement('div'); box.className = 'fp';
  box.innerHTML = `<p class="sub" aria-hidden="true"></p><div class="fc2"><button type="button" class="fb pp">${I('<g class="a"><path d="M8 5v14M16 5v14"/></g><path class="b" d="M8 5.500l11 6.500-11 6.500z" fill="currentColor"/>')}</button><input type="range" min="0" max="1000" value="0" step="1" aria-label="Where you are in the video"><span class="tm"></span><button type="button" class="fb snd"></button></div>`;
  const q = s => box.querySelector(s), sub = q('.sub'), pp = q('.pp'), bar = q('input'), tm = q('.tm'), sb = q('.snd');
  const html = c => c.w.map(x => { const z = x[1].replace(/[.,:!?]/g, ''); return `<span class="${z === 'YES' ? 'sy' : z === 'NO' ? 'sn' : /[$\u00a2]/.test(z) ? 'sm' : ''}">${x[1]}</span>`; }).join(' ');
  const lit = (c, t) => { let n = 0; while (n < c.w.length && t >= c.w[n][0] - .06) n++; if (n !== wi) { wi = n; for (let i = 0; i < sub.children.length; i++) sub.children[i].classList.toggle('on', i < n); } };
  const face = () => { sb.innerHTML = I('<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>' + (snd ? '<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>' : '<path d="M16 9.500l5 5M21 9.500l-5 5"/>')); sb.setAttribute('aria-label', snd ? 'Turn the sound off' : 'Turn the sound on'); sb.setAttribute('aria-pressed', snd); };
  const sound = on => { snd = on; if (v) v.muted = !on; try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch (e) {} face(); };
  const go = () => { const p = v && v.play(); if (p && p.catch) p.catch(() => {}); }, tap = () => { if (!v) return; if (v.paused) go(); else v.pause(); };
  pp.addEventListener('click', tap); sb.addEventListener('click', () => sound(!snd)); bar.addEventListener('input', () => { if (v) { v.currentTime = A + (B - A) * bar.value / 1000; draw(); } });

  const draw = () => {
    const t = v.currentTime; let i = -1; L.forEach((c, n) => { if (t >= c.a - .12) i = n; });
    if (i !== cue) { cue = i; wi = -1; sub.innerHTML = i < 0 ? '' : html(L[i]); } if (i >= 0) lit(L[i], t);
    const p = Math.min(1, Math.max(0, (t - A) / (B - A))); if (d.activeElement !== bar || !v.paused) bar.value = Math.round(p * 1000); bar.style.setProperty('--p', p * 100 + '%'); bar.setAttribute('aria-valuetext', `${clock(t - A)} of ${clock(Math.round(B - A))}`); tm.textContent = `${clock(t - A)} / ${clock(Math.round(B - A))}`;
    if (t >= B - .04 && !done) { done = true; v.pause(); d.dispatchEvent(new CustomEvent('told')); const x = pop.querySelector('[data-pl-x]'); if (x) x.click(); }              // over: the phone closes itself and the page is where it was
  };
  const tick = () => { if (!v) return; if (!v.isConnected) return leave(); draw(); raf = requestAnimationFrame(tick); };
  const leave = () => { cancelAnimationFrame(raf); v = null; box.remove(); pop.classList.remove('flp', 'run', 'wide', 'wait'); };

  /* ---- the wide picture for Full Screen on a wide screen, the tall one everywhere else */
  const fit = () => {
    if (!v || dead) return; const s = pop.classList.contains('max') && LAND.matches ? 'wide' : 'tall'; pop.classList.toggle('wide', s === 'wide'); if (s === shape) return; shape = s;
    const t = v.currentTime, on = !v.paused, f = F[s], small = slow || (s === 'wide' ? w.innerWidth : 400) * (w.devicePixelRatio || 1) <= f.s; v.poster = ''; v.src = N.base + f[small ? 'lite' : 'hd'];
    v.addEventListener('loadedmetadata', () => { v.currentTime = t; if (on) go(); }, { once: true });
  };
  new MutationObserver(fit).observe(pop, { attributes: true, attributeFilter: ['class'] }); LAND.addEventListener('change', () => { side(); fit(); });
  const side = () => { if (v && LAND.matches && w.innerHeight <= 520 && !pop.classList.contains('max')) { const m = pop.querySelector('[data-pl-max]'); if (m) m.click(); } };                                    // a phone on its side: the film fills the screen

  const start = k => {
    const x = k === 'film' ? null : N.x[+k.slice(4)]; v = pop.querySelector('video'); if (!v) return;
    L = x ? x.c : N.cues; A = x ? x.at : 0; B = x ? L[L.length - 1].b + 1 : N.end; cue = -2; wi = -1; shape = 'tall'; dead = done = false;
    const me = v; v.controls = false; v.muted = false; sound(true); v.addEventListener('click', tap);
    v.addEventListener('play', () => { pop.classList.add('run'); pp.setAttribute('aria-label', 'Pause'); }); v.addEventListener('pause', () => { pop.classList.remove('run'); pp.setAttribute('aria-label', 'Play'); });
    v.addEventListener('waiting', () => pop.classList.add('wait')); for (const e of ['playing', 'canplay', 'error']) v.addEventListener(e, () => pop.classList.remove('wait'));
    v.addEventListener('error', () => { if (v !== me || dead || !me.isConnected || !me.getAttribute('src')) return; dead = true; const t = me.currentTime || A; me.poster = T.film.p; me.src = N.voice; me.addEventListener('loadedmetadata', () => { me.currentTime = t; go(); }, { once: true }); });
    pp.setAttribute('aria-label', v.paused ? 'Play' : 'Pause'); pop.classList.toggle('run', !v.paused); pop.classList.add('flp', 'wait'); scr.append(box); face(); fit(); cancelAnimationFrame(raf); tick(); side();
  };
  d.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-play]'); if (b && /^film/.test(b.dataset.play)) start(b.dataset.play); });                                         // after the shared player's own listener: the phone is open by now
  d.addEventListener('keydown', e => { if (v && e.key === ' ' && !e.target.closest('button,input')) { e.preventDefault(); tap(); } });
  w.NBFILM = { start: i => d.querySelector(`[data-play="film${i == null ? '' : i}"]`).click(), tap, get v() { return v; }, get t() { return v ? v.currentTime : -1; }, get end() { return B; }, get shape() { return shape; }, get dead() { return dead; } };
})();
