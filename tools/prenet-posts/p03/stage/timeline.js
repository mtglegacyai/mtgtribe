// PRENET post 3: the 130,000+ poster, animated. Everything is a pure function of t (seek(t) draws one frame), so frames render in any order.
(() => {
const V = new URLSearchParams(location.search).get('v') || '916';
const W = 1080, H = V === '45' ? 1350 : 1920, T = 15, IW = 1024, IH = 1280, S = W / IW, Y0 = V === '45' ? 0 : 285;
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const x = cv.getContext('2d');
const img = new Image(); img.src = 'poster.jpg';
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), eo = u => 1 - Math.pow(1 - cl(u), 3), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// regions of the poster (poster pixels) and when each one punches in
const R = { logo: [240, 22, 790, 125], num: [140, 575, 900, 712], mem: [185, 706, 852, 774], days: [168, 782, 852, 866],
  c232: [140, 872, 882, 960], pre: [60, 966, 962, 1048], eyes: [400, 298, 642, 402], lL: [40, 560, 185, 765], lR: [835, 560, 995, 765] };
const P = { num: 1.2, mem: 1.95, days: 2.6, c232: 3.25, pre: 3.95 };           // punch-ins
const FW = [[0.25, 105, 62], [0.55, 905, 62], [2.2, 905, 62], [2.5, 105, 62], [4.6, 105, 62], [4.85, 905, 62],
  [7.0, 905, 62], [7.3, 105, 62], [9.4, 105, 62], [9.7, 905, 62], [11.8, 905, 62], [12.1, 105, 62]];   // firework bursts
const SH = [[0.75, 'logo'], [1.55, 'num'], [5.3, 'num'], [5.9, 'pre'], [8.2, 'num'], [8.8, 'days'], [10.6, 'pre'], [11.2, 'num'], [13.2, 'c232'], [13.6, 'num']];  // gold shines
const PULSE = [6.5, 9.0, 11.6, 14.0];   // the prelaunch banner breathes

// precomputed: a "bright" mask of the poster (alpha = how bright the pixel is), the twinkling city lights, the firework sparks
let MASK, LIGHTS = [], SPARK = [];
function prep() {
  const o = document.createElement('canvas'); o.width = IW; o.height = IH; const g = o.getContext('2d'); g.drawImage(img, 0, 0);
  const d = g.getImageData(0, 0, IW, IH), p = d.data;
  for (let i = 0; i < p.length; i += 4) { const l = (.3 * p[i] + .59 * p[i + 1] + .11 * p[i + 2]) / 255; p[i + 3] = 255 * sm((l - .55) / .4); }
  g.putImageData(d, 0, 0); MASK = o;
  const cand = [];
  for (let y = 1070; y < IH - 6; y += 3) for (let xx = 6; xx < IW - 6; xx += 3) { const i = (y * IW + xx) * 4; if (p[i + 3] > 235 && p[i] > 200 && p[i + 2] < 190) cand.push([xx, y]); }
  for (let k = 0; k < 70 && cand.length; k++) { const c = cand[Math.floor(rnd() * cand.length)]; LIGHTS.push([c[0], c[1], rnd() * 6.28, 1.2 + rnd() * 2.2, 5 + rnd() * 9]); }
  for (let k = 0; k < FW.length; k++) { const a = []; for (let j = 0; j < 46; j++) { const th = rnd() * 6.28, sp = 70 + rnd() * 120; a.push([Math.cos(th) * sp, Math.sin(th) * sp, rnd() < .25 ? '#ffffff' : rnd() < .5 ? '#ffd955' : '#ffb347', 1.4 + rnd() * 1.8]); } SPARK.push(a); }
}

const tmp = document.createElement('canvas'), tg = tmp.getContext('2d');
function masked(r, paint) {   // draw only the bright pixels of region r, painted by paint(ctx, w, h)
  const w = r[2] - r[0], h = r[3] - r[1]; tmp.width = w; tmp.height = h; tg.clearRect(0, 0, w, h); tg.globalCompositeOperation = 'source-over';
  paint(tg, w, h); tg.globalCompositeOperation = 'destination-in'; tg.drawImage(MASK, r[0], r[1], w, h, 0, 0, w, h); return tmp;
}
function shine(t, t0, r, a = .75) {
  const u = (t - t0) / .75; if (u < 0 || u > 1) return; const m = masked(r, (g, w, h) => {
    const cx = -.3 * w + u * 1.6 * w, gr = g.createLinearGradient(cx - h * .9, 0, cx + h * .9, h);
    gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(.5, 'rgba(255,255,240,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  x.save(); x.globalCompositeOperation = 'lighter'; x.globalAlpha = a * Math.sin(Math.PI * u); x.drawImage(m, r[0], r[1]); x.restore();
}
function punch(t, t0, r, amp = .16) {   // the region's bright pixels jump out and settle, with a flash
  const u = t - t0; if (u < 0 || u > .9) return; const k = amp * Math.exp(-u * 6) * Math.cos(u * 15), cx = (r[0] + r[2]) / 2, cy = (r[1] + r[3]) / 2;
  const m = masked(r, (g, w, h) => g.drawImage(img, r[0], r[1], w, h, 0, 0, w, h));
  x.save(); x.translate(cx, cy); x.scale(1 + k, 1 + k); x.globalAlpha = cl(1 - u / .9); x.drawImage(m, r[0] - cx, r[1] - cy);
  x.globalCompositeOperation = 'lighter'; x.globalAlpha = .55 * Math.exp(-u * 7); x.drawImage(m, r[0] - cx, r[1] - cy); x.restore();
}
function burst(t, t0, cx, cy, n = 28, sp = 260) {   // sparkles flying out of a punch
  const u = t - t0; if (u < 0 || u > 1.2) return; x.save(); x.globalCompositeOperation = 'lighter';
  for (let j = 0; j < n; j++) { const th = j / n * 6.28 + j, v = sp * (.5 + ((j * 37) % 10) / 20), d = v * eo(u / 1.2), a = cl(1 - u / 1.2);
    const px = cx + Math.cos(th) * d * 1.6, py = cy + Math.sin(th) * d * .8, s = 3 + (j % 3) * 2;
    x.globalAlpha = a; x.fillStyle = j % 4 ? '#ffe27a' : '#ffffff'; star(px, py, s * (1 + .5 * Math.sin(u * 20 + j))); }
  x.restore();
}
function star(px, py, s) { x.beginPath(); x.moveTo(px, py - s * 2.2); x.quadraticCurveTo(px, py, px + s * 2.2, py); x.quadraticCurveTo(px, py, px, py + s * 2.2); x.quadraticCurveTo(px, py, px - s * 2.2, py); x.quadraticCurveTo(px, py, px, py - s * 2.2); x.fill(); }
function fireworks(t) {
  x.save(); x.globalCompositeOperation = 'lighter';
  FW.forEach(([t0, fx, fy], k) => { const u = t - t0; if (u < 0 || u > 1.8) return;
    if (u < .18) { x.globalAlpha = 1 - u / .18; const g = x.createRadialGradient(fx, fy, 0, fx, fy, 70); g.addColorStop(0, 'rgba(255,250,220,1)'); g.addColorStop(1, 'rgba(255,200,80,0)'); x.fillStyle = g; x.fillRect(fx - 70, fy - 70, 140, 140); }
    SPARK[k].forEach(([vx, vy, col, r]) => { for (let q = 0; q < 4; q++) { const uu = Math.max(0, u - q * .04), dmp = (1 - Math.exp(-uu * 2.6)) / 2.6;
      const px = fx + vx * dmp, py = fy + vy * dmp + 34 * uu * uu; x.globalAlpha = cl(1 - u / 1.8) * (1 - q * .24) * (.6 + .4 * Math.sin(u * 30 + vx));
      x.fillStyle = col; x.beginPath(); x.arc(px, py, r * (1 - q * .18), 0, 6.3); x.fill(); } }); });
  x.restore();
}
function lights(t) {
  x.save(); x.globalCompositeOperation = 'lighter';
  LIGHTS.forEach(([lx, ly, ph, f, r]) => { const a = Math.pow(cl(.5 + .5 * Math.sin(t * f + ph)), 3) * .9; if (a < .02) return;
    const g = x.createRadialGradient(lx, ly, 0, lx, ly, r); g.addColorStop(0, `rgba(255,240,190,${a})`); g.addColorStop(1, 'rgba(255,200,90,0)'); x.fillStyle = g; x.fillRect(lx - r, ly - r, 2 * r, 2 * r);
    x.globalAlpha = a * .8; x.fillStyle = '#fffbe8'; star(lx, ly, r * .16); x.globalAlpha = 1; });
  x.restore();
}
function eyes(t) {   // the robot's eyes glow, a little brighter now and then
  const a = .22 + .18 * Math.sin(t * 2.4) + .35 * Math.exp(-Math.pow((t % 5.5) - 2.8, 2) * 18);
  const m = masked(R.eyes, (g, w, h) => { g.fillStyle = '#9fd4ff'; g.fillRect(0, 0, w, h); });
  x.save(); x.globalCompositeOperation = 'lighter'; x.globalAlpha = cl(a); x.filter = 'blur(6px)'; x.drawImage(m, R.eyes[0], R.eyes[1]); x.filter = 'none'; x.globalAlpha = cl(a * .6); x.drawImage(m, R.eyes[0], R.eyes[1]); x.restore();
}
function laurels(t) {
  const a = .18 + .14 * Math.sin(t * 3.1);
  ['lL', 'lR'].forEach(k => { const r = R[k], m = masked(r, (g, w, h) => { g.fillStyle = '#ffe9a0'; g.fillRect(0, 0, w, h); });
    x.save(); x.globalCompositeOperation = 'lighter'; x.globalAlpha = a; x.filter = 'blur(5px)'; x.drawImage(m, r[0], r[1]); x.restore(); });
}
function breathe(t) {   // the prelaunch banner swells and glows
  PULSE.forEach(t0 => { const u = t - t0; if (u < 0 || u > 1) return; const k = .045 * Math.sin(Math.PI * u), r = R.pre, cx = (r[0] + r[2]) / 2, cy = (r[1] + r[3]) / 2;
    x.save(); x.translate(cx, cy); x.scale(1 + k, 1 + k); x.drawImage(img, r[0], r[1], r[2] - r[0], r[3] - r[1], r[0] - cx, r[1] - cy, r[2] - r[0], r[3] - r[1]);
    x.globalCompositeOperation = 'lighter'; x.globalAlpha = .4 * Math.sin(Math.PI * u); x.filter = 'blur(10px)'; x.drawImage(MASK, r[0], r[1], r[2] - r[0], r[3] - r[1], r[0] - cx, r[1] - cy, r[2] - r[0], r[3] - r[1]); x.restore(); });
}
function motes(t, w, h, n = 26) {   // gold dust drifting up
  x.save(); x.globalCompositeOperation = 'lighter';
  for (let j = 0; j < n; j++) { const sp = 30 + (j * 53) % 50, px = (j * 397) % w + 18 * Math.sin(t * .8 + j), py = h - ((t * sp + j * 131) % (h + 40)), a = .35 + .3 * Math.sin(t * 3 + j);
    x.globalAlpha = cl(a); x.fillStyle = '#ffd955'; x.beginPath(); x.arc(px, py, 1.6 + (j % 3), 0, 6.3); x.fill(); }
  x.restore();
}

// the 9:16 frame: the poster blurred behind, a hook above, the link pill below
function frame916(t) {
  x.save(); x.filter = 'blur(40px) brightness(.45) saturate(1.3)'; x.drawImage(img, -200, -300, W + 400, H + 600); x.restore();
  const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(5,11,38,.55)'); g.addColorStop(.5, 'rgba(5,11,38,0)'); g.addColorStop(1, 'rgba(5,11,38,.6)'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  motes(t, W, H, 34);
  // hook
  const hu = 1, hs = 1 + .04 * Math.exp(-Math.pow(t - 4.6, 2) * 6) + .04 * Math.exp(-Math.pow(t - 9.6, 2) * 6);
  x.save(); x.globalAlpha = cl(hu * 1.4); x.translate(W / 2, 150); x.scale(hs, hs); x.textAlign = 'center'; x.textBaseline = 'middle';
  x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 24; x.font = "900 76px Montserrat, 'Noto Color Emoji'"; x.fillStyle = '#ffffff'; x.fillText('Still Free To Join.', 0, -44);
  const gg = x.createLinearGradient(0, 10, 0, 80); gg.addColorStop(0, '#ffe27a'); gg.addColorStop(.55, '#f5c02a'); gg.addColorStop(1, '#e09a12'); x.fillStyle = gg; x.fillText('Still Early. \u{1F440}', 0, 46); x.restore();
}
function pill(t) {
  const py = 1778, u = 1, beat = 1 + .035 * Math.max(0, Math.sin(t * 6.3)) * (t > 1 ? 1 : 0) + .1 * Math.exp(-Math.pow(t - 12.6, 2) * 30);
  x.save(); x.globalAlpha = cl(u * 1.3); x.translate(W / 2, py); x.scale(.7 + .3 * u * beat, .7 + .3 * u * beat);
  x.font = "800 56px Manrope, 'Noto Color Emoji'"; const tw = x.measureText('mtgtribe.com/prenet').width, pw = tw + 150, ph = 104;
  x.shadowColor = 'rgba(245,182,15,.65)'; x.shadowBlur = 50; const g = x.createLinearGradient(0, -ph / 2, 0, ph / 2); g.addColorStop(0, '#ffe066'); g.addColorStop(1, '#f5b60f');
  x.fillStyle = g; rr(-pw / 2, -ph / 2, pw, ph, ph / 2); x.fill(); x.shadowBlur = 0;
  x.save(); rr(-pw / 2, -ph / 2, pw, ph, ph / 2); x.clip(); const su = ((t - 1) % 2.6) / .8; if (t > 1 && su < 1) { const sx = -pw / 2 + su * (pw + 200) - 100, sg = x.createLinearGradient(sx - 70, 0, sx + 70, 0);
    sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(.5, 'rgba(255,255,255,.75)'); sg.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = sg; x.fillRect(-pw / 2, -ph / 2, pw, ph); } x.restore();
  x.fillStyle = '#1b1300'; x.beginPath(); x.arc(-pw / 2 + 54, 0, 40, 0, 6.3); x.fill(); x.textBaseline = 'middle'; x.font = "44px 'Noto Color Emoji'"; x.textAlign = 'center';
  x.fillText('\u{1F449}', -pw / 2 + 54 + 4 * Math.sin(t * 8), 3); x.font = "800 56px Manrope"; x.fillStyle = '#1b1300'; x.textAlign = 'left'; x.fillText('mtgtribe.com/prenet', -pw / 2 + 108, 3);
  x.restore();
  // two fingers pointing down at the pill, bobbing (MTG liked them on Three People)
  x.save(); x.globalAlpha = 1; x.font = "74px 'Noto Color Emoji'"; x.textAlign = 'center'; x.textBaseline = 'middle';
  const b = 10 * Math.abs(Math.sin(t * 4.2)); x.fillText('\u{1F447}', 330, 1662 + b); x.fillText('\u{1F447}', 750, 1662 + b); x.restore();
  // tap ripple on the call to action
  const ru = (t - 12.6) / .8; if (ru > 0 && ru < 1) { x.save(); x.strokeStyle = '#ffffff'; x.globalAlpha = 1 - ru; x.lineWidth = 6; x.beginPath(); x.font = "800 56px Manrope"; const pw2 = x.measureText('mtgtribe.com/prenet').width + 150, gr = 60 * eo(ru); rr(W / 2 - pw2 / 2 - gr, py - 52 - gr * .6, pw2 + 2 * gr, 104 + 1.2 * gr, 52 + gr * .6); x.stroke(); x.restore(); }
}
function rr(a, b, w, h, r) { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + w, b, a + w, b + h, r); x.arcTo(a + w, b + h, a, b + h, r); x.arcTo(a, b + h, a, b, r); x.arcTo(a, b, a + w, b, r); x.closePath(); }

function seek(t) {
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.filter = 'none';
  x.fillStyle = '#050b26'; x.fillRect(0, 0, W, H);
  if (V !== '45') frame916(t);
  // the poster, with a slow push-in after a quick zoom from a little bigger
  const zoom = 1 + .035 * sm(t / T);   // frame 0 is the whole poster (it is the preview)
  x.save(); x.beginPath(); x.rect(0, Y0, W, IH * S); x.clip();
  x.translate(W / 2, Y0 + IH * S / 2); x.scale(S * zoom, S * zoom); x.translate(-IW / 2, -IH / 2);
  x.drawImage(img, 0, 0);
  lights(t); eyes(t); laurels(t); fireworks(t); breathe(t);
  Object.entries(P).forEach(([k, t0]) => punch(t, t0, R[k], k === 'num' ? .2 : .14));
  SH.forEach(([t0, k]) => shine(t, t0, R[k]));
  burst(t, P.num, 520, 640, 34, 300); burst(t, P.pre, 512, 1006, 24, 260); burst(t, P.days, 560, 825, 14, 160);
  motes(t, IW, IH, 18);
  x.restore();
  const fl = Math.exp(-Math.max(0, t - P.num) * 9) * (t >= P.num ? .28 : 0); if (fl > .01) { x.fillStyle = `rgba(255,246,210,${fl})`; x.fillRect(0, Y0, W, IH * S); }   // a soft flash as 130,000+ lands (frame 0 stays the full poster: it is the preview)
  if (V !== '45') { // a thin gold rim round the poster
    x.save(); x.strokeStyle = 'rgba(255,217,85,.55)'; x.lineWidth = 3; x.strokeRect(1.5, Y0 + 1.5, W - 3, IH * S - 3); x.restore(); pill(t); }
}
window.T = T; window.FPS = 30; window.seek = seek;
window.CUES = { impact: [P.num], rise: [0.4], cta: [12.6] };
window.ready = new Promise(res => { img.onload = () => document.fonts.ready.then(() => { prep(); seek(0); res(true); }); });
})();
