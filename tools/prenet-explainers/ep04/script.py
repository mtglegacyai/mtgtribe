"""PRENET explainer 4: "64,863 People Joined After Me" (MTG, 7 Dec 2026: "capture their attention ... the advantages of getting started and
registering right now before even the first program or company launches ... more powerful, more punchy ... You the judge").
Built on explainers 1 to 3 (community first, never start from zero, the 4 Sleeping Giants): this one is about TIMING. True, dated proof
from MTG's own back office (tools/prenet/BACKOFFICE.md): he registered on 22 Nov 2026 and by 3 Dec 2026 64,863 people had joined PRENET
after him (his "Joined After Me", the Global Line), said as people, never money. PRENET's milestone: 100,000+ in 14 days (thousands a day).
Still pre-launch: Phase 1 (NEX Generation Systems) has not launched. The picture: taking a number at a busy bakery (fresh, universal;
never taxis). Spoken "Prenet" so V3 says it as one word. No income talk."""
PARAS = [
    ('hook', "Sixty-four thousand, eight hundred and sixty-three people joined Prenet after me, in just eleven days. And every one of them is in my line."),
    ('what', "Prenet's Global Line is every member in the world, in the order they registered. Everyone who joins after you, is in your line."),
    ('ticket', "It's like taking a number at a busy bakery. Your number never changes, and everyone who walks in after you gets a higher one."),
    ('now', "And Prenet is still in pre-launch. The first project hasn't even launched yet, and thousands join every single day."),
    ('free', "It's free, it takes two minutes, and every project is opt-in."),
    ('cta1', "Take your number now, at MTG tribe dot com slash Prenet."),
    ('group', "And join my WhatsApp group at MTG tribe dot com slash group, for Prenet updates and Zoom trainings."),
    ('cta2', "Every day you wait, your number gets bigger. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words')
