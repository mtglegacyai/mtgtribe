"""PRENET explainer 6: "Financial Advice? Here's What It Actually Is" (MTG, 14 Dec 2026: "the word financial advice is trending ...
we are not going to be giving any financial advice ... educate around financial advice without giving financial advice, and tie
everything back to Prenet ... cook one of the best videos ever"). The lesson: financial advice is a personal recommendation from a licensed
adviser (a doctor's prescription with your name on it); education is a recipe book anyone can read; the smart move is learning, then
deciding yourself. PRENET is not financial advice and not an investment (free, nothing to buy), and its first project's University teaches
by doing, with trading education practised on virtual funds (PRENET's presentation, 13 Dec 2026). Numbers: back office 12 Dec 2026.
Spoken "Prenet" and "Nex"; no income, money, profit or team words (TikTok safe)."""
PARAS = [
    ('hook', "Everyone wants financial advice. But do you know what financial advice actually is?"),
    ('what', "Financial advice is a personal recommendation about your finances, from a licensed adviser who knows your situation. Like a prescription from a doctor, with your name on it."),
    ('edu', "Education is different. It's like a recipe book. Anyone can read it, learn from it, and decide for themselves."),
    ('smart', "So the smart move isn't chasing tips from strangers online. It's learning how things work, then making your own decisions."),
    ('prenet', "That's why I like Prenet. It's not financial advice, and it's not an investment. Registering is free, and there's nothing to buy."),
    ('nex', "And its first project, Nex Generation Systems, is building a university where you learn by doing. Artificial intelligence, blockchain, and trading education, practised with virtual funds, so nothing real is at stake."),
    ('proof', "Over one hundred and twenty four thousand people, in two hundred and thirty two countries, are already building the community first."),
    ('cta1', "Claim your free place at MTG tribe dot com slash Prenet."),
    ('group', "And join my WhatsApp group at MTG tribe dot com slash group, for Prenet updates and the daily live presentations."),
    ('cta2', "Learn first, then decide. This is education, not financial advice. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invite', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash']
import re
hits = [b for b in BANNED if re.search(r'\b' + b, TTS_TEXT.lower())]   # word starts, so 'learn' is not 'earn'
assert not hits, hits
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words')
