/* A page's film (page 1 since 27 Dec 2026): a 3D picture told by a voice, made by tools/neuralbet-film. The film is the clock, her words run as subtitles (NBV, written by build.py),
   the wide picture is for wide screens and the tall one for phones. Nothing lies on the picture while it plays: the buttons come back when you move or tap.
   Somebody who asked for less movement, or whose film cannot be loaded, gets one still picture per line and the same voice. */
(() => {
  'use strict';
  const d = document, w = window, el = d.querySelector('.flm'), N = w.NBV; if (!el || !N) return;
  const q = s => el.querySelector(s), I = p => `<svg viewBox="0 0 24 24" aria-hidden="true">${p}</svg>`, RM = w.matchMedia('(prefers-reduced-motion:reduce)').matches, MQ = w.matchMedia('(max-width:699px) and (orientation:portrait)'), KEY = 'nb-sound', net = navigator.connection || {}, slow = net.saveData || /2g|3g/.test(net.effectiveType || '');
  const pic = q('.fs'), film = q('.flv'), loop = q('.lp'), go = q('.xpl'), sub = q('.sub'), end = q('.fin'), ctl = q('.fct'), END = N.end, au = d.createElement('audio'); au.preload = 'none'; au.src = N.voice;
  let snd = true, k = 'cover', part = null, soft = RM, playing = false, want = false, vis = true, raf = 0, cueN = -2, wi = -1, S = null, idle = 0, big = false; try { snd = localStorage.getItem(KEY) !== 'off'; } catch (e) {}
  const clk = () => soft ? au : film, cls = (c, on) => el.classList.toggle(c, on);

  /* ---- the right file for this screen */
  const src = () => { const f = N.f[MQ.matches ? 'tall' : 'wide'], small = slow || pic.clientWidth * Math.min(2, w.devicePixelRatio || 1) <= f.s; return N.base + f[small ? 'lite' : 'hd']; };
  const load = p => { const s = src(); if (film.dataset.s !== s) { const t = film.currentTime || 0; film.dataset.s = s; film.src = s; film.preload = p || 'auto'; if (t > .1) film.addEventListener('loadedmetadata', () => { film.currentTime = t; }, { once: true }); } else if (p !== 'metadata' && film.preload !== 'auto') film.preload = 'auto'; };
  const ready = () => { if (!RM && !slow) load('metadata'); }; if (d.readyState === 'complete') setTimeout(ready, 900); else w.addEventListener('load', () => setTimeout(ready, 900));
  for (const e of ['pointerenter', 'touchstart', 'focusin']) el.addEventListener(e, () => { if (k === 'cover' && !RM) load('auto'); }, { passive: true });

  /* ---- the cover breathes while it is on the screen */
  const cover = () => { if (!loop) return; if (k === 'cover' && vis && !d.hidden && !RM && !slow) { const s = N.base + N.f[MQ.matches ? 'tall' : 'wide'].cover; if (loop.dataset.s !== s) { loop.dataset.s = s; loop.src = s; } const p = loop.play(); if (p) p.then(() => cls('live', true), () => {}); } else loop.pause(); };

  /* ---- the words */
  const html = c => c.w.map(x => { const z = x[1].replace(/[.,:!?]/g, ''); return `<span class="${z === 'YES' ? 'sy' : z === 'NO' ? 'sn' : /[$\u00a2]/.test(z) ? 'sm' : ''}">${x[1]}</span>`; }).join(' ');
  const show = c => { sub.innerHTML = c ? html(c) : ''; wi = -1; }, lit = (c, t) => { let n = 0; while (n < c.w.length && t >= c.w[n][0] - .06) n++; if (n !== wi) { wi = n; for (let i = 0; i < sub.children.length; i++) sub.children[i].classList.toggle('on', i < n); } };
  const rows = N.cues.concat(N.x.y, N.x.n); let W0 = 0;
  /* the band is as high as the longest line needs, so nothing jumps while she speaks */
  const band = () => { const W = el.clientWidth + (big ? .5 : 0); if (W === W0) return; W0 = W; const h = sub.innerHTML; let m = 0; sub.style.minHeight = ''; rows.forEach(c => { sub.innerHTML = html(c); m = Math.max(m, sub.offsetHeight); }); sub.innerHTML = h; el.style.setProperty('--sh', m + 'px'); if (cueN >= 0 || k === 'play') { cueN = -2; wi = -1; } };
  const state = z => { k = z; cls('cov', z === 'cover'); cls('end', z === 'end'); go.hidden = z !== 'cover'; end.hidden = z !== 'end'; if (z !== 'play') show(null); cueN = -2; cover(); if (z !== 'play') awake(); };

  /* ---- the buttons go away while it plays */
  const awake = () => { clearTimeout(idle); cls('idle', false); if (playing) idle = setTimeout(() => cls('idle', !ctl.contains(d.activeElement) || !d.activeElement.matches(':focus-visible')), 2600); };
  el.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') awake(); }); ctl.addEventListener('focusin', awake);

  /* ---- play, pause, the end */
  const still = t => { const L = part ? N.x[part] : N.cues; let i = 0; while (i < L.length - 1 && t >= L[i + 1].a) i++; const q = L[i].w; return Math.min(L[i].b - .1, q[q.length - 1][0] + .3); };
  const run = on => { playing = on; cls('on', on); pb.setAttribute('aria-label', on ? 'Pause' : 'Play'); awake(); cancelAnimationFrame(raf); if (on) raf = requestAnimationFrame(tick); };
  const play = () => { want = true; const c = clk(); c.muted = !snd; c.volume = 1; cls('wait', true); const p = c.play(); if (p) p.catch(e => { if (e.name === 'NotAllowedError') { want = false; cls('wait', false); if (k === 'play' && c.currentTime < 1) state('cover'); run(false); } else if (e.name !== 'AbortError') fail(c); }); };
  const stop = () => { clk().pause(); cls('wait', false); run(false); };
  const keep = () => { if (want && vis && !d.hidden) { if (clk().paused) play(); } else if (!clk().paused) stop(); cover(); };
  const from = t => { try { clk().currentTime = t; } catch (e) {} };
  const begin = () => { part = null; load('auto'); if (clk().readyState) from(0); else if (soft) au.addEventListener('loadedmetadata', () => { au.currentTime = 0; }, { once: true }); if (k !== 'cover') state('play'); play(); };
  const answer = z => { part = z; load('auto'); from(z === 'y' ? 76.93 : 83.75); state('play'); play(); };
  const finish = () => { want = false; clk().pause(); run(false); const first = !part; state('end'); if (first) el.dispatchEvent(new CustomEvent('told', { bubbles: true })); };
  const fail = c => { if (soft) { if (c === au) { want = false; cls('wait', false); } return; } const t = film.currentTime || 0; soft = true; cls('soft', true); film.pause(); const f = () => { au.currentTime = t; if (want) play(); }; if (au.readyState) f(); else { au.addEventListener('loadedmetadata', f, { once: true }); au.load(); } };
  const tick = () => {
    raf = requestAnimationFrame(tick); const t = clk().currentTime, L = part ? N.x[part] : N.cues; let i = -1; L.forEach((c, n) => { if (t >= c.a - .12) i = n; });
    if (i !== cueN) { cueN = i; show(L[i]); } if (i >= 0) lit(L[i], t); if (soft && RM && film.readyState) { const s = still(t); if (s !== S) { S = s; film.currentTime = s; } }
    if (t >= (part ? L[L.length - 1].b + .2 : END)) finish();
  };
  for (const c of [film, au]) {
    c.addEventListener('playing', () => { if (c !== clk()) return; cls('wait', false); if (k === 'cover') { state('play'); if (RM) load('auto'); } if (!playing) run(true); });
    c.addEventListener('waiting', () => { if (c === clk() && want) cls('wait', true); }); c.addEventListener('pause', () => { if (c === clk() && playing) { run(false); } });
    c.addEventListener('ended', () => { if (c === clk() && k === 'play') finish(); });
  }
  if (RM) { cls('soft', true); film.addEventListener('seeked', () => cls('soft', false)); }                            // the cover stays until the first still is there
  film.addEventListener('error', () => { if (film.dataset.s && (want || k !== 'cover')) fail(film); else delete film.dataset.s; });

  /* ---- the buttons */
  const mk = (h, name, f, c) => { const b = d.createElement('button'); b.type = 'button'; b.innerHTML = h; if (name) b.setAttribute('aria-label', name); if (c) b.className = c; b.addEventListener('click', e => { e.stopPropagation(); f(); awake(); }); return b; };
  const sound = on => { snd = on; film.muted = au.muted = !on; try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch (e) {} face(); };
  const mb = mk('', '', () => sound(!snd), 'snd'), pb = mk(I('<g class="a"><path d="M8 5v14M16 5v14"/></g><path class="b" d="M8 5.500l11 6.500-11 6.500z" fill="currentColor"/>'), 'Play', () => tap()), xb = mk('', '', () => full(!big), 'full');
  const face = () => { mb.innerHTML = I('<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/>' + (snd ? '<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/>' : '<path d="M16 9.500l5 5M21 9.500l-5 5"/>')); mb.setAttribute('aria-label', snd ? 'Turn the sound off' : 'Turn the sound on'); mb.setAttribute('aria-pressed', snd); };
  const words = () => { xb.innerHTML = I(big ? '<path d="M6 6l12 12M18 6L6 18"/>' : '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>') + `<span>${big ? 'Close' : 'Full Screen'}</span>`; };
  const full = on => { big = on; cls('max', on); d.documentElement.style.overflow = on ? 'hidden' : ''; d.documentElement.classList.toggle('stg-on', on); words(); W0 = 0; band(); if (on && k === 'cover') { sound(true); begin(); } };
  const tap = () => { if (k === 'cover' || k === 'end') { if (k === 'cover') sound(true); begin(); } else if (playing || want) { want = false; stop(); } else play(); };
  face(); words(); ctl.append(mb, pb, xb); d.addEventListener('keydown', e => { if (e.key === 'Escape' && big) full(false); });
  end.append(mk(I('<path d="M4 12a8 8 0 1 0 2.600-5.900M4 4v4.500h4.500"/>') + 'Play Again', '', begin, 'ag'), mk('If Bitcoin Rises', '', () => answer('y')), mk('If Bitcoin Falls', '', () => answer('n')));
  go.addEventListener('click', e => { e.stopPropagation(); sound(true); begin(); }); pic.addEventListener('click', e => { if (!e.target.closest('button') && k === 'play') { tap(); awake(); } });
  d.addEventListener('click', e => { if (e.target.closest('[data-play],[data-menu]')) { want = false; stop(); } });                     // another film or the menu opens: the voice stops

  /* ---- the screen */
  new ResizeObserver(band).observe(el); new IntersectionObserver(z => { vis = z[z.length - 1].isIntersecting || big; keep(); }, { threshold: .2 }).observe(el); d.addEventListener('visibilitychange', keep);
  MQ.addEventListener('change', () => { if (k === 'cover') { cover(); if (film.dataset.s) load(film.preload); } else if (!soft) { const on = playing; load('auto'); if (on) { want = true; play(); } } });
  /* a phone turned on its side while she speaks: the film fills the screen, and goes back when the phone is turned back */
  const side = w.matchMedia('(orientation:landscape) and (max-height:520px)'); let turned = false; side.addEventListener('change', () => { if (side.matches && !big && (playing || want)) { turned = true; full(true); } else if (!side.matches && turned) { turned = false; full(false); } });
  band(); state('cover'); if (d.fonts) d.fonts.ready.then(() => { W0 = 0; band(); });
  /* somebody who comes from another page of this guide has already tapped: the browser lets her begin at once. Everybody else gets the play button */
  if (snd && !RM && !slow && d.referrer.indexOf(location.origin + '/neuralbet/') === 0) setTimeout(() => { if (k === 'cover' && vis) begin(); }, 500);
  w.NBFILM = { el, film, au, begin, answer, tap, full, get k() { return k; }, get t() { return clk().currentTime; }, get playing() { return playing; }, get soft() { return soft; }, get part() { return part; } };
})();
