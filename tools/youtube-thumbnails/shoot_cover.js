// Shoot a vertical cover (TikTok, Instagram Reels, Facebook Reels): node tools/youtube-thumbnails/shoot_cover.js <folder>
// Renders <folder>/cover-9x16.html at 1080x1920 and writes <folder>/cover-9x16.jpg, plus cover-grid-check.png: the middle 3:4
// part that TikTok's profile grid shows, at the size of one grid tile on a phone (about 240 px wide). It must still read there.
const { chromium } = require('playwright'); const path = require('path'); const { execFileSync } = require('child_process');
(async () => {
  const dir = path.resolve(process.argv[2] || '.');
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(dir, 'cover-9x16.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const f of ['400 100px Anton', '800 40px Manrope', '40px "Noto Color Emoji"']) await p.evaluate(f => document.fonts.load(f), f);
  const png = path.join(dir, 'cover.png'); await p.screenshot({ path: png }); await b.close();
  execFileSync('python3', ['-c', `from PIL import Image;import os,sys
d=sys.argv[1];im=Image.open(os.path.join(d,'cover.png')).convert('RGB')
im.save(os.path.join(d,'cover-9x16.jpg'),quality=90)
im.crop((0,240,1080,1680)).resize((240,320),Image.LANCZOS).save(os.path.join(d,'cover-grid-check.png'))
os.remove(os.path.join(d,'cover.png'));print('cover-9x16.jpg',os.path.getsize(os.path.join(d,'cover-9x16.jpg'))//1024,'KB')`, dir], { stdio: 'inherit' });
})();
