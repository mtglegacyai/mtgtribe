SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
L = "👉 https://mtgtribe.com/mint"
CREDIT = "Original video by Scott from the MoveMint community, edited and explained by MTG."
NOTE = "Not financial advice. A tokenized stock follows the price of the real share, and what you receive from holding MINT depends on trading, never guaranteed."
CH = """0:00 MoveMint explained simply
0:47 Why most tokens crash and burn
2:08 Why it's called MoveMint: every trade pays a fee
2:47 The fees go back to holders
3:04 Fees buy tokenized stocks, gold and silver
3:50 Dropped daily into your wallet
4:43 No more getting burned
4:59 Your money stays in your wallet
5:31 You hold your assets
5:56 Sell any time, they're yours
6:19 Everything is on the blockchain
6:55 How to get started
7:46 Be part of the movement
8:26 Your next step: every video and the 4 simple steps"""
P = {
'yt_title': "How MoveMint Drops Stocks Into Your Wallet 📈 MoveMint Explained Simply",
'yt_desc': f"How does MoveMint work? Every time MINT is bought or sold, a trading fee is paid. Instead of the developer keeping those fees, MoveMint uses them to buy tokenized stocks, bonds, gold, silver and stablecoins, and drops them into the wallets of everyone holding MINT, every day, shared by how much you hold. Your tokens stay in your own wallet, you can sell what you receive any time, and every transaction is on the blockchain for anyone to check.\n\nEvery video and the 4 simple steps:\n\n{L}\n\nChapters:\n{CH}\n\n{CREDIT}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #TokenizedStocks #Crypto #Solana #PassiveRewards",
'fb': f"How MoveMint drops stocks into your wallet 📈 Explained simply in 9 minutes: where the trading fees go, what tokenized stocks are, how the daily drops are shared, and why your money stays in your own wallet.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with a friend who asks \"what is MoveMint?\"\n\n{CREDIT}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana",
'tt': f"How MoveMint drops stocks into your wallet 📈 The whole thing explained simply in 9 minutes.\n\nEvery video and the 4 simple steps (link in my bio):\n\n👉 mtgtribe.com/mint\n\n🔖 Save this for later.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #CryptoTok #TokenizedStocks #Solana #Crypto #fyp",
'ig': f"How MoveMint drops stocks into your wallet 📈\n\nIn this video:\n💳 Every trade pays a fee\n🤝 MoveMint gives the fees back to holders\n📈 They buy tokenized stocks, gold and silver\n🪂 Dropped daily, shared by how much you hold\n🔐 Your money stays in your own wallet\n🔍 Everything on the blockchain\n\nEvery video and the 4 simple steps (link in my bio):\n\n👉 mtgtribe.com/mint\n\n🔖 Save this, and send it to a friend who asks \"what is MoveMint?\"\n\n{CREDIT}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana #TokenizedStocks #Web3",
'wa': f"What is MoveMint, and how does it drop stocks into your wallet? 📈\n\nThis 9 minute video explains it simply, start to finish:\n\n👉 [video link]\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{SIG}",
'tg': f"How MoveMint drops stocks into your wallet 📈 Explained simply in 9 minutes.\n\n👉 mtgtribe.com/mint\n\nLet's Get This Crypto! 💪",
}
LIM = {'yt_title': 100, 'yt_desc': 5000, 'fb': 63206, 'tt': 2200, 'ig': 2200, 'wa': 65536, 'tg': 200}
for k, v in P.items():
    assert '—' not in v and '–' not in v, k
    n = len(v.encode('utf-16-le')) // 2; assert n <= LIM[k], (k, n); print(k, n)
open('MoveMint-Explained-Full-Video-POSTING-PACK.txt', 'w').write('\n\n'.join(f'=== {k}\n{v}' for k, v in P.items()) + '\n')
