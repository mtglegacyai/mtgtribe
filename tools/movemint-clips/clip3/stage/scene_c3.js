// Clip 3 3D cutaways: the wallet only you can open (a face scan and a padlock that snaps shut), moving your tokens from your
// MoveMint wallet to another wallet (SOL, MINT and stocks fly across), and rewards landing in every wallet that holds MINT.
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

  // ---------- 1. the wallet only you can open: a face scan on the phone, a gold padlock snaps shut on "you"
  const LK = TL.lock, lockG = new THREE.Group(); sc.add(lockG);
  const lp = phone(); lockG.add(lp);
  const pad = new THREE.Group(); lockG.add(pad);
  const body = new THREE.Mesh(new RoundedBoxGeometry(0.95, 0.8, 0.36, 4, 0.1), MAT.gold); pad.add(body);
  const kh = new THREE.Group(); kh.position.set(0, -0.02, 0.182); pad.add(kh);
  const khM = new THREE.MeshStandardMaterial({ color: 0x1a1206, metalness: .4, roughness: .5 });
  const khc = new THREE.Mesh(new THREE.CircleGeometry(0.075, 32), khM); khc.position.y = 0.05; kh.add(khc);
  const khs = new THREE.Mesh(new THREE.PlaneGeometry(0.05, 0.14), khM); khs.position.y = -0.03; kh.add(khs);
  const piv = new THREE.Group(); piv.position.set(0.3, 0.25, 0); pad.add(piv);           // the shackle turns on its right leg
  const shk = new THREE.Group(); shk.position.set(-0.3, 0, 0); piv.add(shk);
  const arc = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.075, 24, 64, Math.PI), MAT.silver); arc.position.y = 0.28; shk.add(arc);
  [-0.3, 0.3].forEach(x => { const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, 0.3, 24), MAT.silver); leg.position.set(x, 0.13, 0); shk.add(leg); });
  const padGlow = glow('rgba(255,213,107,.95)', 3.2); lockG.add(padGlow);
  function drawLock(lpPhone, t) {
    const q = cl((t - LK.scan) / (LK.ok - LK.scan)), ok = t >= LK.ok, k = ok ? 'ok' + Math.floor((t - LK.ok) * 20) : 's' + Math.floor(q * 40);
    const u = lpPhone.userData; if (u.key === k) return; u.key = k; const g = u.s.g, w = 600;
    screenBase(g, 'My Wallet', 'Self-custody wallet');
    const cx = 300, cy = 590, S = 190, col = ok ? '#40e4a8' : '#cbfb61';
    g.strokeStyle = col; g.lineWidth = 16; g.lineCap = 'round';
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { g.beginPath(); g.moveTo(cx + sx * S, cy + sy * (S - 60)); g.lineTo(cx + sx * S, cy + sy * S); g.lineTo(cx + sx * (S - 60), cy + sy * S); g.stroke(); });
    g.lineWidth = 12; g.beginPath(); g.moveTo(cx - 48, cy - 40); g.lineTo(cx - 48, cy - 16); g.moveTo(cx + 48, cy - 40); g.lineTo(cx + 48, cy - 16); g.moveTo(cx, cy - 34); g.lineTo(cx, cy + 14); g.lineTo(cx - 14, cy + 14); g.stroke();
    g.beginPath(); g.arc(cx, cy + 30, 52, 0.25 * Math.PI, 0.75 * Math.PI); g.stroke();
    if (!ok) { const y = cy - S + 2 * S * (0.5 - 0.5 * Math.cos(q * Math.PI * 2)); const lg = g.createLinearGradient(0, y - 40, 0, y + 40); lg.addColorStop(0, 'rgba(203,251,97,0)'); lg.addColorStop(.5, 'rgba(203,251,97,.75)'); lg.addColorStop(1, 'rgba(203,251,97,0)');
      g.fillStyle = lg; g.fillRect(cx - S - 10, y - 40, 2 * S + 20, 80); g.fillStyle = '#cfe9df'; g.font = '700 54px Pop'; g.textAlign = 'center'; g.fillText('Scanning...', w / 2, 900); g.textAlign = 'left'; }
    else { const d = t - LK.ok; g.fillStyle = '#40e4a8'; g.beginPath(); g.arc(cx, 880, 58 * eb(d / 0.25), 0, 7); g.fill(); g.strokeStyle = '#03110d'; g.lineWidth = 14; g.beginPath(); g.moveTo(cx - 26, 880); g.lineTo(cx - 6, 902); g.lineTo(cx + 30, 860); g.stroke();
      g.globalAlpha = cl(d / 0.2); g.fillStyle = '#fff'; g.font = '700 66px Pop'; g.textAlign = 'center'; g.fillText('Only you', w / 2, 1028); g.fillStyle = '#9fd9c4'; g.font = '600 40px Pop'; g.fillText('can open it', w / 2, 1086); g.textAlign = 'left'; g.globalAlpha = 1; }
    u.s.t.needsUpdate = true;
  }

  // ---------- 2. move your tokens: MoveMint wallet on the left, another wallet on the right, a coin flies over on each thing he names
  const MV = TL.move, moveG = new THREE.Group(); sc.add(moveG);
  const pL = phone(), pR = phone(); moveG.add(pL); moveG.add(pR);
  const ITEMS = MV.items.map(([t0, k]) => { const c = coin(k, 0.34); moveG.add(c); const gl = glow(k === 'sol' ? 'rgba(160,120,255,.9)' : k === 'mint' ? 'rgba(255,213,107,.9)' : 'rgba(64,228,168,.9)', 1.3); moveG.add(gl); return { t0, k, c, gl }; });
  const trail = []; for (let i = 0; i < 22; i++) { const s = glow('rgba(203,251,97,.85)', 0.16); moveG.add(s); trail.push(s); }
  const ringM = () => new THREE.Mesh(new THREE.RingGeometry(0.3, 0.36, 64), new THREE.MeshBasicMaterial({ color: 0xcbfb61, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  const landRing = ringM(); moveG.add(landRing);
  function drawWallet(p, t, side) {
    const sent = ITEMS.map(it => t >= it.t0), landed = ITEMS.map(it => t >= it.t0 + MV.fly);
    const k = side + sent.join('') + landed.join('') + (side === 'R' ? Math.floor(t * 8) % 2 : ''); const u = p.userData; if (u.key === k) return; u.key = k; const g = u.s.g;
    if (side === 'L') { screenBase(g, 'MoveMint', 'Your wallet'); ITEMS.forEach((it, i) => row(g, 310 + i * 172, it.k, LABEL[it.k], sent[i] ? 0.35 : 1, sent[i] ? 'Sent ✓' : '')); }
    else { screenBase(g, 'Phantom', 'Another wallet'); let n = 0; ITEMS.forEach((it, i) => { if (landed[i]) row(g, 310 + (n++) * 172, it.k, LABEL[it.k], 1, '+ In'); });
      if (!n) { g.fillStyle = 'rgba(255,255,255,.35)'; g.font = '600 44px Pop'; g.textAlign = 'center'; g.fillText('Waiting...', 300, 440); g.textAlign = 'left'; } }
    u.s.t.needsUpdate = true;
  }
  const bez = (a, c, b, q) => new THREE.Vector3().copy(a).multiplyScalar((1 - q) * (1 - q)).add(c.clone().multiplyScalar(2 * q * (1 - q))).add(b.clone().multiplyScalar(q * q));

  // ---------- 3. rewards land in every wallet that holds MINT: MoveMint, Phantom, Trust Wallet
  const DR = TL.drop, dropG = new THREE.Group(); sc.add(dropG);
  const NAMES = ['MoveMint', 'Phantom', 'Trust Wallet'], dp = NAMES.map(() => { const p = phone(); dropG.add(p); return p; });
  const pings = dp.map(() => { const m = ringM(); dropG.add(m); return m; });
  const KINDS = ['stock', 'gold', 'mint', 'silver'];
  const proto = { stock: coin('stock', 0.24), mint: coin('mint', 0.24), gold: bar(MAT.gold, 'GOLD', 0.3), silver: bar(MAT.silver, 'SILVER', 0.3) };
  const R = (() => { let s = 11; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  const FALL = 0.62, rainEnd = B.drops[1] - 0.25, drops = [];
  for (let k = 0, t = DR.rain; t < rainEnd - FALL * 0.6; k++, t += 0.115 + 0.05 * R()) drops.push({ t, p: k % 3, kind: KINDS[Math.floor(k / 3) % 4], x: (R() - 0.5) * 0.35, sp: R() * 6 });
  DR.burst.forEach(tb => { for (let j = 0; j < 6; j++) drops.push({ t: tb + j * 0.05, p: j % 3, kind: KINDS[(j + 1) % 4], x: (R() - 0.5) * 0.4, sp: R() * 6 }); });
  drops.forEach(d => { d.o = proto[d.kind].clone(); d.o.visible = false; dropG.add(d.o); d.gl = glow(d.kind === 'silver' ? 'rgba(230,240,255,.9)' : d.kind === 'stock' ? 'rgba(64,228,168,.9)' : 'rgba(255,213,107,.9)', 0.6); d.gl.visible = false; dropG.add(d.gl); });
  function drawDrop(p, i, t) {
    const got = drops.filter(d => d.p === i && t >= d.t + FALL), cnt = {}; got.forEach(d => { cnt[d.kind] = (cnt[d.kind] || 0) + 1; });
    const last = got.length ? got[got.length - 1].t + FALL : -9, flash = t - last < 0.18;
    const k = JSON.stringify(cnt) + flash + (t >= DR.ping[i]); const u = p.userData; if (u.key === k) return; u.key = k; const g = u.s.g;
    screenBase(g, NAMES[i], 'Holding MINT');
    let n = 0; KINDS.forEach(kd => { if (cnt[kd]) row(g, 310 + (n++) * 172, kd, LABEL[kd], 1, '+' + cnt[kd]); });
    if (!n) { g.fillStyle = t >= DR.ping[i] ? '#cbfb61' : 'rgba(255,255,255,.35)'; g.font = '700 58px Pop'; g.textAlign = 'center'; g.fillText(t >= DR.ping[i] ? 'MINT ✓' : '', 300, 440); g.textAlign = 'left'; }
    g.fillStyle = flash ? '#cbfb61' : 'rgba(64,228,168,.85)'; g.beginPath(); g.roundRect(90, 1060, 420, 100, 50); g.fill(); g.fillStyle = '#03110d'; g.font = '700 44px Pop'; g.textAlign = 'center'; g.fillText('+ Rewards', 300, 1126); g.textAlign = 'left';
    u.s.t.needsUpdate = true;
  }
  const scrW = (p, y = 0) => p.localToWorld(new THREE.Vector3(0, y, 0.1));

  return {
    render(t) {
      const inL = t >= B.lock[0] - 0.05 && t < B.lock[1] + 0.2, inM = t >= B.move[0] - 0.05 && t < B.move[1] + 0.2, inD = t >= B.drops[0] - 0.05 && t < B.drops[1] + 0.3;
      lockG.visible = inL; moveG.visible = inM; dropG.visible = inD;
      if (inL) { const d = t - B.lock[0];
        lp.position.set(-0.3, 0.08 + 0.35 * (1 - eo(d / 0.5)), 0.4); lp.rotation.set(-0.05, 0.18 + 0.05 * Math.sin(t * 0.9), 0.02 * Math.sin(t * 0.7)); lp.scale.setScalar(1.05); lp.updateMatrixWorld(); drawLock(lp, t);
        const sh = t - LK.shut, enter = eo((d - 0.15) / 0.45);
        pad.position.set(0.74 + 1.6 * (1 - enter), -0.86 - 0.2 * (1 - enter), 2.1); pad.rotation.set(0.12, -0.42 + 0.06 * Math.sin(t * 1.2), 0.04);
        pad.scale.setScalar(1.1 * (1 + 0.08 * Math.max(0, 1 - Math.abs(sh) / 0.12)));
        const close = eio((t - (LK.shut - 0.32)) / 0.2), drop = eo((t - (LK.shut - 0.1)) / 0.1);
        piv.rotation.y = 1.15 * (1 - close); piv.position.y = 0.25 + 0.2 * (1 - drop);
        padGlow.position.set(pad.position.x, pad.position.y, pad.position.z - 0.3); padGlow.material.opacity = sh >= 0 ? 0.95 * Math.exp(-sh * 2.2) : 0.12;
      }
      if (inM) { const d = t - B.move[0], ent = eo(d / 0.45);
        pL.position.set(-1.0 - 1.2 * (1 - ent), -0.05, 0.3); pL.rotation.set(-0.04, 0.3, 0); pL.scale.setScalar(0.8);
        pR.position.set(1.0 + 1.2 * (1 - ent), -0.05, 0.3); pR.rotation.set(-0.04, -0.3, 0); pR.scale.setScalar(0.8);
        pL.updateMatrixWorld(); pR.updateMatrixWorld(); drawWallet(pL, t, 'L'); drawWallet(pR, t, 'R');
        const A = scrW(pL, 0.35), Bp = scrW(pR, 0.35), C = new THREE.Vector3(0, 1.85, 1.8);
        const pathOn = cl((t - MV.path) / 0.35);
        trail.forEach((s, i) => { const q = (i + 1) / (trail.length + 1); s.position.copy(bez(A, C, Bp, q)); const wave = 0.5 + 0.5 * Math.sin(t * 9 - q * 14); s.material.opacity = pathOn * (0.25 + 0.6 * wave) * cl(q * trail.length / 2 - (1 - pathOn) * 30); });
        let lastLand = -9;
        ITEMS.forEach(it => { const q = (t - it.t0) / MV.fly; it.c.visible = q >= 0 && q < 1; it.gl.visible = it.c.visible;
          if (q >= 1) lastLand = Math.max(lastLand, it.t0 + MV.fly);
          if (!it.c.visible) return; const e = eio(q); const p = bez(A, C, Bp, e); it.c.position.copy(p); it.c.scale.setScalar(0.7 + 0.6 * Math.sin(Math.PI * q)); it.c.rotation.set(0.15, Math.PI * 2 * (1 - e), 0.1 * Math.sin(t * 3));
          it.gl.position.copy(p); it.gl.material.opacity = 0.85; });
        const ld = t - lastLand; landRing.position.copy(Bp); landRing.quaternion.copy(pR.quaternion); landRing.scale.setScalar(1 + 2.5 * eo(ld / 0.4)); landRing.material.opacity = ld >= 0 && ld < 0.4 ? 0.9 * (1 - ld / 0.4) : 0;
      }
      if (inD) { const d = t - B.drops[0];
        dp.forEach((p, i) => { const e = eo((d - i * 0.08) / 0.5); p.position.set((i - 1) * 1.24, -0.2 - 1.6 * (1 - e), 0.2 + (i === 1 ? 0.3 : 0)); p.rotation.set(-0.06, (1 - i) * 0.2, 0); p.scale.setScalar(0.62);
          p.updateMatrixWorld(); drawDrop(p, i, t);
          const pg = t - DR.ping[i]; pings[i].position.copy(scrW(p, 0.15)); pings[i].quaternion.copy(p.quaternion); pings[i].scale.setScalar(1 + 2.2 * eo(pg / 0.5)); pings[i].material.opacity = pg >= 0 && pg < 0.5 ? 0.9 * (1 - pg / 0.5) : 0; });
        drops.forEach(dd => { const q = (t - dd.t) / FALL; const on = q >= 0 && q < 1; dd.o.visible = on; dd.gl.visible = on; if (!on) return;
          const target = scrW(dp[dd.p], 0.1), top = target.clone().add(new THREE.Vector3(dd.x, 1.45, 0.35));
          const pos = top.clone().lerp(target, ei(q)); dd.o.position.copy(pos); dd.o.rotation.set(0.6 + dd.sp, t * 3 + dd.sp, 0.3 * Math.sin(t * 4 + dd.sp));
          dd.o.scale.setScalar(dd.kind === 'gold' || dd.kind === 'silver' ? 0.3 * (1 - 0.5 * ei(q)) : (1 - 0.5 * ei(q)));
          dd.gl.position.copy(pos); dd.gl.material.opacity = 0.7 * (1 - q) * cl(q / 0.15); dd.o.scale.multiplyScalar(0.4 + 0.6 * eo(q / 0.2)); });
      }
      r.render(sc, cam);
    },
    // the thumbnail: the phone that only opens for you, the padlock shut, a key that cannot open it
    cover() {
      moveG.visible = false; dropG.visible = false; lockG.visible = true;
      lp.position.set(0.45, 0.14, 0.6); lp.rotation.set(-0.05, -0.26, 0.03); lp.scale.setScalar(0.87); lp.updateMatrixWorld(); drawLock(lp, LK.ok + 1.5);
      pad.position.set(-0.6, -0.6, 2.0); pad.rotation.set(0.14, 0.42, -0.05); pad.scale.setScalar(1.0); piv.rotation.y = 0; piv.position.y = 0.25;
      padGlow.position.set(-0.6, -0.6, 1.7); padGlow.material.opacity = 0.55;
      const keyG = new THREE.Group(); lockG.add(keyG);
      const bow = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.085, 24, 64), MAT.gold); keyG.add(bow);
      const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.058, 0.058, 1.05, 24), MAT.gold); shaft.rotation.z = Math.PI / 2; shaft.position.x = 0.8; keyG.add(shaft);
      [[1.14, 0.16], [1.28, 0.11]].forEach(([x, h]) => { const tooth = new THREE.Mesh(new THREE.BoxGeometry(0.09, h, 0.1), MAT.gold); tooth.position.set(x, -h / 2 - 0.03, 0); keyG.add(tooth); });
      keyG.position.set(-1.3, 1.0, 1.2); keyG.rotation.set(0.3, 0.25, -0.55); keyG.scale.setScalar(0.84);
      r.render(sc, cam);
      return { phone: this.project(lp.localToWorld(new THREE.Vector3(0.62, 1.3, 0))), key: this.project(keyG.localToWorld(new THREE.Vector3(0.65, 0, 0))),
               pad: this.project(pad.position) };
    },
    project(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * 1080, (1 - p.y) / 2 * 1920]; },
  };
}
