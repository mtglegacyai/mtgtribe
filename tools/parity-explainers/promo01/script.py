"""Parity promo 1: Spot The Difference (MTG, 22 Dec 2026: "Cook a short, punchy, educational, sales, promo video"). About 70 seconds, for his
socials, ending on mtgtribe.com/parity. Never TikTok (Regulated Goods and Services, 20 Dec 2026).

The whole idea is a game everybody knows: two pictures, spot the difference. The same cinema, the same queue, the same question on the marquee
(will this movie break the record?), and only the price is different. That difference IS the gap Parity looks for.
Numbers: Platform A sells YES at 46c; Platform B sells YES at 48c, so NO costs 52c there; 46c + 52c = 98c, and one side settles at $1.00: 2c, before
costs. Honest: small gap, before costs, "Results are never guaranteed", no returns, rates or income. $1,000 is today's minimum, expected to rise.
Leo narrates (his normal speed and his usual tags, never sped up: MTG, 22 Dec 2026, on the first take, which was: "It's no longer the same Leo that I
know"); Papi has three lines in his own voice. No em or en dashes."""
PARAS = [
    ('deep voice', "Spot the difference! You've got three seconds. Three... two... one."),                                              # 0
    ('warm', "Sharp eyes, Papi! Same question: will this movie break the record? Two platforms. Two prices. And that little gap? "
                "That's what Parity hunts."),                                                                                        # 1
    ('serious', 'YES, over here, forty six cents. NO, over there, fifty two cents. Together, ninety eight cents.'),               # 2
    ('warm', 'And record or no record, one side settles at one dollar.'),                                                          # 3
    ('warm', 'Two cents, before costs. And nobody had to guess! Now picture thousands of questions, day and night, with gaps that '
             'close before you can even say, gap.'),                                                                                 # 4
    ('serious', "That's why Parity built AI to find them, check them, and act fast."),                                                # 5
    ('warm', "New to this? Perfect. Every step is on video. It's pre-launch, by personal invitation, and today's minimum to start is "
             'one thousand dollars.'),                                                                                               # 6
    ('serious', 'Results are never guaranteed. So learn first, then decide.'),                                                        # 7
    ('warm', 'Go to MTG tribe dot com slash Parity, tap Join, and claim your place!'),                                             # 8 MTG's cut
    ('warm', 'Ask the person who shared this video for your invitation, and claim your place!'),                                   # 9 neutral
    ('warm', 'Tap any gold Join button on this page, and claim your place!'),                                                      # 10 his page
]
CTA = {'mtg': 8, 'neutral': 9, 'site': 10}
# Papi's lines: (word, start, end) in papi/<clip>.wav; the pieces of the clip that are played (long pauses cut out)
PAPI = {'found': ([('Found', .80, 1.12), ('it!', 1.13, 1.45), ('The', 1.72, 1.92), ('price!', 1.95, 2.85)], [(.70, 1.60), (1.70, 5.1)]),
        'twocents': ([('Two', 1.15, 1.40), ('cents?', 1.41, 1.98), ("That's", 3.15, 3.42), ('it?', 3.43, 3.78)], [(1.08, 2.05), (3.07, 5.1)]),
        'imin': ([('Okay,', .19, .62), ("I'm", .94, 1.20), ('in!', 1.21, 1.72)], [(.05, .74), (.90, 2.1)])}
SEQ = [('N', 0), ('P', 'found'), ('N', 1), ('N', 2), ('N', 3), ('P', 'twocents'), ('N', 4), ('N', 5), ('N', 6), ('N', 7), ('P', 'imin'), ('N', 'CTA')]
