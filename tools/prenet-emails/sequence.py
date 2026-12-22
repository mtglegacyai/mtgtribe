"""MTG's 21-email PRENET sequence (MTG, 12 Dec 2026: "the first three ones must go out 3 days in a row ... make sure that they actually
register and create their pre-net account ... Then ... every other day ... each and every single one compelling ... if where possible,
include a video ... a compelling lesson ... In total, I want to have 21 emails").

python3 tools/prenet-emails/sequence.py      writes the WELCOME and SERIES block into Code.gs (between the SEQUENCE markers) and
                                             sequence-preview.html (every email, as a lead will see it, for checking)

Schedule (days after the opt-in): email 1 at once (the welcome), 2 on day 1, 3 on day 2, then every other day: 4 on day 4 ... 21 on day 38.
Emails 1 to 3 have one job: the PRENET account (most people think opting in on mtgtribe.com/prenet is registering). Every email after that
teaches one thing, links one video where possible (thumbnails in R2 bitcoinwealth-media/downloads/prenet-email/, the videos in
downloads/prenet-*), and ends on a clear action. The script adds the gold "Not registered yet?" box, the four links, the signature and
the footer to every email. Rules: PRENET forbids income talk (never money, earnings or payouts), no dashes, no fear; true facts only
(tools/prenet/BACKOFFICE.md, the guide). Numbers that age are dated or kept evergreen ("over 120,000", "thousands every day")."""
import html, json, os, re, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
M = 'https://media.bitcoinwealthpays.com/downloads/'
REG = 'https://prenet.world/ref/mtg'
LOGIN = 'https://prenet.world/login'
GROUP = 'https://mtgtribe.com/group'
TG = 'https://t.me/Prenetofficial_Global'
G = 'https://mtgtribe.com/prenet/what-is-prenet?utm_source=email&utm_campaign=sequence'
LOGINHELP = 'https://mtgtribe.com/prenet/login?utm_source=email&utm_campaign=sequence'
GLM = 'https://mtgtribe.com/prenet/global-line-matrix?utm_source=email&utm_campaign=sequence'
NEXP = 'https://mtgtribe.com/prenet/nex-generation-systems?utm_source=email&utm_campaign=sequence'
WA = lambda msg: 'https://wa.me/27721714626?text=' + urllib.parse.quote(msg)
DONE = WA("Hi MTG, I just created my PRENET account. My PRENET username is: ")
HELP = WA("Hi MTG, I need help creating my PRENET account.")
PAGE = WA("Hi MTG, I joined PRENET through you and I would like my own free PRENET page. My PRENET username is: ")

V = {   # key: (video link, label)
 'teaser': (M + 'prenet-official/PRENET-Teaser-9x16.mp4', "PRENET's Official Teaser (1:33)"),
 'ex1': (M + 'prenet-explainers/PRENET-Explainer-1-9x16.mp4', 'Build Your Team Before It Launches (0:52)'),
 'short3': (M + 'prenet-shorts/PRENET-Short-3-Late-Again-9x16.mp4', 'Late Again? How To Be Early, For Once (1:34)'),
 'ex2': (M + 'prenet-explainers/PRENET-Explainer-2-9x16.mp4', 'Why Start From Zero Again? (0:50)'),
 'ex3': (M + 'prenet-explainers/PRENET-Explainer-3-9x16.mp4', 'The 4 Sleeping Giants (0:59)'),
 'how': (M + 'prenet-official/PRENET-How-It-Works-9x16.mp4', 'How PRENET Works (4:12)'),
 'ex4': (M + 'prenet-explainers/PRENET-Explainer-4-9x16.mp4', '64,863 Joined After Me In 11 Days (0:52)'),
 'intro': (M + 'prenet-official/PRENET-Intro-9x16.mp4', "PRENET's Official Intro (2:54)"),
 'whatis': (M + 'prenet-official/PRENET-What-Is-Prenet-9x16.mp4', 'What Is PRENET? The Full Official Explainer (6:48)'),
 'short2': (M + 'prenet-shorts/PRENET-Short-2-9x16.mp4', 'I Just Got Promoted (1:15)'),
 'three': (M + 'prenet-official/PRENET-Three-People-Same-Day-9x16.mp4', 'Three People, Same Day (4:55)'),
 'ad1': (M + 'prenet-ads/PRENET-Ad-1-9x16.mp4', "You're Still Early. But Not For Long (0:29)"),
 'worlds': ('https://mtgtribe.com/prenet/what-is-prenet?t=152&utm_source=email&utm_campaign=sequence#v-worlds', 'One Community. Infinite Worlds: The NEX Part (from 2:32)'),
 'short1': (M + 'prenet-shorts/PRENET-Short-1-9x16.mp4', 'Most People Join Late. Don\'t Be At The Back (2:05)'),
 'dash': ('https://mtgtribe.com/prenet/login?utm_source=email&utm_campaign=sequence#v-dash', 'Your PRENET Dashboard, Click By Click (3:18)'),
 'level4': (M + 'prenet-posts/PRENET-Level-4-Unlocked-9x16.mp4', '17 Days In: Level 4 Unlocked (0:30)'),
}
IMG = lambda k: M + 'prenet-email/prenet-email-' + k + '.jpg'

# ---------------------------------------------------------------- blocks: each gives (html, text)
def p(t): return ('<p style="margin:0 0 14px">' + t + '</p>', re.sub(r'<[^>]+>', '', t))
def h(t): return ('<p style="margin:6px 0 12px;font-size:19px;font-weight:bold;color:#0a1440">' + t + '</p>', re.sub(r'<[^>]+>', '', t).upper())
def li(items): return ('<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 14px">' + ''.join(
    '<tr><td valign="top" style="padding:0 10px 8px 0;font-size:16px">✔️</td><td style="padding:0 0 8px;font-size:16px;line-height:1.5">' + i + '</td></tr>' for i in items) + '</table>',
    '\n'.join('✔️ ' + re.sub(r'<[^>]+>', '', i) for i in items))
def btn(href, label, bg='#0a1440', color='#ffffff', mb=16):
    """A button that keeps its colour in every email app: the colour sits on a table cell (bgcolor) and on the link."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 ' + str(mb) + 'px"><tr><td align="center" bgcolor="' + bg +
            '" style="background:' + bg + ';border-radius:10px"><a href="' + html.escape(href) + '" style="display:block;background:' + bg + ';color:' + color +
            ';text-decoration:none;border-radius:10px;padding:15px 16px;font-size:17px;font-weight:bold;text-align:center">' + label + '</a></td></tr></table>',
            re.sub(r'<[^>]+>', '', label) + ': ' + href)
def reg(label='Create My Free PRENET Account 👉'):
    """The gold card (MTG, 12 Dec 2026): after the greeting, never above it. Its words, then the gold button."""
    b = btn(REG, label, '#f5b60f', '#1b1300', 0)
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:4px 0 18px"><tr><td bgcolor="#fff8e1" '
            'style="background:#fff8e1;border:2px solid #f5c02a;border-radius:12px;padding:16px 18px;color:#1a2033;font-size:16px;line-height:1.5">'
            '<p style="margin:0 0 12px"><b>Not registered yet?</b> Your free place only counts once your PRENET account exists, and it is free:</p>' + b[0] + '</td></tr></table>',
            'Not registered yet? Your free place only counts once your PRENET account exists, and it is free.\n' + b[1])
def done(): return btn(DONE, "📲 I've Registered: Send MTG My Username", '#1fbf5f')
def group(): return btn(GROUP, '💬 Join My WhatsApp Group (Live Call Links)', '#1fbf5f')
def tg(): return btn(TG, '📣 Join The Official PRENET Telegram', '#229ed9')
def vid(k, intro=None):
    url, label = V[k]
    out = ('<a href="' + html.escape(url) + '" style="display:block;margin:4px 0 8px;text-decoration:none"><img src="' + IMG(k) + '" alt="' +
           html.escape(label) + '" width="508" style="display:block;width:100%;max-width:508px;height:auto;border:0;border-radius:12px"></a>'
           '<p style="margin:0 0 18px;text-align:center;font-size:15px"><a href="' + html.escape(url) + '" style="color:#1a56d6;font-weight:bold">▶ Watch: ' +
           html.escape(label) + '</a></p>')
    return (out, '▶ Watch: ' + label + ': ' + url)
def img(src, href, alt):
    return ('<a href="' + html.escape(href) + '" style="display:block;margin:4px 0 16px"><img src="' + src + '" alt="' + html.escape(alt) +
            '" width="508" style="display:block;width:100%;max-width:508px;height:auto;border:0;border-radius:12px"></a>', alt + ': ' + href)
def ps(t): return ('<p style="margin:8px 0 14px;padding:12px 14px;background:#eef3ff;border-radius:10px;font-size:15px">' + t + '</p>', 'P.S. ' + re.sub(r'<[^>]+>', '', t).replace('P.S. ', ''))

# ---------------------------------------------------------------- the 21 emails
E = []
def email(day, subject, preview, title, *blocks):
    E.append(dict(day=day, subject=subject, preview=preview, title=title,
                  body=''.join(b[0] for b in blocks), text='\n\n'.join(b[1] for b in blocks)))

# 1, day 0: the welcome. One job: the account.
email(0, "{{FirstName}}, you're not in PRENET yet (1 step left) ⏳", 'Your place only counts once your free account exists. 2 minutes.',
  'Welcome! One Step Left ⏳',
  p('Welcome, and thank you for claiming your place with me. 🎉 I am really glad you are here.'),
  p('<b>One important thing first, because most people miss it:</b> claiming your place on my page was step 1. Your place in PRENET only '
    'exists once you create your <b>free PRENET account</b>. Until then, PRENET does not know you are there.'),
  reg(),
  h('It takes about 2 minutes'),
  li(['Tap the gold button. PRENET\'s registration opens with <b>me as your sponsor</b>.',
      'Fill in the short form and choose a password.',
      'Open the email PRENET sends you and confirm your address. Look in your spam folder too: the link is valid for 7 days.']),
  p('<b>Done?</b> Tap the green button and send me your PRENET username. I will welcome you personally and check that your place is saved. 🤝'),
  done(),
  p('While you are here, watch PRENET\'s 93 second teaser. It shows what you are stepping into:'),
  vid('teaser'),
  ps('P.S. Tomorrow I will show you exactly what changes the moment your account exists.'))

# 2, day 1
email(1, 'Did your PRENET account go through, {{FirstName}}? 🔐', 'A 2 second check that saves your place.',
  'Guest List Or Ticket? 🎟️',
  p('Yesterday you claimed your place on my page. Today, let\'s make sure it counts.'),
  p('Think of a concert. My page is like putting your name on the guest list. Your PRENET account is <b>the ticket in your hand</b>. '
    'Without the ticket, nobody lets you in, no matter how early you arrived.'),
  h('The 2 second check'),
  li(['Tap <b>Log In To PRENET</b> below. If you can log in and see your back office, you are in. Bookmark that page.',
      'If you cannot, tap <b>Create My Free PRENET Account</b>. It is free, and your place starts the moment you register.']),
  btn(LOGIN, '🔐 Log In To PRENET (Check My Account)'),
  reg(),
  h('What you get the second your account exists'),
  li(['Your own back office, with your place in <b>all 4 structures at once</b>.',
      'Your own personal invitation link, with share buttons and your own QR code.',
      'PRENET\'s official live webinars, in many languages, right inside your dashboard.',
      'Everyone who registers after you lines up behind you, from any country.']),
  p('Logged in? Here is your dashboard, <b>click by click</b>: your numbers, your 4 structures, where to copy your link, the live webinars and the presentation in your language.'),
  vid('dash'),
  done())

# 3, day 2
email(2, "{{FirstName}}, the line moved again overnight 🚌", "Thousands registered since yesterday. Here's why that matters to you.",
  'The Line Keeps Moving 🚌',
  p('Since you opted in two days ago, <b>thousands of people</b> registered in PRENET. Every single day.'),
  p('PRENET is now in <b>232 countries</b>. South Africa alone has over 11,000 members, the second most in the world after the Philippines.'),
  p('Here is why that matters. In PRENET your place is saved <b>in the order you register</b>. Everyone who registers after you lines up behind you. '
    'It works like a bus at its first stop: get on early and you pick your seat, get on at the last stop and you stand at the back.'),
  p('<b>And here is the part nobody tells you:</b> a place cannot be reserved, and you cannot move up the line later. The only moment that counts '
    'is the moment your account is created.'),
  vid('short3'),
  h('What stops people (and the fix)'),
  li(['<b>No sponsor link?</b> Use the gold button below. I am your sponsor.',
      '<b>No confirmation email?</b> Look in your spam folder. The link is valid for 7 days.',
      '<b>Forgot your password?</b> Use the reset option on the login page.']),
  btn(LOGINHELP, '🧭 PRENET Login Help, Step By Step'),
  reg('Take My Place In Line Now 👉'),
  btn(HELP, '🙋 Still Stuck? WhatsApp Me, I Will Help', '#1fbf5f'),
  ps('P.S. Registered already? Amazing. Tap "Log In To PRENET" below and bookmark it. From now on, my emails teach you how PRENET works, one lesson every other day.'))

# 4, day 4
email(4, 'Why do you always start from zero? 📱', 'The phone that deletes all your contacts every time you upgrade.',
  'Never Start From Zero Again 📱',
  p('You join a new company. You work hard for months and build a team. Then the company closes, or changes, or you move on.'),
  p('<b>And your team is gone. Back to zero.</b>'),
  p('It is like a phone that deletes all your contacts every time you upgrade. Nobody would accept that from a phone. Yet most people accept it every time a new opportunity comes along.'),
  p('PRENET turns it around: <b>first the community, then the projects.</b> You build your network once. When a new project connects, your structure is carried over into it. PRENET calls this mirroring.'),
  vid('ex2'),
  btn(G + '#what', '📘 See How PRENET Keeps What You Build'),
  ps('P.S. In 2 days: the 4 Sleeping Giants. PRENET\'s roadmap, phase by phase.'))

# 5, day 6
email(6, '4 sleeping giants are about to wake up 🛌', "PRENET's roadmap, phase by phase.",
  'The 4 Sleeping Giants 🛌',
  p('PRENET\'s own roadmap has four phases. Each phase switches on one structure and brings a project with it:'),
  li(['<b>Phase 1, Matrix:</b> NEX Generation Systems, an AI workspace in preparation.',
      '<b>Phase 2, Unilevel:</b> AURIVA, still under wraps.',
      '<b>Phase 3, the Global Line:</b> PAIOS.',
      '<b>Phase 4, Binary:</b> a future project, not named yet.']),
  p('Picture four lamps, all plugged in <b>before</b> the power is switched on. When the switch flips, every lamp that is already plugged in lights up. '
    'The structures grow with every new person, long before the first project opens.'),
  p('And you stay in control: every project is <b>opt-in</b>. You choose which ones you join.'),
  vid('ex3'),
  btn(G + '#next', '🛌 See The 4 Sleeping Giants On My Guide'),
  p('PRENET announces each project in its official Telegram channel first. Make sure you are in:'),
  tg())

# 6, day 8
email(8, '1 free sign-up, 4 structures (in plain words) 🧩', 'Matrix, Global Line, Unilevel and Binary, explained simply.',
  'Your 4 Structures 🧩',
  p('One free registration places you in <b>four structures at once</b>. Here they are, in plain words:'),
  li(['<b>Global Line:</b> everyone who joins PRENET after you, anywhere in the world, lines up behind you.',
      '<b>Matrix (3 x 3):</b> up to 3 people sit directly under each person, and the levels fill up one by one.',
      '<b>Unilevel:</b> the people you invite yourself, and the people they invite.',
      '<b>Binary:</b> two sides, left and right. In your dashboard you choose where new partners land: left, right or automatic (the smaller side).']),
  p('Why four? Because different projects can be built on different structures, and you are already sitting in all of them.'),
  vid('how'),
  btn(GLM, '🧩 The Global Line And The Matrix, Drawn Out'),
  ps('P.S. Next time: real numbers from my own back office, with dates.'))

# 7, day 10
email(10, '93,401 people joined PRENET after me 🤯', 'Proof from my own back office, with dates.',
  'Real Numbers, Real Dates 📊',
  p('I registered in PRENET on <b>22 November 2026</b>. Here is what my back office showed after that:'),
  li(['<b>3 December 2026:</b> 64,863 people had joined PRENET after me. In 11 days.',
      '<b>9 December 2026:</b> 85,440 people had joined after me. In 17 days.',
      '<b>12 December 2026:</b> 93,401 people had joined after me. In 20 days.']),
  p('Not money. <b>People.</b> Every one of them registered after me, so every one of them stands behind me in the Global Line.'),
  p('That is what timing looks like. The same is true for you: everyone who registers after the day you register lines up behind you.'),
  vid('ex4'),
  reg('Start My Own Count Today 👉'),
  p('Already registered? Log in and look at your own "Joined After Me" number. It grows every day.'))

# 8, day 12
email(12, 'Your PRENET link is your seat number 🎟️', 'Where to find it, and how to share it the right way.',
  'Your Link Is Your Seat Number 🎟️',
  p('Your PRENET account comes with your own <b>personal invitation link</b>. Everyone who registers through it joins your structures with you as their sponsor.'),
  h('Where to find it'),
  p('Tap <b>Log In To PRENET</b> below. On your dashboard, scroll to <b>Your Referral Link</b> and tap <b>Copy</b>. Under <b>Profile</b> you also get share buttons for WhatsApp and Telegram, and your own <b>QR code</b>.'),
  p('<a href="https://mtgtribe.com/prenet/login?t=69&utm_source=email&utm_campaign=sequence#v-dash" style="color:#1a56d6;font-weight:bold">▶ See it on screen: my dashboard video, from 1:09</a>'),
  h('How to share it, the right way'),
  li(['Send it to people you know who are tired of starting from zero.',
      'Let them understand first: send them PRENET\'s official intro below, then your link.',
      'No spam. PRENET\'s fair use rules ask every member to share in a friendly, honest way.']),
  vid('intro'),
  btn(LOGIN, '🔐 Log In And Copy My Link'),
  ps('P.S. Not sure what to say? In a few emails I will give you a short message you can copy word for word.'))

# 9, day 14
email(14, 'What PRENET is, and what it is NOT ✔️', 'Straight answers, so you can share it with confidence.',
  'What PRENET Is, And Is NOT',
  p('When you tell people about PRENET, these are the questions they ask. Here are the straight answers, from PRENET\'s own rules:'),
  li(['<b>It is</b> a free platform to build your network in advance, before the projects arrive.',
      '<b>It is run by</b> PreNet Enterprise Systems UG in Berlin, in the German company register under HRB 284602 B.',
      '<b>It is not an investment:</b> no money goes in, and no returns are promised.',
      '<b>It is not a product seller:</b> partner projects connect later, and you choose which ones you join. Each project has its own terms.']),
  vid('whatis'),
  btn(G + '#legit', '🛡️ Is PRENET Legit? The Facts You Can Check'),
  ps('P.S. Save this email. It answers 90% of the questions you will hear.'))

# 10, day 16
email(16, 'I got promoted. No boss. No interview. 🎉', 'What the 13 PRENET ranks are, and how people climb them.',
  'Ranks In PRENET 🏅',
  p('On 9 December 2026 my main rank in PRENET became <b>Leader, level 4 of 13</b>. Fusor, Starter, Builder, Leader: four levels in 17 days.'),
  p('Ranks in PRENET are <b>recognition</b>. They show how your structures are growing, through three careers: the Team Career, the Network Career and the Firstline Career.'),
  p('Everyone starts at level 1. Me too. The sooner you start, the sooner you climb.'),
  vid('short2'),
  btn(G + '#ranks', '🏅 See All 13 PRENET Ranks'))

# 11, day 18
email(18, '3 people found PRENET on the same day. Which one are you? 👀', 'Same information. Three different decisions.',
  'Three People, Same Day 👀',
  p('PRENET made a short film about this, and it is one of my favourites.'),
  li(['<b>Person 1</b> joins on day 1 and takes their place.',
      '<b>Person 2</b> says "I will do it later". Life gets busy, and the structure moves on.',
      '<b>Person 3</b> waits until everyone else is in, and says: "I should have joined earlier."']),
  p('Its line stays with me: <b>"You can still join. But you cannot choose yesterday\'s position."</b>'),
  vid('three'),
  reg('Be Person 1: Create My Free Account 👉'),
  p('Already in? Forward this video to the "Person 2" in your life. You know who it is. 😉'))

# 12, day 20
email(20, 'Where PRENET announces the first project 📣', 'Two places you want to be before launch day.',
  "Don't Miss Launch Day 📣",
  p('The first projects are on their way. When they come, the news moves fast, and these are the two places it lands first:'),
  li(['<b>PRENET\'s official Telegram:</b> launch news, marketing materials and every important update, straight from the company.',
      '<b>My WhatsApp group:</b> where I share the links to our daily live presentations, and walk you through each step.']),
  tg(),
  group(),
  vid('ad1'),
  ps('P.S. Two taps, and you will never hear about a PRENET launch from someone else first.'))

# 13, day 22
email(22, 'Meet NEX: the AI studio coming first 🤖', "PRENET's Phase 1 project, explained simply.",
  'NEX Generation Systems 🤖',
  p('NEX Generation Systems is the project PRENET names first, the project of Phase 1, which switches on the Matrix.'),
  p('It is an <b>AI workspace in preparation</b>. You describe what you need in everyday words, and an AI Director picks the right AI tools for the job. '
    'PRENET\'s official film shows it as a way to create with AI, right from your phone.'),
  p('When? PRENET\'s own back office plans NEX for <b>Q4 2026 to Q1 2027, after the international launch</b>.'),
  p('Like every PRENET project, it is separate from PRENET and opens <b>only if you opt in</b>.'),
  vid('worlds'),
  btn(NEXP, '🤖 Everything Known About NEX So Far'),
  ps('P.S. People also search for it as "Next Generation Systems". Same project.'))

# 14, day 24
email(24, "Most people join late. Don't be at the back 🏃", 'What pre-launch really means, and why it never comes back.',
  'Pre-Launch Only Happens Once 🏃',
  p('Most people hear about an opportunity <b>after</b> it launches. By then, the early places are taken and everyone is talking about it.'),
  p('PRENET is different right now: it is still in <b>pre-launch</b>. No project is open yet. The community is being built first.'),
  p('That is the window. Once the first project launches, pre-launch is over. It does not come back.'),
  vid('short1'),
  reg('Take My Place Before Launch 👉'),
  p('Already in? Then this is your moment to tell the people you care about, while it is still pre-launch.'))

# 15, day 26
email(26, 'How to explain PRENET in 20 seconds (copy my message) 💬', 'A short message you can send today, word for word.',
  'Copy My Message 💬',
  p('Explaining something new is hard. So here is a short message you can copy and send on WhatsApp today. Add your own invitation link at the end:'),
  ('<p style="margin:0 0 16px;padding:14px 16px;background:#f4f6fb;border-left:4px solid #f5c02a;border-radius:8px;font-size:15px;line-height:1.55">'
   'Hi 👋 Have you heard of PRENET? It\'s a free global community that builds its network before its projects launch. One free sign-up and you '
   'have your place, in the order you join. No card, nothing to buy. Watch this 93 second video first, then use my link to join 👇</p>',
   'COPY THIS:\nHi 👋 Have you heard of PRENET? It\'s a free global community that builds its network before its projects launch. One free sign-up and you have your place, in the order you join. No card, nothing to buy. Watch this 93 second video first, then use my link to join 👇'),
  p('Send it together with PRENET\'s teaser (link below), so they understand first:'),
  vid('teaser'),
  btn(G + '#presentation', '📄 PRENET\'s Business Presentation (32 Languages)'),
  ps('P.S. Your link is on your dashboard under Your Referral Link: copy it and paste it under the message. The presentation is in your back office too: Tools, PreNet Media, Presentations.'))

# 16, day 28
email(28, 'Live today: PRENET explained, questions answered 🎥', 'Every day on Google Meet and Zoom. Free.',
  'Join A Live Presentation 🎥',
  p('Reading is good. Seeing it live is better. Every day there are free live PRENET presentations where you can ask your questions:'),
  li(['<b>Google Meet:</b> 9:00 AM and 3:00 PM (South Africa time)',
      '<b>Zoom:</b> 11:00 AM and 8:00 PM (South Africa time)',
      'That is 8:00 AM, 10:00 AM, 2:00 PM and 7:00 PM in West Africa.']),
  img(M + 'prenet-live/PRENET-Daily-9AM-3PM-Square.jpg', GROUP, 'Daily PRENET live presentations'),
  p('The links are shared in my WhatsApp group, so you always have the right one:'),
  group(),
  p('Registered already? PRENET also runs its own official webinars in many languages. Log in and look for <b>Webinars: Live with PreNet</b> on your dashboard, then tap Join.'),
  ps('P.S. Bring a friend who keeps asking you "what is this PRENET thing?". Let the presentation do the explaining.'))

# 17, day 30
email(30, 'The 3 mistakes most new PRENET members make 🙈', 'Easy to avoid, once you know them.',
  'The 3 Easy Mistakes 🙈',
  h('1. Thinking the opt-in was the registration'),
  p('Claiming your place on my page is not a PRENET account. If you never created one, your place does not exist yet. The gold button below fixes that in 2 minutes.'),
  h('2. Never confirming the email'),
  p('PRENET sends a confirmation email. If it is still unopened (look in spam), your account is not complete. The link is valid for 7 days.'),
  h('3. Losing the login'),
  p('Bookmark <b>prenet.world/login</b> and only ever log in there. Never share your password with anyone, your sponsor included.'),
  btn(LOGINHELP, '🧭 PRENET Login Help, Step By Step'),
  reg())

# 18, day 32
email(32, 'Is PRENET really free? (the honest answer) 💯', 'What costs nothing, and what you decide yourself.',
  'Is It Really Free? 💯',
  p('Yes. <b>Registering in PRENET is free.</b> No card, no starter pack, nothing to buy inside PRENET.'),
  p('So where is the catch? There is none hidden, and here is the full picture:'),
  li(['PRENET itself has no products and no payouts. It builds the community first.',
      'Partner projects connect later. Each one has its own offer and its own terms.',
      'You decide, project by project, whether to opt in. Nothing switches on without you.']),
  p('That is why joining now costs you nothing but 2 minutes, and waiting costs you your place in line.'),
  vid('how'),
  btn(G + '#pay', '💯 Does PRENET Pay You? The Straight Answer'))

# 19, day 34
email(34, 'Get your own PRENET website, free 🎁', 'For members who joined with me as their sponsor.',
  'Your Own PRENET Website 🎁',
  p('Here is something I do for the people who joined PRENET through me: <b>your own PRENET website, free.</b>'),
  li(['A full PRENET guide like mine, with <b>your</b> invitation link on every Join button.',
      'Your name on it, and your WhatsApp number if you want.',
      'The official videos, the FAQ, the 4 structures and the roadmap, all explained.',
      'A link you can share anywhere, so the website does the explaining for you.']),
  p('Tap the button, send me your PRENET username, and I will set it up for you.'),
  btn(PAGE, '🎁 Yes, I Want My Free PRENET Website', '#1fbf5f'),
  p('One more reason to register with me as your sponsor:'),
  reg())

# 20, day 36
email(36, 'A month ago you raised your hand. Your checklist ✔️', '6 quick ticks to be fully set up in PRENET.',
  'Your PRENET Checklist ✔️',
  p('About a month ago you claimed your place on my page. Let\'s make sure you are fully set up:'),
  li(['<b>My free PRENET account exists</b> (gold button below if not)',
      '<b>I confirmed PRENET\'s email</b>',
      '<b>I bookmarked prenet.world/login</b>',
      '<b>I joined the official PRENET Telegram</b>',
      '<b>I joined MTG\'s WhatsApp group</b> for the live calls',
      '<b>I copied my invitation link</b> and shared it with one person']),
  p('Six ticks, and you are ready for launch day. Here is what a few weeks can look like:'),
  vid('level4'),
  reg(),
  group())

# 21, day 38
email(38, 'Everything about PRENET in one email (save this) 📌', 'Every video and every link, in one place.',
  'Your PRENET Library 📌',
  p('This is the last email of my series, so I put everything in one place for you. <b>Save it.</b> Whenever you need to explain PRENET, it is all here:'),
  h('The videos'),
  li(['<a href="' + V['teaser'][0] + '">' + V['teaser'][1] + '</a>',
      '<a href="' + V['intro'][0] + '">' + V['intro'][1] + '</a>',
      '<a href="' + V['how'][0] + '">' + V['how'][1] + '</a>',
      '<a href="' + V['whatis'][0] + '">' + V['whatis'][1] + '</a>',
      '<a href="' + V['three'][0] + '">' + V['three'][1] + '</a>',
      '<a href="' + V['ex3'][0] + '">' + V['ex3'][1] + '</a>',
      '<a href="' + V['ex1'][0] + '">' + V['ex1'][1] + '</a>',
      '<a href="' + V['dash'][0] + '">' + V['dash'][1] + '</a>']),
  h('The pages'),
  li(['<a href="' + G + '">What Is PRENET? My full guide</a>',
      '<a href="' + GLM + '">The Global Line and the Matrix</a>',
      '<a href="' + NEXP + '">NEX Generation Systems</a>',
      '<a href="' + LOGINHELP + '">PRENET login help and the dashboard video</a>']),
  vid('whatis'),
  p('My emails don\'t stop here: I will keep sending you launch news, live call reminders and big announcements as they happen.'),
  reg(),
  group())

assert len(E) == 21, len(E)
for e in E:
    for f in ('subject', 'preview', 'title', 'body', 'text'):
        assert '—' not in e[f] and '–' not in e[f], (e['subject'], f)
    low = e['text'].lower()
    for w in ('earn', 'income', 'profit', 'guarantee', 'make money', 'cash'):
        assert w not in re.sub(r'https?://\S+', '', low), (e['subject'], w)

# ---------------------------------------------------------------- write into Code.gs and a preview page
js = ('// ==== SEQUENCE START (written by sequence.py: edit sequence.py, not this block) ====\n'
      'var WELCOME = ' + json.dumps({k: E[0][k] for k in ('subject', 'preview', 'title', 'body', 'text')}, ensure_ascii=False) + ';\n'
      'var SERIES = [\n' + ',\n'.join(json.dumps({**{k: e[k] for k in ('day', 'subject', 'preview', 'title', 'body', 'text')},
                                                  'gap': 20 if e['day'] <= 2 else 44}, ensure_ascii=False) for e in E[1:]) + '\n];\n'
      '// ==== SEQUENCE END ====\n')
gs = os.path.join(HERE, 'Code.gs'); s = open(gs, encoding='utf-8').read()
s = re.sub(r'// ==== SEQUENCE START.*?// ==== SEQUENCE END ====\n', lambda m: js, s, flags=re.S)
assert js in s, 'Code.gs has no SEQUENCE markers'
open(gs, 'w', encoding='utf-8').write(s)
pv = ['<!doctype html><meta charset="utf-8"><title>PRENET email sequence</title><body style="font-family:Arial;background:#eef1f8;margin:0;padding:20px">']
for i, e in enumerate(E):
    pv.append(f'<div style="max-width:560px;margin:0 auto 30px;background:#fff;border-radius:14px;overflow:hidden"><div style="background:#0a1440;color:#fff;padding:14px 20px">'
              f'<b>Email {i + 1} · day {e["day"]}</b><br>{html.escape(e["subject"])}<br><small style="color:#ffd955">{html.escape(e["preview"])}</small></div>'
              f'<div style="padding:20px;font-size:16px;line-height:1.55;color:#1a2033"><p style="margin:0 0 14px">Hi Thandi,</p>{e["body"]}</div></div>')
open(os.path.join(HERE, 'sequence-preview.html'), 'w', encoding='utf-8').write(''.join(pv))
print('21 emails written: days', [e['day'] for e in E])
