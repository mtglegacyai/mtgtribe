# Avatar frames for the stage: 30 fps, with 160 px of the room's own ceiling extended above MTG's head so the circle has headroom
# (MTG, 4 Dec 2026). HeyGen's square render puts his head top at about row 24, so rows 0 to 9 (clean ceiling in every frame of
# episode 1) are stretched to 160 px and softened, then the render's rows 0 to 919 follow: the frame stays 1080 x 1080.
#   bash frames.sh avatar.mp4 stage/av [SHIFT]
# SHIFT (seconds, promo 2): Avatar III moves the lips about 80 ms later than Avatar 6 does (measured on the b, p and m closures and on
# the voice envelope, 17 Dec 2026; MTG: "my lip sync ... lagging a little bit"), so its frames start SHIFT seconds into the render.
# Check a new render first: the ceiling rows must stay clean (no hair above row 10) in every frame.
set -e
S=${3:-0}
mkdir -p "$2"; rm -f "$2"/f*.jpg
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]trim=start=$S,setpts=PTS-STARTPTS,fps=30,split=2[a][b];[a]crop=1080:10:0:0,scale=1080:160:flags=bicubic,gblur=sigma=4[top];[b]crop=1080:920:0:0[body];[top][body]vstack=inputs=2[o]" -map "[o]" -q:v 2 -start_number 0 "$2/f%05d.jpg"
ls "$2" | wc -l
