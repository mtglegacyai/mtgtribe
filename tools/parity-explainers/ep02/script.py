"""Parity explainer 2, the remake: How Parity Finds The Gap (MTG, 19 Dec 2026, on the first version: "You quickly ran out of analogies ...
the rain and the Cape Town analogy ... We want to have something different on each and every single video ... Papi is not live ... I want to
see him move ... act ... dance ... Remember Leo and Tandy, how they were interacting? Give Papi a real life ... the background music was boring
... stick with the background music you used in the previous video ... It doesn't have any strong hooks ... cook something 100 times better").

Two voices talk to each other: the narrator (Leo, HeyGen "Leo deep (MTG mascot lion)", one request with every call to action) and Papi, Parity's
teal mascot, on screen and alive: HeyGen Video 1 clips from his own key frames (he speaks his lines with lip sync, dances, searches, reacts),
his lines re-voiced into his own designed voice ("Papi (Parity mascot)") with one conversion, so every line is the same voice.

Fresh pictures, none from explainer 1 or the first version: a rocket and the Moon (the question), a dollar torn into two halves (YES + NO),
mangoes in two towns (one crowd, two prices), two doors and both keys (holding both sides), an empty seat on a busy bus (gaps close fast).
New numbers: 37c + 58c = 95c. Parity's own three steps, in its own words: find, filter, execute ("Finding these opportunities, filtering out the
false ones and executing them with speed and precision").

TikTok-safe, every word: no betting words (bet, odds, wager, gamble), no earning or income words, no "pays" or "wins" for money (a side
"settles at one dollar"), no platform names, no returns or rates, no recruiting words. Never "link in bio": MTG's cut names his address.

SEQ is the order on screen: ('N', i) narrator paragraph PARAS[i]; ('P', name) Papi's line PAPI[name]. The last three PARAS are the calls to
action: MTG's (his address, every platform), the neutral one (builders' copies), and the one for his own page (no address)."""
PARAS = [
    ('deep voice', 'Same question. Same second. Two different prices.'),                                                            # 0
    ('warm', "It is, Papi! It happens every day. And by the end of this video, you'll spot it too. Let's go!"),                     # 1
    ('serious', "Quick refresher. Will a rocket land on the Moon this year? YES has a price. NO has a price. When it's over, the right "
                'side settles at one dollar. The other, at zero.'),                                                                 # 2
    ('excited', "So here's the rule. Picture one dollar, torn in two. YES is one half. NO is the other. Together, one whole dollar."),  # 3
    ('deep voice', "Remember that. It's about to matter."),                                                                         # 4
    ('serious', "Here's what most people never notice: every platform has its own crowd."),            # 5
    ('warm', 'Think of mangoes in two towns. One town is packed with buyers, so the price climbs. The next is quiet, so it '
             'stays low. Same mango. Different crowd.'),                                                           # 6
    ('warm', "Exactly. Except here, nothing has to travel. It's one question, on two screens."),                                    # 7
    ('excited', "Let's look. Same question, same moment. Platform A: YES costs thirty seven cents. Platform B: NO costs fifty eight cents."),  # 8
    ('deep voice', 'Ninety five cents. For two halves that make one whole dollar.'),                                                # 9
    ('warm', 'Now picture two doors, with a dollar behind one of them. Holding both sides is like owning both keys, for ninety five '
             'cents. Rocket lands or not, one side settles at one dollar.'),                                                        # 10
    ('serious', "In real life, it only works when both platforms settle by the same rules, and fees don't swallow the gap."),        # 11
    ('serious', "So why isn't everybody doing it? Because gaps don't wait. Like an empty seat on a busy bus: blink, and it's taken. "
                'Thousands of questions. Prices changing every second.'),                                                           # 12
    ('excited', "No person can. That's where Parity comes in. Its technology is built to do three things, around the clock."),  # 13
    ('serious', 'One. Find. It scans the platforms for the same question at two different prices.'),                               # 14
    ('serious', 'Two. Filter. It checks the rules match, and throws out the false gaps that fees or thin trading would swallow.'),  # 15
    ('excited', 'Three. Execute. When a real gap shows up, it takes both sides, fast, before the gap closes.'),                     # 16
    ('warm', "So Parity doesn't need to know if the rocket lands. It isn't guessing. It isn't crypto trading. It's two prices, and the gap between them."),  # 17
    ('deep voice', 'Everybody sees the question. Now, you see the gap.'),                                                           # 18
    ('excited', 'Want the full story, step by step? Go to MTG tribe dot com slash Parity, and see it for yourself!'),              # 19 MTG's cut
    ('excited', 'Want the full story, step by step? Ask the person who shared this video to show you!'),                           # 20 neutral
    ('excited', "Want the full story, step by step? Keep scrolling: it's all right here on this page. And when you're ready, tap any gold Join button!"),  # 21 his page
]
CTA = {'mtg': 19, 'neutral': 20, 'site': 21}
BODY = 19
# Papi's lines: each one spoken in his own clip (lip sync), then re-voiced into his designed voice
PAPI = {
    'shock': 'Wait... is that even allowed?',
    'proud': 'Two halves, one dollar. Got it!',
    'mango': 'Same mango... two prices?',
    'count': 'Thirty seven... plus fifty eight...',
    'point': 'Whoa! A five cent gap!',
    'dizzy': "Too many! I can't watch them all!",
    'bulb': 'So nobody has to guess. Just watch the gap!',
}
SEQ = [('N', 0), ('P', 'shock'), ('N', 1), ('N', 2), ('N', 3), ('P', 'proud'), ('N', 4), ('N', 5), ('N', 6), ('P', 'mango'), ('N', 7),
       ('N', 8), ('P', 'count'), ('N', 9), ('P', 'point'), ('N', 10), ('N', 11), ('N', 12), ('P', 'dizzy'), ('N', 13), ('N', 14), ('N', 15),
       ('N', 16), ('N', 17), ('P', 'bulb'), ('N', 18), ('N', 'CTA')]
# words left out of the cut (word index ranges in a paragraph, end exclusive), to keep MTG's cut under 3:00: "Quick refresher." opens straight on
# the question; Leo's "It isn't guessing." is said by Papi right after ("So nobody has to guess")
DROP = {2: [(0, 2)], 17: [(10, 13)]}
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
    n = sum(len(t.split()) for _, t in PARAS[:BODY]) + len(PARAS[19][1].split())
    print(tts_text() if 'tts' in sys.argv else json.dumps({'narrator_words': n, 'papi_words': sum(len(t.split()) for t in PAPI.values()), 'chars': len(tts_text())}))
