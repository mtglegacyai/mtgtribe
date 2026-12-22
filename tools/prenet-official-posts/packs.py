"""Posting packs for PRENET's three official videos (MTG, 5 Dec 2026): TikTok, Facebook, YouTube, Instagram, Telegram status,
WhatsApp status. python3 packs.py OUT_DIR writes one pack per video. Every link carries ?utm_source=<platform>."""
import os, sys
OUT = sys.argv[1]
SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
FAIR = 'PRENET registration is free. Signing up is not a promise of income.'
P = 'https://mtgtribe.com/prenet?utm_source='; G = 'https://mtgtribe.com/prenet/what-is-prenet?utm_source='
V = [
 dict(k='Teaser', length='1:33', yt='When Will You Join? PRENET Official Teaser | 100K+ Members, Free To Join',
      hook='When will you join? 🌍', facts=['✔️ 100,000+ members in 229 countries', '✔️ Free to join, no investment',
      '✔️ Projects connect later, only if you choose'],
      line='People are joining PRENET from every continent. One free registration, and new projects like NEX Generation Systems, Gaming and Entertainment, and Health and Lifestyle connect later, only if you opt in.',
      chapters=None, tags='PRENET, PRENET teaser, PRENET official, what is PRENET, PRENET free sign up, prenet world, pre-launch, MTG Tribe',
      status='When will you join? 🌍 PRENET: 100,000+ members, 229 countries, free to join. Claim your free place 👉 mtgtribe.com/prenet?utm_source={p}',
      ask='Which country are you watching from? Tell me below 👇'),
 dict(k='Intro', length='2:54', yt='What Is PRENET? Stop Starting From Zero | Official PRENET Intro',
      hook='Tired of starting from zero with every new company? 😩', facts=['✔️ One free registration, four team structures',
      '✔️ Matrix, Global Line, Unilevel and Binary', '✔️ 32 languages, 229 countries', '✔️ Build once. Connect to what is next.'],
      line="This is PRENET's official intro: why every new project makes you start again, and how PRENET lets you build your network once and keep it for what comes next.",
      chapters=['0:00 Why every new project makes you start again', '0:20 PRENET, a pre-networking platform', '1:03 Four structures: Matrix, Global Line, Unilevel, Binary',
                '1:20 Global from day one, in 32 languages', '1:36 You decide what you take part in', '1:51 What comes next: NEX Generation Systems and PAIOS',
                '2:13 New projects connect to the network', "2:38 Build once. Connect to what's next."],
      tags='PRENET, what is PRENET, PRENET explained, PRENET intro, PRENET official, PRENET review, network building, pre-launch, MTG Tribe',
      status='Tired of starting from zero with every new company? 😩 PRENET: build once, connect to what is next. Free 👉 mtgtribe.com/prenet?utm_source={p}',
      ask='Have you ever had to start from zero with a new company? Tell me below 👇'),
 dict(k='How-It-Works', length='4:12', yt='How PRENET Works: 1 Free Sign-Up, 4 Team Structures | Official Explainer',
      hook='1 free sign-up. 4 team structures. Here is how PRENET works 👇', facts=['✔️ Free registration, no fees',
      '✔️ Your position starts the moment you register', '✔️ Placed in all 4 structures at once', '✔️ Partner companies are checked before they connect'],
      line="PRENET's official explainer, step by step: why the timing of your entry matters, how one registration places you in four structures, and how new projects connect to the network.",
      chapters=['0:00 Community, network and shared buying power', '0:10 Free registration, no fees', '0:21 Why the timing of your entry matters',
                '0:38 One registration, four structures', '1:09 One international community', '1:32 Companies come to the network',
                '2:06 Your structure is carried into new projects', '2:21 Your back office and your four positions',
                '2:42 Project areas: AI, software, health, gaming, learning', '3:03 What registering alone does and does not include',
                '3:39 Build your community once', '3:58 Get started for free'],
      tags='how PRENET works, PRENET explained, PRENET structures, PRENET matrix, PRENET binary, PRENET unilevel, PRENET global line, PRENET free, MTG Tribe',
      status='1 free sign-up = 4 team structures 🧩 How PRENET works, in 4 minutes. Claim your free place 👉 mtgtribe.com/prenet?utm_source={p}',
      ask='Which of the 4 structures do you want explained next? Tell me below 👇'),
]
def block(title, body): return f'===== {title} =====\n\n{body.strip()}\n\n'
for v in V:
    f = '\n'.join(v['facts'])
    yt = (f"{v['line']} Claim your free place:\n\n👉 {P}youtube\n\n{f}\n\n" + (('Chapters:\n\n' + '\n'.join(v['chapters']) + '\n\n') if v['chapters'] else '') +
          f"{v['ask']}\n\nThe full guide, what PRENET is and what it is not:\n\n👉 {G}youtube\n\nJoin my free WhatsApp group for PRENET updates and Zoom trainings:\n\n👉 https://mtgtribe.com/group\n\n"
          f"Telegram:\n\n👉 https://t.me/mtgtribe\n\nFacebook:\n\n👉 https://www.facebook.com/mtgtribe\n\nTikTok: @musathegiant\n\n"
          f"Official PRENET video, shared by MTG.\n\n{FAIR}\n\n{SIG}\n\n#PRENET #PreLaunch #MTGTribe")
    tt = f"{v['hook']}\n\n{v['line']}\n\n{f}\n\nClaim your free place (link in my bio):\n\n👉 mtgtribe.com/prenet\n\n{v['ask']}\n\n{SIG}\n\n#PRENET #PreLaunch #MTGTribe #BuildYourTeam #SouthAfrica"
    ig = tt.replace('#SouthAfrica', '#Community')
    fb = (f"{v['hook']}\n\n{v['line']}\n\n{f}\n\nClaim your free place:\n\n👉 {P}facebook\n\nThe full guide, what PRENET is and what it is not:\n\n👉 {G}facebook\n\n"
          f"{v['ask']}\n\n{FAIR}\n\n{SIG}\n\n#PRENET #PreLaunch #MTGTribe")
    tg = v['status'].format(p='telegram'); wa = v['status'].format(p='whatsapp')
    assert len(tg) <= 200, (v['k'], len(tg))
    files = (f"Files: YouTube PRENET-{v['k']}-16x9 (the original wide video) + YouTube-Thumbnail; TikTok, Instagram and Facebook PRENET-{v['k']}-9x16 + Cover-9x16;\n"
             f"Telegram status and WhatsApp status PRENET-{v['k']}-Status-59s (Telegram stories take up to 60 s: the opening, then the ending).\n\n")
    out = (f"PRENET OFFICIAL {v['k'].upper().replace('-', ' ')} ({v['length']}): POSTING PACK (5 Dec 2026)\n" + files +
           block('YOUTUBE: TITLE', v['yt']) + block('YOUTUBE: DESCRIPTION', yt) + block('YOUTUBE: TAGS', v['tags']) +
           block('YOUTUBE: PINNED COMMENT', f"Claim your free PRENET place here 👉 {P}youtube\n\n{v['ask']}") +
           block('TIKTOK (cover: Edit cover, Upload, the Cover-9x16 image; the address in the caption, never "link in bio")', tt) +
           block('INSTAGRAM REELS (cover: Edit cover, Add from camera roll; the address in the caption, never "link in bio")', ig) + block('FACEBOOK (Reels or page post)', fb) +
           block(f'TELEGRAM STATUS ({len(tg)} characters)', tg) + block('WHATSAPP STATUS', wa))
    assert '–' not in out and '—' not in out
    open(os.path.join(OUT, f"PRENET-{v['k']}-POSTING-PACK.txt"), 'w', encoding='utf-8').write(out)
    print(v['k'], 'yt title', len(v['yt']), 'telegram', len(tg))
