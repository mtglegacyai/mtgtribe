"""PRENET promo 4 (explainer kit, episode 10): "150,000+ In 30 Days. Final Phase Of Prelaunch." (MTG, 21 Dec 2026: "Craft a new promotional
video based on this announcement"). PRENET's own announcement and poster (21 Dec 2026): over 150,000 members in 30 days, 235 countries and
territories, still in prelaunch, "now entering the final phase of our pre-launch", new videos coming that members can personalize and share,
a Christmas video in several languages. First promo under the living-characters rule (CLAUDE.md, 18 Dec 2026): little people walk in, line up,
hop and wave; nothing is a dot. Spoken "Prenet"; no income, money, team or invite words (TikTok safe); no dates or fake urgency."""
PARAS = [
    ('hook', "One hundred and fifty thousand people. In just thirty days. And Prenet hasn't even launched yet."),
    ('me', "Hi, I'm MTG, Your Digital Architect, with the latest news from Prenet."),
    ('num', "Prenet just announced over one hundred and fifty thousand members, from two hundred and thirty five countries and territories, in its very first month."),
    ('final', "And here's the big one. Prenet says it is now entering the final phase of its prelaunch."),
    ('mean', "Prelaunch means the doors are open, before the projects start. Registration is free, and everyone who joins after you is placed after you."),
    ('coming', "And more is coming. New videos that explain Prenet in a simple way, that you'll be able to personalize and share with your own contacts. Plus a special Christmas video, in several languages."),
    ('gift', "So this festive season, give yourself a gift that costs nothing. Your free place in Prenet."),
    ('honest', "No pressure, no promises. Learn first, then decide."),
    ('cta1', "Claim your free place now, at MTG tribe dot com slash Prenet."),
    ('group', "Then join my WhatsApp group at MTG tribe dot com slash group, for the daily Zoom presentations."),
    ('cta2', "The final phase has started. Don't watch from outside. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invit', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash']
import re
hits = [b for b in BANNED if re.search(r'\b' + b, TTS_TEXT.lower())]
assert not hits, hits
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
