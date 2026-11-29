SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
NOTE = "Mint Points can turn into MINT when approved."
L = "👉 mtgtribe.com/mint 👈"
P = {
'yt_title': "Stop Staring At Charts All Day 🌳 Why He Built MoveMint",
'yt_desc': f"MoveMint's founder and developer on why he built it: too many crypto traders sit in a chair staring at screens all day. MoveMint World gets you outside instead. Walk your neighbourhood, catch things in augmented reality with your real camera, and collect Mint Points. AI even checks your push-ups.\n\nIn this short:\n😩 Why screens all day is a problem\n🌳 A crypto game you play outside\n🤖 AR, AI and Mint Points\n🔍 How to find MoveMint World\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #Crypto #AugmentedReality #Shorts",
'tt': f"Stop staring at charts all day 🌳 The founder of MoveMint built a crypto game you play outside: walk, catch things in AR, collect Mint Points. AI even checks your push-ups 🤖\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who trades all day.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #CryptoTok #Fitness #AR #fyp",
'ig': f"Crypto traders: stop staring at charts all day 🌳 MoveMint's founder and developer built a game that gets you outside.\n\nIn this reel:\n😩 Why he built it\n🚶 Walk your neighbourhood, catch things in AR\n⭐ Collect Mint Points\n🤖 AI checks your push-ups\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to a friend who trades all day.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #Crypto #FitnessMotivation #AugmentedReality #Solana #Web3",
'fb': f"Stop staring at charts all day 🌳 The founder and developer of MoveMint explains why he built a crypto game you play outside: walk, catch things in augmented reality, collect Mint Points.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with a friend who trades all day.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #Crypto",
'tg': f"Stop staring at charts all day 🌳 MoveMint's founder built a crypto game you play outside. Hear why.\n\n{L}\n\nLet's Get This Crypto! 💪",
}
for k, v in P.items():
    assert '\u2014' not in v and '\u2013' not in v, k
    print(k, len(v.encode('utf-16-le')) // 2)
