#!/bin/bash
set -e
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/clips/c2
export NODE_PATH=$(npm root -g)
N=$(node -e "global.window={};eval(require('fs').readFileSync('stage/timeline.js','utf8'));console.log(Math.round(window.TL.T*window.TL.fps))")
Q=$(( (N + 3) / 4 ))
rm -rf frames && mkdir frames
for i in 0 1 2 3; do node render.js range $((i*Q)) $(((i+1)*Q)) frames > r$i.log 2>&1 & done
wait
echo "rendered $(ls frames | wc -l) of $N"
ffmpeg -v error -y -framerate 30 -i frames/f%05d.jpg -i mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -profile:v high \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest movemint-founder-clip2.mp4
echo "encoded $(ffprobe -v error -show_entries format=duration -of csv=p=0 movemint-founder-clip2.mp4) s"
