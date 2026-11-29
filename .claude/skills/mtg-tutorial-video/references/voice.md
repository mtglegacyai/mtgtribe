# Voice workflow

1. List the lines the part needs (script template). Search `sentences.tsv` in the voice bank for each; reuse what fits.
2. Write the new lines as one tagged script, sentences separated by `<break time="0.6s"/>`, speed 1.0 (tutorials).
3. Check credits (get_current_user) and the voice (get_voice), then one create_speech_without_player request, wav 48 kHz.
   Download the file at once; record the request id, duration and sentence spans.
4. Cut every sentence at the real silence nearest HeyGen's break positions; check each cut with speech-to-text.
5. Measure word times per sentence (faster-whisper word timestamps, proportional fallback) for captions and cues.
6. Add the file (mp3), the tagged text, the spans and words to the voice bank branch, with rows in `sentences.tsv` and the
   README table. Tell MTG the credits used (about 2 per 500 characters).

**Closing track rule (MTG, 8 Nov 2026):** a video longer than 60 seconds gets the full 51.36 s track "They Call Me MTG",
starting 51.36 s before the end, soft under speech (about -14 dB while he speaks) and ending on the last frame; a video of
60 seconds or less gets only its last line ("Let's get this crypto, wherever I go!", 48.38 s to the end of the track)
right after his last word.

**Addresses said right (MTG, 29 Nov 2026):** clickbaitpaysus.com is "clickbait pays us dot com" in every voice script (the
word "us", never the letters "U S"); a copy is "clickbait pays us dot com slash your name". Screens and captions keep
clickbaitpaysus.com.

**Every word to its last sound (MTG, 29 Nov 2026: "right to the last letter"):** cut two neighbouring sentences at ONE
point, the quietest moment between them (never 0.12 s after a measured speech end: soft endings were lost), fade only a
breath that follows 100 ms of quiet after the word, space the lines speech to speech, and measure audio frames in samples.
Then speech-to-text every line (first and last word heard) and check each file ends in silence. The tool and the full
note are in MTG's private studio repo (ClickBaitPays Tutorial 7, `build/recut.py`).
