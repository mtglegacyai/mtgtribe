#!/bin/bash
# loop.sh FRAMES_DIR OUT_NAME CRF: the rendered frames (every 3rd of 240), the pictures in between (smooth.py), a soft glow, one closed 10 second loop
# (every picture gets the same quality, so the join cannot be seen)  PY = a python with opencv, numpy and pillow
set -e
here=$(cd "$(dirname "$0")" && pwd); src=$1; out=$2; crf=${3:-29}; tmp=$(mktemp -d)
${PY:-python3} - "$here" "$src" "$tmp" <<'PYEOF'
import sys, os, cv2
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1]); from bloom import bloom; from smooth import flows, between; from PIL import Image
src, tmp = sys.argv[2:4]; cv2.setNumThreads(1)
def one(i):
    a, b = (cv2.imread(os.path.join(src, f'{n % 240:04d}.png')) for n in (i, i + 3)); F = flows(a, b)
    for k in range(3): bloom(Image.fromarray(cv2.cvtColor(a if k == 0 else between(a, b, k / 3, F), cv2.COLOR_BGR2RGB))).save(os.path.join(tmp, f'{i + k:04d}.png'), compress_level=1)
with ProcessPoolExecutor(4) as ex: list(ex.map(one, range(0, 240, 3)))
PYEOF
ffmpeg -v error -y -framerate 24 -i "$tmp/%04d.png" -vf format=yuv420p -an -c:v libx264 -preset slow -crf "$crf" -g 240 -x264-params ipratio=1.0:pbratio=1.0:mbtree=0:scenecut=0:zones=0,3,q=20/216,239,q=20 -movflags +faststart "$out.mp4"
python3 -c "import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2],quality=80,method=6)" "$tmp/0000.png" "$out.webp"
rm -r -- "$tmp"; ls -l "$out.mp4" "$out.webp"
