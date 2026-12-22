"""PRENET promo 3 (explainer kit, episode 9): "What Does Prelaunch Actually Mean?" (MTG, 18 Dec 2026: "Let's [cook] another educational promo
video right now"). Educational promo on the question people search ("prenet prelaunch"): one everyday picture (a concert: the gates open
hours before the music, the early ones get the front rows; never taxis), mapped back to PRENET (doors open, projects later, free to walk
in), PRENET's own numbers from its poster of 18 Dec 2026 (140,000+ members in 27 days, 233 countries and territories, still in prelaunch),
the placement fact (everyone who joins after you is placed after you), projects are opt-in (NEX Generation Systems first), an honest line,
mtgtribe.com/prenet twice and the group once. Spoken "Prenet" and "Nex"; no income, money, team or invite words (TikTok safe)."""
PARAS = [
    ('hook', "Prenet says it's still in prelaunch. But what does prelaunch actually mean? And why did over one hundred and forty thousand people join before it even launched?"),
    ('me', "Hi, I'm MTG, Your Digital Architect. Let me explain it in one minute."),
    ('show', "Think of a big concert. The gates open hours before the music starts. The people who walk in early get the front rows. The people who arrive when the music starts, stand at the back."),
    ('map', "That's prelaunch. The doors are open, the projects haven't started yet, and you can walk in right now, for free."),
    ('num', "In just twenty seven days, over one hundred and forty thousand people walked in, from two hundred and thirty three countries and territories."),
    ('line', "And here's the part most people miss. Everyone who joins after you is placed after you. So the earlier you arrive, the more people come in behind you."),
    ('opt', "When the projects open, starting with Nex Generation Systems, you choose which ones to join. Nothing is forced."),
    ('honest', "No promises, no pressure. Registration is free. Learn first, then decide."),
    ('cta1', "Claim your free place now, at MTG tribe dot com slash Prenet."),
    ('group', "Then join my WhatsApp group at MTG tribe dot com slash group, for the daily Zoom presentations."),
    ('cta2', "The doors are open. Walk in early. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invit', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash']
import re
hits = [b for b in BANNED if re.search(r'\b' + b, TTS_TEXT.lower())]
assert not hits, hits
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
