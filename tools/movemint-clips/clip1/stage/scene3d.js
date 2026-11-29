// Sample 2: the 3D world of the cutaways. One persistent scene: a premium phone wallet lying in front of the viewer;
// each thing the founder names drops in, spins once in the light, then dives into the wallet and appears in its list.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const ei = x => Math.pow(cl(x), 2.2);
const eb = x => { x = cl(x); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };

function tex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
function studio(renderer) {
  // a studio of soft boxes: a big white top light, a warm gold side, a mint side, so metal has something to reflect
  const s = new THREE.Scene();
  const room = new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), new THREE.MeshBasicMaterial({ color: 0x0b1412, side: THREE.BackSide }));
  s.add(room);
  const box = (w, h, col, k, pos, look) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide }));
    m.position.set(...pos); m.lookAt(...look); s.add(m); };
  box(30, 12, 0xffffff, 4.0, [0, 16, 4], [0, 0, 0]);
  box(10, 16, 0xffd38a, 2.2, [-18, 3, 6], [0, 0, 0]);
  box(10, 16, 0x7ff0c6, 1.6, [18, 2, 4], [0, 0, 0]);
  box(44, 26, 0xfff1d6, 2.4, [0, 4, 22], [0, 0, 0]);
  box(30, 8, 0xffffff, 1.6, [0, -10, 12], [0, 0, 0]);
  box(30, 4, 0x223a33, 1.0, [0, -14, 0], [0, 0, 0]);
  const pm = new THREE.PMREMGenerator(renderer); const env = pm.fromScene(s, 0.02).texture; pm.dispose(); return env;
}
const M = {
  gold: () => new THREE.MeshStandardMaterial({ color: 0xffc552, metalness: 1, roughness: 0.16, envMapIntensity: 1.7 }),
  silver: () => new THREE.MeshStandardMaterial({ color: 0xeef2f5, metalness: 1, roughness: 0.14, envMapIntensity: 1.6 }),
  plat: () => new THREE.MeshStandardMaterial({ color: 0xd8e0ec, metalness: 1, roughness: 0.2, envMapIntensity: 1.6 }),
  copper: () => new THREE.MeshStandardMaterial({ color: 0xe8916a, metalness: 1, roughness: 0.2, envMapIntensity: 1.6 }),
  mint: () => new THREE.MeshStandardMaterial({ color: 0x40e4a8, metalness: 0.85, roughness: 0.2 }),
};
function bar(mat, label) {
  const g = new RoundedBoxGeometry(1.5, 0.55, 0.78, 3, 0.06); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) if (p.getY(i) > 0.05) { p.setX(i, p.getX(i) * 0.8); p.setZ(i, p.getZ(i) * 0.76); }
  g.computeVertexNormals();
  const grp = new THREE.Group(); grp.add(new THREE.Mesh(g, mat));
  const stamp = tex(512, 256, (c, w, h) => { c.fillStyle = 'rgba(0,0,0,0)'; c.clearRect(0, 0, w, h); c.strokeStyle = 'rgba(70,40,0,.55)'; c.lineWidth = 8;
    c.strokeRect(20, 20, w - 40, h - 40); c.fillStyle = 'rgba(60,35,0,.62)'; c.font = '700 64px Pop'; c.textAlign = 'center'; c.fillText(label, w / 2, 118); c.font = '600 44px Pop'; c.fillText('999.9', w / 2, 190); });
  const top = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.5), new THREE.MeshStandardMaterial({ map: stamp, transparent: true, metalness: 0.6, roughness: 0.4 }));
  top.rotation.x = -Math.PI / 2; top.position.y = 0.281; grp.add(top); return grp;
}
function coin(mat, faceDraw, r = 0.62) {
  const face = tex(512, 512, faceDraw); face.center.set(0.5, 0.5); face.rotation = Math.PI / 2;
  const mats = [mat, new THREE.MeshStandardMaterial({ map: face, metalness: 0.7, roughness: 0.25 }), new THREE.MeshStandardMaterial({ map: face, metalness: 0.7, roughness: 0.25 })];
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.13, 72), mats); m.rotation.x = Math.PI / 2; const g = new THREE.Group(); g.add(m); return g;
}
function stockFace(c, w, h) {
  const gr = c.createRadialGradient(w * .4, h * .35, 30, w / 2, h / 2, w / 2); gr.addColorStop(0, '#b8ffe2'); gr.addColorStop(.6, '#40e4a8'); gr.addColorStop(1, '#16936a');
  c.fillStyle = gr; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill();
  c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 14; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 26, 0, 7); c.stroke();
  c.strokeStyle = '#04261c'; c.lineWidth = 30; c.lineJoin = 'round'; c.lineCap = 'round'; c.beginPath();
  c.moveTo(120, 330); c.lineTo(205, 250); c.lineTo(270, 300); c.lineTo(385, 170); c.stroke();
  c.fillStyle = '#04261c'; c.beginPath(); c.moveTo(405, 145); c.lineTo(340, 160); c.lineTo(392, 212); c.fill();
  c.font = '700 54px Pop'; c.textAlign = 'center'; c.fillText('STOCKS', w / 2, 425);
}
function copperFace(c, w, h) {
  const gr = c.createRadialGradient(w * .4, h * .35, 30, w / 2, h / 2, w / 2); gr.addColorStop(0, '#ffd2b0'); gr.addColorStop(.55, '#e0875a'); gr.addColorStop(1, '#8d4626');
  c.fillStyle = gr; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill();
  c.strokeStyle = 'rgba(80,30,10,.5)'; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 28, 0, 7); c.stroke();
  c.fillStyle = 'rgba(80,30,10,.72)'; c.font = '700 170px Pop'; c.textAlign = 'center'; c.fillText('Cu', w / 2, 300); c.font = '700 46px Pop'; c.fillText('COPPER', w / 2, 400);
}
function goldFace(c, w, h) {
  const gr = c.createRadialGradient(w * .4, h * .35, 30, w / 2, h / 2, w / 2); gr.addColorStop(0, '#fff3c4'); gr.addColorStop(.55, '#ffc552'); gr.addColorStop(1, '#a8701a');
  c.fillStyle = gr; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill();
  c.strokeStyle = 'rgba(90,55,0,.5)'; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 28, 0, 7); c.stroke();
  c.fillStyle = 'rgba(90,55,0,.75)'; c.font = '700 120px Pop'; c.textAlign = 'center'; c.fillText('MINT', w / 2, 300);
}
function cash() {
  const t = tex(768, 352, (c, w, h) => { c.fillStyle = '#2f7d4f'; c.fillRect(0, 0, w, h); const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(0,0,0,.2)');
    c.fillStyle = g; c.fillRect(0, 0, w, h); c.strokeStyle = '#d8f2c9'; c.lineWidth = 10; c.strokeRect(22, 22, w - 44, h - 44); c.beginPath(); c.arc(w / 2, h / 2, 110, 0, 7); c.fillStyle = '#d8f2c9'; c.fill();
    c.fillStyle = '#1f5c39'; c.font = '700 170px Pop'; c.textAlign = 'center'; c.fillText('$', w / 2, h / 2 + 60); });
  const grp = new THREE.Group();
  for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.028, 0.69), [new THREE.MeshStandardMaterial({ color: 0xdfe9d6, roughness: .8 }), new THREE.MeshStandardMaterial({ color: 0xdfe9d6, roughness: .8 }),
      new THREE.MeshStandardMaterial({ map: t, roughness: .7 }), new THREE.MeshStandardMaterial({ color: 0xcfe0c4, roughness: .8 }), new THREE.MeshStandardMaterial({ color: 0xdfe9d6, roughness: .8 }), new THREE.MeshStandardMaterial({ color: 0xdfe9d6, roughness: .8 })]);
    b.position.set((i % 2) * 0.03, i * 0.032, (i % 3) * 0.01); b.rotation.y = (i - 2.5) * 0.02; grp.add(b); }
  const band = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.22, 0.71), new THREE.MeshStandardMaterial({ color: 0xffd56b, roughness: .5, metalness: .2 })); band.position.y = 0.08; grp.add(band);
  return grp;
}
function bond() {
  const t = tex(768, 512, (c, w, h) => { c.fillStyle = '#f5ecd2'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2d5a4a'; c.lineWidth = 12; c.strokeRect(24, 24, w - 48, h - 48); c.lineWidth = 3; c.strokeRect(44, 44, w - 88, h - 88);
    c.fillStyle = '#2d5a4a'; c.textAlign = 'center'; c.font = '700 64px Pop'; c.fillText('TREASURY', w / 2, 150); c.fillText('BOND', w / 2, 226);
    c.font = '600 30px Pop'; c.fillText('TOKENIZED', w / 2, 290); c.fillStyle = '#c0392b'; c.beginPath(); c.arc(w - 150, h - 130, 62, 0, 7); c.fill(); c.fillStyle = '#ffd56b'; c.beginPath(); c.arc(w - 150, h - 130, 36, 0, 7); c.fill();
    c.strokeStyle = '#8d7a50'; c.lineWidth = 4; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(90, 360 + i * 34); c.lineTo(470, 360 + i * 34); c.stroke(); } });
  const g = new THREE.PlaneGeometry(1.5, 1.0, 20, 1); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.12 * Math.sin((p.getX(i) / 1.5 + 0.5) * Math.PI)); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t, side: THREE.DoubleSide, roughness: .85 })); const grp = new THREE.Group(); grp.add(m); return grp;
}
function card(tk, name) {
  const t = tex(512, 720, (c, w, h) => { const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#0e2f28'); g.addColorStop(1, '#03110d'); c.fillStyle = g;
    c.beginPath(); c.roundRect(0, 0, w, h, 46); c.fill(); c.strokeStyle = '#ffd56b'; c.lineWidth = 12; c.beginPath(); c.roundRect(8, 8, w - 16, h - 16, 40); c.stroke();
    c.fillStyle = '#40e4a8'; c.beginPath(); c.roundRect(60, 70, 230, 64, 32); c.fill(); c.fillStyle = '#03110d'; c.font = '700 34px Pop'; c.textAlign = 'center'; c.fillText('TOKENIZED', 175, 115);
    c.fillStyle = '#ffffff'; c.font = '700 150px Pop'; c.fillText(tk, w / 2, 380); c.fillStyle = '#cbfb61'; c.font = '700 60px Pop'; c.fillText(name, w / 2, 470);
    c.strokeStyle = '#40e4a8'; c.lineWidth = 12; c.lineJoin = 'round'; c.beginPath(); c.moveTo(80, 640); c.lineTo(170, 590); c.lineTo(240, 615); c.lineTo(330, 545); c.lineTo(430, 560); c.stroke(); });
  const m = new THREE.Mesh(new RoundedBoxGeometry(1.0, 1.4, 0.05, 3, 0.04), [new THREE.MeshStandardMaterial({ color: 0xffd56b, metalness: 1, roughness: .3 }), new THREE.MeshStandardMaterial({ color: 0xffd56b, metalness: 1, roughness: .3 }),
    new THREE.MeshStandardMaterial({ color: 0xffd56b, metalness: 1, roughness: .3 }), new THREE.MeshStandardMaterial({ color: 0xffd56b, metalness: 1, roughness: .3 }),
    new THREE.MeshBasicMaterial({ map: t, toneMapped: false }), new THREE.MeshStandardMaterial({ color: 0x0b1f1a, metalness: .6, roughness: .4 })]);
  const g = new THREE.Group(); g.add(m); return g;
}
function chute(gold) {
  const g = new THREE.Group();
  const cn = tex(512, 256, (c, w, h) => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#ffffff' : (gold ? '#ffc552' : '#40e4a8'); c.fillRect(i * w / 8, 0, w / 8, h); } });
  const canopy = new THREE.Mesh(new THREE.SphereGeometry(0.62, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2.3), new THREE.MeshStandardMaterial({ map: cn, side: THREE.DoubleSide, roughness: .6 }));
  canopy.position.y = 1.0; g.add(canopy);
  const pts = []; for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; pts.push(new THREE.Vector3(Math.cos(a) * 0.55, 0.78, Math.sin(a) * 0.55), new THREE.Vector3(0, 0.2, 0)); }
  g.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xdfe9e4 })));
  const cc = coin(gold ? M.gold() : M.mint(), gold ? goldFace : stockFace, 0.34); cc.position.y = 0; g.add(cc); return g;
}

export function createWorld(canvas) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1080, 1920, false); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = THREE.SRGBColorSpace;
  const sc = new THREE.Scene(); sc.environment = studio(r);
  const key = new THREE.DirectionalLight(0xffffff, 2.6); key.position.set(3, 6, 8); sc.add(key);
  const front = new THREE.DirectionalLight(0xfff0d0, 1.6); front.position.set(-1, 1, 10); sc.add(front);
  const rim = new THREE.DirectionalLight(0x7ff0c6, 1.4); rim.position.set(-6, 2, -4); sc.add(rim);
  const cam = new THREE.PerspectiveCamera(32, 1080 / 1920, 0.1, 100); cam.position.set(0, 0.4, 12); cam.lookAt(0, 0.4, 0);

  // the phone wallet: gold titanium rim, thin black bezel, camera island, a live screen
  const phone = new THREE.Group();
  const rimM = new THREE.MeshStandardMaterial({ color: 0xd9b25e, metalness: 1, roughness: 0.22 });
  phone.add(new THREE.Mesh(new RoundedBoxGeometry(1.62, 3.18, 0.16, 6, 0.2), rimM));
  const bez = new THREE.Mesh(new RoundedBoxGeometry(1.56, 3.12, 0.17, 6, 0.18), new THREE.MeshStandardMaterial({ color: 0x050707, metalness: .3, roughness: .35 })); phone.add(bez);
  const sCan = document.createElement('canvas'); sCan.width = 600; sCan.height = 1240; const sTex = new THREE.CanvasTexture(sCan); sTex.colorSpace = THREE.SRGBColorSpace; sTex.anisotropy = 8;
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(1.46, 3.02), new THREE.MeshBasicMaterial({ map: sTex, toneMapped: false })); screen.position.z = 0.0861; phone.add(screen);
  const isl = new THREE.Mesh(new RoundedBoxGeometry(0.42, 0.11, 0.01, 2, 0.05), new THREE.MeshBasicMaterial({ color: 0x000000 })); isl.position.set(0, 1.39, 0.09); phone.add(isl);
  const ring = new THREE.Mesh(new THREE.RingGeometry(0.2, 0.26, 64), new THREE.MeshBasicMaterial({ color: 0xcbfb61, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  ring.position.set(0, 0.55, 0.09); phone.add(ring);
  phone.position.set(-0.12, -0.36, 0); phone.rotation.set(-1.0, 0, 0); sc.add(phone);
  const screenPos = () => { const v = new THREE.Vector3(0, 0.55, 0.09); return phone.localToWorld(v); };

  const mk = { stock: () => coin(M.mint(), stockFace), cash, metals: () => { const g = new THREE.Group(); const a = bar(M.gold(), 'GOLD'), b = bar(M.silver(), 'SILVER'), c = bar(M.plat(), 'PT');
      [a, b, c].forEach((x, i) => { x.scale.setScalar(0.62); x.position.set((i - 1) * 0.72, (i === 1 ? 0.2 : 0), 0); g.add(x); }); return g; },
    gold: () => bar(M.gold(), 'FINE GOLD'), silver: () => bar(M.silver(), 'FINE SILVER'), platinum: () => bar(M.plat(), 'PLATINUM'), copper: () => coin(M.copper(), copperFace), bond };
  const TL = window.TL;
  const items = TL.items.map(([t, k]) => { const o = mk[k](); o.visible = false; sc.add(o); return { t, o, k }; });
  const cards = TL.cards.map(([t, tk, nm]) => { const o = card(tk, nm); o.visible = false; sc.add(o); return { t, o }; });
  const drops = TL.drops.map((t, i) => { const o = chute(i % 2 === 0); o.visible = false; sc.add(o); return { t, o, x: [-0.8, 0.5, -0.3, 0.7, -0.9, 0.2, 0.6, -0.5][i] }; });

  // the wallet's list: a row appears for each thing that lands (no amounts, nothing invented)
  const ROWS = [...TL.items.map(i => [i[0] + 0.62, i[3], i[2].charAt(0) + i[2].slice(1).toLowerCase()]), ...TL.cards.map(c => [c[0] + 0.62, '📈', c[2] + ' (tokenized)']),
    ...TL.drops.filter((_, i) => i % 2 === 0).map(t => [t + 1.1, '🪂', 'Airdrop received'])];
  let lastKey = '';
  const ICOL = { Stocks: '#40e4a8', Cash: '#4caf6e', Metals: '#c9ced6', Gold: '#ffc552', Silver: '#e9edf1', Platinum: '#d0d8e4', Copper: '#e0875a', Bonds: '#f5ecd2' };
  function drawScreen(t) {
    const shown = ROWS.filter(r => t >= r[0]); const n = shown.length, newest = n ? shown[n - 1][0] : -9, slide = eo((t - newest) / 0.25);
    const k = n + ':' + Math.round(slide * 20); if (k === lastKey) return; lastKey = k;
    const c = sCan.getContext('2d'), w = 600, h = 1240;
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0a2a23'); g.addColorStop(1, '#020b09'); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(64,228,168,.18)'; c.beginPath(); c.arc(w * .8, 120, 260, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.font = '700 30px Pop'; c.textAlign = 'left'; c.fillText('9:41', 40, 62);
    c.font = '700 72px Pop'; c.fillText('My Wallet', 40, 180); c.fillStyle = '#40e4a8'; c.font = '700 34px Pop'; c.fillText('MINT holder  ·  Solana', 42, 232);
    c.fillStyle = 'rgba(203,251,97,.14)'; c.beginPath(); c.roundRect(32, 262, w - 64, 100, 28); c.fill(); c.strokeStyle = 'rgba(203,251,97,.6)'; c.lineWidth = 3; c.stroke();
    c.fillStyle = '#cbfb61'; c.font = '700 36px Pop'; c.fillText('Drops arrive on their own', 60, 326);
    const top = 392, rh = 138, maxR = 6, list = shown.slice(-maxR);
    list.forEach((r, i) => { const isNew = i === list.length - 1 && t - r[0] < 0.25; const y = top + i * rh + (isNew ? (1 - slide) * 50 : 0);
      c.globalAlpha = isNew ? slide : 1; c.fillStyle = isNew ? 'rgba(203,251,97,.16)' : 'rgba(255,255,255,.07)'; c.beginPath(); c.roundRect(28, y, w - 56, rh - 16, 26); c.fill();
      const nm = r[2], col = ICOL[nm] || (nm.startsWith('Airdrop') ? '#ffd56b' : '#40e4a8');
      c.fillStyle = col; c.beginPath(); c.arc(84, y + 61, 34, 0, 7); c.fill(); c.fillStyle = '#03110d'; c.font = '700 34px Pop'; c.textAlign = 'center';
      c.fillText(nm.startsWith('Airdrop') ? '+' : nm.charAt(0), 84, y + 74); c.textAlign = 'left';
      c.fillStyle = '#fff'; c.font = '700 44px Pop'; c.fillText(nm.replace(' (tokenized)', ''), 140, y + 77);
      c.fillStyle = '#40e4a8'; c.beginPath(); c.arc(w - 76, y + 61, 26, 0, 7); c.fill(); c.strokeStyle = '#03110d'; c.lineWidth = 7; c.lineCap = 'round'; c.lineJoin = 'round';
      c.beginPath(); c.moveTo(w - 88, y + 62); c.lineTo(w - 79, y + 71); c.lineTo(w - 63, y + 52); c.stroke(); c.globalAlpha = 1; });
    sTex.needsUpdate = true;
  }
  const HERO = new THREE.Vector3(-0.1, 0.98, 2.9);
  function place(o, t, t0, tNext, opt = {}) {
    // drop in from above, hold with a slow turn, then dive into the wallet's screen
    const d = t - t0, hold = Math.max(0.42, Math.min(0.75, (tNext ?? t0 + 0.8) - t0 - 0.06)), dive = 0.3;
    if (d < 0 || d > hold + dive) { o.visible = false; return 0; }
    o.visible = true; const sp = screenPos(); const s0 = opt.scale || 1;
    if (d < hold) { const q = eb(d / 0.32); o.position.set(HERO.x + (opt.dx || 0), HERO.y + 3.2 * (1 - q), HERO.z); o.scale.setScalar(s0 * (0.7 + 0.3 * q));
      o.rotation.set((opt.rx ?? 0.5) + 0.25 * Math.sin(d * 3), (opt.ry ?? 0) + d * 2.2 - 1.2 * (1 - eo(d / 0.4)), (opt.rz ?? 0) + 0.15 * Math.sin(d * 2)); }
    else { const q = ei((d - hold) / dive); o.position.lerpVectors(HERO, sp, q); o.scale.setScalar(s0 * (1 - 0.88 * q)); o.rotation.y += 0.25; }
    return d > hold + dive - 0.06 ? 1 : 0;
  }
  return {
    render(t) {
      phone.position.y = -0.36 + 0.04 * Math.sin(t * 1.4); phone.rotation.z = 0.03 * Math.sin(t * 0.9); phone.rotation.y = 0.06 * Math.sin(t * 0.7);
      let flash = -9;
      items.forEach((it, i) => { const nx = items[i + 1] ? items[i + 1].t : null; place(it.o, t, it.t, nx, { rx: it.k === 'bond' ? -0.2 : it.k === 'stock' || it.k === 'copper' ? 0.15 : 0.45, scale: it.k === 'metals' ? 1.05 : 1 });
        const land = it.t + Math.max(0.42, Math.min(0.75, (nx ?? it.t + 0.8) - it.t - 0.06)) + 0.3; if (t >= land) flash = Math.max(flash, land); });
      cards.forEach((c, i) => { // a 2 x 2 grid, every ticker readable, then all four dive into the wallet
        const d = t - c.t, allDive = TL.B[1][1] - 0.36; if (d < 0) { c.o.visible = false; return; }
        const gx = [-0.5, 0.27][i % 2], gy = [0.918, -0.057][Math.floor(i / 2)], gz = 1.8, q = eb(d / 0.34);
        const from = new THREE.Vector3(i % 2 ? 2.6 : -2.6, gy + 0.6, gz);
        if (t < allDive) { c.o.visible = true; c.o.position.set(from.x + (gx - from.x) * q, from.y + (gy - from.y) * q, gz);
          c.o.rotation.set(-0.08, (1 - q) * (i % 2 ? -2.6 : 2.6) + 0.1 * Math.sin(t * 1.6 + i), (i % 2 ? -0.06 : 0.06)); c.o.scale.setScalar(0.66); }
        else { const z = ei((t - allDive) / 0.36); const sp = screenPos(); c.o.visible = z < 1; c.o.position.lerpVectors(new THREE.Vector3(gx, gy, gz), sp, z); c.o.scale.setScalar(0.66 * (1 - 0.85 * z)); if (z >= 1) flash = Math.max(flash, allDive + 0.36); }
      });
      drops.forEach(dp => { const d = t - dp.t, dur = 1.15; if (d < 0 || d > dur) { dp.o.visible = false; if (d > dur) flash = Math.max(flash, dp.t + dur); return; }
        dp.o.visible = true; const sp = screenPos(), q = d / dur; const start = new THREE.Vector3(dp.x * 0.9 - 0.1, 1.05, 0.9);
        const p = new THREE.Vector3().lerpVectors(start, sp, eo(q * 0.92) * 0.9 + q * 0.1); p.x += 0.12 * Math.sin(d * 5 + dp.x * 3); dp.o.position.copy(p);
        dp.o.rotation.set(0.12 * Math.sin(d * 4), d * 1.5, 0.15 * Math.sin(d * 3 + dp.x)); dp.o.scale.setScalar(0.7 * Math.min(1, 0.55 + 0.45 * eo(d / 0.2)) * (q > 0.85 ? 1 - (q - 0.85) / 0.15 * 0.8 : 1)); });
      const fd = t - flash; ring.material.opacity = fd >= 0 && fd < 0.45 ? 0.9 * (1 - fd / 0.45) : 0; ring.scale.setScalar(1 + 2.2 * cl(fd / 0.45));
      drawScreen(t); r.render(sc, cam);
    },
    cover() {
      // one still for the thumbnail: everything that lands in the wallet, at once, in the light
      const P = (o, x, y, z, rx, ry, rz, sc) => { o.visible = true; o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.scale.setScalar(sc); };
      items.forEach(it => it.o.visible = false); cards.forEach(c => c.o.visible = false); drops.forEach(d => d.o.visible = false);
      const get = k => items.find(i => i.k === k).o;
      P(cards[0].o, -0.46, 1.1, 0.6, -0.05, 0.22, 0.2, 0.55); P(cards[1].o, 0.42, 1.1, 0.5, -0.05, -0.22, -0.18, 0.55);
      P(get('gold'), -0.05, 0.56, 3.0, 0.5, -0.55, 0.05, 0.86);
      P(get('stock'), 0.86, 0.86, 2.4, 0.08, -0.35, -0.1, 0.64);
      P(get('cash'), -1.0, 0.6, 2.3, 0.55, 0.5, 0.15, 0.62);
      P(get('silver'), -0.95, -0.12, 2.5, 0.45, 0.6, -0.1, 0.52);
      P(get('copper'), 0.92, 0.04, 2.5, 0.1, 0.45, 0.2, 0.55);
      phone.position.set(-0.05, -0.74, 0); phone.rotation.set(-1.0, 0, 0);
      ring.material.opacity = 0;
      lastKey = ''; drawScreen(TL.items[5][0] + 0.7); r.render(sc, cam);
    },
    project(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * 1080, (1 - p.y) / 2 * 1920]; },
    hero: HERO,
  };
}
