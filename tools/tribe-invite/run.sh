#!/bin/bash
# run.sh FRAMES_DIR LAST: four browsers share the film; safe to start again, finished frames are kept
cd "$(dirname "$0")"; for((a=0;a<$2;a+=140));do echo $a $((a+140));done | xargs -P 4 -L1 bash -c 'node render.js range $0 $1 '$1' || node render.js range $0 $1 '$1
