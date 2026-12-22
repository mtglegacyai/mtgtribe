"""PRENET short 2: "I Just Got Promoted" (MTG, 9 Dec 2026: "I thought you'd create a shorts video similar to the first one ... but this new
with the new updates as per my screenshots"). The Short 1 format (tools/prenet-shorts/ep01: MTG on camera, V3 voice, every element on its word)
with a new story and new proof, TikTok-safe from the first word (no money, no recruiting or team words, no structure names).
Facts from MTG's screenshots of 9 Dec 2026 (tools/prenet/BACKOFFICE.md, "Latest numbers"): main rank Leader, level 4 of 13 (Fusor, Starter,
Builder, Leader; Builder on 3 Dec); next Diamond; 85,440 joined PRENET after him since 22 Nov 2026 (16.6 days: about 5,000 a day); global
members 92,937 on 3 Dec and 115,356 on 9 Dec. The guide's "What Are The PRENET Ranks?" answers the tease. Spoken "Prenet", "MTG tribe dot com slash Prenet"."""
PARAS = [
    ('hook', "I just got promoted. No boss. No interview. And it didn't cost me a thing."),
    ('rank', "Meet my new rank in Prenet. Leader. Level four, out of thirteen."),
    ('climb', "Fusor. Starter. Builder. Leader. Four levels, in seventeen days."),
    ('proof', "And this is straight from my back office, today."),
    ('what', "Quick reminder. Prenet is a free community that builds its network before its projects launch. And a rank is simply recognition inside Prenet."),
    ('me', "Now look at this. Since the day I joined, eighty-five thousand, four hundred and forty people joined Prenet after me. That's about five thousand people, every single day."),
    ('growth', "Six days ago, Prenet had ninety-two thousand members. Today? Over one hundred and fifteen thousand."),
    ('next', "So what's next for me? Diamond. Level five. Then Titan, Supreme, Architect, Legend, all the way up to Apex."),
    ('tease', "What does each of the thirteen ranks take? And what are the three careers behind them? I show you all of it at MTG tribe dot com slash Prenet."),
    ('early', "Everyone starts at level one. Me too, seventeen days ago. The sooner you start, the sooner you climb."),
    ('quote', "Build once. Connect to what's next."),
    ('cta', "Claim your free place, and start your climb today. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invited', 'matrix', 'binary', 'unilevel', 'team', 'recruit']
assert not [b for b in BANNED if b in TTS_TEXT.lower()], [b for b in BANNED if b in TTS_TEXT.lower()]
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
