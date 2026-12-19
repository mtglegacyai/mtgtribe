"""Parity explainer 2: One Question, Two Prices (MTG, 19 Dec 2026: "Let's cook the next video ... hook after hook after hook from start to finish ...
educational ... empowering ... tie everything back to parity ... a strong call to action to my page, mtgtribe.com/parity ... feature Papi ... pop up,
from time to time ... teach people more about what parity is and how it works, and how it takes advantage of the gaps ... compliant with TikTok").

One Leo request (HeyGen "Leo deep (MTG mascot lion)", no pitch shift, word timestamps), every call to action in it: MTG's cut (his address, every
platform, TikTok too), the neutral cut (builders' copies) and the cut for his own page (no address). TikTok-safe words only: no betting words
(bet, odds, wager, gamble), no earning or income words, no "pays" or "wins" for money (a side "settles at one dollar"), no platform names, no
returns or rates. Parity's steps are its own public description (find, match, filter, act; "built to"): never a promise."""
PARAS = [
    ('deep voice', 'One question. Two prices. And a gap most people never see.'),
    ('warm', "Meet Papi. Stay with him to the end, and you'll see the market the way he does."),
    ('serious', "First, a quick reminder. On a prediction market, every question has two sides: YES and NO. When it's over, the right side settles at one dollar. The other settles at zero."),
    ('excited', "Now here's the rule that changes everything. One side always settles at one dollar. So YES plus NO should add up to one dollar. Sixty cents plus forty cents. One dollar. Perfectly balanced."),
    ('serious', "But here's what nobody tells you. There isn't just one market. There are many platforms, and each one has its own crowd of buyers and sellers."),
    ('warm', 'Picture the same loaf of bread in two shops on the same street. Same bread. Different price. Because each shop has its own customers.'),
    ('serious', 'Prediction markets work the same way. The same question can carry two different prices, at the very same moment.'),
    ('excited', "And here's where it gets interesting. Will it rain in Cape Town tomorrow? On Platform A, YES costs forty one cents. On Platform B, NO costs fifty five cents."),
    ('deep voice', 'Add them together. Ninety six cents. For a pair where one side settles at a full dollar.'),
    ('warm', 'That four cent difference is the gap. Hold both sides, and if both platforms settle the same way, the weather no longer matters. Rain or shine, one side settles at one dollar.'),
    ('serious', "Sounds easy? Well, here's the catch: gaps like this are small, and they can close in milliseconds. Thousands of questions. Many platforms. Prices moving every second. No person can watch all of that."),   # retake fix10 (the first take swallowed "Here's the catch")
    ('excited', "And that's exactly what Parity is built for. Here's how it works, in four steps."),
    ('serious', "One. Watch. Parity's technology watches prices across platforms, around the clock."),
    ('serious', 'Two. Match. It finds the same question on different platforms, and checks that both settle by the same rules.'),
    ('serious', 'Three. Check. It filters out the false gaps: the ones that fees, thin trading, or different rules would swallow.'),
    ('excited', 'Four. Act. When a real gap shows up, it takes both sides, fast, before the gap closes.'),
    ('warm', "So this isn't guessing the outcome. It isn't crypto trading either. It's two prices, and the gap between them."),
    ('warm', 'Let the crowd guess the outcome. Papi just watches the gap.'),
    ('deep voice', 'Everybody sees the question. Now, you see the gap.'),
    ('excited', "Want to see Parity's full story, step by step? Go to MTG tribe dot com slash Parity, and see it for yourself!"),             # MTG's cut
    ('excited', "Want to see Parity's full story, step by step? Ask the person who shared this video to show you!"),                       # neutral
    ('excited', "Want to see Parity's full story, step by step? Keep scrolling: it's all right here on this page. And when you're ready, tap any gold Join button!"),   # his page
]
CTA = {'mtg': 19, 'neutral': 20, 'site': 21}
BODY = 19
IPA = {'Parity': '/ˈpærɪtʰiː/'}
import re
def tts_text():
    out = []
    for tag, t in PARAS:
        for w, ipa in IPA.items(): t = re.sub(rf'\b{w}\b', f'<pron ipa="{ipa}">{w}</pron>', t)
        out.append(f'[{tag}] {t}')
    return '\n\n'.join(out)
if __name__ == '__main__':
    import json, sys
    print(tts_text() if 'tts' in sys.argv else json.dumps({'words': sum(len(t.split()) for _, t in PARAS[:BODY]) + len(PARAS[19][1].split()), 'chars': len(tts_text())}))
