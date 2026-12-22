"""PRENET explainer 2: "Why do you have to start from zero every time?" (MTG, 5 Dec 2026: "let's cook the next explainer video").
The picture: a phone that deletes every contact each time you upgrade (fresh, universal; never taxis). Facts from PRENET's own
material (tools/prenet/BACKOFFICE.md, "The Principle"): built structures are transferred and fully preserved, and the PRENET account
becomes the one login for all partner projects. 100,000+ members in 14 days: PRENET's milestone, 4 Dec 2026. Spoken "Prenet" so V3
says it as one word; captions and graphics show PRENET. No income talk."""
PARAS = [
    ('hook', "Why do you have to start from zero, every single time?"),
    ('old', "You join a new company and build a team for months. Then it closes, or you move on, and your team is gone. Back to zero."),
    ('phone', "It's like a phone that deletes all your contacts every time you upgrade."),
    ('flip', "Prenet fixes that. You build your network once, in four team structures. When new projects launch, your structure moves with you, fully preserved, with one Prenet login."),
    ('proof', "That's why over one hundred thousand people joined in just fourteen days."),
    ('cta1', "Stop starting from zero. Claim your free place at MTG tribe dot com slash Prenet."),
    ('group', "And join my WhatsApp group at MTG tribe dot com slash group, for Prenet updates, Zoom trainings, and my other income streams."),
    ('cta2', "Build once, and take it with you. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words')
