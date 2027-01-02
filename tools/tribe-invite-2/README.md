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

## The longer film (1 January 2027, 4:35)

MTG: "Yes, record the new words (... polish them accordingly, improve them, make them more compelling ...) and make the longer video." Four new passages in the same film: what we
do together, the honest part (a project can disappoint, a coin, token or stock can crash, so never all our hope in one), respect (no spam, no private messages, scammers are
blocked, banned and reported, "respect yourself"), and never give up. "We learn best when we teach others" moved from the fire scene to the respect part,
and "If that sounds like you, you'll feel right at home" now follows "lift someone else up with you".

- `script-long.txt`: all the words. `more/`: the new take (one V3 request) in its own clock. `long/make.py` joins the old and the new voice and words, `long/sfx.py` moves the old sounds and adds the new ones.
- `scenes-more.js`: the four scenes (sceneZ call and replay, sceneH honesty, sceneV respect, sceneR the stairs). `long.js`: the pieces (`SEG`), camera, headlines and captions of the new parts.
- `FILM=film-long.html AV=... node render.js test 40,80 OUT`. Only the new parts and the joins are drawn: the first film's finished frames are hard links in the same folder
  (every old frame except 10 on each side of a join and 4534 to 4606, where the fire scene closes over the moved sentence). Then `bash run.sh FRAMES 8242` with the same two settings.
- Sound: `mix.py ../tribe-invite-2/long voice WORK site SND`, then `join`.
- Found by eye, not by a scan, after the drawing: look at 12 pictures around each of the six joins. An old headline must end before its join (`HL` lines at the end of `long.js`),
  and pictures 1413, 2129 and 2130 glared pale (the camera passes close to a tree) and were repaired from the pictures beside them, his face kept as drawn. Do it again after a full redraw.

## Live and posted (1 Jan 2027, MTG: "Yes, put the longer video live on mtgtribe.com, musathegiant.com, and provide me with social media posting pack")

- The longer film (4:35) is the invite on both websites. It plays from media.mtgtribe.com/tribe/media/mtg-tribe-whatsapp-community-invite{,-1080p}.mp4 (bucket mtgtribe-media; the MP4s are not
  in this repository, a private copy is in prenet-media/tribe-invite-2/). On the page: the pop-up `#vm` in index.html, its VideoObject (transcript, 15 key moments, `?t=85#invite` starts at that second),
  sitemap-home.xml, llms.txt, dash.js. musathegiant.com: its sync copies the home page; its own VideoObject is in `.github/sync/sync.py`.
  A new version needs a new file name (Cloudflare keeps a video 4 hours).
- The pop-up has no camera notch and its close button never lies on the picture.
- `posting/`: still.js (a clean picture of a scene, any shape), thumbs.py (the covers, "I Saved You A Seat."), frames.py and shapes.sh (the 16:9 and 4:5 videos, the film framed whole, never cropped),
  pack.py (POSTING-PACK.txt, never TikTok). The 4:5 is also cut into four parts under 90 seconds for WhatsApp status (re-encoded cuts at 84.75, 166.0 and 229.45 s, in the silence between sentences).
