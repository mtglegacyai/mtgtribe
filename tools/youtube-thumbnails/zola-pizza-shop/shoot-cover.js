// node shoot-cover.js <folder>: renders cover.html at 1080x1920 -> cover-1080x1920.jpg, plus the 3:4 grid view check
const { chromium } = require('playwright'); const path = require('path'); const { execFileSync } = require('child_process');
(async () => {
  const dir = path.resolve(process.argv[2] || '.');
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(dir, 'cover.html'), { waitUntil: 'networkidle' });
  for (const f of ['400 100px Anton', '800 40px Manrope', '40px "Noto Color Emoji"']) await p.evaluate(f => document.fonts.load(f), f);
  await p.evaluate(() => document.fonts.ready);
  const png = path.join(dir, 'c.png'); await p.screenshot({ path: png }); await b.close();
  execFileSync('python3', ['-c', `from PIL import Image;import os,sys
d=sys.argv[1];im=Image.open(os.path.join(d,'c.png')).convert('RGB');im.save(os.path.join(d,'cover-1080x1920.jpg'),quality=92)
im.crop((0,240,1080,1680)).resize((240,320),Image.LANCZOS).save(os.path.join(d,'cover-grid-check.png'))
os.remove(os.path.join(d,'c.png'));print('cover', os.path.getsize(os.path.join(d,'cover-1080x1920.jpg'))//1024,'KB')`, dir], { stdio: 'inherit' });
})();
