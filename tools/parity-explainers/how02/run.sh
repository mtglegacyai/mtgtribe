#!/bin/bash
# run.sh SHAPE VARIANT OUT FRAMES: three browsers share the film in small pieces; safe to start again, finished frames are kept
cd "$(dirname "$0")"; for((a=0;a<$4;a+=60));do echo $a $((a+60));done | xargs -P 3 -L1 bash -c 'node render.js '$1' '$2' range $0 $1 '$3' || node render.js '$1' '$2' range $0 $1 '$3
