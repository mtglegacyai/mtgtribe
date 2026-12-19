"""Parity explainer 5: This Is Not Crypto Trading, for the socials (MTG, 19 Dec 2026: "Let's cook the next explainer video for the socials,
which means the CTA must be a full mtgtribe.com/parity URL because it doesn't go to Parity, but drives traffic to the mtgtribe.com/parity page").

The page's own section 02 The Difference ("Let's Be Clear: This Is Not Crypto Trading", `VS_NO` and `VS_YES` in parity/_build/build.py) and its FAQ
"Is Parity crypto trading?", in one picture: the crystal ball (crypto trading guesses up or down; one bad headline; glued to charts, news and hype;
fear sells low, greed buys high) against the measuring tape (prediction market arbitrage measures a price gap that is already there: maths, not
opinion; technology watches prices around the clock, because gaps close in milliseconds; every gap is checked for trading costs, liquidity,
settlement rules and execution risk before it acts). Parity's own line closes it: "We're not trying to predict the future. We're identifying
inefficiencies in how markets price it."

Fresh pictures, none from episodes 1 to 4 or the game video: the crystal ball and the measuring tape, a price line under a breaking headline that
sinks under water, breakfast, midnight and the group chat, the fear and greed dial, the new bridge (YES 44c on Platform A, NO 53c on Platform B,
97c, a 3c gap measured by the tape), the phone unlock that is too slow, the sun and moon around the clock, a pilot's checklist before take off.

Leo narrates (one request with all three calls to action); Papi asks the opening question and the closing one in his own voice, and acts every
line he appears on (MTG's rule, 19 Dec 2026). TikTok-safe words: no earning, income, profit or returns, no betting words, no platform names, no
recruiting or pay-plan words. Honest: "Nothing is guaranteed, and every method has its risks", the risk line on the end card. No em or en dashes."""
PARAS = [
    ('deep voice', "Short answer, Papi: no. And once you see the difference, you can't unsee it."),                                    # 0
    ('warm', 'Picture two tools: a crystal ball, and a measuring tape. One guesses. One measures. Guess which one Parity uses.'),       # 1
    ('serious', 'Crypto trading is the crystal ball. Will the price go up, or down? You buy, and hope you guessed right.'),             # 2
    ('serious', 'Then one bad headline, and your position is underwater.'),                                                            # 3
    ('warm', 'So you stay glued to the screen. Charts at breakfast. News at midnight. Hype in every group chat.'),                      # 4
    ('serious', 'And emotions take the wheel. Fear sells low. Greed buys high.'),                                                      # 5
    ('excited', 'Now, put the crystal ball down, and pick up the measuring tape.'),                                                    # 6
    ('warm', 'Take a question on a prediction market: will the new bridge open this year? Two sides, YES, or NO. When it is decided, '
             'the right side settles at one dollar.'),                                                                                 # 7
    ('excited', 'Platform A sells YES for forty four cents. Platform B sells NO for fifty three cents. Together: ninety seven cents, '
                'for one dollar at the end.'),                                                                                         # 8
    ('deep voice', "That's a three cent gap. Nobody guessed. It was measured."),                                                       # 9
    ('warm', 'Bridge opens or not, one side settles at a dollar. Maths, not opinion.'),                                                 # 10
    ('serious', "But here's the catch: gaps like that can close in milliseconds. By the time you unlock your phone, it's gone."),       # 11
    ('warm', "That's why Parity uses technology that watches prices around the clock, while you live your life."),                     # 12
    ('serious', 'And before it acts, every gap goes through a checklist, like a pilot before take off.'),                              # 13
    ('excited', 'Trading costs? Checked. Enough liquidity? Checked. Same settlement rules on both platforms? Checked. Execution risk? '
                'Checked. One box fails? No go.'),                                                                                     # 14
    ('warm', "So, side by side: the crystal ball guesses the future. The measuring tape measures a gap that's already there."),         # 15
    ('deep voice', "Or, as Parity puts it: we're not trying to predict the future. We're identifying inefficiencies in how markets "
                   'price it.'),                                                                                                       # 16
    ('warm', "Nothing is guaranteed, and every method has its risks. But now you know: this isn't crypto trading."),                    # 17
    ('excited', "Tell us in the comments, and send this to a friend who still thinks it's crypto trading."),                           # 18
    ('excited', "Want the full picture? Go to MTG tribe dot com slash Parity. It's all explained, step by step. Learn first, then "
                'decide.'),                                                                                                            # 19 MTG's cut
    ('excited', 'Want the full picture? Ask the person who shared this video to show you, step by step. Learn first, then decide.'),     # 20 neutral
    ('excited', "Want the full picture? Keep scrolling: it's all explained, step by step, right here on this page. And when you're "
                'ready, tap any gold Join button to register and create your account.'),                                               # 21 his page
]
BODY = 19
CTA = {'mtg': 19, 'neutral': 20, 'site': 21}
# Papi's own lines (his clips speak them; convert_speech turns them into his voice "Papi (Parity mascot)")
PAPI = {'wait': "Wait... isn't this just crypto trading?",
        'which': 'So which one were you using? The crystal ball, or the tape?'}
# the order: Papi asks, Leo answers; Papi asks again before the comments line. His page (MTG, 19 Dec 2026: "make a version with the CTA of a
# video that goes to my website, just the CTA part") keeps Papi's question as a thought to take along, and has no comments line: nothing to
# comment on there, the page itself is the full picture.
SEQ = {v: [('P', 'wait')] + [('N', k) for k in range(18)] + [('P', 'which')] + ([('N', 18)] if v != 'site' else []) + [('N', 'CTA')]
       for v in CTA}
IPA = {'Parity': '/ˈpærɪti/'}
import re
def tts_text(paras=None):
    out = []
    for tag, t in (paras or PARAS):
        for w, ipa in IPA.items(): t = re.sub(rf'\b{w}\b', f'<pron ipa="{ipa}">{w}</pron>', t)
        out.append(f'[{tag}] {t}')
    return '\n\n'.join(out)
if __name__ == '__main__':
    import json, sys
    if 'tts' in sys.argv: print(tts_text()); sys.exit()
    nw = sum(len(t.split()) for _, t in PARAS[:BODY + 1]) + sum(len(t.split()) for t in PAPI.values())
    print(json.dumps({'words_mtg_cut': nw, 'chars': len(tts_text())}))
