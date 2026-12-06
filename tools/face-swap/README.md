# Put MTG in place of someone in a video, nothing else changed (MTG, 6 Dec 2026)

MTG: "Replace that guy with my avatar. Only replace him, nothing else. Then put my URL: mtgtribe.com where it will look clean."
1. Cut the video into parts of 5 to 15 seconds at pauses (HeyGen's recast limit).
2. HeyGen `create_video_remix`, mode recast, with a clear portrait of MTG (a frame of his blazer avatar) and the person described by
   position and clothing. Recast swaps the face, hair and skin, but it also DROPS or GARBLES burned-in captions, stickers and logos,
   and can invent people in the background.
3. So only the person is taken from the recast: `align.py` measures the recast's small shift and stretch against the original (ECC),
   `comp.py` composites per frame: the changed pixels around the person from the recast, every caption, sticker, logo and the rest
   of the picture from the original (protected), the original sound, and the mtgtribe.com pill in the calmest corner.
First use: the "Leadership tip of the day" video, 26 s, two recast parts, MTG-Leadership-Tip.mp4.
