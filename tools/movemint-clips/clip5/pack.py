SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
NOTE = "A rug pull is when the people behind a coin take the money and disappear. Check before you buy: every MINT reward is posted on chain for anyone to see."
L = "👉 mtgtribe.com/mint 👈"
P = {
'yt_title': "He Got Rug Pulled. So He Built This. 🧶 The MoveMint Story",
'yt_desc': f"MoveMint's founder and developer has been rug pulled and scammed more times than he can count. His answer: crypto needs a change, a movement. That's where the name MoveMint comes from. And the real reason he works day and night? His first child is on the way. He's building for someone.\n\nIn this short:\n😤 Rug pulled and scammed, again and again\n🛑 Why crypto needs a change\n✊ It needs a movement, literally\n💡 MOVE + MINT: where the name comes from\n🤍 Who he's really building for\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #RugPull #Solana #Shorts",
'tt': f"He got rug pulled. So he built this 🧶 MoveMint's founder on why crypto needs a movement, where the name comes from, and who he's really building for 🤍\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who got burned in crypto.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #CryptoTok #RugPull #Solana #Crypto #fyp",
'ig': f"He got rug pulled. So he built this 🧶\n\nIn this reel:\n😤 Rug pulled and scammed, again and again\n🛑 Why crypto needs a change\n✊ It needs a movement, literally\n💡 MOVE + MINT: where the name comes from\n🤍 Who he's really building for\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who got burned in crypto.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #RugPull #Solana #Web3 #CryptoCommunity",
'fb': f"He got rug pulled. So he built this 🧶 MoveMint's founder on being scammed, why crypto needs a movement, where the name MoveMint comes from, and the real reason he builds day and night.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with a friend who got burned in crypto.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #Crypto #RugPull",
'tg': f"He got rug pulled. So he built this 🧶 The story behind the name MoveMint.\n\n{L}\n\nLet's Get This Crypto! 💪",
}
LIM = {'yt_title': 100, 'yt_desc': 5000, 'tt': 2200, 'ig': 2200, 'fb': 63206, 'tg': 200}
for k, v in P.items():
    assert '—' not in v and '–' not in v, k
    n = len(v.encode('utf-16-le')) // 2
    assert n <= LIM[k], (k, n); print(k, n)
open('MoveMint-Founder-Clip-5-POSTING-PACK.txt', 'w').write('\n\n'.join(f'=== {k}\n{v}' for k, v in P.items()) + '\n')
