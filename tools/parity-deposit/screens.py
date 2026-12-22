"""MTG's real deposit recording (20 Dec 2026, his phone: Parity's Funds page, then Binance, then the proof of payment), as masked stills for
the tutorial's phone (MTG's rule: hide all personal and sensitive data in every frame; his own amounts may show).

    python3 screens.py RECORDING.mp4 OUT_DIR [SHOTS_DIR]   writes OUT_DIR/<id>.jpg (590 x 1280, the recording's own size) and OUT_DIR/sheet.jpg

SHOTS_DIR: MTG's two screenshots of his dashboard once Parity credited the deposit (20 Dec 2026, 18:35: top.jpg with the trading total,
details.jpg with the account details and the deposit in Recent activity), made the same size as the recording (EXTRA).

STILLS: one frame per moment (id, the recording's second). MASKS: what is hidden on each (source pixels):
  fill   the screen's own background colour over a stray black bar
  black  the phone's status bar on a screenshot (the clock and his notification icons)
  heal   painted out from what is around it (the screen recorder's timer bubble on the right edge, a stray clipboard bar)
  pill   a calm rounded label over a private word: his name ("Your name"), his Member ID, his Binance balances ("Hidden")
  addr   his Parity deposit address, shown only as its first and last characters (0xEb2f ... 55914A): the lesson is to check those,
         and nobody can copy a whole address from the video
  hash   a transaction hash, shown only by its last characters
  qr     his deposit QR code: a tile "Your own QR code" (a viewer must never scan his QR and send to his account)
The raw recording never goes in the repository (it is on MTG's Google Drive). No em or en dashes."""
import json, os, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

STILLS = [('dash', 10), ('funds', 45), ('drop', 88), ('selected', 115), ('info', 135), ('conditions', 175), ('amount0', 185), ('amount', 200),
          ('qr', 210), ('bnover', 260), ('method', 268), ('addr0', 270), ('addr', 280), ('network', 300), ('addrbsc', 305), ('amt1000', 320),
          ('amt1001', 340), ('whoto', 380), ('addrtype', 385), ('confirm', 395), ('verify', 436), ('processing', 475), ('after', 500),
          ('form', 520), ('hash', 790), ('hashstart', 805), ('submitted', 815), ('pending', 855)]
TIMER = ('heal', (504, 414, 590, 498))
ADDR = ('0xEb2f', '55914A')
MASKS = {
 'dash': [('pill', (20, 286, 102, 320), 'Your name'), ('pill', (326, 376, 424, 426), 'You')],
 'funds': [('pill', (20, 286, 102, 320), 'Your name')],
 'drop': [('pill', (18, 52, 104, 84), 'Your name')],
 'qr': [('qr', (40, 540, 300, 790)), ('addr', (62, 826, 522, 900))],
 'bnover': [('pill', (24, 206, 372, 274), 'Balance hidden'), ('pill', (22, 284, 400, 326), 'Hidden'), ('pill', (16, 538, 582, 584), 'Hidden'),
            ('pill', (346, 842, 550, 910), 'Hidden'), ('pill', (404, 998, 550, 1070), 'Hidden')],
 'method': [('pill', (24, 206, 446, 278), 'Balance hidden'), ('fill', (20, 282, 260, 318)), ('pill', (376, 462, 548, 528), 'Hidden'), ('fill', (548, 488, 580, 528))],
 'addr0': [('pill', (20, 656, 570, 726), 'Your recent addresses')],
 'addr': [('addr', (20, 292, 566, 464))],
 'addrbsc': [('addr', (20, 292, 566, 464))],
 'amt1000': [('pill', (262, 270, 560, 306), 'Your balance')],
 'amt1001': [('pill', (262, 270, 560, 306), 'Your balance')],
 'confirm': [('addr', (100, 550, 530, 614))],
 'verify': [('fill', (0, 924, 590, 1106))],
 'after': [('qr', (40, 260, 300, 490)), ('addr', (62, 538, 522, 610))],
 'hash': [('hash', (52, 362, 520, 410))],
 'hashstart': [('hash', (52, 556, 532, 594))],
 'pending': [('pill', (20, 84, 102, 116), 'Your name'), ('pill', (326, 164, 424, 222), 'You'), ('pill', (46, 980, 150, 1022), 'Your name'),
             ('pill', (150, 1036, 292, 1128), 'Your ID')],
}
# MTG's screenshots after the deposit was credited (1187 x 2576, made 590 x 1280): his name and Member ID hidden, his $1,000 shown (the proof
# that the steps work, MTG: "it will make complete sense once people see that the money ... actually came through")
EXTRA = [
 ('credited', 'top.jpg', [('black', (0, 0, 590, 64)), ('pill', (20, 286, 102, 320), 'Your name'), ('pill', (326, 376, 424, 426), 'You')]),
 ('details', 'details.jpg', [('black', (0, 0, 590, 64)), ('pill', (46, 150, 142, 192), 'Your name'), ('pill', (150, 206, 292, 300), 'Your ID')]),
]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'


def font(path, size):
    try: return ImageFont.truetype(path, size)
    except OSError: return ImageFont.load_default()


def bg_of(a, box):
    """the colour around a box (the median of a 6 px ring outside it)"""
    x0, y0, x1, y1 = box; h, w = a.shape[:2]
    ring = np.concatenate([a[max(0, y0 - 6):y0, x0:x1].reshape(-1, 3), a[y1:min(h, y1 + 6), x0:x1].reshape(-1, 3),
                           a[y0:y1, max(0, x0 - 6):x0].reshape(-1, 3), a[y0:y1, x1:min(w, x1 + 6)].reshape(-1, 3)])
    return tuple(int(v) for v in np.median(ring, 0)) if len(ring) else (240, 240, 240)


def qr_box(a, box):
    """the QR code inside a search box: the bounds of its dark modules"""
    x0, y0, x1, y1 = box; g = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_RGB2GRAY)
    ys, xs = np.where(g < 90)
    return (x0 + xs.min() - 8, y0 + ys.min() - 8, x0 + xs.max() + 9, y0 + ys.max() + 9)


def apply(a, masks, timer=True):
    a = a.copy(); heal = np.zeros(a.shape[:2], np.uint8)
    for m in ([TIMER] if timer else []) + masks:
        if m[0] == 'heal':
            x0, y0, x1, y1 = m[1]; heal[y0:y1, x0:x1] = 255
    if heal.any(): a = cv2.inpaint(a, heal, 7, cv2.INPAINT_TELEA)
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for m in masks:
        kind, box = m[0], m[1]
        if kind == 'heal': continue
        if kind == 'black':
            d.rectangle(m[1], fill=(0, 0, 0)); continue
        if kind == 'fill':
            d.rectangle(m[1], fill=bg_of(a, (m[1][0] + 8, m[1][1], m[1][2] - 8, m[1][3]))); continue
        if kind == 'qr':
            box = qr_box(a, box)
        bg = bg_of(a, box); dark = sum(bg) < 300
        fill = tuple(min(255, c + 14) for c in bg) if dark else tuple(max(0, c - 10) for c in bg)
        ink = (205, 212, 224) if dark else (96, 108, 128)
        x0, y0, x1, y1 = box; r = min(16, (y1 - y0) // 2)
        d.rounded_rectangle(box, r, fill=fill, outline=tuple(min(255, c + 40) for c in bg) if dark else tuple(max(0, c - 34) for c in bg), width=2)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if kind == 'pill':
            f = font(FONT, max(13, min(22, int((y1 - y0) * .55))))
            d.text((cx, cy), m[2], font=f, fill=ink, anchor='mm')
        elif kind == 'addr':
            f = font(MONO, max(16, min(40, int((y1 - y0) * .42))))
            gold = (240, 185, 11) if dark else (24, 96, 200)
            txt = f'{ADDR[0]}  \u2022\u2022\u2022\u2022\u2022\u2022  {ADDR[1]}'
            d.text((cx, cy), txt, font=f, fill=gold, anchor='mm')
        elif kind == 'hash':
            f = font(MONO, max(14, min(22, int((y1 - y0) * .5))))
            d.text((cx, cy), '0x  \u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022  3dc', font=f, fill=ink, anchor='mm')
        elif kind == 'qr':
            f = font(FONT, 20)
            d.text((cx, cy - 14), 'Your own', font=f, fill=ink, anchor='mm'); d.text((cx, cy + 14), 'QR code', font=f, fill=ink, anchor='mm')
    return im


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    thumbs = []
    for sid, t in STILLS:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', src, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                             capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.uint8).reshape(1280, 590, 3)
        im = apply(a, MASKS.get(sid, []))
        im.save(os.path.join(out, sid + '.jpg'), quality=92); thumbs.append((sid, t, im))
    if len(sys.argv) > 3:
        for sid, f, masks in EXTRA:
            a = np.asarray(Image.open(os.path.join(sys.argv[3], f)).convert('RGB').resize((590, 1280), Image.LANCZOS))
            im = apply(a, masks, timer=False)
            im.save(os.path.join(out, sid + '.jpg'), quality=92); thumbs.append((sid, 'shot', im))
    W, H = 236, 512; cols = 8; rows = -(-len(thumbs) // cols)
    sheet = Image.new('RGB', (W * cols, H * rows), 'black'); d = ImageDraw.Draw(sheet)
    for i, (sid, t, im) in enumerate(thumbs):
        x, y = (i % cols) * W, (i // cols) * H; sheet.paste(im.resize((W, H)), (x, y))
        d.rectangle([x, y, x + 120, y + 16], fill='black'); d.text((x + 3, y + 2), f'{sid} {t}s', fill='yellow')
    sheet.save(os.path.join(out, 'sheet.jpg'), quality=85)
    print(len(thumbs), 'stills ->', out)
