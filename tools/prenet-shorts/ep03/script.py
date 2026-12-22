"""PRENET short 3, version 2: "Late Again?" (MTG, 12 Dec 2026). Version 1 ("What's The Catch?") was rejected: "no educational topic ... very
weak, not compelling ... no pain points, no FOMO, no scarcity ... Do 100x better than that, while always making sure that TikTok is not going to
delete my videos." Version 2 opens on a pain everyone knows (arriving late), teaches one idea with MTG's everyday picture (a bus at its first stop:
your place is saved in the order you joined, everyone after you lines up behind you) and says where the picture stops, then true FOMO and
scarcity from his numbers: 115,356 on 9 Dec, 122,929 on 12 Dec 06:14 (MTG: "call it over 123,000"), so nearly 8,000 in 3 days; a place cannot
be reserved or moved up; pre-launch happens once. TikTok-safe (the banned words are checked; no "no matter who brought them").
Spoken "Prenet", "MTG tribe dot com slash Prenet"."""
PARAS = [
    ('hook', "Have you ever found out about something big, only after everyone else got there first?"),
    ('pain', "The best seats, gone. The front of the line, full. And all you hear is: you should have been here earlier."),
    ('promise', "Today I'll show you how to be early, for once. In sixty seconds."),
    ('what', "Prenet is a free global community, built before its projects launch. Think of a bus at its very first stop."),
    ('bus', "Get on at the first stop, and you pick your seat. Get on at the last stop, and you stand at the back."),
    ('line', "Prenet works the same way. When you register, your place is saved, in the order you joined. Everyone who registers after you, from any country, lines up behind you."),
    ('stop', "And here's where the bus picture stops. On a bus, the seats run out. In Prenet, the line just keeps growing behind you."),
    ('proof', "Three days ago, Prenet had one hundred and fifteen thousand members. Today, over one hundred and twenty-three thousand. That's nearly eight thousand people, in just three days."),
    ('fomo', "And here's the part nobody tells you. Your place can't be reserved, and you can't move up the line later. Every hour you wait, more people step in front of you."),
    ('now', "Right now, Prenet is still in pre-launch. No project is open yet. And this moment, before the first launch, only happens once."),
    ('easy', "It's free. No card. Nothing to buy. Twenty seconds."),
    ('loop', "What's launching first? And how long is the line already? I show you everything at MTG tribe dot com slash Prenet."),
    ('cta', "So, front of the line, or back of the line? The choice is yours, but the line won't wait. Claim your free place now, at MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invite', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash', 'brought']
assert not [b for b in BANNED if b in TTS_TEXT.lower()], [b for b in BANNED if b in TTS_TEXT.lower()]
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
