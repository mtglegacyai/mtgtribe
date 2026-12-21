"""PRENET promo 2 (explainer kit, episode 8): "What's Your Excuse?" (MTG, 17 Dec 2026: "hard-hitting ... sting like a bee ... my face
... serious ... ask each and every single question very seriously"). For people who have seen his PRENET videos, know it is free, and still
have not claimed their free place. MTG's questions, kept sharp and TikTok safe: no mocking of disabled people (his "amputated thumbs,
can't read, can't hear" becomes "you can read these words, you can hear my voice"), no income, money, team or invite words, no income promises.
Facts: free to register (not one cent), over 135,000 members (MTG, 17 Dec 2026), his free page offer to the group: one form out of almost
one hundred people. CTA: mtgtribe.com/prenet (name, email, then the free PRENET account), the group for the daily Zoom calls and trainings."""
PARAS = [
    ('hook', "You've seen my Prenet videos. You know it's free. So why haven't you claimed your place yet?"),
    ('me', "I'm MTG. Today, I'm not smiling. Today, I'm asking you straight."),
    ('email', "Is it because you don't have an email address? A Gmail address is free. Ask me in the group, and I'll help you make one."),
    ('thumbs', "Are your thumbs too tired to type your own name? You can read these words. You can hear my voice. So it's not your eyes. And it's not your ears."),
    ('busy', "Are you too busy? Busy with what, exactly? Too busy to spend three minutes on something free?"),
    ('scroll', "Scrolling. Laughing at videos. Watching other people live their lives. Is that so important, that you'll let over one hundred and thirty five thousand people take their place before you? Many of them heard about Prenet long after you did."),
    ('rich', "Or are you so comfortable, so important, that one free place is beneath you? Are you bigger than your own dreams?"),
    ('cost', "Is it the cost? There is no cost. Registration is free. Not one dollar. Not one cent. So what's the excuse?"),
    ('like', "Is it me? You don't have to like me to join Prenet. And if you already joined under someone else, good. That's all I wanted. Just be in."),
    ('page', "Yesterday, I offered every Prenet member in my WhatsApp group a free page of their own. A page I normally charge for. Almost one hundred people in that group. Do you know how many filled in the form? One. One person."),
    ('lazy', "So let me ask you the hard question. Is it laziness? Too lazy to type a name and an email, and tap one button?"),
    ('later', "Or will you only take it seriously once it stops being free? Because then, the excuse will be, I can't afford it."),
    ('truth', "Here's the truth. That's not a reason. That's an excuse. And excuses don't build anything."),
    ('cta1', "So here's what you do, today. Go to MTG tribe dot com slash Prenet. Type your name and your email, tap the button, and create your free Prenet account."),
    ('group', "Then join my WhatsApp group at MTG tribe dot com slash group, for the daily Zoom calls and trainings."),
    ('cta2', "No more excuses. Claim your place today. MTG tribe dot com slash Prenet."),
]
TTS_TEXT = '\n\n'.join(t for _, t in PARAS)
BANNED = ['earn', 'income', 'money', 'paid', 'referral', 'downline', 'spillover', 'invit', 'matrix', 'binary', 'unilevel', 'team', 'recruit', 'profit', 'cash']
import re
hits = [b for b in BANNED if re.search(r'\b' + b, TTS_TEXT.lower())]
assert not hits, hits
assert '—' not in TTS_TEXT and '–' not in TTS_TEXT
if __name__ == '__main__': print(TTS_TEXT); print(len(TTS_TEXT.split()), 'words', len(TTS_TEXT), 'chars')
