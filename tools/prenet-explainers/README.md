# PRENET explainers: one short video a day (MTG, 4 Dec 2026)

MTG: "I really love the Bitcoin update video you just created ... create explainer videos for prenet ... choose a topic from the
beginning, and just each and every single day, you churn out one video that will explain a topic. It mustn't be longer than a minute
... use that avatar ... start from the basics ... make examples of other programs ... bring it back to prenet and position prenet as the
best idea ... call to actions must be strong ... register for free, and position themselves." He wants each one "clean ... crystal clear
... educational ... regardless of their age ... level of education ... bad or good experiences", in his voice.

These are different from the voiceless daily posts in `tools/prenet-posts/`: MTG on camera, his voice, one topic explained.

## The format (episode 1 is the reference)

- **15 to 60 seconds.** One idea, one everyday picture (never taxis), where the picture stops when it matters, back to PRENET, the CTA.
- **MTG on camera:** HeyGen look "MTG Blazer Profile (talking head)" `31b9f6af40d5d3878589f987658bcf64` (the look of the Friday Bitcoin
  update MTG loved), `create_video_from_avatar` with the voice file as `audioUrl` (the full URL), 1:1, 1080p. **One square render makes
  both sizes:** 9:16 (1080 x 1920: TikTok, Reels, Shorts, WhatsApp status) and 16:9 (1920 x 1080: YouTube).
- **Voice:** MTG Master Voice V3 only (`65f1b9ff3f1e418496de5715a801e7dd`), no model or engine override, no break tags, one paragraph
  per pause, with word times. Write **"Prenet"** in the spoken text so V3 says it as one word (captions and graphics show PRENET).
  Credits per episode: one speech request plus one avatar render (about 50 s). Ask MTG before spending.
- **The calls to action (MTG):** say **mtgtribe.com/prenet at least twice**, the **WhatsApp group mtgtribe.com/group once** (PRENET
  updates, Zoom trainings, his other income streams). Each address is big on screen the moment he says it, and **both stay on screen
  together to the last frame**, mtgtribe.com/prenet first and larger. The small `mtgtribe.com/prenet` pill sits in the header until the
  big addresses take over.
- **PRENET's rules** (`tools/prenet/BACKOFFICE.md`): free, early position, structure, community, what opens later. Never income,
  earnings, returns or money amounts about PRENET. Member count: PRENET announced 100,000+ members (14 days, 229 countries) on
  4 Dec 2026, so new episodes say "over one hundred thousand" (episode 1's voice says "close to", recorded the day before). Never other members' names.
- **Look:** PRENET's navy, blue and gold, **MTG in a gold circle with good headroom** (MTG, 4 Dec 2026: "my avatar to be in a circle, not in a
  rectangle ... create a good headroom"; his name tag sits on the ring's top), a drifting network behind, word captions (gold key words,
  addresses as gold pills), one scene per idea, the first frame shows the whole hook (it is the preview). Vertical graphics stay inside
  x 80 to 960 and above y 1620, clear of the TikTok and Reels buttons and captions.
- **Sound:** his voice at -16 LUFS, his theme "They Call Me MTG" in full at -29 LUFS ending on the last frame (+3 dB after his last word),
  the four signature sounds on the cues, master -14 LUFS. MTG never says "Let's Get This Crypto!" in his voice: the end card shows it
  while the song sings it.
- **Living characters, never plain dots (MTG, 18 Dec 2026, after promo 3):** people are small people walking in, hopping and taking their
  seats; animals, birds, trees, rain as themselves, moving on their word. See `.claude/CLAUDE.md`, "living characters".
- **Thumbnails and the posting pack come after MTG approves the video** (MTG: "Don't do the thumbnails yet").

## Build (per episode, `epNN/`)

1. `script.py`: the paragraphs. Send `TTS_TEXT` to V3 with word timestamps; save the result as `voice.json` (`{"words": [[w, a, b], ...]}`)
   and the audio as `voice.wav` in a build folder outside the repo.
2. Avatar render from the same audio; download `avatar.mp4` to the build folder.
3. Build folder `stage/`: `stage.html`, the fonts (Anton, Manrope, Montserrat 900), `prenet-logo.webp` (`prenet/img/prenet-logo-352.webp`),
   `mtg-tribe-logo.webp` (`mint/img/mtg-tribe-logo-192.webp`), avatar frames from `bash frames.sh avatar.mp4 stage/av` (30 fps, with
   160 px of the room's ceiling extended above his head: HeyGen's square render leaves almost no headroom).
4. `python3 gen_tl.py voice.json stage <avatar frames>`: timeline and captions (it stops if the voice does not match the script).
5. `python3 mix.py <build>` (needs `theme.mp3` in the build folder: MTG's song, never in the repo).
6. Serve the build folder on port 8799, `node render.js v|h test t1,t2 out` to look, then `range` for every frame; x264 CRF 18 with `mix.wav`.
7. QA: listen-check with speech to text, frames at full size and phone size, no dashes, no private data, addresses correct.

Finished videos go to the private R2 bucket `prenet-media`, folder `explainers/`, once MTG approves.

## The series, basics first (proposed 4 Dec 2026; MTG picks and reorders)

1. **Build Your Team Before The Opportunity Launches** (what PRENET is: community first, projects later). Made 4 Dec 2026, 52 s.
2. Why does everyone start from zero every time? (the old way, program after program; PRENET keeps what you build)
3. What is a pre-launch, and why does early matter?
4. The Global Line: everyone who joins after you
5. What is a matrix? (3 x 3)
6. What is a unilevel?
7. What is a binary, left and right?
8. What is spillover? (a real, dated example from MTG's back office)
9. Is PRENET an investment? What it is, and what it is not
10. What are projects, and why opt-in matters (one login for everything)
11. Is PRENET really free? (registration is free; projects may have their own terms)
12. How to claim your free place, step by step

Made after the list:
5. **Is PRENET Really Free?** (made 13 Dec 2026, about 67 s, MTG: "Let's cook another explainer video"): the doubt people raise most, answered honestly (registration free, no purchase, PRENET sells nothing itself, community first, projects later and opt-in); the picture: a shopping mall, free to walk in, each shop with its own prices; over 124,000 members in 232 countries (back office, 12 Dec 2026). `ep05/`.
6. **Financial Advice? Here's What It Actually Is** (made 14 Dec 2026, 1:18, approved by MTG the same day; it rides the trending "financial advice" search): advice is a personal prescription from a licensed adviser, education a recipe book anyone can read; learn first, then decide; PRENET is not financial advice and not an investment, and NEX University teaches by doing (virtual funds). `ep06/`, thumbnails and posting pack (five financial-advice hashtags) in `ep06/thumbs/` and `ep06/POSTING-PACK.txt`.
7. **Promo 1: 130,000+ In 24 Days. Still In Prelaunch.** (made 16 Dec 2026, 1:02, approved by MTG the same day; mtg-promo-video skill): PRENET's own 130,000+ announcement as the hook, "you're not late, you're early", free now and projects later (NEX "planned for the new year": the back office says Q4 2026 to Q1 2027), three things the live presentation shows, the daily Zoom at 11:00 AM South Africa time (10 AM Nigeria, 12 noon Kenya), step 1 mtgtribe.com/prenet, step 2 the group for the Zoom link. `ep07/`, thumbnails and posting pack in `ep07/thumbs/` and `ep07/POSTING-PACK.txt`.
8. **Promo 2: What's Your Excuse?** (made 17 Dec 2026, 1:59; MTG: "hard-hitting ... sting like a bee ... my face ... that serious ... I don't want to smile"): for people who have seen his PRENET videos, know it is free, and still have not claimed their place. One straight question per scene (email, tired thumbs, too busy, scrolling while 135,000+ took their place, too important, the cost, "is it me?", the free page offer: one form out of almost 100, laziness, "only serious when it stops being free?", "not a reason, an excuse"), then mtgtribe.com/prenet (name, email, button, free account) and the group for the daily Zoom calls and trainings. His "amputated thumbs, can't read, can't hear" lines became "you can read these words, you can hear my voice: not your eyes, not your ears" (no mocking of disabled people, TikTok safe). `ep08/`.
   **The serious face:** Avatar 6 smiles on its own, even with `motion_expressiveness: less` and a stern motion prompt (it grinned on the closing lines). **Avatar III** (`engine: avatar_iii`) on look 31b9 keeps his face straight for the whole video: use it whenever MTG wants a serious face. Smiles are found with `face_landmarker` blendshapes (mouthSmile) plus a look at the peak frames (`tools/prenet-explainers/ep08/README.md`).
   The V3 take had a stray "A" sound in a pause (32.9 s): `cut_frames.py` cuts 0.6 s from the voice and the avatar frames together.
9. **Promo 3: What Does Prelaunch Actually Mean?** (made 18 Dec 2026, 1:15): the concert picture (gates open early, early ones get the front rows), "that's prelaunch" (doors open, projects later, walk in free), PRENET's 140,000+ in 27 days and 233 countries (its poster of 18 Dec), "everyone who joins after you is placed after you", projects opt-in (NEX first), honest line, the two addresses. **First promo made in three sizes, 4:5 for his WhatsApp status.** `ep09/`.
   **Since 13 Dec 2026 "cook a video" means make it at once (MTG: "Don't ask me questions"): pick the topic, spend the usual credits, deliver.**
