#!/bin/bash
# v2 build: card video, graphics, composition, signature ending. Run from anywhere.
set -e
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/fv
export NODE_PATH=$(npm root -g)
step=${1:-all}
if [[ $step == all || $step == card ]]; then
  # frames hidden behind a graphic were never upscaled: point them at the last real frame before, so the temporal denoise sees no jump
  python3 - <<'PY'
import json, os
cov = json.load(open('v2/card_covered.json')); FPS = 30; ph = os.stat('v2/card_placeholder.jpg').st_ino; n_fix = 0
for a, b in cov:
    import math
    n0, n1 = math.ceil(a * FPS), math.floor(b * FPS); src = f'v2/card/c{n0 - 1:05d}.jpg'
    for n in range(n0, n1 + 1):
        p = f'v2/card/c{n:05d}.jpg'
        if os.path.exists(p) and os.stat(p).st_ino == ph: os.remove(p); os.link(src, p); n_fix += 1
print('covered frames relinked', n_fix)
PY
  ffmpeg -v error -y -framerate 30 -i v2/card/c%05d.jpg -vf "hqdn3d=0.6:0.6:2.2:2.2" -c:v libx264 -preset medium -crf 11 -pix_fmt yuv444p v2/card_talk.mp4
  echo "card $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 v2/card_talk.mp4) frames"
fi
if [[ $step == all || $step == gfx ]]; then
  mkdir -p v2/g/out
  for s in ${GFX:-pump spell fees comm tick assets drops burn wallet updown sell chain start tell}; do
    rm -rf v2/g/fr_$s; for w in 0 1; do node v2/g/r.js $s frames v2/g/fr_$s $w 2 > v2/g/r_${s}_$w.log 2>&1 & done; wait
    ffmpeg -v error -y -framerate 30 -i v2/g/fr_$s/f%05d.jpg -c:v libx264 -preset medium -crf 12 -pix_fmt yuv444p v2/g/out/$s.mp4 && echo "gfx $s $(ls v2/g/fr_$s | wc -l)"
    rm -rf v2/g/fr_$s
  done
fi
if [[ $step == all || $step == comp ]]; then
  python3 v2/comp.py
fi
if [[ $step == all || $step == join ]]; then
  T=$(python3 -c "import json;print(json.load(open('tl.json'))['T'])")
  OFF=$(python3 -c "print(round($T-0.35,3))")
  ffmpeg -v error -y -i v2/main.mp4 -i ending.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.35:offset=$OFF,format=yuv420p[v];[0:a][1:a]acrossfade=d=0.35[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 17 -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart v2/MoveMint-Explained-Full-Video-MTG-v2.mp4
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 v2/MoveMint-Explained-Full-Video-MTG-v2.mp4
fi
echo BUILD_DONE $step
