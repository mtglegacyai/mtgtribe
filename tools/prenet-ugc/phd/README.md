# PRENET UGC 1: "I've got a PhD in starting over" (MTG, 16 Dec 2026)

MTG sent a third-party UGC video (a man in a car: "I think I have a PhD in starting over ...") and asked to "extract the script ... redo it from
scratch using my HeyGen avatar 6, my voice, my environment/office, my style, pace, no theme music, clean, crystal clear, pure, realistic user
generated, strong closing/ending CTA to my mtgtribe.com/prenet landing page."

- Script: the original's hook and arc in MTG's words, made honest and PRENET-specific (no money words: "I'm not selling you a shortcut"; free to
  join, projects later; "Take ten minutes. See how it works. Then decide for yourself."), then the close: mtgtribe.com/prenet said twice.
- Voice: V3, one request (43 s). Avatar: look 31b9f6af40d5d3878589f987658bcf64 (his office, blazer), engine heygen-avatar-6 (Avatar 6 Pro),
  9:16 1080p, motion prompt "natural, conversational, like talking to a friend on a phone camera".
- Overlay (`ov.html`, `ro.js`, `caps.js` from `words.txt`): word captions (Montserrat 900, white with a black outline, gold key words), and from
  "Go to" (34.45 s) the gold mtgtribe.com/prenet pill with 👉 👈 ☝️ to the last frame (1.5 s hold). No music, no sound effects.
- File: PRENET-UGC-PhD-In-Starting-Over-9x16.mp4 (R2 prenet-media/posts/, public copy bitcoinwealth-media downloads/prenet-posts/).

## Refinement (MTG, 16 Dec 2026: "Premium professional presence")

MTG: camera further back (a medium shot from mid-torso, both hands visible), more of a premium executive office (desk, laptop, accessories),
natural confident gestures, sharp and realistic, branding tasteful. His talking-head look is a close-up, so a new still was made from it with
`create_look_remix` (identity: look 31b9f6af..., prompt: same navy blazer and white tee, seated behind a walnut desk with a silver laptop, a
leather notebook and a small plant, floor-to-ceiling windows with soft city light, dark shelving, 35mm, shallow depth of field; 3 options, the
first was the closest likeness: `mtg-executive-office-look.jpg`). It was animated with `create_video_from_image` from the SAME V3 voice take
(no new voice credits), Avatar 6 Pro, 9:16 1080p, motion prompt "confident executive ... small, smooth, controlled open-hand gestures".
Overlay: the name tag "MTG 👑 | Your Digital Architect" at the top for the first 6 s, captions over the desk (y 1560, Manrope 800, white with a
thin outline, gold key words), the CTA over the desk from 34.45 s (captions off then). File: PRENET-UGC-PhD-Executive-Office-9x16.mp4.
For the next premium videos, use the same still with `create_video_from_image`.

## Version 3 (MTG, 16 Dec 2026: "Not approved, my face looks roundish ... My left hand repeats the same movement way too many times")

Lesson: **never remix MTG's face into a new still** (`create_look_remix` redraws the face: rounder, not his) and **never prompt for hand
gestures** (Avatar 6 loops the same movement). Use his approved look 31b9f6af40d5d3878589f987658bcf64 as it is: 1:1 render, Avatar 6 Pro with
`motion_expressiveness: less` and a calm prompt (hands low, out of frame, no looping gestures), the same V3 take. The 9:16 frame is built by
`comp.sh`: the square in the middle, the ceiling extended 300 px above (his top rows stretched and softened: seamless), and below him a smooth
fade into deep navy (#0a1128, `shade.png`), where the captions and the closing button sit, clear of his face and body. The name tag sits on the
ceiling. File: PRENET-UGC-PhD-Approved-Face-9x16.mp4. The 2nd version (the remixed office still) is not approved: do not reuse it.

## Final build (16 Dec 2026): MTG's real recorded twin

Both earlier versions were rejected: the look remix changed his face, and the approved look stretched into a fake office made no sense.
The final video uses his recorded Motion Look digital twin `a1d6d22228f947aabe42db2775288fd9` (a real recording: his own face and natural
hands, black t-shirt, plain wall), Avatar 6 Pro, 9:16 1080p, the same V3 voice take. No extensions, no fake rooms: the render is full bleed.
- `ov2.html` overlay: name tag 0.4 to 6.4 s; captions over the wall above his head, only the words already spoken (so every line stays
  centred), gold key words, three words a line (`caps.js`); from 34.45 s the gold mtgtribe.com/prenet pill with 👉 👈 ☝️ to the last frame.
- `node ro2.js <dir> 0 1334` renders the overlay frames (30 fps), then:
  `ffmpeg -i avatar4.mp4 -framerate 30 -i of2/o%05d.png -filter_complex "[0:v]fps=30,scale=1080:1920,tpad=stop_mode=clone:stop_duration=1.6,format=rgba[a];[a][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[0:a]apad=pad_dur=1.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[au]" -map "[v]" -map "[au]" -c:v libx264 -crf 17 -c:a aac -b:a 192k -movflags +faststart -t 44.46 out.mp4`
- Result: 44.5 s, -14 LUFS, speech check clean. media.bitcoinwealthpays.com/downloads/prenet-posts/PRENET-UGC-PhD-Motion-9x16.mp4
  (private copy: prenet-media posts/).

## The version to use: his Avatar 6 (16 Dec 2026)

MTG on the recorded-twin build ("What happened to my avatar V6?"): the job is always his HeyGen **Avatar 6** render of his approved look
`31b9f6af40d5d3878589f987658bcf64` (navy blazer, white tee, city office), never the t-shirt Motion Look recording. That render already exists
(`avatar.mp4`, Avatar 6 Pro, 9:16, made in the first take), so the fix cost no credits. Because his head fills the top of the frame, everything
sits on the lower half (`ov3.html`): name tag under his chin (y 1060, first 6 s), captions on a dark navy pill at y 1420, the gold
mtgtribe.com/prenet pill with 👉 👈 ☝️ at y 1300 from "Go to" to the end; all above y 1700, where his hands show now and then.
`node ro3.js <dir> 0 1334`, then the same ffmpeg line with `avatar.mp4` and `of3/`. File: PRENET-UGC-PhD-Avatar6-9x16.mp4 (44.5 s, -14 LUFS).
