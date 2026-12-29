#!/bin/sh
# Her voice alone, nothing under it (MTG, 27 Dec 2026: "remove the sound effects and only leave the voice narrator"): a little warmth, softer s sounds, an even level.   sh master.sh OUT_DIR/PAGE.wav ../../neuralbet/audio/NAME.mp3
set -e; F="highpass=f=70,equalizer=f=210:t=q:w=0.9:g=1.6,equalizer=f=3300:t=q:w=1.1:g=-1.4,highshelf=f=7000:g=-2.5,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=0.06:ratio=2.2:attack=8:release=180:makeup=2"
M=$(ffmpeg -hide_banner -nostats -i "$1" -af "$F,loudnorm=I=-18:TP=-2.5:LRA=7:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p'); g() { echo "$M" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ffmpeg -v error -y -i "$1" -af "$F,loudnorm=I=-18:TP=-2.5:LRA=7:linear=true:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset)" -ar 44100 -ac 1 -b:a 80k "$2"
