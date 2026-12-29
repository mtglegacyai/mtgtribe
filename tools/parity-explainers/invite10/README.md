# How To Invite Without Chasing (MTG's second coaching film for team builders)

MTG, 29 Dec 2026: "Yes, cook it". 3:53, 16:9, his V3 voice, no face, his signature ending and closing track. The exact words to send: the first message, the video,
the follow-up after two days, a kind no; then the honest answers to four questions. It goes with the Team Room page (`parity/_build/team.py`).

- One voice request (HeyGen item 30ed9fa0-03a4-43fe-8a5f-a1639d214293, "Parity invite coaching MTG"). `script.txt` is what he says.
- **The messages in the film and on the Team Room page are the same words.** Change both or neither.
- Made with `kit3d` like `lead09`. `words.js` carries `"hold": 5.2, "theme": 0.85`: put them back after running voice.py again.
- Two new sounds, `s_click.mp3` and `s_knock.mp3`, made by code (short filtered bursts), in the film's own sounds folder.
- `scenes.js` has `CLI` branches ready for a client cut (no name, no song, no signature); it is not made yet.
- Nothing about earnings: "I can't promise you that" is one of the answers. Pay-plan topic: never on TikTok.
- **Pictures used, never again:** the birthday party and its invitation, the envelope with his name, the zebra crossing, the washing line with three letters, selling, begging and
  inviting, the chase in the garden, five presents, the parcel of links on the doorstep, the garden fence, the message cards, the door knocker and the window climber, the
  kitchen, the two alarm clocks, the turning question boards, the soap bubbles, the kite, the house with the light on, the rolled out page, seven letterboxes, the retired
  running shoes, the five candle cake, the ten names on a line, the Team Room with its doors, the chalkboard, the thank you party.

- **Finished 29 Dec 2026 and sent to MTG for review** (3:53, 6,986 frames). On the private Team Room preview only (`draft()` in team.py shows it while its files are in `parity/team-room/`, which
  git ignores). The film, the smaller file, his take, the sound and the cover: privately on R2, `prenet-media/parity-explainers/invite10/`. The cover: `node kit3d/cover.js invite10 OUT.jpg` (the alarm
  clocks chasing Sam); its small picture: `SCENES['invite']` in tools/parity/covers.py. The first Full HD file is over GitHub's 100 MB: encode it again (crf 21, at most 6 Mbit/s) when it is published.
