#!/bin/bash
# run.sh FILM SHAPE VARIANT OUT FRAMES: three browsers share the film in small pieces; safe to start again, finished frames are kept
cd "$(dirname "$0")"; for((a=0;a<$5;a+=60));do echo $a $((a+60));done | xargs -P 3 -L1 bash -c 'node render.js '$1' '$2' '$3' range $0 $1 '$4' || node render.js '$1' '$2' '$3' range $0 $1 '$4
