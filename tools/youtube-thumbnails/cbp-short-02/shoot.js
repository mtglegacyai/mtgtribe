// Every social shape of the ClickBaitPays Short 2 thumbnail:  node tools/youtube-thumbnails/cbp-short-02/shoot.js OUT_DIR
// Writes the files MTG uploads (names say where each goes) plus a 320 px phone check of the YouTube one.
const { chromium } = require('playwright'); const path = require('path'); const { execFileSync } = require('child_process');
const dir = __dirname, out = path.resolve(process.argv[2] || dir);
const SHOTS = [ // layout, viewport, final size, file
  ['yt', 1920, 1080, 1280, 720, 'youtube-thumbnail-1280x720.jpg'],
  ['yt', 1920, 1080, 1920, 1080, 'youtube-thumbnail-1920x1080.jpg'],
  ['yt', 1920, 1005, 1200, 630, 'link-preview-1200x630.jpg'],
  ['v', 1080, 1920, 1080, 1920, 'cover-9x16-tiktok-reels-shorts-facebook-telegram.jpg'],
  ['pin', 1000, 1500, 1000, 1500, 'pinterest-pin-1000x1500.jpg'],
  ['ig', 1080, 1350, 1080, 1350, 'instagram-facebook-feed-4x5-1080x1350.jpg'],
  ['sq', 1080, 1080, 1080, 1080, 'square-1x1-1080x1080.jpg'],
];
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const [L, vw, vh, w, h, name] of SHOTS) {
    const p = await b.newPage({ viewport: { width: vw, height: vh } });
    await p.goto('file://' + path.join(dir, 'thumb.html') + '?L=' + L, { waitUntil: 'networkidle' });
    for (const f of ['400 100px Anton', '900 40px Orb', '900 40px Pop', '40px "Noto Color Emoji"']) await p.evaluate(f => document.fonts.load(f), f);
    await p.evaluate(() => document.fonts.ready);
    const png = path.join(out, '_shot.png'); await p.screenshot({ path: png }); await p.close();
    execFileSync('python3', ['-c', `from PIL import Image;import sys,os
im=Image.open(sys.argv[1]).convert('RGB').resize((int(sys.argv[2]),int(sys.argv[3])),Image.LANCZOS);im.save(sys.argv[4],quality=90,optimize=True)
if 'youtube-thumbnail-1280' in sys.argv[4]: im.resize((320,180),Image.LANCZOS).save(os.path.join(os.path.dirname(sys.argv[4]),'check-320.png'))
print(os.path.basename(sys.argv[4]),os.path.getsize(sys.argv[4])//1024,'KB')`, png, String(w), String(h), path.join(out, name)], { stdio: 'inherit' });
  }
  require('fs').unlinkSync(path.join(out, '_shot.png')); await b.close();
})();
