"""PRENET promo 1 (explainer kit, episode 7): "130,000+ In 24 Days. Still In Prelaunch." (MTG, 16 Dec 2026: "let's cook another fresh, hot,
compelling promo video"). An invitation (mtg-promo-video skill): the hook is PRENET's own announcement (130,000+ members in 24 days, 232
countries, still in prelaunch: PRENET's poster, 14 Dec 2026), "you're not late, you're early", free now and projects later (NEX planned
for the new year: the back office says Q4 2026 to Q1 2027, so no exact date), three things the live presentation shows, the daily Zoom at
11:00 AM South Africa time (10 AM Nigeria, 12 noon Kenya; MTG's preferred session), an honest line, then mtgtribe.com/prenet twice and the
group once (the Zoom link lives in the group). Spoken "Prenet" and "Nex"; no income, money, team or invite words (TikTok safe)."""
PARAS = [
    ('hook', "Over one hundred and thirty thousand people, in just twenty four days. And Prenet is still in prelaunch."),
    ('me', "Hi, I'm MTG, Your Digital Architect. If you think you're too late, you're not. You're early."),
    ('free', "Prenet is free to join. You claim your place now, and the projects come later. The first one, Nex Generation Systems, is planned for the new year."),
    ('three', "So come to my live presentation, and see three things. One, what Prenet really is. Two, how your free place works. Three, what's coming next."),
    ('when', "It's on Zoom every day, at eleven A M South Africa time. That's ten A M in Nigeria, and twelve noon in Kenya."),
    ('honest', "No pressure, no promises. Learn first, then decide for yourself."),
    ('cta1', "Claim your free place first, at MTG tribe dot com slash Prenet."),
    ('group', "Then join my WhatsApp group at MTG tribe dot com slash group, for the Zoom link."),
    ('cta2', "Send this to someone who should be there. See you on Zoom! MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invit', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash']
import re
hits = [b for b in BANNED if re.search(r'\b' + b, TTS_TEXT.lower())]
assert not hits, hits
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
