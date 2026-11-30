SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
NOTE = "What you receive from holding MINT depends on trading, and is never guaranteed."
L = "👉 mtgtribe.com/mint 👈"
P = {
'yt_title': "AI Checks Every Push-Up 💪 But The Workout Is Optional",
'yt_desc': f"MoveMint's founder and developer on the workouts inside MoveMint World. There's a push-up contest in the missions where AI tracks every move, so only perfect push-ups count, with up-downs and burpees coming next. Right now the game tracks your walking, your sprints and the things you catch around your neighbourhood. And the twist: the workout is optional. Holding MINT is a separate way to receive rewards, with stocks and metals landing in your wallet.\n\nIn this short:\n💪 A push-up contest in the missions\n🤖 AI tracks every move\n🔜 Up-downs and burpees coming next\n🚶 Walking, sprints and catching things\n🙌 The workout is optional\n\nEvery video and the 4 simple steps:\n\n{L}\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #PushUps #Fitness #Crypto #Shorts",
'tt': f"AI checks every push-up 💪 Only perfect reps count in MoveMint World's push-up contest. The twist? The workout is optional 🙌\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to your gym buddy.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #PushUps #FitTok #CryptoTok #fyp",
'ig': f"AI checks every push-up 💪 Only perfect reps count.\n\nIn this reel:\n🏆 A push-up contest in MoveMint World's missions\n🤖 AI tracks every move\n🔜 Up-downs and burpees coming next\n🚶 Walking, sprints and catching things around your neighbourhood\n🙌 The twist: the workout is optional\n\nEvery video and the 4 simple steps (link in my bio):\n\n{L}\n\n🔖 Save this, and send it to your gym buddy.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #PushUps #FitnessMotivation #Crypto #Solana #Web3",
'fb': f"AI checks every push-up 💪 MoveMint's founder explains the push-up contest in MoveMint World, where only perfect reps count, what the game tracks right now, and the twist: the workout is optional.\n\nEvery video and the 4 simple steps:\n\n{L}\n\n🔖 Save this, and share it with your gym buddy.\n\n{NOTE}\n\n{SIG}\n\n#MoveMint #MoveToEarn #Fitness",
'tg': f"AI checks every push-up 💪 Only perfect reps count. The twist? The workout is optional.\n\n{L}\n\nLet's Get This Crypto! 💪",
}
LIM = {'yt_title': 100, 'yt_desc': 5000, 'tt': 2200, 'ig': 2200, 'fb': 63206, 'tg': 200}
for k, v in P.items():
    assert '—' not in v and '–' not in v, k
    n = len(v.encode('utf-16-le')) // 2
    assert n <= LIM[k], (k, n); print(k, n)
open('MoveMint-Founder-Clip-4-POSTING-PACK.txt', 'w').write('\n\n'.join(f'=== {k}\n{v}' for k, v in P.items()) + '\n')
