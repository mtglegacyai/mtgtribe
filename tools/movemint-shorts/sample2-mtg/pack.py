# Posting pack for MoveMint Short sample 2c (MTG's own avatar, 53 s, 9:16). Checks dashes and platform lengths.
SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
NOTE = ("A tokenized stock follows the price of the real shares. It is not the same as owning shares at a broker, "
        "and what you receive depends on trading, so it is never a fixed amount.")
L = "👉 mtgtribe.com/mint 👈"
LIST = ("📈 Tokenized stocks from 20+ companies, plus gold and silver\n"
        "👛 They drop straight into your own wallet, nothing to claim\n"
        "🔑 Only you hold the keys, not even the founder can open it\n"
        "🎁 Buy with an invite: +20% MINT bonus once approved")
P = {
'YouTube Shorts title': "What If Your Crypto Wallet Could Collect Stocks? 📈 MoveMint Explained",
'YouTube Shorts description': f"What if your crypto wallet could collect stocks? With MoveMint, you hold one coin, MINT, on Solana. While you hold it, tokenized stocks from more than 20 companies, like Apple, Nvidia, Google, Coca-Cola and McDonald's, plus gold and silver, drop straight into your own wallet. For most people, it is their first time ever holding stocks.\n\nIn this short:\n{LIST}\n\nEvery step by step video, free to watch:\n\n{L}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MINT #Solana #TokenizedStocks #Crypto #Shorts",
'TikTok': f"What if your crypto wallet could collect stocks? 📈 Hold MINT on Solana, and tokenized stocks from 20+ companies, plus gold and silver, drop straight into your own wallet 👛\n\nEvery step by step video (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who has never held a stock.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #CryptoTok #Solana #TokenizedStocks #Crypto #fyp",
'Instagram Reels': f"What if your crypto wallet could collect stocks? 📈\n\nIn this reel:\n{LIST}\n\nEvery step by step video (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who has never held a stock.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana #TokenizedStocks #Web3 #CryptoCommunity",
'Facebook Reels': f"What if your crypto wallet could collect stocks? 📈 Hold one coin, MINT, on Solana, and tokenized stocks from 20+ companies, plus gold and silver, drop straight into your own wallet. Nothing to claim, keep them or sell them any time, and only you hold the keys.\n\nEvery step by step video, free to watch:\n\n{L}\n\n🔖 Save this, and share it with a friend who has never held a stock.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana",
'Telegram / WhatsApp status': f"What if your crypto wallet could collect stocks? 📈 Hold MINT, and tokenized stocks drop into your own wallet.\n\n{L}\n\nLet's Get This Crypto! 💪",
}
LIM = {'YouTube Shorts title': 100, 'YouTube Shorts description': 5000, 'TikTok': 2200, 'Instagram Reels': 2200,
       'Facebook Reels': 63206, 'Telegram / WhatsApp status': 200}
for k, v in P.items():
    assert '—' not in v and '–' not in v, k
    n = len(v.encode('utf-16-le')) // 2
    assert n <= LIM[k], (k, n); print(k, n)
open('MoveMint-Short-2c-POSTING-PACK.txt', 'w').write('\n\n'.join(f'=== {k}\n{v}' for k, v in P.items()) + '\n')
