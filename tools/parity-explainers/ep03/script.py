"""Parity explainer 3: Why Now, the section video for 03 Why Now on mtgtribe.com/parity (MTG, 19 Dec 2026: "identify ... a section ... on my Parity
page ... that is going to explain that section even much better through a video. Papi doesn't have to speak, but he just needs to react on the most
important parts ... the call to action must be relevant ... join Parity now ... because the person ... will be on the Parity page already ... very
educational, opens a bulb moment ... hooks from start to finish ... call to actions, especially towards the end of it, without being pushy").

From Parity's presentation (MTG's screenshots of the 18 Dec 2026 call) and the section itself: monthly volume Jan $27B to Sep $79.5B (2026), daily
activity 24.2x (99.4 million to 2.41 billion contracts a day), traders 10.3x (660,000 to 6.8 million), Bernstein's $10T a year by 2035 (a forecast),
volume is notional (face value, not deposits, revenue or profits), JD Osorio (founder, mechanical engineer and technology entrepreneur; Parity says he
worked with Binance as a technology contractor), March 2026 development, August 2026 trading its own capital, October 2026 open to members, pre-launch,
$1,000 to start, expected to rise to between $5,000 and $10,000 (Parity's materials, no date), the Parity Panama Leaders Summit (22 to 24 Jan 2027,
qualifying members), the official launch expected about 15 Feb 2027.

Leo narrates (one request); Papi never speaks: he reacts. Fresh pictures, none from episodes 1 or 2: concert tickets (what volume means), phone
messages (24 times), stadiums to a city (10 times), a chef tasting the dish (testing with its own capital), early-bird pricing (the minimum).
One cut: it plays on his page and on builders' copies alike (it never says MTG, never an address: "tap any gold Join button")."""
PARAS = [
    ('deep voice', 'Twenty seven billion dollars in January. Seventy nine and a half billion in September.'),                       # 0
    ('warm', "That's one month of prediction market trading, then and now: nearly three times bigger, in nine months. Let's unpack "
             "what's behind it, who's behind Parity, and why now matters."),                                                       # 1
    ('serious', "First, what that number means. It's volume: the face value of every contract traded. Like adding up the price printed "
                "on every ticket at a concert. A big number, but not money in anyone's pocket. Not deposits, revenue or profits."),  # 2
    ('excited', 'Now, the growth. Daily activity is up twenty four times: from ninety nine million contracts a day, to two point four '
                'billion. Like your phone going from one message an hour, to twenty four.'),                                       # 3
    ('excited', 'Traders are up ten times: from six hundred and sixty thousand, to six point eight million. From a few packed stadiums, '
                'to a whole city.'),                                                                                                # 4
    ('deep voice', 'Why does that matter? More activity can create more price differences between platforms. More gaps for Parity to find.'),  # 5
    ('warm', 'And looking ahead, Bernstein forecasts ten trillion dollars a year by twenty thirty five. A forecast, not a promise.'),    # 6
    ('serious', "So, who's behind Parity? Founder JD Osorio, a mechanical engineer and technology entrepreneur. Parity says he worked "
                'with Binance as a technology contractor.'),                                                                       # 7
    ('warm', 'He started building Parity in March. In August, the team traded its own capital first, like a chef tasting the dish '
             'before serving guests. And in October, Parity opened to members.'),                                                  # 8
    ('excited', "Which brings us to now: pre-launch. The minimum to start is one thousand dollars, and Parity's materials say it's "
                'expected to rise, to between five and ten thousand. Early-bird pricing, in plain words.'),                        # 9
    ('warm', 'Next: the Parity Panama Leaders Summit in January, for qualifying members. Then the official launch, expected around mid February.'),  # 10
    ('deep voice', 'A booming market. A team that tested first. An early start.'),                                                   # 11
    ('excited', "Take your time with this page. When you're ready, tap any gold Join button, register, and create your account. Then "
                'fund it with a minimum of one thousand dollars, and claim your early place.'),                                    # 12
]
IPA = {'Parity': '/ˈpærɪtʰiː/', 'Osorio': '/oʊˈsɔːrioʊ/', 'Bernstein': '/ˈbɜːrnstaɪn/'}
import re
def tts_text():
    out = []
    for tag, t in PARAS:
        for w, ipa in IPA.items(): t = re.sub(rf'\b{w}\b', f'<pron ipa="{ipa}">{w}</pron>', t)
        out.append(f'[{tag}] {t}')
    return '\n\n'.join(out)
if __name__ == '__main__':
    import json, sys
    print(tts_text() if 'tts' in sys.argv else json.dumps({'words': sum(len(t.split()) for _, t in PARAS), 'chars': len(tts_text())}))
