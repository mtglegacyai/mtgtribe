"""PRENET explainer 5: "Is PRENET Really Free?" (MTG, 13 Dec 2026: "Let's cook another explainer video", then "Where's the video?").
The objection people raise most, answered honestly: registering is free (no purchase), PRENET sells nothing itself, the community comes
first and the projects later, each one opt-in with its own terms. The picture: a shopping mall, free to walk in, each shop with its own
prices (fresh, universal; never taxis). Numbers from MTG's back office, 12 Dec 2026 (tools/prenet/BACKOFFICE.md): over 124,000 members,
232 countries. Spoken "Prenet" and "Nex" so V3 reads them as words; captions and graphics show PRENET and NEX. No income talk, TikTok safe."""
PARAS = [
    ('hook', "Free? Then why did the last free opportunity end on a payment page?"),
    ('pain', "You've seen it. Free sign-up, then a starter pack, then a monthly fee. So when people hear Prenet is free, they get suspicious. Fair enough."),
    ('truth', "Here's the honest answer. Registering with Prenet is free. No purchase, no starter pack. You only need an invitation link."),
    ('why', "Why? Because Prenet sells nothing itself. It builds the community first. The projects come later."),
    ('mall', "Think of a shopping mall. Walking in is free. Each shop has its own prices, and you only walk into the shops you choose."),
    ('shops', "That's Prenet. The mall is free. Projects like Nex Generation Systems are the shops, and each one opens only if you opt in."),
    ('proof', "Over one hundred and twenty four thousand people, in two hundred and thirty two countries, have already walked in."),
    ('cta1', "Claim your free place at MTG tribe dot com slash Prenet."),
    ('group', "And join my WhatsApp group at MTG tribe dot com slash group, for Prenet updates and the daily live presentations."),
    ('cta2', "The doors are open, and it costs nothing to walk in. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words')
