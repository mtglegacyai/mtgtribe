#!/bin/bash
# the three loops as the page loads them: web.sh LOOPS OUT (small, no sound, start fast, play on every phone and browser)
set -e
one(){ ffmpeg -v error -y -i "$1/$3.mp4" -vf "scale=$4:-2:flags=lanczos,hqdn3d=1:1:1.5:1.5" -r $6 -an -c:v libx264 -profile:v high -level 4.0 -preset veryslow -crf $5 -maxrate $7 -bufsize $7 -g 60 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart "$2/crowd-$3.mp4"
  ffmpeg -v error -y -ss $8 -i "$1/$3.mp4" -frames:v 1 -vf "scale=$4:-2:flags=lanczos" -c:v libwebp -quality 62 "$2/crowd-$3.webp"; }
one "$1" "$2" phone 540 30 30 1100k 7.6 &
one "$1" "$2" left  720 30 30 1500k 7.6 &
one "$1" "$2" right 720 30 30 1500k 9.6 &
wait; ls -la "$2"/crowd-*
