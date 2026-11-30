# White-label QA: OCR every 1/3 s of the whole frame (badge included) for any MTG trace or the wrong ticker, then speech to text.
import os, re, sys, subprocess
from multiprocessing import Pool
import pytesseract
from PIL import Image, ImageOps
V = sys.argv[1]; FD = V + '.qa'; os.makedirs(FD, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-vf', 'fps=3', '-q:v', '3', os.path.join(FD, 'q%05d.jpg')], check=True)
RX = re.compile(r'\bMTG\b|mtg|\bMNT\b|tribe|musa|giant|architect|crypto!|crypto-regards', re.I)
def scan(f):
    im = Image.open(os.path.join(FD, f)).convert('L'); im = im.resize((im.width * 2, im.height * 2))
    hits = []
    for img in (im, ImageOps.invert(im)):
        txt = pytesseract.image_to_string(img, config='--psm 11')
        for m in RX.finditer(txt): hits.append(txt[max(0, m.start() - 25):m.end() + 25].replace('\n', ' '))
    return f, hits
if __name__ == '__main__':
    fs = sorted(os.listdir(FD))
    with Pool(4) as p: res = p.map(scan, fs, chunksize=8)
    bad = [(int(f[1:6]) / 3, h) for f, h in res if h]
    print(os.path.basename(V), 'OCR frames', len(fs), 'flagged', len(bad))
    for t, h in bad[:40]: print(f'  {t:7.2f}s', h[:2])
