# Posting pack for version 2 (QA round 2): the chapters are read from the edit's own titles, so they always match the video.
SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
L = "👉 https://mtgtribe.com/mint"
CREDIT = "Original video by Scott from the MoveMint community, edited and explained by MTG."
NOTE = "Not financial advice. A tokenized stock follows the price of the real share, and what you receive from holding MINT depends on trading, never guaranteed."
import json
TL = json.load(open('tl.json'))
CHS = [(None, 'MoveMint explained simply'), ('Why Most Tokens', 'Why most tokens crash and burn'), ("Why It's Called", "Why it's called MoveMint: every trade pays a fee"),
       ('MoveMint Gives Them', 'The fees go back to holders'), ('Fees Buy', 'Fees buy tokenized stocks, gold and silver'), ('Dropped Daily', 'Dropped daily into your wallet'),
       ('Tired Of', 'Tired of getting burned?'), ('Your Tokens Stay', 'Your tokens stay in your wallet'), ('You Hold', 'You hold your assets'),
       ('Sell Any Time,', "Sell any time, they're yours"), ('Everything Is', 'Everything is on the blockchain'), ('How To', 'How to get started'),
       ('Be Part Of', 'Be part of the movement'), ('Every Video And', 'Your next step: every video and the 4 simple steps')]
def at(l1): return 0 if l1 is None else int(next(t for t, d in TL['titles'] if d['l1'] == l1))   # whole seconds, at the title change
CH = '\n'.join(f"{at(k) // 60}:{at(k) % 60:02d} {name}" for k, name in CHS)
ts = [at(k) for k, _ in CHS]; assert all(b - a >= 10 for a, b in zip(ts, ts[1:])), ts

P = {
'yt_title': "How MoveMint Drops Tokenized Stocks Into Your Wallet 📈 MoveMint Explained",
'yt_desc': f"How does MoveMint work? Every time MINT is bought or sold, a trading fee is paid. Instead of the developer keeping those fees, MoveMint uses them to buy tokenized stocks, bonds, gold, silver and stablecoins, and drops them into the wallets of everyone holding MINT, every day, shared by how much you hold. Your tokens stay in your own wallet, you can sell what you receive any time, and every transaction is on the blockchain for anyone to check.\n\nEvery video and the 4 simple steps:\n\n{L}\n\nChapters:\n{CH}\n\n{CREDIT}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #TokenizedStocks #Crypto #Solana #PassiveRewards",
'fb': f"How MoveMint drops tokenized stocks into your wallet 📈 Explained simply in 9 minutes: where the trading fees go, what tokenized stocks are, how the daily drops are shared, and why your tokens stay in your own wallet.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with a friend who asks \"what is MoveMint?\"\n\n{CREDIT}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana",
'tt': f"How MoveMint drops tokenized stocks into your wallet 📈 The whole thing explained simply in 9 minutes.\n\nEvery video and the 4 simple steps (link in my bio):\n\n👉 mtgtribe.com/mint\n\n🔖 Save this for later.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #CryptoTok #TokenizedStocks #Solana #Crypto #fyp",
'ig': f"How MoveMint drops tokenized stocks into your wallet 📈\n\nIn this video:\n💳 Every trade pays a fee\n🤝 MoveMint gives the fees back to holders\n📈 They buy tokenized stocks, gold and silver\n🪂 Dropped daily, shared by how much you hold\n🔐 Your tokens stay in your own wallet\n🔍 Everything on the blockchain\n\nEvery video and the 4 simple steps (link in my bio):\n\n👉 mtgtribe.com/mint\n\n🔖 Save this, and send it to a friend who asks \"what is MoveMint?\"\n\n{CREDIT}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana #TokenizedStocks #Web3",
'wa': f"What is MoveMint, and how does it drop tokenized stocks into your wallet? 📈\n\nThis 9 minute video explains it simply, start to finish:\n\n👉 [video link]\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{SIG}",
'tg': f"How MoveMint drops tokenized stocks into your wallet 📈 Explained simply in 9 minutes.\n\n👉 mtgtribe.com/mint\n\nLet's Get This Crypto! 💪",
}
LIM = {'yt_title': 100, 'yt_desc': 5000, 'fb': 63206, 'tt': 2200, 'ig': 2200, 'wa': 65536, 'tg': 200}
for k, v in P.items():
    assert '\u2014' not in v and '\u2013' not in v, k
    n = len(v.encode('utf-16-le')) // 2; assert n <= LIM[k], (k, n); print(k, n)
HOWTO = ("=== how to post (for MTG)\n"
 "WhatsApp: send MoveMint-Explained-Full-Video-MTG-v2-WhatsApp.mp4 (smaller, made for WhatsApp), or send the full file as a Document so WhatsApp does not shrink it and soften the small text.\n"
 "TikTok and Reels: their buttons and post text cover the bottom of the picture (the link pill and the credit). Keep the post text to 1 or 2 short lines, put mtgtribe.com/mint in your bio, and pin a comment with the link.\n"
 "YouTube: paste the chapters exactly as they are (the first one must be 0:00).")
open('v2/MoveMint-Explained-Full-Video-v2-POSTING-PACK.txt', 'w').write(HOWTO + '\n\n' + '\n\n'.join(f'=== {k}\n{v}' for k, v in P.items()) + '\n')
print(CH)
