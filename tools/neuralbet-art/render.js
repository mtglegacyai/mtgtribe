/* node render.js OUT_DIR [name...] : draws the guide's own 3D pictures (our robot, the digital dollar, the walker) as WebP sheets with a clear background. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const T = Math.PI * 2, D = Math.PI / 180, out = process.argv[2], want = process.argv.slice(3);
const J = {
  bot: { w: 380, h: 380, all: { k: 0, z: 2.9, aa: 3 }, f: [-30, -20, -10, 0, 10, 20, 30].map(a => ({ yaw: -a * D })).concat([{ eye: 1 }, { eye: 2 }]), q: .84 },
  coin: { w: 128, h: 128, all: { k: 1, z: 4.4, aa: 4, pit: .12 }, f: [...Array(16)].map((_, i) => ({ yaw: i / 16 * T })), q: .84 },
  walk: { w: 220, h: 396, all: { k: 2, z: 5.2, aa: 2, yaw: .6, pit: .08 }, f: [...Array(12)].map((_, i) => ({ ph: i / 12 * T })), q: .6 },
};
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const n of want) { const p = await b.newPage(); p.on('console', m => console.log(m.text())); p.on('pageerror', e => console.log('ERR', e.message)); await p.goto('file://' + path.join(__dirname, 'art.html')); const t = Date.now();
    const d = await p.evaluate(o => sheet(o), J[n]); const f = path.join(out, n + (J[n].type ? '.png' : '.webp')); fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64')); console.log(n, fs.statSync(f).size, (Date.now() - t) / 1000 + 's'); await p.close(); }
  await b.close();
})();
