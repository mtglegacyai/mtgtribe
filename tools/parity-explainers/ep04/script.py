"""Parity explainer 4: The Compensation Plan, for the builders (MTG, 19 Dec 2026: "This one is for the builders ... the leaders ... the top and
upcoming leaders ... someone who doesn't settle for just okay ... They must see and feel the potential ... let's say someone has a team of 10 direct
referrals, and each one of those 10 ... is earning $100 a day on average ... 9% ... level 2 ... 4% ... level 3 ... 2% ... put everything together ...
the estimated amount that he would make on a daily basis, and also the number of the people that he would have in his entire team ... Don't make
it just about me ... it must speak to the person who's watching ... each one teach one ... we learn best when we teach others ... make it hard to go
to bed after watching it").

Parity's plan (its own plan page and presentation, December 2026, as on mtgtribe.com/parity#plan): optional; referral bonuses paid daily on three
levels, Level 1 9%, Level 2 4%, Level 3 2%, calculated on the referrals' daily income (daily earnings), never on member deposits; commissions need a
minimum trading balance of $1,000 in the member's own account. Parity's own example uses $100 of a referral's daily income on a given day: this
video uses the same number for every person, and says plainly that it is an example, not a promise, and that daily income varies.

MTG's example, worked out on screen: level 1, 10 people x $100 = $1,000 of daily income x 9% = $90 a day; level 2, 100 people x $100 = $10,000
x 4% = $400 a day; level 3, 1,000 people x $100 = $100,000 x 2% = $2,000 a day; together $2,490 a day, a team of 1,110, and you introduced 10.
The turn: the smallest percentage gives the biggest number, because that is where the people are, so the work is teaching (each one, teach ten).

Leo narrates (one request with all three calls to action); Papi reacts and never speaks. Fresh pictures, none from episodes 1 to 3: a network of
lights from you to 1,110, a candle lighting ten candles, Papi at a giant calculator, Papi teaching at a chalkboard, Papi awake in bed at night.
Not for TikTok (pay-plan words): his page, YouTube, Facebook, WhatsApp, Telegram. No em or en dashes."""
PARAS = [
    ('deep voice', "Ten people. That's where it starts. Just ten."),                                                                # 0
    ('excited', "By the end of this video, you'll see how ten becomes one thousand, one hundred and ten. And why the smallest number "
                'in this plan becomes the biggest.'),                                                                               # 1
    ('warm', 'This one is for the builders. The ones who see the bigger picture, and never settle for okay.'),                       # 2
    ('serious', "First, the plan. It's optional, paid daily, three levels deep. Nine percent from the people you invite. Four percent "
                'from the people they invite. Two percent from the level after that.'),                                            # 3
    ('serious', "All from your team's daily earnings, never from their deposits. And to qualify, you keep at least one thousand "
                'dollars trading in your own account.'),                                                                           # 4
    ('warm', "Now, the example: Parity's own number. One hundred dollars of daily income per person, on a given day. Real income goes "
             'up and down; this just shows how the plan works.'),                                                                  # 5
    ('excited', 'Level one. You introduce ten people. Ten times one hundred, is one thousand dollars of daily income. Nine percent of '
                'that: ninety dollars a day.'),                                                                                    # 6
    ('warm', "Now picture a candle. Light ten others, and your flame doesn't shrink. The whole room just gets brighter."),         # 7
    ('excited', "Level two. Each of your ten teaches ten. That's one hundred people, most of them strangers to you. One hundred times "
                'one hundred, is ten thousand. Four percent: four hundred dollars a day.'),                                        # 8
    ('deep voice', 'Level three. Each of those hundred teaches ten. One thousand people. One thousand times one hundred, is one '
                   'hundred thousand. Two percent: two thousand dollars a day.'),                                                  # 9
    ('serious', "Read that again. The smallest percentage. The biggest number. Because that's where the people are."),             # 10
    ('excited', "Put it all together: ninety, plus four hundred, plus two thousand. That's two thousand, four hundred and ninety "
                'dollars a day, from a team of one thousand, one hundred and ten. And you introduced just ten.'),                # 11
    ('warm', "So the secret isn't recruiting. It's teaching. Each one, teach ten. Then teach them to teach. Because we learn best, "
             'when we teach others.'),                                                                                             # 12
    ('deep voice', 'If you want to go fast, go alone. If you want to go far, go together.'),                                         # 13
    ('serious', 'This is an example, not a promise: real teams grow at their own pace, and daily income varies. But now you see why '
                'builders build.'),                                                                                                # 14
    ('deep voice', 'Sleep on that. If you can.'),                                                                                   # 15
    ('excited', 'Your ten starts today. Go to MTG tribe dot com slash Parity, and claim your place. Then teach your ten to do the same.'),  # 16 MTG's cut
    ('excited', 'Your ten starts today. Ask the person who shared this video to help you start. Then teach your ten to do the same.'),     # 17 neutral
    ('excited', 'Your ten starts today. Tap any gold Join button, register, and fund your account with at least one thousand dollars. '
                'Then teach your ten to do the same.'),                                                                            # 18 his page
]
BODY = 16
CTA = {'mtg': 16, 'neutral': 17, 'site': 18}
# Version 2 (MTG, 19 Dec 2026: "teach them some few leadership skills ... attend as many Zoom calls, presentations with your team ... invite your
# team ... live events ... do not go alone ... you support each other ... you attend the trainings, you are always on time, you lead by an example ...
# go live on TikTok, explain about Parity Arbitrage ... Some will join you, some will not ... Some will join you and build with you. The aim is to try
# to work with 10 strong leaders ... people who are sick and tired of being sick and tired ... hungry for the next level ... touch on all those
# sensitive and personal challenges ... in a motivational way ... without having to recruit 100 people yourself ... This is the opportunity").
# The leadership chapter, a second Leo request (voice-take2.wav, voice-raw2.json), goes between the proverb (13) and the honest line (14).
# Nothing of version 1 is changed: its take stays as it is.
LEAD = [
    ('serious', "So, what does it take to lead? Not a title. Not a big speech. It's the small things, done every single day."),       # L0
    ('warm', "Show up. Join the Zoom calls and the presentations. And don't join alone: invite your team, every time."),             # L1
    ('excited', "When there's a live event near you, don't go alone. Go with your team. Sit together, learn together, grow together."),  # L2
    ('warm', 'Support each other. Attend the trainings. Always be on time.'),                                                      # L3
    ('serious', "And lead by example. You can't expect your team to do what you don't do yourself. They won't do what you say. "
                "They'll do what you do."),                                                                                      # L4
    ('excited', 'If you know TikTok, go live. Explain what Parity Arbitrage is, and how it works. Teach more people.'),             # L5
    ('serious', "Some will join you. Some won't. Some will join, and do nothing. Some will join, and do something. And some will join, "
                'and build with you.'),                                                                                          # L6
    ('deep voice', "Those are the ones you're looking for. Ten strong partners, with big dreams."),                                  # L7
    ('warm', "People who are sick and tired of being sick and tired. Hungry for the next level. Ready to change their family's "
             'financial story.'),                                                                                                # L8
    ('warm', 'The ones whose salary runs out before the month does. Who want to give their children what they never had. Who want to '
             'look after the parents who looked after them.'),                                                                   # L9
    ('serious', 'The ones who have carried a dream for ten, twenty years, still waiting for the right vehicle.'),                    # L10
    ('deep voice', "You don't need a hundred people. You need ten. Running with you, side by side. Each one, teaching their ten to do "
                   'the same.'),                                                                                                 # L11
    ('excited', "If you've been waiting for your vehicle, here it is. Where it takes you is up to you, and your ten."),              # L12
]
# the body in order: (take, paragraph) with take 1 = PARAS, take 2 = LEAD
SEQ = [(1, k) for k in range(14)] + [(2, k) for k in range(len(LEAD))] + [(1, 14), (1, 15)]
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
    if 'tts2' in sys.argv: print(tts_text(LEAD)); sys.exit()
    print(tts_text() if 'tts' in sys.argv else json.dumps({'words': sum(len(t.split()) for _, t in PARAS[:BODY + 1]), 'chars': len(tts_text())}))
