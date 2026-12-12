"""PRENET short 3: "What's The Catch?" (MTG, 12 Dec 2026: "make it convert ... I need to get signups ... Strong call to actions, and just make
them take action"; approved script, "Yes"). The objection every curious visitor still has ("free? what's the catch?"), answered in three
questions, then the real 20-second flow on mtgtribe.com/prenet (Claim My Free Place, three boxes, You're In, PRENET's registration with MTG as
sponsor), the turn (every day you wait, thousands claim their place before you), proof and one action. TikTok-safe and Meta-safe from the
first word (script checks the banned words). Numbers: tools/prenet/BACKOFFICE.md, 9 Dec 2026 (115,356 members; 85,440 in 17 days: about 5,000
a day). Spoken "Prenet", "MTG tribe dot com slash Prenet"."""
PARAS = [
    ('hook', "Free? Okay. So what's the catch?"),
    ('trust', "That's exactly what I asked, before I joined Prenet. So let me answer the three questions everyone asks me."),
    ('q1', "Question one. Do I have to pay anything? No. No card. No starter pack. Nothing to buy. Registration is free."),
    ('q2', "Question two. What do I have to give? Your first name, your email, and your WhatsApp number. That's it. Twenty seconds."),
    ('q3', "Question three. What happens after I tap the button? Watch this."),
    ('flow', "You tap Claim My Free Place. You fill in three boxes. You see: You're in. And Prenet's registration opens, with me as your sponsor, so you're never on your own."),
    ('turn', "So the real question isn't what's the catch. It's this: every day you wait, thousands of people claim their place before you."),
    ('proof', "Over one hundred and fifteen thousand people already did. And about five thousand more join every single day."),
    ('loop', "What is Prenet building, and what's coming first? I show you everything at MTG tribe dot com slash Prenet."),
    ('quote', "Build once. Connect to what's next."),
    ('cta', "So, no catch. Just a choice. Claim your free place now. MTG tribe dot com slash Prenet. It takes twenty seconds."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invited', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash']
assert not [b for b in BANNED if b in TTS_TEXT.lower()], [b for b in BANNED if b in TTS_TEXT.lower()]
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
