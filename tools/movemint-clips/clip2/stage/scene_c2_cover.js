// Clip 2 3D cutaways: a trader's monitor (screens all day), an AR phone with a MINT coin floating out of it (go outside, AR, AI,
// catch it with your hand), and a neighbourhood map where a walk lights up and collectibles pop.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = x => 1 - Math.pow(1 - cl(x), 3);
const ei = x => Math.pow(cl(x), 2.2);
const eb = x => { x = cl(x); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
function studio(r) {
  const s = new THREE.Scene(); s.add(new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), new THREE.MeshBasicMaterial({ color: 0x0b1412, side: THREE.BackSide })));
  const box = (w, h, col, k, pos) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); s.add(m); };
  box(30, 12, 0xffffff, 4.0, [0, 16, 4]); box(10, 16, 0xffd38a, 2.2, [-18, 3, 6]); box(10, 16, 0x7ff0c6, 1.6, [18, 2, 4]); box(44, 26, 0xfff1d6, 2.4, [0, 4, 22]); box(30, 8, 0xffffff, 1.6, [0, -10, 12]);
  const pm = new THREE.PMREMGenerator(r); const env = pm.fromScene(s, 0.02).texture; pm.dispose(); return env;
}
function canvasTex(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { c, g: c.getContext('2d'), t }; }
function rng(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
function goldFace(c, w, h) {
  const gr = c.createRadialGradient(w * .4, h * .35, 30, w / 2, h / 2, w / 2); gr.addColorStop(0, '#fff3c4'); gr.addColorStop(.55, '#ffc552'); gr.addColorStop(1, '#a8701a');
  c.fillStyle = gr; c.beginPath(); c.arc(w / 2, h / 2, w / 2, 0, 7); c.fill(); c.strokeStyle = 'rgba(90,55,0,.5)'; c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 28, 0, 7); c.stroke();
  c.fillStyle = 'rgba(90,55,0,.78)'; c.font = '700 120px Pop'; c.textAlign = 'center'; c.fillText('MINT', w / 2, 300);
}
function coin(r = 0.5) {
  const f = canvasTex(512, 512); goldFace(f.g, 512, 512); f.t.center.set(.5, .5); f.t.rotation = Math.PI / 2;
  const side = new THREE.MeshStandardMaterial({ color: 0xffc552, metalness: 1, roughness: 0.18, envMapIntensity: 1.7 });
  const face = new THREE.MeshStandardMaterial({ map: f.t, metalness: 0.7, roughness: 0.25 });
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.11, 72), [side, face, face]); m.rotation.x = Math.PI / 2; const g = new THREE.Group(); g.add(m); return g;
}
function glow(col, size) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); s.scale.setScalar(size); return s;
}
function phoneBody(screenW, screenH) {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new RoundedBoxGeometry(screenW + 0.16, screenH + 0.16, 0.16, 6, 0.2), new THREE.MeshStandardMaterial({ color: 0xd9b25e, metalness: 1, roughness: 0.22 })));
  g.add(new THREE.Mesh(new RoundedBoxGeometry(screenW + 0.1, screenH + 0.1, 0.17, 6, 0.18), new THREE.MeshStandardMaterial({ color: 0x050707, metalness: .3, roughness: .35 })));
  const isl = new THREE.Mesh(new RoundedBoxGeometry(0.38, 0.1, 0.01, 2, 0.05), new THREE.MeshBasicMaterial({ color: 0 })); isl.position.set(0, screenH / 2 - 0.12, 0.092); g.add(isl);
  return g;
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

  // ---------- 1. the trader's monitor: candles all day long
  const mon = new THREE.Group(); sc.add(mon);
  mon.add(new THREE.Mesh(new RoundedBoxGeometry(3.2, 2.05, 0.14, 4, 0.08), new THREE.MeshStandardMaterial({ color: 0x15191a, metalness: .6, roughness: .35 })));
  const mS = canvasTex(1024, 640); const mScreen = new THREE.Mesh(new THREE.PlaneGeometry(3.02, 1.88), new THREE.MeshBasicMaterial({ map: mS.t, toneMapped: false })); mScreen.position.z = 0.075; mon.add(mScreen);
  const neck = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.75, 0.12), new THREE.MeshStandardMaterial({ color: 0x2a3032, metalness: .8, roughness: .3 })); neck.position.set(0, -1.38, -0.1); mon.add(neck);
  const base = new THREE.Mesh(new RoundedBoxGeometry(1.3, 0.08, 0.6, 3, 0.03), new THREE.MeshStandardMaterial({ color: 0x2a3032, metalness: .8, roughness: .3 })); base.position.set(0, -1.76, 0.05); mon.add(base);
  const R1 = rng(7); const candles = []; let p = 100; for (let i = 0; i < 46; i++) { const o = p, c = p + (R1() - 0.52) * 6; candles.push([o, c, Math.max(o, c) + R1() * 3, Math.min(o, c) - R1() * 3]); p = c; }
  const floaters = []; for (let i = 0; i < 7; i++) { const up = i % 2 === 0; const m = new THREE.Mesh(new RoundedBoxGeometry(0.16, 0.5 + R1() * 0.5, 0.16, 2, 0.04), new THREE.MeshStandardMaterial({ color: up ? 0x29d38a : 0xff4d5e, emissive: up ? 0x0a4a30 : 0x4a0a12, metalness: .3, roughness: .4 }));
    sc.add(m); floaters.push({ m, x: [-1.9, 1.85, -1.6, 1.7, -2.0, 1.95, 1.2][i], y: [1.35, 1.25, -0.45, -0.6, 0.45, 0.3, -1.05][i], z: 0.6 + R1() * 0.8, ph: R1() * 6 }); }
  let monKey = '';
  function drawMon(t) {
    const n = Math.min(candles.length, 18 + Math.floor((t - B.mon[0]) * 9)), flick = Math.floor(t * 12) % 2, k = n + ':' + flick; if (k === monKey) return; monKey = k;
    const g = mS.g, w = 1024, h = 640; g.fillStyle = '#071012'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(64,228,168,.08)'; g.lineWidth = 2; for (let x = 0; x < w; x += 64) { g.beginPath(); g.moveTo(x, 60); g.lineTo(x, h); g.stroke(); } for (let y = 60; y < h; y += 58) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    g.fillStyle = '#e9eef0'; g.font = '700 30px Pop'; g.fillText('CRYPTO / USDT   1m', 28, 42); g.fillStyle = flick ? '#ff4d5e' : '#29d38a'; g.font = '700 30px Pop'; g.textAlign = 'right'; g.fillText(flick ? '▼ SELL?' : '▲ BUY?', w - 28, 42); g.textAlign = 'left';
    const vis = candles.slice(0, n), lo = Math.min(...vis.map(c => c[3])), hi = Math.max(...vis.map(c => c[2])), Y = v => 600 - (v - lo) / (hi - lo + 1e-6) * 500;
    vis.forEach((c, i) => { const x = 40 + i * 21, up = c[1] >= c[0], col = up ? '#29d38a' : '#ff4d5e'; g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.moveTo(x + 6, Y(c[2])); g.lineTo(x + 6, Y(c[3])); g.stroke();
      g.fillStyle = col; const y0 = Y(Math.max(c[0], c[1])), y1 = Y(Math.min(c[0], c[1])); g.fillRect(x, y0, 13, Math.max(3, y1 - y0)); });
    mS.t.needsUpdate = true;
  }

  // ---------- 2. the AR phone and the MINT coin floating out of its camera view
  const SW = 1.36, SH = 2.82, ar = phoneBody(SW, SH); sc.add(ar);
  const aS = canvasTex(600, 1244); const arScreen = new THREE.Mesh(new THREE.PlaneGeometry(SW, SH), new THREE.MeshBasicMaterial({ map: aS.t, toneMapped: false })); arScreen.position.z = 0.0861; ar.add(arScreen);
  const arCoin = coin(0.42); sc.add(arCoin); const arGlow = glow('rgba(255,213,107,.85)', 2.2); sc.add(arGlow);
  const sparks = []; for (let i = 0; i < 10; i++) { const s = glow(i % 2 ? 'rgba(203,251,97,.9)' : 'rgba(255,240,200,.9)', 0.22); sc.add(s); sparks.push({ s, a: i / 10 * 6.28, rr: 0.55 + (i % 3) * 0.12 }); }
  let arKey = '';
  function drawAR(t, caught) {
    const k = Math.floor(t * 15) + ':' + (caught ? 1 : 0); if (k === arKey) return; arKey = k;
    const g = aS.g, w = 600, h = 1244;
    const sky = g.createLinearGradient(0, 0, 0, h * .62); sky.addColorStop(0, '#0d3b4b'); sky.addColorStop(.6, '#2e6f74'); sky.addColorStop(1, '#ffb36b'); g.fillStyle = sky; g.fillRect(0, 0, w, h);
    g.fillStyle = '#16302f'; [[0, 520, 120, 260], [110, 470, 90, 320], [190, 540, 130, 240], [310, 450, 110, 340], [410, 510, 80, 280], [480, 480, 140, 300]].forEach(([x, y, bw, bh]) => g.fillRect(x, y, bw, bh));
    g.fillStyle = 'rgba(255,214,140,.55)'; for (let i = 0; i < 26; i++) { const x = (i * 97) % 580 + 10, y = 480 + (i * 53) % 260; if ((i + Math.floor(t * 2)) % 7) g.fillRect(x, y, 14, 18); }
    const road = g.createLinearGradient(0, 780, 0, h); road.addColorStop(0, '#2b3a37'); road.addColorStop(1, '#101716'); g.fillStyle = road; g.beginPath(); g.moveTo(0, h); g.lineTo(240, 780); g.lineTo(360, 780); g.lineTo(w, h); g.fill();
    g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 8; g.setLineDash([40, 40]); g.lineDashOffset = -t * 160; g.beginPath(); g.moveTo(300, 790); g.lineTo(300, h); g.stroke(); g.setLineDash([]);
    g.strokeStyle = 'rgba(203,251,97,.9)'; g.lineWidth = 6; const rr = 120 + 10 * Math.sin(t * 5); g.beginPath(); g.arc(300, 600, rr, 0, 7); g.stroke();
    [[0, -1], [1, 0], [0, 1], [-1, 0]].forEach(([dx, dy]) => { g.beginPath(); g.moveTo(300 + dx * (rr + 10), 600 + dy * (rr + 10)); g.lineTo(300 + dx * (rr + 40), 600 + dy * (rr + 40)); g.stroke(); });
    g.fillStyle = 'rgba(3,17,13,.72)'; g.beginPath(); g.roundRect(30, 70, 150, 58, 29); g.fill(); g.fillStyle = '#cbfb61'; g.font = '700 30px Pop'; g.fillText('● AR', 58, 110);
    g.fillStyle = 'rgba(3,17,13,.72)'; g.beginPath(); g.roundRect(390, 70, 180, 58, 29); g.fill(); g.fillStyle = '#fff'; g.font = '700 28px Pop'; g.fillText('🤖 AI ON', 410, 109);
    if (caught) { g.fillStyle = 'rgba(64,228,168,.92)'; g.beginPath(); g.roundRect(70, 1040, 460, 110, 55); g.fill(); g.fillStyle = '#03110d'; g.font = '700 44px Pop'; g.textAlign = 'center'; g.fillText('+ Mint Points', 300, 1110); g.textAlign = 'left'; }
    else { g.fillStyle = 'rgba(255,213,107,.95)'; g.beginPath(); g.roundRect(150, 1050, 300, 100, 50); g.fill(); g.fillStyle = '#03110d'; g.font = '700 44px Pop'; g.textAlign = 'center'; g.fillText('Catch!', 300, 1116); g.textAlign = 'left'; }
    aS.t.needsUpdate = true;
  }

  // ---------- 3. the neighbourhood map: a walk lights up, collectibles pop as the walker reaches them
  const mapG = new THREE.Group(); sc.add(mapG);
  const mpS = canvasTex(1024, 1280); const mapPlane = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 4.5), new THREE.MeshStandardMaterial({ map: mpS.t, roughness: .9, metalness: 0, emissive: 0xffffff, emissiveMap: mpS.t, emissiveIntensity: 0.55 }));
  mapG.add(mapPlane); const edge = new THREE.Mesh(new RoundedBoxGeometry(3.7, 4.6, 0.08, 3, 0.04), new THREE.MeshStandardMaterial({ color: 0xd9b25e, metalness: 1, roughness: .25 })); edge.position.z = -0.05; mapG.add(edge);
  const PATH = [[180, 1200], [180, 980], [420, 980], [420, 760], [700, 760], [700, 520], [460, 520], [460, 280], [820, 280], [820, 120]];
  const segL = []; let totL = 0; for (let i = 1; i < PATH.length; i++) { const l = Math.hypot(PATH[i][0] - PATH[i - 1][0], PATH[i][1] - PATH[i - 1][1]); segL.push(l); totL += l; }
  const along = f => { let d = f * totL; for (let i = 0; i < segL.length; i++) { if (d <= segL[i]) { const q = d / segL[i]; return [PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * q, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * q]; } d -= segL[i]; } return PATH[PATH.length - 1]; };
  const toLocal = ([x, y]) => new THREE.Vector3((x / 1024 - 0.5) * 3.6, (0.5 - y / 1280) * 4.5, 0);
  const walkF = t => cl((t - B.map[0] - 0.25) / (B.map[1] - B.map[0] - 0.6));
  const orbF = TL.coins.map(tc => walkF(tc));
  const orbs = orbF.map(f => { const o = coin(0.17); const gl = glow('rgba(255,213,107,.9)', 0.75); mapG.add(o); mapG.add(gl); return { o, gl, f }; });
  const walker = new THREE.Group(); const wb = new THREE.Mesh(new THREE.SphereGeometry(0.12, 32, 16), new THREE.MeshStandardMaterial({ color: 0x40e4a8, emissive: 0x1e8a64, metalness: .2, roughness: .3 }));
  wb.position.z = 0.12; walker.add(wb); const wr = new THREE.Mesh(new THREE.RingGeometry(0.16, 0.2, 48), new THREE.MeshBasicMaterial({ color: 0xcbfb61, transparent: true, opacity: .8, toneMapped: false })); wr.position.z = 0.01; walker.add(wr);
  walker.add(glow('rgba(64,228,168,.9)', 0.9)); mapG.add(walker);
  let mapKey = '';
  function drawMap(f) {
    const k = Math.round(f * 300); if (k === mapKey) return; mapKey = k;
    const g = mpS.g, w = 1024, h = 1280; g.fillStyle = '#0b1714'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#123b2c'; g.beginPath(); g.roundRect(560, 860, 380, 330, 40); g.fill(); g.fillStyle = '#1f6d55'; for (let i = 0; i < 14; i++) { g.beginPath(); g.arc(600 + (i * 71) % 320, 900 + (i * 53) % 260, 22, 0, 7); g.fill(); }
    g.fillStyle = '#16303a'; g.beginPath(); g.ellipse(250, 420, 130, 80, 0.3, 0, 7); g.fill();
    g.fillStyle = '#1a2622'; for (let x = 40; x < w; x += 180) for (let y = 40; y < h; y += 170) g.fillRect(x, y, 120, 110);
    g.strokeStyle = '#3a4a46'; g.lineWidth = 26; [[0, 980, w, 980], [0, 760, w, 760], [0, 520, w, 520], [0, 280, w, 280], [180, 0, 180, h], [420, 0, 420, h], [700, 0, 700, h], [820, 0, 820, h], [460, 0, 460, 760]].forEach(([a, b, c, d]) => { g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); });
    g.setLineDash([22, 18]); g.strokeStyle = 'rgba(203,251,97,.35)'; g.lineWidth = 10; g.beginPath(); PATH.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.setLineDash([]);
    g.strokeStyle = '#cbfb61'; g.lineWidth = 16; g.lineCap = 'round'; g.lineJoin = 'round'; g.shadowColor = '#cbfb61'; g.shadowBlur = 24; g.beginPath(); g.moveTo(...PATH[0]);
    let d = f * totL; for (let i = 0; i < segL.length && d > 0; i++) { const q = Math.min(1, d / segL[i]); g.lineTo(PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * q, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * q); d -= segL[i]; }
    g.stroke(); g.shadowBlur = 0; mpS.t.needsUpdate = true;
  }
  const show = (o, on) => { o.visible = on; };
  return {
    render(t) {
      const inM = t >= B.mon[0] - 0.05 && t < B.mon[1] + 0.2, inA = (t >= B.ar[0] - 0.05 && t < B.ar[1] + 0.2) || (t >= B.ar2[0] - 0.05 && t < B.ar2[1] + 0.05), inP = t >= B.map[0] - 0.05 && t < B.map[1] + 0.2;
      show(mon, inM); floaters.forEach(f => show(f.m, inM)); show(ar, inA); show(arCoin, inA); show(arGlow, inA); sparks.forEach(s => show(s.s, inA)); show(mapG, inP);
      if (inM) { const d = t - B.mon[0]; mon.position.set(-0.08, 0.36 + 0.3 * (1 - eo(d / 0.5)), 0.2 + 0.45 * eo(d / 3)); mon.scale.setScalar(0.92); mon.rotation.set(-0.05, 0.22 * Math.sin(d * 0.6) - 0.1, 0); drawMon(t);
        floaters.forEach(f => { f.m.position.set(f.x, f.y + 0.12 * Math.sin(t * 1.5 + f.ph), f.z); f.m.rotation.set(0.2 * Math.sin(t + f.ph), t * 0.6 + f.ph, 0.15); }); }
      if (inA) {
        const second = t >= B.ar2[0] - 0.05, d = t - (second ? B.ar2[0] : B.ar[0]);
        ar.position.set(-0.08, 0.06 + 0.35 * (1 - eo(d / 0.5)), 0.6); ar.rotation.set(-0.06, -0.22 + 0.08 * Math.sin(t * 0.8), 0.04 * Math.sin(t * 0.6)); ar.scale.setScalar(0.8);
        const caught = second && t >= TL.catch + 0.25, grab = second ? eo((t - TL.catch) / 0.35) : 0;
        const home = new THREE.Vector3(0.3, 0.95 + 0.08 * Math.sin(t * 2.2), 2.2), into = ar.localToWorld(new THREE.Vector3(0, -0.2, 0.2));
        arCoin.position.lerpVectors(home, into, ei(grab)); arCoin.scale.setScalar(1 - 0.75 * ei(grab)); arCoin.rotation.set(0.18 * Math.sin(t * 2), t * 2.4, 0.1);
        arGlow.position.copy(arCoin.position); arGlow.material.opacity = 0.9 * (1 - ei(grab)) * (0.8 + 0.2 * Math.sin(t * 6));
        sparks.forEach((s, i) => { const a = s.a + t * 1.8; s.s.position.set(arCoin.position.x + Math.cos(a) * s.rr, arCoin.position.y + Math.sin(a) * s.rr * 0.8, arCoin.position.z + 0.1); s.s.material.opacity = (1 - grab) * (0.6 + 0.4 * Math.sin(t * 7 + i)); });
        drawAR(t, caught);
      }
      if (inP) { const d = t - B.map[0]; mapG.position.set(-0.05, 0.25 + 0.4 * (1 - eo(d / 0.6)), 0.5); mapG.rotation.set(-0.92, 0, 0.12 * (1 - eo(d / 1.2)));
        const f = walkF(t); drawMap(f); walker.position.copy(toLocal(along(f))); wr.scale.setScalar(1 + 0.25 * Math.sin(t * 6));
        orbs.forEach(o => { const p = toLocal(along(o.f)); const k = (f - o.f) / 0.06; const pop = cl(k); o.o.position.set(p.x, p.y, 0.24 + 0.05 * Math.sin(t * 3 + o.f * 9) + 0.6 * eo(pop));
          o.o.rotation.set(0.92, 0.45 * Math.sin(t * 3 + o.f * 7), 0); o.o.scale.setScalar(k < 0 ? 1 : 1 + 1.2 * pop); o.o.visible = pop < 1; o.gl.position.copy(o.o.position); o.gl.material.opacity = k < 0 ? 0.8 : 1 - pop; }); }
      r.render(sc, cam);
    },
    cover() {
      // the thumbnail: screens all day (left, dim) versus the AR game outside (right, bright)
      floaters.forEach(f => f.m.visible = false); mapG.visible = false; sparks.forEach(sp => sp.s.visible = true);
      mon.visible = true; mon.position.set(-0.98, 0.42, 0.0); mon.rotation.set(-0.04, 0.42, 0); mon.scale.setScalar(0.5); B.mon[0] = -2; drawMon(9);
      ar.visible = true; ar.position.set(0.62, 0.1, 0.9); ar.rotation.set(-0.06, -0.3, 0.05); ar.scale.setScalar(0.66); drawAR(1.2, false);
      arCoin.visible = true; arCoin.position.set(0.9, 0.98, 2.3); arCoin.rotation.set(0.1, 0.5, 0.08); arCoin.scale.setScalar(0.95);
      arGlow.visible = true; arGlow.position.copy(arCoin.position); arGlow.material.opacity = 0.9;
      sparks.forEach((sp, i) => { const a2 = sp.a; sp.s.position.set(arCoin.position.x + Math.cos(a2) * sp.rr, arCoin.position.y + Math.sin(a2) * sp.rr * 0.8, arCoin.position.z + 0.1); sp.s.material.opacity = 0.45; sp.s.scale.setScalar(0.16); });
      r.render(sc, cam);
      return { mon: this.project(mon.position), ar: this.project(ar.position) };
    },
    project(v) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * 1080, (1 - p.y) / 2 * 1920]; },
    coinScreen() { return this.project(arCoin.position); },
  };
}
