# The MTG TRIBE invite, his original script, with his talking head (1 January 2027)

MTG, after the "empty chair" film: "I actually love the script of my original invite video, I want you to remake it with the same script, except for the
altruva example, use my avatar 6 talking head, improve the parts that can do with some improvement". 2:51, 9:16.

- `script.txt`: the original words. Changed only: the silent opening is now spoken; the ALTRUVA example is his website service in general; the "comparison stops here" line is gone;
  TikTok is @mtgtribe.com (his business account since 1 January 2027; the MusaTheGiant account is not for business); "Let's get this crypto" is sung by his song, not said.
- Voice: one V3 request, cut by `kit3d/voice.py` -> `words.js`. Talking head: his approved look 31b9, Avatar 6, calm motion, one render (56 credits), from the finished voice.
- His face is always there: a small gold circle beside the captions, big when he speaks to the viewer himself (`FC` in film.js).
- `scenes.js`: one living scene for each idea (burned and still here, steps to the door, the long table, the group on a phone, the signpost, the farmer, the website and its copy,
  his own wallet, the fire, the gym, home). `common.js`: the people and things shared with `../tribe-invite/`. `film.js`: camera, headlines, captions, ending. `sfx.py`: sounds.
- Avatar frames: 30 a second, 160 px of ceiling added above his head, 840 px, in a folder outside the repo: `AV=file:///.../av/`.
- `AV=... node render.js test 1.5,20 OUT` for pictures, `AV=... bash run.sh FRAMES 5144` for the film, then `mix.py ../tribe-invite-2 voice WORK site SND` and `join` in kit3d.
- Voice, avatar render and the finished film are kept privately on R2, `prenet-media/tribe-invite-2/`.

**Finished film (1 January 2027, sent to MTG, not live until he says yes):** `invite2-1080.mp4` and the phone copy, both private on R2 in the same folder.
Frame 3789 (2:06) was repaired by hand: the camera passes close to the back of the gym and that one picture flashed bright, so it is the average of the
pictures before and after it. Do the same after a full redraw. The whole drawing takes a little over two hours: start `run.sh` again when it stops, finished pictures are kept.
