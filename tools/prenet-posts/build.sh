#!/bin/bash
# bash build.sh p01   -> p01/out/<name>.mp4 (frames, mix, x264)
set -e; cd "$(dirname "$0")"; P=$1; NAME=${2:-$P}
rm -rf $P/frames; node render.js $P all 4; python3 mix.py $P
ffmpeg -v error -y -framerate 30 -i $P/frames/f%05d.jpg -i $P/out/mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 192k -shortest $P/out/$NAME.mp4
ls -la $P/out/$NAME.mp4
