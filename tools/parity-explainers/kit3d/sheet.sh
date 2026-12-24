#!/bin/bash
# sheet.sh FILM SHAPE VARIANT times OUT.jpg cols width: a contact sheet, three browsers at once (pictures kept in OUT.d)
cd "$(dirname "$0")"; D=${5%.jpg}.d; mkdir -p "$D"; find "$D" -maxdepth 1 -name 't*.jpg' -delete
python3 -c "
import sys
t=sys.argv[1].split(',')
for i in range(3):
    if t[i::3]: print(','.join(t[i::3]))" "$4" | xargs -P 3 -I{} node render.js $1 $2 $3 test {} "$D"
n=$(ls "$D"/t*.jpg | wc -l); ffmpeg -v error -y -pattern_type glob -i "$D/t*.jpg" -vf "scale=$7:-1,tile=$6x$(( (n+$6-1)/$6 ))" -frames:v 1 -q:v 3 "$5"
