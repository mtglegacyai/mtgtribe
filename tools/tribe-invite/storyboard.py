"""python3 storyboard.py PICTURES_DIR OUT_DIR: the storyboard page of the MTG TRIBE invite (words, times, pictures)."""
import sys,re,html
from PIL import Image
src,out=sys.argv[1:3]
S=[ # (title, his words, what you see)
('The empty chair','See that empty chair? I kept it for you.','A long table at sunset, lanterns, people talking and eating. One gold chair stays empty, right in front of you.'),
('Hello','Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video. I\'m inviting you into my community: the MTG TRIBE.','Your approved photo in its gold ring, with the table behind you.'),
('What the tribe is','It\'s a WhatsApp group for people who want to learn about crypto and new projects, one step at a time. You watch. You try it yourself. Then you show someone else.','The group chat on a giant phone. One person watches, one tries it and jumps for joy, one shows a child.'),
('What you get','Here\'s what you get at the table. Tutorials. Explainer videos. Reminders before the live calls. And when you\'re stuck, you ask me.','Four dishes arrive, each one on its word: play, steps, bell, question mark.'),
('The five roads','So, what are we busy with right now? Five things. One: Private Alpha, a new app that isn\'t open to the public yet. You can ask to become a beta tester. Two: PRENET. It\'s free to join. Three: Parity Arbitrage. It looks for price gaps between prediction markets, and it\'s by invitation. Four: Bellver Cards, so you can spend your crypto like cash. And five: Aureus Alliance, shares in gold mining.','A signpost at a crossroads. Each sign lights up as you say its name, in your order.'),
('You choose','You don\'t have to join all five. You don\'t have to join any of them today. Learn first, then choose for yourself.','Two friends sit on a bench and read before they pick a road.'),
('Your own keys','I\'ll also teach you to stand on your own feet. Your wallet. Your keys. Your decisions.','She opens her own safe with her own key. You stand next to her with your hands behind your back.'),
('Your own website','Want your own website? I build those too, with your name on it, and your links inside.','Builders finish a website. The last block goes in and the name lights up.'),
('A chair for someone else','And then comes my favourite part. You pull out a chair for somebody else. Because we learn best when we teach others.','The one who sat down first now pulls out the gold chair for a newcomer.'),
('The invitation','So, come and sit down. Go to MTG tribe dot com slash group, tap Join, and say hello. I\'ll see you inside.','The phone shows your address and the green Join button. A finger taps it on the word "Join".'),
('Your signature ending','It pays to pay attention, and take action. This is education, not financial advice, so always do your own research. Thank you for watching to the end. And thank yourself for taking massive action. You are the best, and I\'ll see you in the next one.','The chair is taken and the whole table cheers. Your signature, the address, and your theme song sings "Let\'s Get This Crypto".'),
]
t=0;R=[];new=0
for i,(a,b,c) in enumerate(S):
    d=len(b.split())/2.45+len(re.findall(r'[.:?]',b))*.18+(.9 if i<10 else 5.5)
    R.append((t,t+d));t+=d
    if i<10: new+=len(b)
mm=lambda x:f'{int(round(x))//60}:{int(round(x))%60:02d}'
for i in range(11): Image.open(f'{src}/s{i:02d}.jpg').resize((720,1280),Image.LANCZOS).save(f'{out}/s{i:02d}.webp',quality=82)
e=html.escape
rows=''.join(f'<li id="scene-{i+1}"><img src="s{i:02d}.webp" width="720" height="1280" alt="{e(c)}"{"" if i<2 else " loading=lazy"}><div><p class="tm">{mm(R[i][0])} to {mm(R[i][1])}</p><h3>{i+1}. {e(a)}</h3><p class="say">{e(b)}</p><p>{e(c)}</p></div></li>' for i,(a,b,c) in enumerate(S))
script='\n\n'.join(b for a,b,c in S)
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tribe invite storyboard</title>
<meta name="claude:search" content="The storyboard of a new invitation video for the MTG TRIBE WhatsApp community: eleven vertical 3D pictures of one evening at a long table, each with the exact words, its time and what happens on screen, then the full script to copy. A shot list or film plan on a warm dusk background.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap"><style>
*{{box-sizing:border-box;min-width:0}}html{{color-scheme:dark}}body{{margin:0;background:#211433;color:#fbf1e2;font:17px/1.55 Figtree,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3,p,ol,ul{{margin:0}}h1{{font-size:clamp(34px,6.4vw,54px);line-height:1.05;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}h2{{font-size:clamp(27px,4.4vw,38px);line-height:1.1;font-weight:800;letter-spacing:-.02em;text-wrap:balance}}h3{{font-size:24px;line-height:1.2;font-weight:800}}
section,header{{padding:clamp(30px,5vw,60px) max(20px,calc(50vw - 480px))}}
header{{background:linear-gradient(180deg,#171034,#5a3350 62%,#b56a45);display:grid;gap:26px;grid-template-columns:minmax(0,1fr)}}header p{{font-size:19px;max-width:36em}}header img{{width:min(100%,340px);height:auto;border-radius:22px;justify-self:center;box-shadow:0 26px 60px rgba(20,8,20,.5)}}
.t{{display:grid;gap:14px;align-content:center}}.f{{list-style:none;padding:0;display:grid;gap:8px;font-weight:600}}.f b{{color:#ffcf6b}}
#board{{background:#211433}}#board ol{{list-style:none;padding:0;margin-top:28px;display:grid;gap:44px}}#board li{{display:grid;gap:18px;grid-template-columns:minmax(0,1fr);align-items:center}}#board img{{width:min(100%,360px);height:auto;border-radius:20px;justify-self:center;display:block}}#board li div{{display:grid;gap:10px}}
.tm{{color:#ffcf6b;font-weight:800;font-variant-numeric:tabular-nums}}.say{{font-size:21px;line-height:1.42;font-weight:600;color:#fff}}.say+p{{color:#dcc9d6}}
#change{{background:#7a3f2c}}#change .g{{display:grid;gap:26px;margin-top:22px}}#change ul,#plan ul{{padding-left:1.15em;display:grid;gap:9px;margin-top:10px}}
#plan{{background:#3a2347}}#plan ul{{margin-top:18px}}#script{{background:#171034}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;margin:16px 0 0;max-width:40em}}
button{{margin-top:16px;min-height:48px;padding:0 22px;border:0;border-radius:99px;background:#ffcf6b;color:#2b1805;font:800 17px Figtree,system-ui,sans-serif;cursor:pointer}}button:focus-visible{{outline:3px solid #fff;outline-offset:3px}}
@media(min-width:680px){{header{{grid-template-columns:minmax(0,1fr) 320px;gap:44px}}#board li{{grid-template-columns:270px minmax(0,1fr);gap:34px}}#change .g{{grid-template-columns:repeat(2,minmax(0,1fr));gap:40px}}}}
</style></head><body>
<header><div class="t"><h1>I kept this chair for you</h1><p>The new MTG TRIBE invitation is one evening at one long table. It opens on an empty chair. By the end, the viewer is sitting in it, and pulling out a chair for someone else.</p>
<ul class="f"><li><b>About {mm(round(t/5)*5)}</b> long (today's invite is 2:48)</li><li><b>Your voice,</b> MTG Master Voice V3</li><li><b>One step at the end:</b> mtgtribe.com/group</li></ul></div><img src="s08.webp" width="720" height="1280" alt="At the long table, one person pulls out a gold chair for a newcomer"></header>
<section id="board"><h2>The film, scene by scene</h2><p>The pictures are real stills from our 3D studio. In the film everything moves. Times are estimates until your voice is recorded.</p><ol>{rows}</ol></section>
<section id="change"><h2>What changes from today's video</h2><div class="g"><div><h3>Out</h3><ul><li>"My ALTRUVA guide"</li><li>The old TikTok name, said out loud</li><li>The farmer, the gym and the risk meter</li><li>The silent opening about losing money</li></ul></div><div><h3>Stays</h3><ul><li>Your own wallet, your own keys</li><li>Websites built for your people</li><li>"We learn best when we teach others"</li><li>The address mtgtribe.com/group, your signature and your theme song</li></ul></div></div></section>
<section id="plan"><h2>How I'd make it</h2><ul><li><b>Two cuts from one recording.</b> Your website gets the full film. Your socials get a shorter one, about 1:50, without scene 5 and the "all five" line, because your promo rule is no project names, and Parity asked that its link isn't posted publicly.</li><li><b>Easy to update.</b> Scene 5 is recorded as its own piece. When your list changes, only that piece is redone.</li><li><b>"Five things", not "five income streams".</b> PRENET doesn't allow income talk, so your voice never says income next to its name.</li><li><b>Almost no HeyGen credits.</b> Only your voice, about {new:,} characters, roughly 5 to 8 credits. You have 186 left. The ending reuses lines you already recorded. The pictures cost nothing. Your photo is used, not a talking avatar.</li><li><b>Sizes:</b> tall for your website, Reels and Shorts, 4:5 for your WhatsApp status, and wide for YouTube.</li><li><b>Nothing goes live</b> until you've watched the finished film and said yes.</li></ul></section>
<section id="script"><h2>The full script</h2><pre id="words">{e(script)}</pre><button id="copy" type="button">Copy the script</button></section>
<script>{{const b=document.getElementById('copy');b.addEventListener('click',()=>navigator.clipboard.writeText(document.getElementById('words').textContent).then(()=>{{b.textContent='Copied'}},()=>{{b.textContent='Select the words above to copy'}}))}}</script></body></html>'''
assert not re.search('[\u2013\u2014]',page)
open(out+'/index.html','w').write(page);print('length',mm(t),'new characters',new,'without 5:',mm(t-(R[4][1]-R[4][0])))
