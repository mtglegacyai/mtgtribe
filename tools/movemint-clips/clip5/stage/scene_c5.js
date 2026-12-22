// Clip 5 3D cold open: a coin standing on a red rug; on "rug pulled" the rug is yanked away and the coin tumbles into the dark.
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



function rugTex() {
  const f = canvasTex(1024, 640), g = f.g, w = 1024, h = 640;
  g.fillStyle = '#7a0f16'; g.fillRect(0, 0, w, h);
  g.strokeStyle = '#d9a441'; g.lineWidth = 18; g.strokeRect(26, 26, w - 52, h - 52); g.lineWidth = 6; g.strokeRect(58, 58, w - 116, h - 116);
  g.fillStyle = '#5a0910'; g.fillRect(70, 70, w - 140, h - 140);
  for (let i = 0; i < 7; i++) for (let j = 0; j < 4; j++) { const x = 150 + i * 120, y = 150 + j * 115, s = 38;
    g.fillStyle = (i + j) % 2 ? '#b8323a' : '#d9a441'; g.beginPath(); g.moveTo(x, y - s); g.lineTo(x + s, y); g.lineTo(x, y + s); g.lineTo(x - s, y); g.closePath(); g.fill();
    g.fillStyle = '#2a0408'; g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill(); }
  g.strokeStyle = '#e8c27a'; g.lineWidth = 3; for (let x = 30; x < w; x += 22) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 18); g.stroke(); g.beginPath(); g.moveTo(x, h); g.lineTo(x, h - 18); g.stroke(); }
  return f.t;
}
function dollarFace(c, w, h) {
  const gr = c.createRadialGradient(w * .4, h * .35, 30, w / 2, h / 2, w / 2); gr.addColorStop(0, '#fff3c4'); gr.addColorStop(.55, '#ffc552'); gr.addColorStop(1, '#a8701a');
  c.fillStyle = gr; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill(); c.strokeStyle = 'rgba(90,55,0,.5)'; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 28, 0, 7); c.stroke();
  c.fillStyle = 'rgba(90,55,0,.8)'; c.font = '700 260px Pop'; c.textAlign = 'center'; c.fillText('$', w / 2, 345);
}

export function createWorld(canvas) {
  const TL = window.TL, B = TL.B, RG = TL.rug;
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1080, 1920, false); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = THREE.SRGBColorSpace;
  const sc = new THREE.Scene(); sc.environment = studio(r);
  const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(3, 6, 8); sc.add(key);
  const red = new THREE.DirectionalLight(0xff3344, 0.9); red.position.set(-5, 2, 3); sc.add(red);
  const front = new THREE.DirectionalLight(0xfff0d0, 1.2); front.position.set(-1, 1, 10); sc.add(front);
  const cam = new THREE.PerspectiveCamera(32, 1080 / 1920, 0.1, 100); cam.position.set(0, 0.4, 12); cam.lookAt(0, 0.4, 0);

  const world = new THREE.Group(); sc.add(world);
  const fl = canvasTex(512, 512); { const g = fl.g, gr = g.createRadialGradient(256, 256, 10, 256, 256, 256); gr.addColorStop(0, '#2a0b0e'); gr.addColorStop(0.45, '#12080a'); gr.addColorStop(1, '#030606'); g.fillStyle = gr; g.fillRect(0, 0, 512, 512); fl.t.needsUpdate = true; }
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 10), new THREE.MeshBasicMaterial({ map: fl.t, toneMapped: false }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -0.01; world.add(floor);
  const rugGeo = new THREE.PlaneGeometry(4.2, 2.6, 60, 30), base = rugGeo.attributes.position.array.slice();
  const rug = new THREE.Mesh(rugGeo, new THREE.MeshStandardMaterial({ map: rugTex(), roughness: .85, side: THREE.DoubleSide }));
  rug.rotation.x = -Math.PI / 2; world.add(rug);
  const c = coin('mint', 0.66); const face = faceTex(dollarFace); c.children[0].material = [MAT.gold, new THREE.MeshStandardMaterial({ map: face, metalness: .6, roughness: .28 }), new THREE.MeshStandardMaterial({ map: face, metalness: .6, roughness: .28 })];
  world.add(c); const cg = glow('rgba(255,213,107,.8)', 2.8); world.add(cg);
  const pool = glow('rgba(255,120,120,.35)', 5.5); pool.position.set(0, 0.02, 0); world.add(pool);
  const dust = []; for (let i = 0; i < 26; i++) { const s = glow('rgba(255,200,170,.8)', 0.08 + (i % 4) * 0.03); world.add(s); dust.push({ s, x: (i * 0.37) % 3 - 1.5, z: ((i * 0.53) % 2) - 1, v: 0.6 + (i % 5) * 0.25, a: (i * 1.7) % 6.28 }); }
  world.position.set(0, -0.2, 0.6); world.rotation.set(0.36, -0.28, 0);

  function pose(t) {
    const p = t - RG.pull, yank = ei(cl(p / 0.32));                                     // the rug flies off to the left
    const P = rugGeo.attributes.position; for (let i = 0; i < P.count; i++) { const x0 = base[i * 3], y0 = base[i * 3 + 1];
      const wave = p > 0 ? 0.25 * Math.sin(x0 * 3 - p * 18) * Math.exp(-p * 2) * cl(p / 0.1) : 0; P.setX(i, x0 - 9 * yank); P.setZ(i, wave + 0.05 * Math.sin(y0 * 4 + t * 2) * (p < 0 ? 1 : 0)); }
    P.needsUpdate = true; rugGeo.computeVertexNormals();
    const q = p - 0.08;                                                                   // the coin stands, is dragged a little, then tumbles and falls
    if (q < 0) { c.position.set(0, 0.67, 0); c.rotation.set(0, 0.35 + 0.15 * Math.sin(t * 1.4), 0); }
    else { const drag = Math.min(q, 0.12); c.position.set(-1.6 * drag, 0.67 + 1.6 * q - 9.8 * q * q, 0.25 * q); c.rotation.set(-6 * q, 0.35 + 3 * q, 7 * q); }
    c.visible = c.position.y > -5; cg.position.copy(c.position); cg.material.opacity = q < 0 ? 0.55 : Math.max(0, 0.55 - q);
    dust.forEach(d => { const k = p > 0 ? cl(p / 0.5) : 0; d.s.position.set(d.x - 1.2 * k + 0.1 * Math.sin(t + d.a), 0.05 + d.v * k * 0.8 + 0.05 * Math.sin(t * 2 + d.a), d.z); d.s.material.opacity = k * (1 - cl((p - 0.6) / 1.2)) * 0.8; });
    const sh = p > 0 && p < 0.35 ? (1 - p / 0.35) : 0; cam.position.set(0.12 * sh * Math.sin(t * 90), 0.4 + 0.1 * sh * Math.cos(t * 70), 12 - 0.6 * cl(t / 2.5)); cam.lookAt(0, 0.4, 0);
  }
  return {
    render(t) { const on = t < B.rug[1] + 0.25; world.visible = on; if (!on) return; pose(t); r.render(sc, cam); },
    cover(t) { world.visible = true; world.position.y = -0.62; pose(t); r.render(sc, cam); return {}; },
    project(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * 1080, (1 - p.y) / 2 * 1920]; },
  };
}
