"""PRENET explainer 3: "The 4 Sleeping Giants" (MTG, 6 Dec 2026: "let's craft a new explainer video"). From PRENET's roadmap slide
(5 Dec 2026, the guide's #next section): Phase 1 Matrix with NEX Generation Systems, Phase 2 Unilevel with AURIVA, Phase 3 Powerline with
PAIOS, Phase 4 Binary with a future project; the structures grow with every new person; each project is opt-in. The picture: four lamps
plugged in before the power is switched on (fresh, universal; never taxis). Spoken "Prenet", "Nex" (NEX was spelled out letter by letter), "Auriva" and "Paios" so V3 reads them as words;
captions and graphics show PRENET, AURIVA and PAIOS. No income talk."""
PARAS = [
    ('hook', "Prenet has four sleeping giants. And if you're registered, you're already placed in all four."),
    ('what', "They're your four team structures: the Matrix, the Unilevel, the Powerline, and the Binary. Right now they're asleep, but they keep growing with every new person who joins."),
    ('lamps', "Think of four lamps, plugged in before the power is switched on. When the power comes, they light up."),
    ('phases', "Phase one wakes the Matrix, with Nex Generation Systems. Phase two wakes the Unilevel, with Auriva. Phase three wakes the Powerline, with Paios. And phase four wakes the Binary, with a project still to come."),
    ('proof', "Each project is opt-in, and over one hundred thousand people are already in."),
    ('cta1', "Get your four giants free, at MTG tribe dot com slash Prenet."),
    ('group', "And join my WhatsApp group at MTG tribe dot com slash group, for Prenet updates, Zoom trainings, and my other income streams."),
    ('cta2', "Plug in before the power comes on. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words')
