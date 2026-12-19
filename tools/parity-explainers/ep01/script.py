"""Parity explainer 1: What Is A Prediction Market? (MTG, 19 Dec 2026: "the first parity explainer video ... the basics about prediction
market ... examples of prediction market, companies, systems, platforms ... tie it all back to parity with a strong call to action ... learn more
on mtgtribe.com/parity ... compelling ... very educational ... without being pushy or salesy ... the same Leo voice ... do not use my theme music.
Do not use my voice.")

One Leo request plus one short retake (paragraph 3, fix3.wav/.json: in the first take "YES, and NO." was heard as
"yes and oh", the n of "no" ran into "and"; "YES, or NO." is clear) (HeyGen "Leo deep (MTG mascot lion)", no pitch shift, word timestamps). PARAS: (tag, text). The last three paragraphs are the
three calls to action: MTG's own (his address; TikTok gets this cut too), the neutral one (builders' copies), and a link-in-bio line that is
never used (MTG, 19 Dec 2026: "Never use 'Link in bio' CTA ever again on any of my videos. Always use the given website address.").
Facts (checked 19 Dec 2026): Iowa Electronic Markets, University of Iowa, 1988, election markets that often beat the polls (Berg, Nelson and
Rietz 2008: closer than the polls about three times in four); Kalshi, a CFTC-regulated US exchange; Polymarket, built on a blockchain (Polygon,
USDC); Kalshi plus Polymarket traded about $50.6 billion in July 2026 alone (Artemis data, reported 3 Aug 2026), so "tens of billions every month"."""
PARAS = [
    ('deep voice', 'What if you could put a price on tomorrow?'),
    ('serious', 'Will it rain? Will interest rates fall? Who wins the final?'),
    ('serious', "People trade billions of dollars on questions like these. It's called a prediction market. Here's how it works, in two minutes."),
    ('warm', 'A prediction market is where people buy and sell answers to real questions about the future. Every question has two sides. YES, or NO.'),
    ('warm', "Each side has a price, between zero and one dollar. When it's over, the right answer pays one dollar. The wrong answer pays nothing."),
    ('serious', "Here's the clever part. The price is the crowd's best guess. If YES costs seventy cents, the market is saying: about a seventy percent chance."),
    ('warm', "Like a weather forecast. Seventy percent chance of rain. But this number doesn't come from one weather service. It comes from thousands of people, backing what they believe with real money. And it moves as the news comes in."),
    ('excited', "Let's try it. Will it rain in Cape Town tomorrow? YES costs seventy cents."),
    ('excited', 'Then the clouds roll in. More people buy YES, and the price climbs to eighty five cents.'),
    ('warm', "The next day, it rains. YES pays one dollar. NO pays zero. And you can sell any time before the end, at the market's price."),
    ('warm', 'There are markets on almost anything. Elections. Sports. The economy. Crypto. Even award shows.'),
    ('serious', "And the idea isn't new. In nineteen eighty eight, the University of Iowa opened a small market to forecast elections, and its prices often beat the polls."),
    ('serious', 'Today, the big names are Kalshi, regulated in the United States, and Polymarket, built on the blockchain. Tens of billions of dollars now trade on them every month.'),
    ('deep voice', "But here's what most people never notice."),
    ('serious', 'Each platform has its own buyers and sellers. So the same question can carry two different prices. On one platform, YES costs forty one cents. On another, NO costs fifty five cents.'),
    ('serious', "Together, that's ninety six cents, for a pair where one side pays a full dollar. That difference is called a price gap."),
    ('serious', 'Gaps like this can close in milliseconds. Finding them, checking them, and acting fast, is exactly what Parity is built to do.'),
    ('warm', 'So now you know. A prediction market turns a question into a price. And the price shows what the crowd believes.'),
    ('deep voice', 'Everybody sees the question. Now, you see the market.'),
    ('warm', "Want to see how Parity finds the gaps? It's all explained, step by step, at MTG tribe dot com slash Parity."),          # MTG's cut
    ('warm', 'Want to see how Parity finds the gaps? Ask the person who shared this video to show you, step by step.'),            # neutral
    ('warm', "Want to see how Parity finds the gaps? It's all explained, step by step, at the link in bio."),                      # TikTok
    ('warm', "Want to see how Parity finds the gaps? Keep scrolling: it's all explained, step by step, right here on this page. And when you're ready, "
             "tap any gold Join button to register and create your account."),   # his page itself (19 Dec 2026), its own Leo request: ctasite.wav/.json
]
CTA = {'mtg': 19, 'neutral': 20, 'site': 22}   # 'site': the cut on his Parity page (the viewer is already there, so no address)        # paragraph 21 (link in bio) is retired: never a cut of its own
IPA = {'Parity': '/ˈpærɪtʰiː/', 'Kalshi': '/ˈkɑːlʃi/'}
import re
def tts_text():
    out = []
    for tag, t in PARAS:
        for w, ipa in IPA.items(): t = re.sub(rf'\b{w}\b', f'<pron ipa="{ipa}">{w}</pron>', t)
        out.append(f'[{tag}] {t}')
    return '\n\n'.join(out)
if __name__ == '__main__':
    import json, sys
    print(tts_text() if 'tts' in sys.argv else json.dumps({'words': sum(len(t.split()) for _, t in PARAS[:20]), 'chars': len(tts_text())}))
