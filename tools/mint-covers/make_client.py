#!/usr/bin/env python3
"""Covers for client copies of the MoveMint guide (MTG, 29 Nov 2026), built from make.py's designs:

python3 make_client.py covers                      the neutral 16:9 covers every client page uses: no "MTG | Your Digital Architect" line,
                                                   Part 1's phone screen blurred (screen1n.jpg) -> mint/img/<cover>-n-cover-1280/-640.webp
python3 make_client.py og <slug> "<Name>" <dst>    a client's social preview: their address mtgtribe.com/mint/<slug> and their name
"""
import os, re, sys, subprocess
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '..', '..'))
src = open(os.path.join(D, 'make.py')).read(); src = src[:src.index('for k, v in V.items():')]
ns = {'__file__': os.path.join(D, 'make.py')}; exec(src, ns)
BASE, V, BRAND = ns['BASE'], ns['V'], ns['BRAND']
SHOOT = r"""const { chromium } = require('playwright'); const path = require('path');
(async () => { const [html, out, w, h] = process.argv.slice(2); const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
 const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
 await p.goto('file://' + html, { waitUntil: 'networkidle' });
 for (const f of ['400 100px Anton', '800 40px Manrope', '40px "Noto Color Emoji"']) await p.evaluate(f => document.fonts.load(f), f);
 await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150); await p.screenshot({ path: out }); await b.close(); })();"""
def shoot(name, v):
    html = os.path.join(D, name + '.html'); png = os.path.join(D, name + '.png')
    open(html, 'w').write(BASE % v); js = os.path.join(D, '_shoot1.js'); open(js, 'w').write(SHOOT)
    subprocess.run(['node', js, html, png, str(v['W']), str(v['H'])], check=True, cwd=D)
    os.remove(js); os.remove(html)
    return png
NEUTRAL_D = {'part1': '5:11', 'part2': '5:43'}     # the neutral videos' lengths (their own endings)
SLUG = {'hiw': 'movemint-how-it-works', 'trailer': 'movemint-trailer', 'founder': 'movemint-founder-presentation', 'part1': 'movemint-part1', 'part2': 'movemint-part2'}
if __name__ == '__main__':
    if sys.argv[1] == 'covers':
        for k, slug in SLUG.items():
            v = dict(V[k]); v['body'] = v['body'].replace(BRAND, '')
            if k == 'part1': v['body'] = v['body'].replace('screen1.jpg', 'screen1n.jpg').replace('STEP BY STEP · 5:12', 'STEP BY STEP · ' + NEUTRAL_D['part1'])
            if k == 'part2': v['body'] = v['body'].replace('STEP BY STEP · 5:39', 'STEP BY STEP · ' + NEUTRAL_D['part2'])
            assert 'DIGITAL ARCHITECT' not in v['body']
            png = shoot(k + '-n', v); im = Image.open(png).convert('RGB')
            for w in (1280, 640): im.resize((w, w * 9 // 16), Image.LANCZOS).save(os.path.join(REPO, 'mint', 'img', f'{slug}-n-cover-{w}.webp'), quality=84, method=6)
            os.remove(png); print('mint/img/' + slug + '-n-cover-1280.webp')
    elif sys.argv[1] == 'og':
        slug, name, dst = sys.argv[2], sys.argv[3], sys.argv[4]
        v = dict(V['og'])
        b = v['body'].replace('>mtgtribe.com/mint</div>', f'>mtgtribe.com/mint/{slug}</div>')
        b = re.sub(r'<div class="brand"[^>]*>MTG <span class="e">👑</span> \| <span class="g">YOUR DIGITAL ARCHITECT</span></div>',
                   f'<div class="brand" style="left:58px;top:570px;font-size:19px"><span class="g">{name.upper()}\'S MOVEMINT GUIDE</span></div>', b)
        assert 'DIGITAL ARCHITECT' not in b and f'mint/{slug}' in b
        v['body'] = b; png = shoot('og-' + slug, v)
        Image.open(png).convert('RGB').save(dst, quality=86, optimize=True, progressive=True); os.remove(png)
        print(dst, os.path.getsize(dst) // 1024, 'KB')
