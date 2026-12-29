# How To Invite Without Chasing (MTG's second coaching film for team builders)

MTG, 29 Dec 2026: "Yes, cook it". 3:53, 16:9, his V3 voice, no face, his signature ending and closing track. The exact words to send: the first message, the video,
the follow-up after two days, a kind no; then the honest answers to four questions. It goes with the Team Room page (`parity/_build/team.py`).

- One voice request (HeyGen item 30ed9fa0-03a4-43fe-8a5f-a1639d214293, "Parity invite coaching MTG"). `script.txt` is what he says.
- **The messages in the film and on the Team Room page are the same words.** Change both or neither.
- Made with `kit3d` like `lead09`. `words.js` carries `"hold": 5.2, "theme": 0.85`: put them back after running voice.py again.
- Two new sounds, `s_click.mp3` and `s_knock.mp3`, made by code (short filtered bursts), in the film's own sounds folder.
- **The client cut (29 Dec 2026):** 4:52, `client.py`. The same film from second 7.6 to 283, his recorded neutral greeting, a WELCOME board and "Hi, and thank you.", no name, no theme song, and a closing card with
  the gold button, "Invite. Never chase." and "Questions? Message the person who shared Parity with you, on WhatsApp." No new credits. Steps: `client.py voice WORK`, `kit3d/mix.py invite10 voice WORK client SND`,
  `kit3d/render.js invite10 16x9 client range 71 228 WORK/cl` and `range 8490 8818 WORK/cl`, `client.py join WORK OUT.mp4`. After a change to the film, make this cut again too.
- **Live since 29 Dec 2026** (MTG: "Yes" to the video and the Team Room together): `VIDEOS['invite']` in build.py, files `how-to-invite-people-without-chasing{,-client}{,-1080p}.mp4`.
- Nothing about earnings: "I can't promise you that" is one of the answers. Pay-plan topic: never on TikTok.
- **Pictures used, never again:** the birthday party and its invitation, the envelope with his name, the zebra crossing, the washing line with three letters, selling, begging and
  inviting, the chase in the garden, five presents, the parcel of links on the doorstep, the garden fence, the message cards, the door knocker and the window climber, the
  kitchen, the two alarm clocks, the turning question boards, the soap bubbles, the kite, the house with the light on, the rolled out page, seven letterboxes, the retired
  running shoes, the five candle cake, the ten names on a line, the Team Room with its doors, the chalkboard, the thank you party.

- **Finished 29 Dec 2026 and sent to MTG for review** (3:53, 6,986 frames). On the private Team Room preview only (`draft()` in team.py shows it while its files are in `parity/team-room/`, which
  git ignores). The film, the smaller file, his take, the sound and the cover: privately on R2, `prenet-media/parity-explainers/invite10/`. The cover: `node kit3d/cover.js invite10 OUT.jpg` (the alarm
  clocks chasing Sam); its small picture: `SCENES['invite']` in tools/parity/covers.py. The first Full HD file is over GitHub's 100 MB: encode it again (crf 21, at most 6 Mbit/s) when it is published.

## Version 2 (29 Dec 2026, 4:54)

MTG: "instead of asking 'Tell me what you think', the best line is something like 'What did you like best?' ... please update that line", and add the best of that teaching.
What changed: six steps, a new step four ("What did you like best?", stop talking, 1 to 10, "what would you like to know, to make it a seven?", send only that), one honest compliment, "When do you
think you'll have time?" (Sam chooses, so the follow up is kept, not chased), and after a yes: "Why did you say yes?", written down, and the next talk agreed. Why, and what was left out:
`.claude/skills/mtg-skill-library/references/inviting-and-team.md`.

- One more voice request (HeyGen item c01f1b6a-34c0-4387-8f2d-7158689e0305, "Parity invite coaching MTG v2 lines"), joined with his first reading.
- **Only the changed parts were drawn again** (3,715 of 8,818 frames): the reused parts of his reading start a whole number of frames later (a few milliseconds of silence before each), so version 1's
  finished pictures fit exactly; the progress line and two step numbers were redrawn on them. The scripts (snap.py, retime.py, pieces.py, assemble.py) are kept with the take, privately on R2.
- Scenes far apart in the world: `SKIP` in `X`'s line makes the camera leave one place and arrive at the next without flying over the ones between (core.js).
- **New pictures, never again:** six presents, the medal for a true compliment, the board where Sam taps his own time, the Saturday calendar, the ice cream tasting, the friend who becomes a judge with a wig,
  a gavel and a magnifying glass, the board with the better question, the ladder of ten blocks, the thought cloud with his family, the jar with "my why" opened on a rainy day, one ticket in two halves at
  the gate, the six candle cake.
