#!/bin/bash
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/fv
export NODE_PATH=$(npm root -g)
for s in pump spell fees comm tick assets drops burn wallet updown sell chain start tell; do
  rm -rf cut/fr_$s; for w in 0 1 2; do node rcut.js $s frames cut/fr_$s $w 3 > cut/r_${s}_$w.log 2>&1 & done; wait
  ffmpeg -v error -y -framerate 30 -i cut/fr_$s/f%05d.jpg -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p cut/$s.mp4 && echo "$s $(ls cut/fr_$s | wc -l)"
done
echo ALLDONE
