#!/usr/bin/env python3
"""Draws the gold Bellver card of the Canton weekly video (MTG, 27 Dec 2026: a gold card, name MTG TRIBE).

  python3 tools/canton-weekly/assets/card/make_card.py     (from the repo root; writes bellver-gold-card.webp here)

Same canvas shape (640:385) and tilt as assets/tribe/bellver-card-640.webp, the black card the pages use, so nothing else in
the video scene moves. The number is masked: never put a real card number on it. Needs Pillow, numpy and the Inter fonts.
"""
import os
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "..", "..", "..", "cbp-shorts", "assets", "bellver-logo-white.webp")
FONTS = "/usr/share/fonts/opentype/inter/"
NAME, NUMBER, EXPIRY = "MTG TRIBE", ["", "", "", "2026"], "09/32"
S = 4                      # drawing scale of the flat card
W, H = 1000 * S, 630 * S
OUT = 3                    # output scale: 1920x1155
QUAD = [(-5.5, 53.5), (563, -1.5), (644, 305.5), (54.5, 380)]  # the black card's corners on its 640x385 canvas
INK = (42, 26, 0)


def font(name, size):
    return ImageFont.truetype(FONTS + name + ".otf", int(size * S))


def spaced(d, x, y, text, f, fill, gap, right=False):
    """Text with letter spacing; y is the baseline, x the left edge (or the right edge)."""
    if right:
        x -= sum(f.getlength(c) for c in text) / S + gap * (len(text) - 1)
    for c in text:
        d.text((x * S, y * S), c, font=f, fill=fill, anchor="ls")
        x += f.getlength(c) / S + gap


def rounded(box, r, size=(W, H)):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle([v * S for v in box], r * S, fill=255)
    return m


def ramp(t, stops):
    return np.stack([np.interp(t, [s[0] for s in stops], [s[1][i] for s in stops]) for i in range(3)], -1)


def flat():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = (xx / W * .72 + yy / H * .28)
    g = ramp(t, [(0, (255, 238, 170)), (.2, (246, 204, 92)), (.46, (222, 160, 34)), (.68, (249, 216, 115)), (1, (196, 132, 18))])
    g *= (1 + .012 * np.sin(yy / S * 1.25))[..., None]                       # fine brushed metal
    s = xx / W - (yy / H - .5) * .28
    shine = np.exp(-((s - .47) / .055) ** 2) * .5 + np.exp(-((s - .585) / .018) ** 2) * .28
    g = g + (255 - g) * shine[..., None]
    im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")
    rim = ImageChops.subtract(rounded((0, 0, 1000, 630), 50), rounded((10, 10, 990, 620), 41))
    im.paste((255, 243, 196, 255), (0, 0), rim)
    d = ImageDraw.Draw(im)

    spaced(d, 48, 112, "LET'S MAKE IT HAPPEN", font("Inter-SemiBold", 34), INK, 0)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 356 * S
    logo = logo.resize((lw, round(lw * logo.height / logo.width)), Image.LANCZOS)
    im.paste(INK + (255,), (W - 46 * S - lw, 40 * S), logo.getchannel("A"))

    cx, cy, cw, ch = 48, 186, 124, 98                                          # chip
    c = Image.fromarray(ramp((xx + yy)[:ch * S, :cw * S] / ((cw + ch) * S), [(0, (255, 253, 243)), (.5, (208, 197, 156)), (1, (247, 240, 214))]).astype(np.uint8))
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 18 * S, fill=255)
    im.paste(c, (cx * S, cy * S), m)
    line = (120, 84, 14)
    d.rounded_rectangle([v * S for v in (cx, cy, cx + cw, cy + ch)], 18 * S, outline=line, width=2 * S)
    d.rounded_rectangle([v * S for v in (cx + 40, cy + 26, cx + 84, cy + 72)], 10 * S, outline=line, width=2 * S)
    for a in ((0, 33, 40, 33), (0, 65, 40, 65), (84, 33, 124, 33), (84, 65, 124, 65), (62, 0, 62, 26), (62, 72, 62, 98)):
        d.line([(cx + a[0]) * S, (cy + a[1]) * S, (cx + a[2]) * S, (cy + a[3]) * S], fill=line, width=2 * S)
    for r in (22, 42, 62):                                                       # contactless arcs
        d.arc([(196 - r) * S, (235 - r) * S, (196 + r) * S, (235 + r) * S], -42, 42, fill=INK, width=7 * S)

    x, f = 48, font("Inter-Bold", 58)
    for grp in NUMBER:
        if grp:
            spaced(d, x, 382, grp, f, INK, 6)
        else:
            for k in range(4):
                d.ellipse([(x + k * 34) * S, 352 * S, (x + k * 34 + 20) * S, 372 * S], fill=INK)
        x += 170
    spaced(d, 50, 462, EXPIRY, font("Inter-SemiBold", 34), INK, 1)
    f = font("Inter-Black", 76)
    spaced(d, 48, 562, NAME, f, (255, 246, 207), 3)
    spaced(d, 48, 559, NAME, f, (31, 19, 0), 3)
    spaced(d, 950, 528, "VISA", font("Inter-BlackItalic", 92), (26, 31, 113), -5, right=True)
    spaced(d, 950, 580, "GOLD", font("Inter-ExtraBold", 40), INK, 9, right=True)
    im.putalpha(rounded((0, 0, 1000, 630), 50))
    return im


def warp(im, quad):
    a, b = [], []
    for (X, Y), (x, y) in zip(((0, 0), (W, 0), (W, H), (0, H)), quad):
        x, y = x * OUT * 2, y * OUT * 2
        a += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]
        b += [X, Y]
    big = im.transform((640 * OUT * 2, 385 * OUT * 2), Image.PERSPECTIVE, np.linalg.solve(np.array(a, float), np.array(b, float)), Image.BICUBIC)
    return big


def main():
    card = flat()
    side = Image.new("RGBA", card.size, (138, 90, 14, 255))
    side.putalpha(card.getchannel("A"))
    out = Image.new("RGBA", (640 * OUT * 2, 385 * OUT * 2), (138, 90, 14, 0))
    for k in range(14, 0, -1):                                                   # the card's thickness, as on the black card
        out.alpha_composite(warp(side, [(x + k * .07, y + k * .5) for x, y in QUAD]))
    out.alpha_composite(warp(card, QUAD))
    out = out.resize((640 * OUT, 385 * OUT), Image.LANCZOS)
    p = os.path.join(HERE, "bellver-gold-card.webp")
    out.save(p, quality=92, method=6)
    print(p, out.size, os.path.getsize(p))


if __name__ == "__main__":
    main()
