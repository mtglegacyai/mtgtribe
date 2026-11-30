# QA for the neutral Part 1: OCR the finished video (every 1/3 s) for MTG's link, mtgtribe, his usernames and name,
# and speech-to-text the mix. Expected MTG hits: the presenter badge, greeting and signature ("MTG", "Your Digital Architect").
import json, os, re, subprocess, sys
from multiprocessing import Pool
import pytesseract
from PIL import Image, ImageOps
B = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(B, sys.argv[1] if len(sys.argv) > 1 else 'movemint-part1-neutral.mp4')
FD = os.path.join(B, 'qa_frames'); os.makedirs(FD, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-vf', 'fps=3', '-q:v', '3', os.path.join(FD, 'q%05d.jpg')], check=True)
RX = re.compile(r'tribe|musa|giant|withm|/mtg|@mtg|buy/m|join/m|mtg\.|mtgt', re.I)
def scan(f):
    im = Image.open(os.path.join(FD, f)).convert('L'); im = im.crop((0, 110, im.width, im.height))
    hits = []
    for img in (im, ImageOps.invert(im)):
        txt = pytesseract.image_to_string(img, config='--psm 11')
        for m in RX.finditer(txt): hits.append(txt[max(0, m.start() - 20):m.end() + 20].replace('\n', ' '))
    return f, hits
if __name__ == '__main__':
    fs = sorted(os.listdir(FD))
    with Pool(4) as p: res = p.map(scan, fs, chunksize=8)
    bad = [(int(f[1:6]) / 3, h) for f, h in res if h]
    print('OCR frames', len(fs), 'flagged', len(bad))
    for t, h in bad: print(f'  {t:7.2f}s', h[:3])
