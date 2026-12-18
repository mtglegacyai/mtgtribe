# "Everybody Sees The Game": the Parity video (MTG, 18 Dec 2026)

MTG: "the 'Everybody Sees The Game' card, can be very interesting if converted into a video, no need to use my voice on it, no need for my
theme music, but a professionally made video that will paint a clear picture of what that card says ... get the inspiration from the
attached image ... make the viewer feel like they are seeing real action, live and in person!"

**The video:** 36.3 s, 9:16, no voice, no theme song, no MTG name, logo or signature (neutral: it works on every builder's copy of the
Parity page and on any account). `parity/media/parity-everybody-sees-the-game-1080p.mp4` (1080x1920, social posts) and
`parity-everybody-sees-the-game.mp4` (720x1280, a page). Not on any page or account yet: that waits for MTG's OK.

## The story (timeline in `stage/game.js`, `T`)

| Time | What you see | Sound |
|---|---|---|
| 0.00 | LIVE, final shot: #11 Panama releases, the clock counts 0.3 to 0.0 and turns red (4.10) | Kling's arena, crowd bed, buzzer at 4.10 |
| 4.83 | The crowd holds its breath: Papi and his friend, arms up | the music builds |
| 6.13 | Close-up: the ball drops toward the rim, slower and slower | a whoosh rises into the freeze |
| 7.00 | Freeze. "Everybody sees the game." (the flyer's type and orange rule) | the music falls silent, a deep boom |
| 8.68 | "Not everybody sees the market." Platform A YES 41¢ and Platform B NO 55¢ (as on the page), Together 96¢, One side pays $1.00, Gap 4¢ | the music's big hit, a pop on each board |
| 12.77 | The shot goes in: YES pays $1.00; the crowd erupts | swish, crowd burst |
| 15.10 | Rewind | tape rewind |
| 15.65 | The shot misses: NO pays $1.00 | clank, groan |
| 17.85 | Both at once (split screen), then "Either way, one side pays $1.00. Both sides were bought together for 96¢." and "If both positions are executed and settle as expected." | |
| 22.10 | "The opportunity isn't the score. It's the gap between the prices." (over the celebrating fans; the 96¢ bar with the 4¢ gap) | |
| 25.40 | "Gaps can close in milliseconds. Parity's AI is built to spot them." (a scan finds the gap, then it closes) | sweep, beep |
| 28.10 | Papi eats popcorn, calm, while the fans panic: "Let the fans predict the outcome. Let the AI find the inefficiencies." | |
| 31.80 | End card: Parity's mark, parity, "Same event. Two prices. Parity finds the gap.", "Ask the person who shared this video for your invitation", Parity's own risk line | the music fades out |

Words stay up about 0.3 s a word. Honest: no returns, rates or income, the conditional line from Parity's own text, Parity's risk line.
Papi is never named (a stranger would not know him; MTG's notes were not sure which character he is).

## How it is made

1. **Key frames** (HeyGen create_image, gpt-image-2.6, 2 credits each, from Parity's picture `tools/parity/material/2026-12-18-everybody-sees-the-game.jpg`,
   uploaded as asset 966160fd93804eda83f92f8bd5f812c5): kwide (the picture without its text, 9:16), krelease (one moment earlier, clock 0.3),
   kcrowd (Papi and his friend, suspense), khoop (the ball above the rim, clock 0.0), krelax (Papi with popcorn).
2. **Shots** (image_to_video, 5 s each): a = Kling 4.5 from krelease to kwide (start and end frame pin the ball's flight; 29 credits);
   c = Kling 4.5 from khoop, the swish (29); d = Kling 4.5 from khoop, the rim out (29); b, e, f = HeyGen Video 1 (about 4 each) from
   kcrowd, krelax, kcrowd. HeyGen Video 1 was tried first on the ball in flight (s1): beautiful, but the ball flew at the camera, so the
   ball shots are Kling. c and d start from the same picture, so the freeze, the rewind and the second ending join without a jump.
3. **Frames:** `python3 tools/parity-game/prep.py WORK` (WORK holds a.mp4 ... f.mp4) writes 1080x1920 JPEGs and `stage/data.js`.
4. **Picture:** `node tools/parity-game/render.js tools/parity-game/stage WORK/full 6` (30 fps, about 2 minutes; frames blend for smooth
   retimed motion; grain, vignette and grade in the stage). Check frames: add a comma list of times as the fourth argument.
5. **Sound:** `python3 tools/parity-game/mix.py WORK` (HeyGen catalog: music m_b1923, "epic cinematic sports trailer", starts at 13.75 s
   so its silence lands on the freeze and its hit on the market; the calm part plays again from 29.2 s to reach the end card; effects
   s_*.mp3; Kling's own arena sound; -15 LUFS, true peak -1).
6. **Encode:** `ffmpeg -framerate 30 -i WORK/full/f%05d.jpg -i WORK/mix.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ...-1080p.mp4`,
   then scale to 720x1280 (crf 22) for the page.

**Kept privately** (R2 bucket `prenet-media`, folder `parity-game/`): the key frames (`keys/`), the seven shots (`shots/`, s1 is the unused
test) and the music, so a re-edit costs no credits. Effects are re-found with search_audio_sounds (ids in mix.py's names: buzzer
fa2bd3a7b20a676c, stadium 6ae21a8949c9bce2, cheer 70894df777ac4a9c, burst 380346728d423751, boom 6b74643ad8f504d5, whoomp 37c3003d3a91b71d,
clank 0093df177df26887, swish df8c73ce46972f98, pop 4558aa1365870399, beep af9279e37cb2908c, sweep 498dc33e29e88b11, rewind 6b03a847ef81df8d).

**Credits:** 115 in all (1,162 to 1,047 on 18 Dec 2026): 12 for the key frames, 87 for the three Kling shots, the rest HeyGen Video 1.
