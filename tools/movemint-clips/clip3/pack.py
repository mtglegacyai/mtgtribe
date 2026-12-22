SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
NOTE = "Only you hold the keys, so keep your 12 recovery words on paper and never share them."
L = "👉 mtgtribe.com/mint 👈"
P = {
'yt_title': "Even The Founder Can't Open Your Wallet 🔐 MoveMint",
'yt_desc': f"MoveMint's founder and developer explains why your MoveMint wallet is yours alone. It is decentralized: nobody can open it but you, not even him. You can move your SOL, your MINT and your tokenized stocks to any Solana wallet, any time, and he explains how the rewards still reach you wherever you hold your MINT.\n\nIn this short:\n🔐 Only you can open your wallet\n🚫 Even the founder can't get in\n💸 Move your tokens any time\n👛 Any Solana wallet works\n⚡ Rewards sent out automatically\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #SelfCustody #Crypto #Solana #Shorts",
'tt': f"Even the founder can't open your wallet 🔐 MoveMint's developer explains: nobody can get in but you. Move your SOL, MINT and stocks to any Solana wallet, any time ⚡\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who asks \"is my crypto safe?\"\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #CryptoTok #Solana #SelfCustody #Crypto #fyp",
'ig': f"Who can open your MoveMint wallet? Only you 🔐 Not even the founder.\n\nIn this reel:\n🚫 Even the founder can't get in\n💸 Move your SOL, MINT and stocks any time\n👛 Any Solana wallet works\n⚡ Rewards sent out automatically, wherever you hold\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who asks \"is my crypto safe?\"\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana #SelfCustody #Web3 #CryptoWallet",
'fb': f"Even the founder can't open your wallet 🔐 MoveMint's founder and developer explains why your wallet is yours alone, how you can move your tokens to any Solana wallet any time, and how the rewards still reach you wherever you hold.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with a friend who asks \"is my crypto safe?\"\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #Solana",
'tg': f"Even the founder can't open your wallet 🔐 Only you can. Hear it from him.\n\n{L}\n\nLet's Get This Crypto! 💪",
}
LIM = {'yt_title': 100, 'yt_desc': 5000, 'tt': 2200, 'ig': 2200, 'fb': 63206, 'tg': 200}
for k, v in P.items():
    assert '—' not in v and '–' not in v, k
    n = len(v.encode('utf-16-le')) // 2
    assert n <= LIM[k], (k, n); print(k, n)
open('pack.txt', 'w').write('\n\n'.join(f'=== {k}\n{v}' for k, v in P.items()) + '\n')
