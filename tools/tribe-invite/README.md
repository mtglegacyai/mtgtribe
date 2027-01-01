# The MTG TRIBE invite film (1 Jan 2027)

One evening at one long table: an empty gold chair "I kept it for you", and at the end the person who sat in it pulls out a chair for
somebody else. MTG approved the storyboard ("Yes, record my voice and make the film"). **Not live: it waits for his yes on the finished film.**

- `script.txt` his words (`@site` paragraphs, the five things, are only in the website cut), `words.js` the second of every word (carries
  `"hold": 5.2, "theme": 0.85`: put them back after running voice.py), `scenes.js` the 3D scenes, `film.js` camera, headlines, captions, ending,
  `film.html` the page, `render.js` (`test`, `range`, `info`), `run.sh FRAMES 3261` (about 90 minutes, safe to start again), `sounds.py` (makes the soft
  sounds), `sfx.py` (which sound on which word).
- Voice: V3, one request, 1 Jan 2027 (HeyGen "MTG Tribe invite remake"); the ending comes from lead09's take. Joined and timed with kit3d/voice.py.
- Sound: `mix.py ../tribe-invite voice WORK site SND` in kit3d, run with a Python that has scipy. His song is the last 51.36 seconds.
- **The cut for socials** needs no new drawing: leave out the five things (the @site paragraphs, film seconds 29.1 to 63.1) and mix with voice-mtg.wav.
  Exactly: frames 0 to 877, then 1893 to 3260 (2,246 frames, 1:14.9; the join is in the middle of a fast move). sfx.py leaves their sounds out when VA is mtg.
  Both finished cuts (1080 and 720) are in the private storage beside the voice. Waiting for MTG's yes: then 4:5 and 16:9, and his website.
  Promos on socials never name projects. Never on TikTok.
- When his streams change: change `SG` and `little()` in scenes.js, the five paragraphs in the script, and record only those lines.
- The storyboard: board.html, board.js, board_shots.js, storyboard.py.
- Work files: private bucket `prenet-media`, `tribe-invite/`.
