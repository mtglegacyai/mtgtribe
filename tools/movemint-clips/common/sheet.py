import sys, glob
from PIL import Image
fs = sys.argv[2:]; out = sys.argv[1]; n = len(fs); cols = min(n, 6); rows = (n + cols - 1) // cols
s = Image.new('RGB', (cols * 366, rows * 646), 'white')
for i, f in enumerate(fs): s.paste(Image.open(f).resize((360, 640)), ((i % cols) * 366, (i // cols) * 646))
s.save(out, quality=86)
