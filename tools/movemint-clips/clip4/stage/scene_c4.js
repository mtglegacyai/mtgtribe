// Clip 4 3D cutaways: the neighbourhood map (walking, then a sprint, collectibles pop as the walker reaches them) and the
// MoveMint wallet where stocks, gold and silver keep landing while you simply hold MINT.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const ei = x => Math.pow(cl(x), 2.2);
const eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eb = x => { x = cl(x); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
function studio(r) {
  const s = new THREE.Scene(); s.add(new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), new THREE.MeshBasicMaterial({ color: 0x0b1412, side: THREE.BackSide })));
  const box = (w, h, col, k, pos) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); s.add(m); };
  box(30, 12, 0xffffff, 4.0, [0, 16, 4]); box(10, 16, 0xffd38a, 2.2, [-18, 3, 6]); box(10, 16, 0x7ff0c6, 1.6, [18, 2, 4]); box(44, 26, 0xfff1d6, 2.4, [0, 4, 22]); box(30, 8, 0xffffff, 1.6, [0, -10, 12]);
  const pm = new THREE.PMREMGenerator(r); const env = pm.fromScene(s, 0.02).texture; pm.dispose(); return env;
}
function canvasTex(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { c, g: c.getContext('2d'), t }; }
function faceTex(draw) { const f = canvasTex(512, 512); draw(f.g, 512, 512); f.t.center.set(.5, .5); f.t.rotation = Math.PI / 2; return f.t; }
function ringFace(c, w, h, stops, edge) {
  const gr = c.createRadialGradient(w * .4, h * .35, 30, w / 2, h / 2, w / 2); stops.forEach(([o, col]) => gr.addColorStop(o, col));
  c.fillStyle = gr; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill(); c.strokeStyle = edge; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 28, 0, 7); c.stroke();
}
function goldFace(c, w, h) { ringFace(c, w, h, [[0, '#fff3c4'], [.55, '#ffc552'], [1, '#a8701a']], 'rgba(90,55,0,.5)'); c.fillStyle = 'rgba(90,55,0,.78)'; c.font = '700 120px Pop'; c.textAlign = 'center'; c.fillText('MINT', w / 2, 300); }
function solFace(c, w, h) {
  const g = c.createLinearGradient(0, h, w, 0); g.addColorStop(0, '#9945ff'); g.addColorStop(.5, '#5e7bff'); g.addColorStop(1, '#14f195');
  c.fillStyle = g; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill(); c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 28, 0, 7); c.stroke();
  c.fillStyle = '#fff'; c.font = '700 150px Pop'; c.textAlign = 'center'; c.fillText('SOL', w / 2, 310);
}
function stockFace(c, w, h) {
  ringFace(c, w, h, [[0, '#b8ffe2'], [.6, '#40e4a8'], [1, '#16936a']], 'rgba(255,255,255,.75)');
  c.strokeStyle = '#04261c'; c.lineWidth = 30; c.lineJoin = 'round'; c.lineCap = 'round'; c.beginPath(); c.moveTo(120, 330); c.lineTo(205, 250); c.lineTo(270, 300); c.lineTo(385, 170); c.stroke();
  c.fillStyle = '#04261c'; c.beginPath(); c.moveTo(405, 145); c.lineTo(340, 160); c.lineTo(392, 212); c.fill(); c.font = '700 54px Pop'; c.textAlign = 'center'; c.fillText('STOCKS', w / 2, 425);
}
const MAT = {
  gold: new THREE.MeshStandardMaterial({ color: 0xffc552, metalness: 1, roughness: 0.16, envMapIntensity: 1.7 }),
  silver: new THREE.MeshStandardMaterial({ color: 0xeef2f5, metalness: 1, roughness: 0.14, envMapIntensity: 1.6 }),
  mint: new THREE.MeshStandardMaterial({ color: 0x40e4a8, metalness: 0.85, roughness: 0.2 }),
  sol: new THREE.MeshStandardMaterial({ color: 0x7b61ff, metalness: 0.8, roughness: 0.25 }),
};
const FACES = {};
function coin(kind, r = 0.32) {
  if (!FACES[kind]) { const t = faceTex({ mint: goldFace, sol: solFace, stock: stockFace }[kind]); FACES[kind] = new THREE.MeshStandardMaterial({ map: t, metalness: 0.6, roughness: 0.28 }); }
  const side = { mint: MAT.gold, sol: MAT.sol, stock: MAT.mint }[kind];
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, r * 0.22, 64), [side, FACES[kind], FACES[kind]]); m.rotation.x = Math.PI / 2; const g = new THREE.Group(); g.add(m); return g;
}
function bar(mat, label, s = 1) {
  const geo = new RoundedBoxGeometry(1.5, 0.55, 0.78, 3, 0.06); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) if (p.getY(i) > 0.05) { p.setX(i, p.getX(i) * 0.8); p.setZ(i, p.getZ(i) * 0.76); }
  geo.computeVertexNormals(); const g = new THREE.Group(); g.add(new THREE.Mesh(geo, mat));
  const st = canvasTex(512, 256); const c = st.g; c.strokeStyle = 'rgba(70,40,0,.55)'; c.lineWidth = 8; c.strokeRect(20, 20, 472, 216); c.fillStyle = 'rgba(60,35,0,.62)'; c.font = '700 64px Pop'; c.textAlign = 'center'; c.fillText(label, 256, 118); c.font = '600 44px Pop'; c.fillText('999.9', 256, 190);
  const top = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.5), new THREE.MeshStandardMaterial({ map: st.t, transparent: true, metalness: 0.6, roughness: 0.4 })); top.rotation.x = -Math.PI / 2; top.position.y = 0.281; g.add(top);
  g.scale.setScalar(s); return g;
}
function glow(col, size) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); s.scale.setScalar(size); return s;
}
const SW = 1.36, SH = 2.82;
function phone() {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new RoundedBoxGeometry(SW + 0.16, SH + 0.16, 0.16, 6, 0.2), new THREE.MeshStandardMaterial({ color: 0xd9b25e, metalness: 1, roughness: 0.22 })));
  g.add(new THREE.Mesh(new RoundedBoxGeometry(SW + 0.1, SH + 0.1, 0.17, 6, 0.18), new THREE.MeshStandardMaterial({ color: 0x050707, metalness: .3, roughness: .35 })));
  const s = canvasTex(600, 1244); const scr = new THREE.Mesh(new THREE.PlaneGeometry(SW, SH), new THREE.MeshBasicMaterial({ map: s.t, toneMapped: false })); scr.position.z = 0.0861; g.add(scr);
  const isl = new THREE.Mesh(new RoundedBoxGeometry(0.38, 0.1, 0.01, 2, 0.05), new THREE.MeshBasicMaterial({ color: 0 })); isl.position.set(0, SH / 2 - 0.12, 0.092); g.add(isl);
  g.userData.s = s; g.userData.key = ''; return g;
}
// a phone screen: status line, a header, then whatever the scene draws
function screenBase(g, title, sub) {
  const w = 600, h = 1244, bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#0a2a23'); bg.addColorStop(1, '#020a08'); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.fillStyle = '#e9eef0'; g.font = '700 26px Pop'; g.textAlign = 'left'; g.fillText('9:41', 54, 74);
  g.textAlign = 'center'; g.font = '700 62px Pop'; g.fillStyle = '#ffffff'; g.fillText(title, w / 2, 196);
  if (sub) { g.font = '600 34px Pop'; g.fillStyle = '#9fd9c4'; g.fillText(sub, w / 2, 248); }
  g.textAlign = 'left';
}
function dot(g, x, y, r, kind) {
  const cols = { mint: ['#fff3c4', '#ffc552', '#a8701a'], sol: ['#c9a7ff', '#7b61ff', '#14f195'], stock: ['#b8ffe2', '#40e4a8', '#16936a'], gold: ['#fff3c4', '#ffc552', '#a8701a'], silver: ['#ffffff', '#dfe6ea', '#8d99a0'] }[kind];
  const gr = g.createRadialGradient(x - r * .3, y - r * .3, 2, x, y, r); gr.addColorStop(0, cols[0]); gr.addColorStop(.55, cols[1]); gr.addColorStop(1, cols[2]);
  g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
}
const LABEL = { mint: 'MINT', sol: 'SOL', stock: 'Stocks', gold: 'Gold', silver: 'Silver' };
function row(g, y, kind, txt, alpha = 1, right = '') {
  g.globalAlpha = alpha; g.fillStyle = 'rgba(255,255,255,.08)'; g.beginPath(); g.roundRect(30, y, 540, 150, 36); g.fill();
  dot(g, 102, y + 75, 46, kind); g.fillStyle = '#fff'; g.font = '700 58px Pop'; g.fillText(txt, 168, y + 95);
  if (right) { g.textAlign = 'right'; g.fillStyle = '#cbfb61'; g.font = '700 46px Pop'; g.fillText(right, 548, y + 92); g.textAlign = 'left'; }
  g.globalAlpha = 1;
}


export function createWorld(canvas) {
  const TL = window.TL, B = TL.B;
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1080, 1920, false); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = THREE.SRGBColorSpace;
  const sc = new THREE.Scene(); sc.environment = studio(r);
  const key = new THREE.DirectionalLight(0xffffff, 2.6); key.position.set(3, 6, 8); sc.add(key);
  const front = new THREE.DirectionalLight(0xfff0d0, 1.6); front.position.set(-1, 1, 10); sc.add(front);
  const rim = new THREE.DirectionalLight(0x7ff0c6, 1.4); rim.position.set(-6, 2, -4); sc.add(rim);
  const cam = new THREE.PerspectiveCamera(32, 1080 / 1920, 0.1, 100); cam.position.set(0, 0.4, 12); cam.lookAt(0, 0.4, 0);
  const ringM = () => new THREE.Mesh(new THREE.RingGeometry(0.3, 0.36, 64), new THREE.MeshBasicMaterial({ color: 0xcbfb61, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));

  // ---------- 1. the neighbourhood map: a walk lights up, then a sprint (faster, a glowing trail), collectibles pop as they are reached
  const mapG = new THREE.Group(); sc.add(mapG);
  const mpS = canvasTex(1024, 1280); const mapPlane = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 4.5), new THREE.MeshStandardMaterial({ map: mpS.t, roughness: .9, metalness: 0, emissive: 0xffffff, emissiveMap: mpS.t, emissiveIntensity: 0.55 }));
  mapG.add(mapPlane); const edge = new THREE.Mesh(new RoundedBoxGeometry(3.7, 4.6, 0.08, 3, 0.04), new THREE.MeshStandardMaterial({ color: 0xd9b25e, metalness: 1, roughness: .25 })); edge.position.z = -0.05; mapG.add(edge);
  const PATH = [[180, 1200], [180, 980], [420, 980], [420, 760], [700, 760], [700, 520], [460, 520], [460, 280], [820, 280], [820, 120]];
  const segL = []; let totL = 0; for (let i = 1; i < PATH.length; i++) { const l = Math.hypot(PATH[i][0] - PATH[i - 1][0], PATH[i][1] - PATH[i - 1][1]); segL.push(l); totL += l; }
  const along = f => { let d = f * totL; for (let i = 0; i < segL.length; i++) { if (d <= segL[i]) { const q = d / segL[i]; return [PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * q, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * q]; } d -= segL[i]; } return PATH[PATH.length - 1]; };
  const toLocal = ([x, y]) => new THREE.Vector3((x / 1024 - 0.5) * 3.6, (0.5 - y / 1280) * 4.5, 0);
  // walking pace, a sprint (2.6x) while he says "your sprints", then walking again; normalised so the walk ends with the cutaway
  const m0 = B.map[0] + 0.25, m1 = B.map[1] - 0.3, s0 = TL.sprint[0], s1 = TL.sprint[1], SP = 2.6;
  const raw = t => { const a = Math.max(0, Math.min(t, s0) - m0), b = Math.max(0, Math.min(t, s1) - s0), c = Math.max(0, Math.min(t, m1) - s1); return a + SP * b + c; };
  const walkF = t => cl(raw(t) / raw(m1));
  const sprinting = t => t >= s0 && t < s1;
  const orbs = TL.coins.map(tc => { const o = coin('mint', 0.17); const gl = glow('rgba(255,213,107,.9)', 0.75); mapG.add(o); mapG.add(gl); return { o, gl, f: walkF(tc) }; });
  const walker = new THREE.Group(); const wb = new THREE.Mesh(new THREE.SphereGeometry(0.12, 32, 16), new THREE.MeshStandardMaterial({ color: 0x40e4a8, emissive: 0x1e8a64, metalness: .2, roughness: .3 }));
  wb.position.z = 0.12; walker.add(wb); const wr = new THREE.Mesh(new THREE.RingGeometry(0.16, 0.2, 48), new THREE.MeshBasicMaterial({ color: 0xcbfb61, transparent: true, opacity: .8, toneMapped: false })); wr.position.z = 0.01; walker.add(wr);
  walker.add(glow('rgba(64,228,168,.9)', 0.9)); mapG.add(walker);
  const trail = []; for (let i = 0; i < 10; i++) { const s = glow('rgba(203,251,97,.9)', 0.32 - i * 0.022); mapG.add(s); trail.push(s); }
  let mapKey = '';
  function drawMap(f, spr) {
    const k = Math.round(f * 300) + ':' + spr; if (k === mapKey) return; mapKey = k;
    const g = mpS.g, w = 1024, h = 1280; g.fillStyle = '#0b1714'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#123b2c'; g.beginPath(); g.roundRect(560, 860, 380, 330, 40); g.fill(); g.fillStyle = '#1f6d55'; for (let i = 0; i < 14; i++) { g.beginPath(); g.arc(600 + (i * 71) % 320, 900 + (i * 53) % 260, 22, 0, 7); g.fill(); }
    g.fillStyle = '#16303a'; g.beginPath(); g.ellipse(250, 420, 130, 80, 0.3, 0, 7); g.fill();
    g.fillStyle = '#1a2622'; for (let x = 40; x < w; x += 180) for (let y = 40; y < h; y += 170) g.fillRect(x, y, 120, 110);
    g.strokeStyle = '#3a4a46'; g.lineWidth = 26; [[0, 980, w, 980], [0, 760, w, 760], [0, 520, w, 520], [0, 280, w, 280], [180, 0, 180, h], [420, 0, 420, h], [700, 0, 700, h], [820, 0, 820, h], [460, 0, 460, 760]].forEach(([a, b, c, d]) => { g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); });
    g.setLineDash([22, 18]); g.strokeStyle = 'rgba(203,251,97,.35)'; g.lineWidth = 10; g.beginPath(); PATH.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.setLineDash([]);
    g.strokeStyle = spr ? '#ffd56b' : '#cbfb61'; g.lineWidth = 16; g.lineCap = 'round'; g.lineJoin = 'round'; g.shadowColor = g.strokeStyle; g.shadowBlur = 24; g.beginPath(); g.moveTo(...PATH[0]);
    let d = f * totL; for (let i = 0; i < segL.length && d > 0; i++) { const q = Math.min(1, d / segL[i]); g.lineTo(PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * q, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * q); d -= segL[i]; }
    g.stroke(); g.shadowBlur = 0;
    g.fillStyle = 'rgba(3,17,13,.85)'; g.beginPath(); g.roundRect(30, 30, spr ? 300 : 280, 76, 38); g.fill(); g.fillStyle = spr ? '#ffd56b' : '#cbfb61'; g.font = '700 44px Pop'; g.fillText(spr ? '🏃 SPRINT' : '🚶 WALK', 56, 84);
    mpS.t.needsUpdate = true;
  }

  // ---------- 2. the MoveMint wallet: you simply hold MINT, and stocks, gold and silver keep landing in it
  const DR = TL.drop, dropG = new THREE.Group(); sc.add(dropG);
  const wp = phone(); dropG.add(wp);
  const KINDS = ['stock', 'gold', 'silver', 'stock', 'gold', 'silver'];
  const proto = { stock: coin('stock', 0.3), gold: bar(MAT.gold, 'GOLD', 0.36), silver: bar(MAT.silver, 'SILVER', 0.36) };
  const RR = (() => { let s = 23; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  const FALL = 0.7, rainEnd = B.drops[1] - 0.2, drops = [];
  for (let k = 0, t = DR.rain; t < rainEnd - FALL * 0.6; k++, t += 0.24 + 0.08 * RR()) drops.push({ t, kind: KINDS[k % KINDS.length], x: (RR() - 0.5) * 0.9, sp: RR() * 6 });
  DR.burst.forEach(tb => { for (let j = 0; j < 4; j++) drops.push({ t: tb + j * 0.06, kind: KINDS[j % 3], x: (RR() - 0.5) * 1.0, sp: RR() * 6 }); });
  drops.forEach(d => { d.o = proto[d.kind].clone(); d.o.visible = false; dropG.add(d.o); d.gl = glow(d.kind === 'silver' ? 'rgba(230,240,255,.9)' : d.kind === 'stock' ? 'rgba(64,228,168,.9)' : 'rgba(255,213,107,.9)', 0.7); d.gl.visible = false; dropG.add(d.gl); });
  const landRing = ringM(); dropG.add(landRing);
  function drawWallet(t) {
    const got = drops.filter(d => t >= d.t + FALL), cnt = {}; got.forEach(d => { cnt[d.kind] = (cnt[d.kind] || 0) + 1; });
    const last = got.length ? Math.max(...got.map(d => d.t + FALL)) : -9, flash = t - last < 0.18;
    const k = JSON.stringify(cnt) + flash; const u = wp.userData; if (u.key === k) return; u.key = k; const g = u.s.g;
    screenBase(g, 'MoveMint', 'Holding MINT');
    row(g, 300, 'mint', 'MINT', 1, 'Held ✓');
    let n = 1; ['stock', 'gold', 'silver'].forEach(kd => { if (cnt[kd]) row(g, 310 + (n++) * 172, kd, LABEL[kd], 1, '+' + cnt[kd]); });
    g.fillStyle = flash ? '#cbfb61' : 'rgba(64,228,168,.85)'; g.beginPath(); g.roundRect(70, 1040, 460, 110, 55); g.fill(); g.fillStyle = '#03110d'; g.font = '700 50px Pop'; g.textAlign = 'center'; g.fillText('+ Rewards', 300, 1114); g.textAlign = 'left';
    u.s.t.needsUpdate = true;
  }
  const scrW = (p, y = 0) => p.localToWorld(new THREE.Vector3(0, y, 0.1));

  return {
    render(t) {
      const inP = t >= B.map[0] - 0.05 && t < B.map[1] + 0.2, inD = t >= B.drops[0] - 0.05 && t < B.drops[1] + 0.25;
      mapG.visible = inP; dropG.visible = inD;
      if (inP) { const d = t - B.map[0]; mapG.position.set(-0.05, 0.12 + 0.4 * (1 - eo(d / 0.6)), 0.6); mapG.rotation.set(-0.92, 0, 0.12 * (1 - eo(d / 1.2)));
        const f = walkF(t), spr = sprinting(t); drawMap(f, spr); walker.position.copy(toLocal(along(f))); wr.scale.setScalar(1 + 0.25 * Math.sin(t * (spr ? 12 : 6)));
        trail.forEach((s, i) => { const p = toLocal(along(Math.max(0, f - (i + 1) * 0.012))); s.position.set(p.x, p.y, 0.12); s.material.opacity = spr ? 0.75 * (1 - i / trail.length) : 0; });
        orbs.forEach(o => { const p = toLocal(along(o.f)); const k = (f - o.f) / 0.06; const pop = cl(k); o.o.position.set(p.x, p.y, 0.24 + 0.05 * Math.sin(t * 3 + o.f * 9) + 0.6 * eo(pop));
          o.o.rotation.set(0.92, 0.45 * Math.sin(t * 3 + o.f * 7), 0); o.o.scale.setScalar(k < 0 ? 1 : 1 + 1.2 * pop); o.o.visible = pop < 1; o.gl.position.copy(o.o.position); o.gl.material.opacity = k < 0 ? 0.8 : 1 - pop; }); }
      if (inD) { const d = t - B.drops[0], e = eo(d / 0.5);
        wp.position.set(0, -0.05 - 1.4 * (1 - e), 0.4); wp.rotation.set(-0.06, 0.12 * Math.sin(t * 0.7), 0.02 * Math.sin(t * 0.9)); wp.scale.setScalar(0.92); wp.updateMatrixWorld(); drawWallet(t);
        let lastLand = -9;
        drops.forEach(dd => { const q = (t - dd.t) / FALL; const on = q >= 0 && q < 1; dd.o.visible = on; dd.gl.visible = on; if (q >= 1) lastLand = Math.max(lastLand, dd.t + FALL); if (!on) return;
          const target = scrW(wp, 0.1), top = target.clone().add(new THREE.Vector3(dd.x, 1.75, 0.5));
          const pos = top.clone().lerp(target, ei(q)); dd.o.position.copy(pos); dd.o.rotation.set(0.6 + dd.sp, t * 3 + dd.sp, 0.3 * Math.sin(t * 4 + dd.sp));
          dd.o.scale.setScalar((dd.kind === 'stock' ? 1 : 0.36) * (1 - 0.55 * ei(q)) * (0.4 + 0.6 * eo(q / 0.2)));
          dd.gl.position.copy(pos); dd.gl.material.opacity = 0.7 * (1 - q) * cl(q / 0.15); });
        const ld = t - lastLand; landRing.position.copy(scrW(wp, 0.1)); landRing.quaternion.copy(wp.quaternion); landRing.scale.setScalar(1 + 2.4 * eo(ld / 0.4)); landRing.material.opacity = ld >= 0 && ld < 0.4 ? 0.8 * (1 - ld / 0.4) : 0;
      }
      r.render(sc, cam);
    },
    // the thumbnail: a phone whose screen shows the AI tracking a perfect push-up, a MINT coin floating beside it
    cover() {
      mapG.visible = false; dropG.visible = true; drops.forEach(d => { d.o.visible = false; d.gl.visible = false; }); landRing.visible = false;
      wp.position.set(0.14, 0.1, 0.6); wp.rotation.set(-0.04, -0.22, 0.03); wp.scale.setScalar(0.86); wp.updateMatrixWorld();
      const g = wp.userData.s.g; screenBase(g, 'Push-Up Contest', 'AI tracking on');
      const L2 = (a, b, w, c) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(...a); g.lineTo(...b); g.stroke(); };
      const F = [50, 640], K = [170, 608], Hp = [300, 570], S = [470, 502], Hh = [540, 452], E = [445, 590], Hd = [505, 670];
      g.strokeStyle = 'rgba(64,228,168,.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(20, 678); g.lineTo(580, 678); g.stroke();
      const body = '#e7eeeb'; L2(F, K, 36, body); L2(K, Hp, 38, body); L2(Hp, S, 50, body); L2(S, E, 28, body); L2(E, Hd, 26, body); g.fillStyle = body; g.beginPath(); g.arc(Hh[0], Hh[1], 34, 0, 7); g.fill();
      g.shadowColor = '#40e4a8'; g.shadowBlur = 12; [[F, K], [K, Hp], [Hp, S], [S, Hh], [S, E], [E, Hd]].forEach(([a, b]) => L2(a, b, 5, '#40e4a8'));
      [F, K, Hp, S, Hh, E, Hd].forEach(q => { g.fillStyle = '#cbfb61'; g.beginPath(); g.arc(q[0], q[1], 12, 0, 7); g.fill(); }); g.shadowBlur = 0;
      g.strokeStyle = 'rgba(203,251,97,.6)'; g.lineWidth = 3; g.setLineDash([14, 10]); g.strokeRect(22, 400, 556, 290); g.setLineDash([]);
      g.fillStyle = 'rgba(3,17,13,.85)'; g.beginPath(); g.roundRect(22, 340, 250, 50, 12); g.fill(); g.fillStyle = '#ff4d5e'; g.beginPath(); g.arc(46, 365, 8, 0, 7); g.fill();
      g.fillStyle = '#e9eef0'; g.font = '700 26px Pop'; g.fillText('AI TRACKING', 64, 375);
      g.fillStyle = '#cbfb61'; g.beginPath(); g.roundRect(100, 1080, 400, 76, 38); g.fill(); g.fillStyle = '#03110d'; g.font = '700 38px Pop'; g.textAlign = 'center'; g.fillText('PERFECT REPS: 3', 300, 1131); g.textAlign = 'left';
      wp.userData.s.t.needsUpdate = true;
      const c = coin('mint', 0.42); c.position.set(-1.08, 1.12, 1.6); c.rotation.set(0.2, 0.55, -0.15); c.scale.setScalar(0.85); dropG.add(c); const cg = glow('rgba(255,213,107,.8)', 2.0); cg.position.copy(c.position); dropG.add(cg);
      r.render(sc, cam);
      return { badge: this.project(wp.localToWorld(new THREE.Vector3(0.6, 1.3, 0))), stamp: this.project(wp.localToWorld(new THREE.Vector3(-0.18, -0.6, 0.1))) };
    },
    project(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * 1080, (1 - p.y) / 2 * 1920]; },
  };
}
