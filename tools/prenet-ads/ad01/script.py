"""PRENET ad 1: "You're Still Early" (MTG, 9 Dec 2026: "a 15 to 30 seconds long video ... optimized for conversions when it is run as an ad
... the strongest hook ... drives traffic to mtgtribe.com/prenet ... at least 1,000 people registered directly under me by 31st of January 2027
... make sure that Facebook is going to approve it ... clean ... no unnecessary fluff").
Built for Meta: the hook in the first second, one idea per line, one action. Every key element sits in the Reels safe zone (y 270 to 1250 on
1080 x 1920) and inside the Feed's 4:5 crop (y 285 to 1635). Meta-safe: no income or money words, no pay-plan names, no claims about the viewer's
personal situation, no fake urgency (the urgency is true: thousands join every day, 92,937 on 3 Dec to 115,356 on 9 Dec 2026).
Facts: tools/prenet/BACKOFFICE.md (9 Dec 2026); the Global Line ("everyone who joins after you") is PRENET's own wording; the form takes about 20 seconds."""
PARAS = [
    ('hook', "You're still early. But not for long."),
    ('proof', "Over one hundred and fifteen thousand people have already claimed a free place in Prenet. And thousands more join every single day."),
    ('what', "Prenet builds the community first. The projects, like AI tools, come later."),
    ('line', "And everyone who joins after you, lines up behind you."),
    ('cta', "It's free, and it takes twenty seconds. Claim your free place now, at MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
BANNED = ['earn', 'income', 'money', 'paid', 'profit', 'referral', 'downline', 'spillover', 'invited', 'matrix', 'binary', 'unilevel', 'recruit', 'rich', 'guarantee']
assert not [b for b in BANNED if b in TTS_TEXT.lower()], [b for b in BANNED if b in TTS_TEXT.lower()]
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words')
