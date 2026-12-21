"""Parity explainer 6: Your First Week With Parity, for the socials (MTG, 20 Dec 2026: "Cook the next Parity explainer for the socials"; never
TikTok: TikTok removed explainer 1 for Regulated Goods and Services, 20 Dec 2026).

The questions people ask right before they join, answered in the page's own words (parity/_build/build.py: the 3 steps of 04 Get Started,
TERMS, PROOF_*, TIMING of 05 Timing Is Everything): by invitation only, a free account (no joining fee, no monthly fee); 2FA with Google
Authenticator, required for withdrawals; Funds: USDT or USDC on ERC20 or BEP20, no deposit fee, $1,000 to start, expected to rise to between
$5,000 and $10,000; the proof of payment (Amount sent / to send, the transaction hash, Submit payment for verification, keep the receipt, never a
second payment while verification is pending); three stages, posted, trades, results, each the day after; the 7 PM Panama cutoff (before: generally
posted the same day; after: typically the next day); profits posted are compounded automatically and trade the next day; withdrawals in up to 48
hours with a 1% fee; a 90-day hold from each deposit, an extra 5% to take trading funds out early, no early charge after 90 days.

Fresh pictures, none from episodes 1 to 5: a golden invitation with a wax seal, a front door with a second lock, digital dollars into a wallet with
the two networks, a printed receipt with the hash, a parcel tracker (dispatched, in transit, delivered), a courier's 7 PM cutoff, a Monday to
Wednesday strip, a loop arrow, an hourglass at 48 hours, a 90-day calendar, a metro line of seven stops.
Leo narrates (one request, three calls to action); Papi asks two questions in his own voice and acts every line he is on. Honest: "Nothing is
guaranteed, and results go up and down", the risk line on the end card; no returns, rates or income. No em or en dashes."""
PARAS = [
    ('warm', "Great question, Papi. Let's walk through your first week with Parity, step by step. No surprises."),                     # 0
    ('excited', "Step one: your invitation. Parity joins by personal invitation only. Tap the link of the person who invited you, and "
                "create your account. It's free: no joining fee, no monthly fee."),                                                # 1
    ('serious', 'Step two: a second lock. Turn on two-factor authentication, with Google Authenticator. Parity needs it before any '
                'withdrawal.'),                                                                                                     # 2
    ('warm', 'Step three: add funds. In your dashboard, tap Funds, and send USDT or USDC, both digital dollars, on E R C 20, or B E P 20. '
             "There's no deposit fee. The minimum to start is one thousand dollars, and it's expected to rise to between five and ten "
             'thousand.'),                                                                                                          # 3
    ('serious', 'Then, the step people forget: your proof of payment. Fill in the amount you sent, paste your transaction hash, the '
                "receipt number from your wallet, and tap Submit payment for verification. Keep that receipt, and never pay twice while "
                "it's being checked."),                                                                                             # 4
    ('excited', 'Think of it like a parcel: dispatched, in transit, delivered. Parity has three stages too: posted, trades, and results.'),  # 5
    ('warm', 'Your deposit is posted to your dashboard. It trades the day after. And the results are reported the day after that.'),   # 6
    ('serious', "And like a courier, there's a daily cutoff: seven PM, Panama time. Send before seven, and it's generally posted the "
                'same day. After seven, usually the next day.'),                                                                   # 7
    ('warm', 'Sent on Monday afternoon? Posted Monday. Trading Tuesday. Results on Wednesday.'),                                        # 8
    ('warm', 'And any profits that are posted are added back automatically, to trade the next day.'),                                  # 9
    ('serious', 'Taking funds out? Withdrawals are processed in up to forty eight hours, with a one percent fee.'),                    # 10
    ('serious', "Each deposit has a ninety day hold. Take trading funds out earlier, and there's an extra five percent. After ninety "
                'days, no early charge.'),                                                                                         # 11
    ('warm', 'Clear rules, up front.'),                                                                                                # 12
    ('excited', 'So, your first week: invitation, second lock, funds, proof. Then posted, trades, results. Seven stops, and no '
                'surprises.'),                                                                                                     # 13
    ('warm', 'Nothing is guaranteed, and results go up and down. But now you know exactly how it works.'),                            # 14
    ('excited', 'Ready for day one? Go to MTG tribe dot com slash Parity. Every step is there, with videos to help. Learn first, then '
                'decide.'),                                                                                                        # 15 MTG's cut
    ('excited', "Ready for day one? Ask the person who shared this video for your invitation. They'll walk you through every step. "
                'Learn first, then decide.'),                                                                                      # 16 neutral
    ('excited', "Ready for day one? Every step is right here on this page, with videos to help. When you're ready, tap any gold Join "
                'button to register and create your account.'),                                                                    # 17 his page
]
# Parity's new minimums (MTG, 21 Dec 2026, Parity's notice "PARITY | MORE FLEXIBILITY."): a second Leo request (voice-take2.wav, voice-raw2.json)
# adds 'add' after paragraph 3 and replaces paragraph 10 (Leo said "Taking funds out?" this time, so no DROPHEAD for it). The two paragraphs keep
# their place in the story; PARAS above stays as the first take was recorded.
PARAS2 = [('add', ('warm', 'Already funded? You can add more, from two hundred and fifty dollars.')),
          (10, ('serious', 'Taking funds out? Withdrawals start from twenty dollars. They are processed in up to forty eight hours, with a one '
                           'percent fee.'))]
BODY = 15
CTA = {'mtg': 15, 'neutral': 16, 'site': 17}
# Papi's own lines (his clips speak them; convert_speech turns them into his voice "Papi (Parity mascot)")
PAPI = {'imin': "Okay, I'm in! So... what happens next?",
        'when': 'Wait... so when does my deposit start trading?'}
SEQ = {v: [('P', 'imin')] + [('N', k) for k in range(4)] + [('N', 'add'), ('N', 4)] + [('P', 'when')] + [('N', k) for k in range(5, 15)] + [('N', 'CTA')] for v in CTA}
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
