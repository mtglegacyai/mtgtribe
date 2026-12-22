# Find MTG's own strings (his link, usernames, name) in every recording frame the edit shows: word boxes from OCR.
import json, os, re, sys
from multiprocessing import Pool
import pytesseract
from PIL import Image, ImageOps
B = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(B, 'stage', 'timeline.js')).read(); TL = json.loads(s[s.index('=') + 1:].strip().rstrip(';'))
RX = re.compile(r'mtg|musa|giant|tribe|withm|thegi', re.I)
from used_frames import used_frames
used = used_frames(B)
STEP = int(sys.argv[1]) if len(sys.argv) > 1 else 1
OLD = json.load(open(os.path.join(B, 'ocr_hits.json'))) if os.path.exists(os.path.join(B, 'ocr_hits.json')) else {}
frames = [k for k in used if str(k) not in OLD][::STEP]
def scan(k):
    im = Image.open(os.path.join(B, 'clips', 'R', f'{k:05d}.jpg')).convert('L')
    big = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    hits = []
    for img in (ImageOps.invert(big),):          # the app is light text on dark: inverted reads best
        d = pytesseract.image_to_data(img, config='--psm 11', output_type=pytesseract.Output.DICT)
        for i, w in enumerate(d['text']):
            if w and RX.search(w):
                hits.append(dict(w=w, x=d['left'][i] // 2, y=d['top'][i] // 2, w_=d['width'][i] // 2, h=d['height'][i] // 2, c=float(d['conf'][i])))
    return k, hits
if __name__ == '__main__':
    with Pool(os.cpu_count()) as p: res = p.map(scan, frames, chunksize=4)
    OLD.update({str(k): h for k, h in res}); json.dump(OLD, open(os.path.join(B, 'ocr_hits.json'), 'w'))
    flagged = [k for k, h in res if h]
    print('scanned', len(frames), 'new of', len(used), 'used frames; with hits:', len(flagged))
