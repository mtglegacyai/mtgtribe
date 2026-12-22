SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
RISK = "Tokenized stocks follow the real share price. What each holder receives depends on trading."
L = "👉 mtgtribe.com/mint 👈"
P = {
'yt_title': "Stocks, Gold & Silver Dropped In Your Wallet? 📈 The Founder Explains",
'yt_desc': f"MoveMint's founder and developer explains it in his own words: hold MINT and tokenized stocks, gold, silver and more drop into your own wallet, multiple times a day. Nothing to claim.\n\nIn this short:\n📈 What lands in your wallet\n🥇 Stocks, cash, gold, silver and bonds\n🪂 How the airdrops reach you\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{RISK}\n\n{SIG}\n\n#MoveMint #TokenizedStocks #Crypto #Solana #Shorts",
'tt': f"Stocks, gold and silver dropped into your wallet, just for holding MINT? 📈 The founder explains it in his own words.\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who wants to start with stocks.\n\n{RISK}\n\n{SIG}\n\n#MoveMint #TokenizedStocks #CryptoTok #Solana #Stocks #fyp",
'ig': f"Stocks, gold and silver dropped into your own wallet, just for holding MINT? 📈 Hear it from the founder and developer himself.\n\nIn this reel:\n📈 What lands in your wallet\n🥇 Stocks, cash, gold, silver and bonds\n🪂 Airdrops multiple times a day, nothing to claim\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who wants to start with stocks.\n\n{RISK}\n\n{SIG}\n\n#MoveMint #TokenizedStocks #Crypto #Solana #Stocks #FinTech #CryptoNews",
'fb': f"Stocks, gold and silver dropped into your own wallet, just for holding MINT? 📈 The founder and developer of MoveMint explains it in his own words.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with a friend who wants to start with stocks.\n\n{RISK}\n\n{SIG}\n\n#MoveMint #TokenizedStocks #Crypto",
'tg': f"Stocks, gold and silver dropped into your wallet, just for holding MINT. 📈 Hear it from the founder.\n\n{L}\n\nLet's Get This Crypto! 💪",
}
for k, v in P.items():
    assert '\u2014' not in v and '\u2013' not in v, k
    print(k, len(v), len(v.encode('utf-16-le')) // 2)
