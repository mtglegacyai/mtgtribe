#!/bin/bash
# loop.sh FRAMES_DIR OUT_NAME CRF: the rendered frames (every 3rd of 240) with a soft glow, made smooth (24 a second) and closed into a 10 second loop
set -e
here=$(cd "$(dirname "$0")" && pwd); src=$1; out=$2; crf=${3:-29}; tmp=$(mktemp -d)
python3 - "$here" "$src" "$tmp" <<'PY'
import sys, os, shutil
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1]); from bloom import bloom; from PIL import Image
src, tmp = sys.argv[2:4]; fs = [f'{i:04d}.png' for i in range(0, 240, 3)]
def one(a): bloom(Image.open(os.path.join(src, a[1]))).save(os.path.join(tmp, f'{a[0]:04d}.png'))
with ProcessPoolExecutor(4) as ex: list(ex.map(one, enumerate(fs, 2)))
n = len(fs)                                                       # two frames of run-up and run-out, so the seam is smoothed like the rest
for k, j in ((0, n - 2), (1, n - 1), (n + 2, 0), (n + 3, 1)): shutil.copy(os.path.join(tmp, f'{j + 2:04d}.png'), os.path.join(tmp, f'{k:04d}.png'))
PY
ffmpeg -v error -y -framerate 8 -i "$tmp/%04d.png" -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,trim=start_frame=6:end_frame=246,setpts=PTS-STARTPTS,format=yuv420p" \
  -an -c:v libx264 -preset slow -crf "$crf" -g 240 -movflags +faststart "$out.mp4"
python3 -c "import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2],quality=80,method=6)" "$tmp/0002.png" "$out.webp"
rm -r -- "$tmp"; ls -l "$out.mp4" "$out.webp"
