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
