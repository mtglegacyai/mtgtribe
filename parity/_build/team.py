"""The Team Room: mtgtribe.com/parity/team-room/ (MTG, 29 Dec 2026: "Yes, cook it"). For people who have already joined: what to do in the first seven
days, the exact words to send (the same words as MTG's coaching video "How To Invite Without Chasing"), a list for their 10 names, the videos in the
order they need them, and the live team calls.

WHAT TO KEEP
- Days 1 to 3 are for everyone. Days 4 to 7 are for people who want to build a team: sharing is optional, and the page says so.
- The messages carry no link to MTG's page: a member who sends mtgtribe.com/parity sends their friend to MTG's invitation, not their own. So Message 2
  goes with Parity's own explainer (nothing of MTG in it), and "When they are ready" carries the member's own Parity invitation link (they paste it once).
- MTG, 29 Dec 2026: never "tell me what you think" anywhere, always "what did you like best?" (a question that makes a friend look for the good, not the wrong).
  With it came: one honest compliment, let them choose the time, 1 to 10, ask why they said yes, agree on the next talk (sources: the skill library's sources.md).
- The words of messages 1 to 5 and of the honest answers are the video's words. Change them in both places or in neither (tools/parity-explainers/invite10/script.txt).
- Names, ticks and the link stay in the visitor's own browser (localStorage parity-team-room). Nothing is sent anywhere, and the page says so.
- LIVE holds the live team calls: (day, times, what, link). Empty until MTG gives them: the page then says "ask for this week's times". Never invent a time.
- noindex, not in the sitemap: it is for members. Its own link preview: ART['team'] in watch.py (python3 tools/parity/covers.py watch team).
- Client copies get the same room at mtgtribe.com/parity/<slug>/team-room/ (copykit.build_client), with their name, face, number and link, and nothing of MTG.
No em or en dashes. No income promises, no rates."""
import html, json, os, re, urllib.parse

SLUG = 'team-room'
READY = os.environ.get('PARITY_TEAM') == '1'          # private until MTG says to publish it (29 Dec 2026): then READY = True, and add parity/team-room/ and its pictures to git
LIVE = []          # e.g. ('Every Tuesday', '7:00 PM South Africa', 'Team call: questions and answers', 'https://...')
BREAK = 'Our live calls are taking a short break, and they resume in 2027. Ask MTG for the first date, and bring someone with you.'   # MTG, 29 Dec 2026; '' once LIVE is filled

# (title, icon, for everyone?, one line, tasks); a task: (id, words, action) and the action: ('v', video key) plays it, ('#', section, label) goes there
DAYS = [
 ('Protect Your Account', 'shield', 1, 'Five quiet minutes that keep your money yours.', [
    ('2fa', 'Turn on 2FA, with Google Authenticator', ('v', 'twofa')),
    ('codes', 'Write your 8 backup codes on paper, and keep them somewhere safe', None),
    ('why', 'Write down your why: the reason you joined', None)]),
 ('Fund Your Account', 'wallet', 1, 'MIN to start. A ELIG trading balance is also what qualifies you for commissions from your own link.', [
    ('dep', 'Make your first deposit, one tap at a time', ('v', 'deposit')),
    ('proof', 'Submit your proof of payment', ('v', 'proof'))]),
 ('Understand What You Joined', 'scale', 1, 'Three short videos. After these, you can explain it to anyone.', [
    ('predict', 'What is a prediction market?', ('v', 'predict')),
    ('arb', 'How does arbitrage work?', ('v', 'arb')),
    ('timing', 'When does my money start working?', ('v', 'timing'))]),
 ('Write Down 10 Names', 'users', 0, 'People who trust you. Not strangers, and not a list of numbers.', [
    ('invite', 'Watch: how to invite without chasing', ('v', 'invite')),
    ('ten', 'Write your 10 names', ('#', 'names', 'My List'))]),
 ('Send Two First Messages', 'plane', 0, 'Only two. Two a day is fourteen in a week.', [
    ('two', 'Choose two names from your list', ('#', 'names', 'My List')),
    ('send', 'Send each one Message 1, in your own words', ('#', 'messages', 'Message 1'))]),
 ('Join A Live Call', 'calendar', 0, 'You learn faster in the room, and your people do too.', [
    ('times', "Ask when the next call is", ('#', 'live', 'Live Calls')),
    ('call', 'Join one call, and bring one question', None)]),
 ('Follow Up, Once', 'clock', 0, "Day 5 was two days ago. One friendly reminder, then leave it.", [
    ('follow', 'Send Message 3 to anyone who has not replied', ('#', 'm3', 'Message 3')),
    ('lead', 'Watch: how to build your team of 10', ('v', 'lead')),
    ('next', 'Choose your next two names', ('#', 'names', 'My List'))]),
]
# (id, title, when, words, more); {n} is the person's name, {l} the member's own invitation link; more: (id, heading, words) under the same card
MSGS = [
 ('m1', 'The First Message', 'Start with the person, not the link. If there is a true compliment, add it. Only if you mean it.', 'Hi {n}, how have you been? I\'ve joined something called Parity, and I thought of you. Can I send you a short video that explains it?'),
 ('m2', 'When They Say Yes', 'Send one video. Not seven. And let them choose the time.', 'Thank you, {n}. This video explains it better than I can. Watch it, and tell me what you like best. When do you think you\'ll have time?'),
 ('m3', 'The Follow Up', 'They gave you a time? Keep to it. If not, give it two days. Once, like a friend, then leave it there.', 'Hi {n}, did you get a chance to watch the video? No rush. I\'d love to hear what you liked best.'),
 ('mb', 'When They Have Watched It', 'Never "what do you think?" That makes a friend a judge. Ask this, then stop talking, and listen.', 'I\'m glad you watched it, {n}. What did you like best?'),
 ('mt', 'Then Ask: 1 To 10', 'After they have told you what they liked best.', 'From 1 to 10, {n}, how interested are you?', [('mk', 'They say 6? Don\'t ask why it\'s not a 10. Ask this, and send only that:', 'What would you like to know, to make it a 7?')]),
 ('m4', 'When They Say No', 'Friendship first. A no today is only a no for today.', 'No problem at all, {n}. Thank you for taking the time to look.'),
 ('m5', 'When They Are Ready', 'Open it together, and go through it step by step.', 'That\'s great, {n}. Parity joins by personal invitation, and this is mine for you: {l} When are you free? Let\'s open it together, and go through it step by step.', [('my', 'When you are together, ask them why:', 'Before we start, {n}, why did you say yes? Write it down, because one day you\'ll need to hear it again.'), ('mg', 'Before you say goodbye:', 'I enjoyed that, {n}. When shall we talk again?')]),
]
ANS = [
 ('a1', 'What does it cost?', 'It starts with $1,000. And like anything you put money into, there are risks, so read everything first.'),
 ('a2', 'How much will I make?', 'I can\'t promise you that, but I can show you how it works.'),
 ('a3', 'Do you earn something too?', 'Yes, I can. And here\'s the plan.'),
 ('a4', 'When you don\'t know', 'Good question. Let me find out, and I\'ll come back to you.'),
]
WATCH = [('Do These First', 'tu', ['twofa', 'deposit', 'proof']), ('Then Understand Parity', 'xp', ['explainer', 'predict', 'arb', 'timing']), ('When You Start Sharing', 'tu', ['invite', 'lead', 'plan'])]
STATUS = [('', 'Not messaged yet'), ('sent', 'Message sent'), ('yes', 'Said yes to the video'), ('seen', 'Has watched it'), ('later', 'Not now'), ('in', 'Joined')]

COPY_I = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="8.5" y="8.5" width="11.5" height="11.5" rx="3" fill="none" stroke="currentColor"/><path d="M15.5 5.2A2.6 2.6 0 0 0 13 4H6.6A2.6 2.6 0 0 0 4 6.6V13c0 1 .5 1.900 1.300 2.400" fill="none" stroke="currentColor" stroke-linecap="round"/></svg>'

CSS = """
.vb .vh{padding-top:20px}
.vs{scroll-margin-top:84px}
.eyeb{display:inline-flex;align-items:center;gap:8px;margin:0 0 14px;padding:7px 15px;border-radius:99px;font-weight:800;font-size:.84rem;line-height:1.1;color:var(--gold);box-shadow:inset 0 0 0 1.5px rgba(233,189,102,.5)}
.eyeb .ic{width:16px;height:16px}
.today{position:relative;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 18px;align-items:center;width:100%;margin:24px 0 0;padding:20px 18px 18px;border-radius:28px;text-align:left;overflow:hidden;
 background:radial-gradient(120% 90% at 12% 0,rgba(233,189,102,.2),transparent 62%),linear-gradient(180deg,#143644,#081a23);box-shadow:inset 0 0 0 1.5px rgba(233,189,102,.42),0 30px 60px -34px rgba(0,0,0,.95)}
.ring{position:relative;width:104px;height:104px}
.ring svg{display:block;width:100%;height:100%;transform:rotate(-90deg)}
.ring circle{fill:none;stroke-width:9}
.ring .r0{stroke:rgba(255,255,255,.12)}
.ring .r1{stroke:url(#rg);stroke-linecap:round;stroke-dasharray:276.5;stroke-dashoffset:276.5;transition:stroke-dashoffset .8s var(--ease)}
.ring p{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;margin:0;line-height:1}
.ring b{font-size:1.9rem;letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.ring span{margin-top:3px;font-weight:700;font-size:.76rem;color:var(--soft)}
.today .k{margin:0;font-weight:800;font-size:.84rem;color:var(--gold)}
.today .t{margin:3px 0 0;font-weight:800;font-size:1.34rem;line-height:1.14;letter-spacing:-.022em;text-wrap:balance}
.today .l{margin:6px 0 0;font-size:.94rem;line-height:1.42;color:var(--soft)}
.today .mini{grid-column:1/-1;justify-content:center;width:100%;min-height:52px;margin-top:12px;font-size:1.02rem;text-decoration:none}
.grp{display:flex;align-items:center;gap:12px;margin:24px 0 4px;font-weight:800;font-size:.92rem;line-height:1.25;color:var(--c)}
.grp:after{content:"";flex:1;height:1px;background:color-mix(in srgb,var(--c) 34%,transparent)}
.grp:first-child{margin-top:4px}
.dys{margin:18px 0 0}
.dy{position:relative;border-radius:22px;margin:10px 0 0;background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px rgba(150,205,215,.16);transition:background-color .3s,box-shadow .3s}
.dy[open]{background:linear-gradient(180deg,rgba(233,189,102,.1),rgba(233,189,102,.03));box-shadow:inset 0 0 0 1.5px rgba(233,189,102,.45)}
.dy summary{display:grid;grid-template-columns:48px minmax(0,1fr) auto;gap:0 13px;align-items:center;min-height:72px;padding:11px 14px 11px 12px;cursor:pointer;list-style:none;border-radius:22px;-webkit-tap-highlight-color:transparent}
.dy summary::-webkit-details-marker{display:none}
.dy summary:focus-visible{outline:3px solid #fff;outline-offset:-3px}
.dy .n{position:relative;display:grid;place-items:center;width:48px;height:48px;border-radius:50%;color:#1d1400;background:linear-gradient(180deg,#ffe08a,#e9b04a)}
.dy .n .ic{width:22px;height:22px;stroke-width:2.3}
.dy .n .ok{display:none;width:25px;height:25px;stroke-width:3.4}
.dy.done .n{color:#04261a;background:linear-gradient(180deg,#8df7cf,#2fcf93)}
.dy.done .n .ic{display:none}.dy.done .n .ok{display:block}
.dy .d{display:block;font-weight:800;font-size:.8rem;line-height:1.2;color:var(--gold)}
.dy.done .d{color:#8df7cf}
.dy b.h{display:block;margin-top:2px;font-size:1.1rem;line-height:1.2;letter-spacing:-.014em}
.dy .c{display:flex;align-items:center;gap:7px;font-weight:700;font-size:.84rem;color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}
.dy .c .ic{width:20px;height:20px;color:var(--gold);transition:transform .3s var(--ease)}
.dy[open] .c .ic{transform:rotate(180deg)}
.dy .in{padding:0 14px 14px}
.dy .in>p{margin:0 0 4px;padding:0 2px 8px;font-size:.95rem;line-height:1.45;color:var(--soft)}
.tsk{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 12px;align-items:center;padding:4px 0;border-top:1px solid rgba(150,205,215,.14)}
.tsk label{display:grid;grid-template-columns:30px minmax(0,1fr);gap:12px;align-items:center;min-height:52px;padding:6px 2px;font-weight:600;font-size:1rem;line-height:1.35;cursor:pointer;-webkit-tap-highlight-color:transparent}
.tsk input{appearance:none;-webkit-appearance:none;display:grid;place-items:center;width:30px;height:30px;margin:0;border-radius:50%;border:2px solid rgba(200,225,235,.5);background:rgba(0,0,0,.2);cursor:pointer;transition:background-color .2s,border-color .2s}
.tsk input:checked{border-color:#2fcf93;background:#2fcf93}
.tsk input:after{content:"";width:12px;height:6px;margin-top:-4px;border:solid #04261a;border-width:0 0 3px 3px;transform:rotate(-45deg) scale(0);transition:transform .25s var(--ease)}
.tsk input:checked:after{transform:rotate(-45deg) scale(1)}
.tsk input:focus-visible{outline:3px solid #fff;outline-offset:3px}
.tsk input:checked+span{color:var(--muted)}
.go2{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:42px;padding:8px 14px;border:0;border-radius:99px;font:inherit;font-weight:800;font-size:.86rem;line-height:1.1;white-space:nowrap;text-decoration:none;cursor:pointer;color:#fff;background:rgba(124,197,212,.12);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--teal) 70%,transparent)}
.go2 .ic{width:14px;height:14px;color:var(--teal)}
.go2:focus-visible,.fld input:focus-visible,.fld select:focus-visible{outline:3px solid #fff;outline-offset:2px}
.fld{display:grid;gap:7px;margin:18px 0 0;padding:14px;border-radius:20px;background:rgba(0,0,0,.22);box-shadow:inset 0 0 0 1px rgba(150,205,215,.2)}
.fld label{font-weight:800;font-size:.96rem;line-height:1.25}
.fld small{font-size:.86rem;line-height:1.4;color:var(--muted)}
.fld input,.nm input,.nm select{width:100%;min-width:0;min-height:50px;box-sizing:border-box;padding:0 15px;border:0;border-radius:14px;font:600 1rem/1.2 var(--font);color:#fff;background:#0b2430;box-shadow:inset 0 0 0 1.5px rgba(150,205,215,.35)}
.fld input::placeholder,.nm input::placeholder{color:#8aa3b2;opacity:1}
.fld .bad{color:#ffc9a8}
.fld .bad[hidden]{display:none}
.ms{display:grid;gap:14px;margin:18px 0 0;padding:0;list-style:none}
.mc{position:relative;padding:18px 14px 14px;border-radius:24px;scroll-margin-top:90px;background:linear-gradient(180deg,rgba(20,58,72,.9),rgba(8,28,37,.95));box-shadow:inset 0 0 0 1px rgba(124,197,212,.3)}
.mc:target{box-shadow:inset 0 0 0 2px var(--gold)}
.mh{display:grid;grid-template-columns:42px minmax(0,1fr);gap:0 12px;align-items:center}
.mh .no{color:#071821;background:var(--teal);box-shadow:none}
.wv .mh h3{margin:0;font-size:1.18rem;line-height:1.2;letter-spacing:-.015em}
.mh p{margin:3px 0 0;font-size:.9rem;line-height:1.36;color:var(--soft)}
.bub{position:relative;margin:15px 0 0;padding:15px 16px 16px;border-radius:6px 20px 20px 20px;font-size:1.05rem;line-height:1.5;font-weight:600;color:#10303f;background:linear-gradient(180deg,#fffaf0,#f3ead8);overflow-wrap:anywhere}
.bub:before{content:"";position:absolute;left:-8px;top:0;width:16px;height:16px;background:#fffaf0;clip-path:polygon(0 0,100% 0,100% 100%)}
.bub em{font-style:normal;font-weight:800;color:#0b6674}
.ma{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0 0}
.btx{display:flex;align-items:center;justify-content:center;gap:9px;min-height:52px;padding:8px 10px;border:0;border-radius:16px;font:800 1rem/1.15 var(--font);text-align:center;text-decoration:none;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .2s var(--ease),background-color .2s}
.btx .ic{flex:none;width:20px;height:20px;stroke-width:2.4}
.btx.cp{color:#071821;background:linear-gradient(180deg,#a6e2ee,var(--teal))}
.btx.cp.ok{color:#04261a;background:linear-gradient(180deg,#8df7cf,#2fcf93)}
.btx.wa{color:#fff;background:#12805a}
.btx:active{transform:scale(.98)}
.btx:focus-visible{outline:3px solid #fff;outline-offset:3px}
.wv .mor{margin:22px 0 0;padding:16px 0 0;border-top:1px solid rgba(150,205,215,.2);font-weight:800;font-size:1rem;line-height:1.35;color:var(--gold2)}
.mor+.bub{margin-top:11px}
.att{display:grid;grid-template-columns:minmax(64px,118px) minmax(0,1fr);gap:0 14px;align-items:center;margin:14px 0 0;padding:12px;border-radius:18px;background:rgba(0,0,0,.24)}
.att button.th{width:100%;border:0;cursor:pointer}
.att b{display:block;font-size:.98rem;line-height:1.25}
.att small{display:block;margin-top:2px;font-size:.86rem;line-height:1.36;color:var(--soft)}
.att .go2{grid-column:1/-1;margin-top:14px;min-height:46px}
.sub{margin:28px 0 0;text-align:center;font-weight:800;font-size:1.3rem;line-height:1.15;letter-spacing:-.02em}
.sub+p{margin:6px auto 0;max-width:28em;text-align:center;color:var(--soft);line-height:1.45;text-wrap:balance}
.vs .faq{width:100%;margin-top:14px}
.qa .bub{margin:0 16px 14px 24px}
.qa .btx{margin:0 16px 16px}
.nms{margin:18px 0 0;padding:0;list-style:none;counter-reset:n}
.nm{display:grid;grid-template-columns:36px minmax(0,1fr) auto;gap:9px 10px;align-items:center;padding:14px 0;border-top:1px solid rgba(150,205,215,.15)}
.nm:first-child{border-top:0}
.nm .no{width:36px;height:36px;font-size:1.02rem;color:#fff;background:#0b2430;box-shadow:inset 0 0 0 2px rgba(233,189,102,.65)}
.nm.has .no{color:#1d1400;background:linear-gradient(180deg,#ffe08a,#e9b04a);box-shadow:none}
.nm.in .no{color:#04261a;background:linear-gradient(180deg,#8df7cf,#2fcf93)}
.nm input{grid-column:2/-1}
.nm select{grid-column:2;appearance:none;-webkit-appearance:none;min-height:46px;padding-right:38px;font-size:16px;cursor:pointer;background:#0b2430 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23e9bd66' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E") no-repeat right 12px center/18px}
.nm select,.nm .go2,.nm .fu{display:none}
.nm.has select{display:block}.nm.has .go2{display:inline-flex;min-height:46px}
.nm.in .go2{display:none}
.nm .fu{grid-column:2/-1;margin:0;font-size:.9rem;line-height:1.4;font-weight:700;color:var(--gold2)}
.nm .fu.on{display:flex;align-items:center;gap:8px}
.nm .fu .ic{flex:none;width:17px;height:17px}
.tally{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:5px;margin:18px 0 0}
.tally i{height:8px;border-radius:9px;background:rgba(255,255,255,.14);transition:background-color .3s}
.tally i.on{background:var(--gold)}.tally i.jn{background:#2fcf93}
.priv{display:flex;gap:10px;align-items:flex-start;margin:14px 0 0;padding:14px;border-radius:18px;font-size:.92rem;line-height:1.45;color:var(--soft);background:rgba(0,0,0,.22)}
.priv .ic{flex:none;width:19px;height:19px;margin-top:2px;color:var(--teal)}
.priv button{padding:4px 0;border:0;background:none;font:700 .92rem/1.4 var(--font);color:#fff;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.lv{display:grid;justify-items:center;gap:6px;margin:20px 0 6px;text-align:center}
.lv p{margin:0;max-width:27em;line-height:1.5;color:var(--soft);text-wrap:balance}
.wal{display:inline-flex;align-items:center;gap:14px;margin-top:16px;padding:12px 24px 12px 14px;border-radius:99px;font-weight:800;font-size:1.04rem;line-height:1.2;text-align:left;text-decoration:none;color:#fff;background:linear-gradient(180deg,#143644,#0a212c);box-shadow:inset 0 0 0 1.5px rgba(124,197,212,.5)}
.wal:focus-visible{outline:3px solid #fff;outline-offset:3px}
.lvs{display:grid;gap:10px;width:100%;margin:18px 0 0;padding:0;list-style:none}
.lvs li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px;align-items:center;padding:16px;border-radius:20px;background:rgba(0,0,0,.24);text-align:left}
.lvs b{font-size:1.08rem;line-height:1.25}.lvs span{grid-column:1;color:var(--soft);font-size:.95rem;line-height:1.4}.lvs a{grid-column:2;grid-row:1/3}
.wv .own{display:grid;justify-items:center;gap:12px;margin:26px 0 0;padding:22px 18px;border-radius:26px;text-align:center;text-decoration:none;color:#fff;background:linear-gradient(180deg,rgba(20,54,68,.8),rgba(8,26,35,.9));box-shadow:inset 0 0 0 1px var(--line2)}
.own b{font-size:1.2rem;line-height:1.2;letter-spacing:-.015em}.own span{max-width:27em;color:var(--soft);line-height:1.45;text-wrap:balance}
.own:focus-visible{outline:3px solid #fff;outline-offset:3px}
.toast{position:fixed;left:50%;bottom:calc(var(--foot) + env(safe-area-inset-bottom,0px) + 34px);z-index:95;max-width:calc(100vw - 32px);box-sizing:border-box;padding:12px 20px;border-radius:99px;font-weight:800;font-size:.95rem;line-height:1.25;color:#04261a;background:#8df7cf;box-shadow:0 18px 40px -12px rgba(0,0,0,.8);opacity:0;transform:translate(-50%,14px);transition:opacity .25s,transform .25s var(--ease);pointer-events:none}
.toast.on{opacity:1;transform:translate(-50%,0)}
@media (max-width:359px){.today{grid-template-columns:minmax(0,1fr);justify-items:center;text-align:center}.tsk{grid-template-columns:minmax(0,1fr)}.tsk .go2{justify-self:start;margin:0 0 8px 44px}.ma{grid-template-columns:minmax(0,1fr)}.dy summary{grid-template-columns:44px minmax(0,1fr) auto;gap:0 10px}}
@media (min-width:600px){.today{gap:6px 28px;padding:30px}.ring{width:132px;height:132px}.ring b{font-size:2.4rem}.today .t{font-size:1.7rem}.dy summary{padding:15px 22px 15px 18px;gap:0 18px}.dy .in{padding:0 22px 20px 84px}.dy b.h{font-size:1.26rem}
 .mc{padding:24px 24px 22px}.nm{grid-template-columns:42px minmax(0,1fr) 210px auto;gap:9px 14px}.nm input{grid-column:2}.nm:not(.has) input{grid-column:2/-1}.nm select{grid-column:3}.nm .no{width:42px;height:42px}}
@media (prefers-reduced-motion:reduce){.ring .r1,.toast,.btx{transition:none}}
"""

JS = """(function(){var d=document,w=window,h=d.documentElement,K='parity-team-room',A=[].slice,S={};try{S=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}
S.t=S.t||{};S.n=S.n||[];S.w=S.w||'';S.l=S.l||'';
var $=function(i){return d.getElementById(i)},days=A.call(d.querySelectorAll('.dy')),names=A.call(d.querySelectorAll('.nm')),M=__M__,RX=/^https:\\/\\/(www\\.)?parity\\.club\\/join\\?ref=[A-Za-z0-9]+$/,to=0;
function save(){try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}}
function say(t){var x=$('toast');x.textContent=t;x.classList.add('on');clearTimeout(to);to=setTimeout(function(){x.classList.remove('on')},2600)}
function link(){return RX.test(S.l)?S.l:''}
function text(k){return M[k].replace(/\\{n\\}/g,S.w.trim()||'Sam').replace(/\\{l\\}/g,link()||'(your invitation link)')}
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function words(){A.call(d.querySelectorAll('[data-m]')).forEach(function(b){var k=b.getAttribute('data-m');
b.innerHTML=esc(M[k]).replace(/\\{n\\}/g,'<em>'+esc(S.w.trim()||'Sam')+'</em>').replace(/\\{l\\}/g,'<em>'+esc(link()||'(your invitation link)')+'</em>')});
A.call(d.querySelectorAll('[data-wa]')).forEach(function(a){a.href='https://wa.me/?text='+encodeURIComponent(text(a.getAttribute('data-wa')))})}
function paint(){var n=0,nx=null;days.forEach(function(x){var b=A.call(x.querySelectorAll('input')),c=b.filter(function(i){return i.checked}).length,ok=c===b.length;x.classList.toggle('done',ok);x.querySelector('.c span').textContent=ok?'Done':c+' of '+b.length;if(ok)n++;else if(!nx)nx=x});
$('dn').textContent=n;$('ring').style.strokeDashoffset=276.5*(1-n/7);
$('nk').textContent=nx?(n||nx!==days[0]||nx.querySelector('input:checked')?'Your next step':'Start here'):'All seven days done';
$('nt').textContent=nx?nx.querySelector('.d').textContent+': '+nx.querySelector('.h').textContent:'You did it. Now do it again.';
$('nl').textContent=nx?nx.querySelector('.in>p').textContent:'Two names a day, and somebody new to teach.';
$('ng').querySelector('span').textContent=nx?'Open '+nx.querySelector('.d').textContent:'Open My 10 Names';$('ng').setAttribute('href',nx?'#'+nx.id:'#names');return nx}
function day(x){var a=new Date(x);return a.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'})}
function list(){var c=0;names.forEach(function(r,i){var p=S.n[i]||{},v=(p.n||'').trim(),f=r.querySelector('.fu'),s='';r.classList.toggle('has',!!v);r.classList.toggle('in',!!v&&p.s==='in');if(v)c++;
$('tl').children[i].className=v?(p.s==='in'?'jn':'on'):'';
if(v&&p.s==='sent'&&p.d){var g=p.d+2*864e5,z=new Date();z.setHours(23,59,59,999);s=g<=z.getTime()?'Two days have passed. Follow up once, today.':'They gave you a time? Follow up then. If not, once, on '+day(g)+'.'}
if(v&&p.s==='yes')s='Send one video, and let them choose the time.';if(v&&p.s==='seen')s='Ask what they liked best. Then listen.';if(v&&p.s==='later')s='Leave the door open. Ask how they are next month.';if(v&&p.s==='in')s='Wonderful. Send them this page, and start their Day 1.';
f.classList.toggle('on',!!s);f.querySelector('span').textContent=s});$('nc').textContent=c+' of 10 names'}
function go(id){var x=$(id);if(!x)return;if(x.tagName==='DETAILS'){days.forEach(function(o){if(o!==x)o.open=false});x.open=true}
x.scrollIntoView({behavior:w.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})}
days.forEach(function(x){A.call(x.querySelectorAll('input')).forEach(function(i){i.checked=!!S.t[i.value];i.addEventListener('change',function(){if(i.checked)S.t[i.value]=1;else delete S.t[i.value];save();var was=x.classList.contains('done'),nx=paint();
if(!was&&x.classList.contains('done')){say(x.querySelector('.d').textContent+' done. Well done!');if(nx)setTimeout(function(){x.open=false;nx.open=true},900)}})})});
names.forEach(function(r,i){var a=r.querySelector('input'),s=r.querySelector('select'),p=S.n[i]||{};a.value=p.n||'';s.value=p.s||'';
a.addEventListener('input',function(){S.n[i]=S.n[i]||{};S.n[i].n=a.value;save();list()});
s.addEventListener('change',function(){S.n[i]=S.n[i]||{};S.n[i].s=s.value;S.n[i].d=s.value==='sent'?Date.now():0;save();list()});
r.querySelector('button').addEventListener('click',function(){S.w=(a.value||'').trim();$('who').value=S.w;save();words();var k={'':'m1',sent:'m3',yes:'m2',seen:'mb',later:'m4'}[s.value]||'m1';go(k);say('The messages now say '+S.w+'.')})});
$('who').value=S.w;$('who').addEventListener('input',function(){S.w=this.value;save();words()});
$('lnk').value=S.l;function lk(){var v=$('lnk').value.trim();S.l=v;save();$('lbad').hidden=!v||RX.test(v);words()}$('lnk').addEventListener('input',lk);
function copied(b){var t=b.querySelector('span'),o=t.getAttribute('data-o')||t.textContent;t.setAttribute('data-o',o);t.textContent='Copied';b.classList.add('ok');say('Copied. Paste it, and send.');setTimeout(function(){t.textContent=o;b.classList.remove('ok')},2200)}
function old(s){var x=d.createElement('textarea');x.value=s;x.setAttribute('readonly','');x.style.cssText='position:fixed;top:0;left:0;opacity:0';d.body.appendChild(x);x.select();x.setSelectionRange(0,s.length);var r=false;try{r=d.execCommand('copy')}catch(e){}x.remove();return r}
d.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-cp],[data-wa],a[href^="#"]');if(!t)return;var k=t.getAttribute('data-cp')||t.getAttribute('data-wa');
if(k==='m5'&&!link()){e.preventDefault();$('lnk').focus();$('lbad').hidden=false;say('First paste your own invitation link.');return}
if(t.hasAttribute('data-cp')){var s=text(k);if(navigator.clipboard&&w.isSecureContext)navigator.clipboard.writeText(s).then(function(){copied(t)},function(){if(old(s))copied(t)});else if(old(s))copied(t);return}
var g=t.getAttribute('href');if(g&&g.charAt(0)==='#'&&g.length>1&&$(g.slice(1))){e.preventDefault();go(g.slice(1));if(history.replaceState)history.replaceState(null,'',g)}});
var cl=$('clr'),sure=0;cl.addEventListener('click',function(){if(!sure){sure=1;cl.textContent='Tap again to clear everything';setTimeout(function(){sure=0;cl.textContent='Clear everything'},4000);return}
S={t:{},n:[],w:'',l:''};save();sure=0;cl.textContent='Clear everything';A.call(d.querySelectorAll('.dy input')).forEach(function(i){i.checked=false});names.forEach(function(r){r.querySelector('input').value='';r.querySelector('select').value=''});$('who').value='';$('lnk').value='';$('lbad').hidden=true;words();list();paint();say('Cleared.')});
__NAV__
words();list();var nx=paint();days.forEach(function(x){x.open=x===nx});if(location.hash&&$(location.hash.slice(1)))setTimeout(function(){go(location.hash.slice(1))},60);spot()})();"""


def page(B, W, who, V):
    """The whole page. who: name, ref, wa (their wa.me address), face(n) and wav(n) (their photo or initial), home (their page), own (MTG's own page) and url. V: the videos as this page plays them."""
    import dash as D
    esc, ic, a, H = B.esc, B.ic, B.a, W.H
    N, own = who['name'], who['own']
    R = f'href="{who["ref"]}" target="_blank" rel="sponsored noopener"'
    NT = H['NT']
    has = lambda k: k in V
    dv = {}
    for k in [k for _, _, ks in WATCH for k in ks if has(k)]:
        v = V[k]
        dv[k] = {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': v['o'], 's': B.med(v['file']), 'h': B.med(v['hd']), 'p': a(B.popic(v)), **H['lite_of'](v)}
    def act(x):
        if not x: return ''
        if x[0] == 'v': return f'<button type="button" class="go2" data-play="{x[1]}" aria-label="{esc("Watch: " + W.CARD[x[1]][0] + " (" + V[x[1]]["d"] + ")")}">{ic("pf")}Watch {V[x[1]]["d"]}</button>'
        return f'<a class="go2" href="#{x[1]}">{x[2]}</a>'
    fill = lambda s: s.replace('MIN', B.MIN, 1).replace('ELIG', B.ELIG)
    dl = ''
    for i, (t, icn, all_, line, tasks) in enumerate(DAYS):
        if i in (0, 3): dl += f'<p class="grp">{"Days 1 To 3: For Everyone" if i == 0 else "Days 4 To 7: If You Want To Build A Team"}</p>'
        tasks = [x for x in tasks if not (x[2] and x[2][0] == 'v' and not has(x[2][1]))]
        dl += (f'<details class="dy" id="day{i + 1}" name="day"><summary><span class="n" aria-hidden="true">{ic(icn)}{ic("check", "ok")}</span><span><span class="d">Day {i + 1}</span><b class="h">{esc(t)}</b></span>'
               f'<span class="c"><span>0 of {len(tasks)}</span>{ic("chev")}</span></summary><div class="in"><p>{esc(fill(line))}</p>'
               + ''.join(f'<div class="tsk"><label><input type="checkbox" value="{x[0]}"><span>{esc(x[1])}</span></label>{act(x[2])}</div>' for x in tasks) + '</div></details>')
    days = (f'<section class="vs tu" id="days" aria-labelledby="h-days"><div class="vsh"><p class="cnt">{ic("steps")}7 days, one small step at a time</p><h2 id="h-days">Your First 7 Days</h2>'
            f'<p class="sl">Tick each step as you finish it. This page remembers where you are.</p></div><div class="dys">{dl}</div></section>')
    say = lambda s: re.sub(r'\{l\}', '<em>(your invitation link)</em>', re.sub(r'\{n\}', '<em>Sam</em>', html.escape(s, quote=False)))
    def btns(k, title):
        return (f'<div class="ma"><button type="button" class="btx cp" data-cp="{k}" aria-label="{esc("Copy: " + title)}">{COPY_I}<span>Copy</span></button>'
                f'<a class="btx wa" data-wa="{k}" href="https://wa.me/" target="_blank" rel="noopener" aria-label="{esc("Send on WhatsApp: " + title)}">{ic("plane")}WhatsApp{NT}</a></div>')
    v0 = V['explainer']
    vfile = B.med(v0['file']).replace('/parity/media/', '/download/parity/media/') if not B.LOCAL else B.med(v0['file'])
    size = W.dl_mb(B, v0['file'])
    att = (f'<div class="att"><button type="button" class="th" data-play="explainer" aria-label="{esc("Watch the video you will send (" + v0["d"] + ")")}"><img src="{a("/parity/img/" + W.THUMBS["explainer"])}" width="400" height="225" loading="lazy" decoding="async" alt=""><i>{ic("pf")}</i></button>'
           f'<div><b>Add This Video</b><small>Parity\'s own explainer, {v0["d"]}. Save it once, then add it to your chat.</small></div><a class="go2" href="{vfile}" download="{v0["file"]}">{ic("download")}Save The Video ({size})</a></div>')
    lf = ('<div class="fld"><label for="lnk">Your Own Invitation Link</label><input id="lnk" type="url" inputmode="url" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="https://parity.club/join?ref=" aria-describedby="lhelp lbad">'
          '<small id="lhelp">Copy it from your Parity dashboard and paste it here once. Your people then join with you.</small><small class="bad" id="lbad" role="status" hidden>It looks like https://parity.club/join?ref= followed by your own code.</small></div>')
    msgs = ''.join(f'<li class="mc" id="{k}"><div class="mh"><span class="no" aria-hidden="true">{i + 1}</span><div><h3>{esc(t)}</h3><p>{esc(l)}</p></div></div>'
                   + (lf if k == 'm5' else '') + f'<p class="bub" data-m="{k}">{say(s)}</p>' + (att if k == 'm2' else '') + btns(k, t)
                   + ''.join(f'<p class="mor">{esc(h)}</p><p class="bub" data-m="{q}">{say(z)}</p>' + btns(q, z) for q, h, z in (x[0] if x else [])) + '</li>' for i, (k, t, l, s, *x) in enumerate(MSGS))
    ans = ''.join(f'<details class="qa" name="ans"><summary><span>{esc(q)}</span>{ic("chev")}</summary><p class="bub" data-m="{k}">{say(s)}</p><button type="button" class="btx cp" data-cp="{k}" aria-label="{esc("Copy the answer: " + q)}">{COPY_I}<span>Copy</span></button></details>' for k, q, s in ANS)
    messages = (f'<section class="vs" id="messages" aria-labelledby="h-msg"><div class="vsh"><p class="cnt">{ic("plane")}Copy, change, send</p><h2 id="h-msg">The Exact Words</h2>'
                '<p class="sl">Change them a little, so that they sound like you.</p></div>'
                '<div class="fld"><label for="who">Who Are You Writing To?</label><input id="who" type="text" autocomplete="off" autocapitalize="words" maxlength="24" placeholder="Sam"></div>'
                f'<ol class="ms">{msgs}</ol><h3 class="sub">When They Ask You A Question</h3><p>Tell the truth, every time. People remember that you were honest.</p><div class="faq">{ans}</div></section>')
    opts = ''.join(f'<option value="{k}">{t}</option>' for k, t in STATUS)
    rows = ''.join(f'<li class="nm"><span class="no" aria-hidden="true">{i}</span><input type="text" autocomplete="off" autocapitalize="words" maxlength="24" placeholder="{"Someone who trusts you" if i == 1 else "Name " + str(i)}" aria-label="Name {i}">'
                   f'<select aria-label="Where are you with name {i}?">{opts}</select><button type="button" class="go2">Message</button><p class="fu">{ic("clock")}<span></span></p></li>' for i in range(1, 11))
    names = (f'<section class="vs tu" id="names" aria-labelledby="h-names"><div class="vsh"><p class="cnt">{ic("users")}<span id="nc">0 of 10 names</span></p><h2 id="h-names">My 10 Names</h2>'
             '<p class="sl">Write them down, then message two a day. The list tells you when to follow up.</p></div>'
             f'<div class="tally" id="tl" aria-hidden="true">{"<i></i>" * 10}</div><ol class="nms">{rows}</ol>'
             f'<div class="priv">{ic("lock")}<div>Only you can see this. Your names stay on your own device, in this browser. Nothing is sent to anyone. <button type="button" id="clr">Clear everything</button></div></div></section>')
    pos, vl = 0, ''
    for g, c, ks in WATCH:
        rows_ = ''
        for k in ks:
            if not has(k): continue
            pos += 1; v = V[k]; t = W.CARD[k][0]
            rows_ += (f'<li class="vr"><span class="no" aria-hidden="true">{pos}</span><span class="th" aria-hidden="true"><img src="{a("/parity/img/" + W.THUMBS[k])}" width="400" height="225" loading="lazy" decoding="async" alt=""><i>{ic("pf")}</i></span>'
                      f'<div class="vr-t"><h3><button type="button" data-play="{k}" aria-label="{esc("Play: " + t + " (" + v["d"] + ")")}">{esc(t)}</button></h3><span class="vr-l">{esc(D.SHORT[k])}</span><div class="vm"><span class="du">{ic("pf")}{v["d"]}</span></div></div></li>')
        vl += f'<p class="grp">{g}</p><ul class="vl" style="margin-top:4px">{rows_}</ul>'
    videos = (f'<section class="vs" id="videos" aria-labelledby="h-vid"><div class="vsh"><p class="cnt">{ic("play")}{pos} short videos</p><h2 id="h-vid">Watch In This Order</h2><p class="sl">Tap a video. It plays right here.</p></div>{vl}</section>')
    ask = who['wa'] + '?text=' + urllib.parse.quote(f"Hi {N}, I'm in the Team Room. When is the next live call?")
    stuck = who['wa'] + '?text=' + urllib.parse.quote(f"Hi {N}, I'm in the Team Room, and I have a question.")
    if LIVE and own:
        lv = '<ul class="lvs">' + ''.join(f'<li><b>{esc(dy)}</b><span>{esc(tm)}<br>{esc(wt)}</span>' + (f'<a class="go2" href="{esc(l)}" target="_blank" rel="noopener">Join The Call{NT}</a>' if l else '') + '</li>' for dy, tm, wt, l in LIVE) + '</ul>'
        lv += f'<div class="lv"><a class="wal" href="{stuck}" target="_blank" rel="noopener">{who["wav"](52)}<span>Ask {esc(N)} A Question</span>{NT}</a></div>'
    else:
        lv = (f'<div class="lv"><p>{BREAK if own and BREAK else f"Times can change from week to week. Ask {esc(N)} for the next call, and bring someone with you."}</p>'
              f'<a class="wal" href="{ask}" target="_blank" rel="noopener">{who["wav"](52)}<span>Ask {esc(N)} For The Times</span>{NT}</a></div>')
    live = (f'<section class="vs tu" id="live" aria-labelledby="h-live"><div class="vsh"><p class="cnt">{ic("calendar")}You learn faster together</p><h2 id="h-live">Live Team Calls</h2></div>{lv}</section>')
    ownpage = (f'<a class="own" href="/paritycopy/"><b>Want A Page Like This With Your Own Link?</b><span>Your name, your photo, your WhatsApp and your invitation link on every button, with this Team Room for your own people.</span><span class="go2">See How It Works</span></a>') if own else ''
    end = (f'<div class="end"><span class="endmk">{B.mark("mk")}</span><h2>Not A Member Yet?</h2><p>Parity joins by personal invitation. {esc(N)}\'s link is your invitation. The minimum to start is {B.MIN}.</p>'
           f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a></div>')
    links = f'<div class="vlinks"><a class="back" href="{who["home"]}">{ic("home")}Back to the Parity Arbitrage page</a></div>'
    foot = (f'</main>\n<footer class="foot"><p>{esc(N)}\'s own page as an independent Parity member, not Parity\'s official website (parity.club). Invited by someone else? Please use their link. '
            'Sharing is optional. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed.'
            + (f' <a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a>' if own else '') + f'</p><p class="mtg">{"MTG 👑 | Your Digital Architect" if own else esc(N)}</p></footer>\n')
    dock = (f'<nav class="dock" aria-label="Quick links"><a href="#days" data-k="days">{ic("steps")}<span>7 Days</span></a><a href="#names" data-k="names">{ic("users")}<span>My 10</span></a>'
            f'<a class="go" href="#messages" aria-label="The messages to copy"><span class="disc">{ic("plane")}</span><span>Messages</span></a>'
            f'<a href="#videos" data-k="videos">{ic("play")}<span>Videos</span></a><a href="#live" data-k="live">{ic("calendar")}<span>Live Calls</span></a></nav>')
    hero = (f'<section class="vh" id="top" aria-labelledby="h-team"><p class="eyeb">{ic("users")}For Members</p><h1 id="h-team">The Team Room</h1>'
            '<p class="wl">Welcome to the team. Your first seven days, the exact words to send, and your 10 names, all in one place.</p>'
            '<div class="today"><div class="ring"><svg viewBox="0 0 104 104" aria-hidden="true"><defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe9a6"/><stop offset="1" stop-color="#e9a93c"/></linearGradient></defs><circle class="r0" cx="52" cy="52" r="44"/><circle class="r1" id="ring" cx="52" cy="52" r="44"/></svg>'
            '<p><b><span class="sr">Days done: </span><span id="dn" style="all:unset">0</span></b><span>of 7 days</span></p></div>'
            f'<div><p class="k" id="nk">Start here</p><p class="t" id="nt">Day 1: {esc(DAYS[0][0])}</p><p class="l" id="nl">{esc(DAYS[0][3])}</p></div>'
            f'<a class="mini" id="ng" href="#day1"><span>Open Day 1</span>{ic("arrow")}</a></div></section>')
    st, sd = 'The Team Room: Your First 7 Days With Parity', 'For Parity members: your first seven days step by step, the exact messages to send, your 10 names, the videos in order and the live team calls.'
    doc = (H['head'](st, sd, who['url'], W.ART['team']['og_file'], 'The Team Room: your first seven days, the exact words to send, and your 10 names')
           .replace('</head>', '<style>' + D.squeeze(B, D.BASE + D.CSS + CSS) + '</style>\n</head>', 1)
           .replace('<main id="main" class="wv">', '<div class="sky" aria-hidden="true"><canvas></canvas></div>\n<main id="main" class="wv vb mtgp">', 1)
           .replace('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">', '<meta name="robots" content="noindex, follow">', 1))
    js = (JS.replace('__NAV__', D.NAV).replace('__M__', json.dumps({**{m[0]: m[3] for m in MSGS}, **{q: z for m in MSGS for q, _, z in (m[4] if len(m) > 4 else [])}, **{k: s for k, _, s in ANS}}, ensure_ascii=False).replace('</', '<\\/')))
    doc += (hero + days + names + messages + videos + live + ownpage + end + links + foot + dock + H['sheet'] + '<p class="toast" id="toast" role="status" aria-live="polite"></p>'
            + f'\n<script>window.MTGV={json.dumps(dv, separators=(",", ":"))};{B.SLOW_JS}</script>\n<script src="{a("/assets/tribe/mtg-player.js")}" defer></script>'
            + f'\n<script>{js}{B.UD_JS}</script>\n<script>{B.minjs(open(os.path.join(B.HERE, "sky.js")).read())}</script>'
            + f'\n<script src="{a("/assets/video-return.js")}" defer></script>\n</body>\n</html>\n')
    bad = [c for c in ('\u2014', '\u2013') if c in doc]
    if bad: raise SystemExit('em or en dash in the Team Room')
    return doc


def write(B, W):
    """MTG's own Team Room"""
    who = dict(name='MTG', own=True, ref=B.REF, wa='https://wa.me/' + B.WA_NUM, face=B.face, wav=B.wav, home='/parity/', url=B.URL + SLUG + '/')
    d = os.path.join(B.REPO, 'parity', SLUG); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(B, W, who, draft(B, W, d)))


def draft(B, W, d):
    """Until MTG publishes it, his video "How To Invite Without Chasing" (tools/parity-explainers/invite10/) lives only in this private folder: its two files, its
    covers and its small picture. When he says publish: VIDEOS['invite'] in build.py, its files on R2, SLUG, PAGES, ART and CARD in watch.py, SHORT in dash.py, and this goes away."""
    V, r = dict(B.VIDEOS), f'/parity/{SLUG}/invite'
    if 'invite' in V or not os.path.isfile(os.path.join(d, 'invite-1080p.mp4')): return V
    V['invite'] = dict(file='invite.mp4', hd='invite-1080p.mp4', d='4:54', iso='PT4M54S', sec=294, o='h', cover=r + '-cover-{}.webp', t='Invite Without Chasing', bar='Parity \u00b7 Invite Without Chasing')
    for f in ('invite.mp4', 'invite-1080p.mp4'): B._MED[f] = B.a(f'/parity/{SLUG}/{f}')
    W.CARD['invite'] = ('How To Invite Without Chasing', 'The exact words to send, in six simple steps.', 'For Builders')
    W.THUMBS['invite'] = f'../{SLUG}/invite-400.webp'
    import dash; dash.SHORT['invite'] = 'The exact words, in six steps'
    return V


def client(B, W, c, V):
    """The same room for a client copy (copykit.build_client): their name, photo or initial, number, link and page, and nothing of MTG."""
    def face(n, lazy=False):
        z = ' loading="lazy"' if lazy else ''
        if c['photo']: return f'<img class="pf" src="../photo-96.webp" srcset="../photo-96.webp 96w, ../photo-192.webp 192w" sizes="{n}px" width="{n}" height="{n}"{z} decoding="async" alt="">'
        return f'<span class="pf ini" aria-hidden="true">{html.escape(c["name"][0].upper())}</span>'
    wav = lambda n, lazy=True: f'<span class="wav" data-overlay style="--pf:{n}px">{face(n, lazy)}{B.ic("wa", "wai")}</span>'
    root = f'https://mtgtribe.com/parity/{c["slug"]}/'
    s = page(B, W, dict(name=c['name'], own=False, ref=c['ref'], wa='https://wa.me/' + c['wa'], face=face, wav=wav, home='../', url=root + SLUG + '/'), V)
    N = html.escape(c['name'], quote=True)
    def sub(old, new, n=1):
        nonlocal s
        assert s.count(old) == n, f'team room of {c["slug"]}: {s.count(old)} of {old[:70]!r}'
        s = s.replace(old, new)
    sub('<meta name="author" content="MTG">', f'<meta name="author" content="{N}">')
    sub('<meta property="og:site_name" content="MTG TRIBE">', '<meta property="og:site_name" content="Parity Arbitrage">')
    sub('content="noindex, follow"', 'content="noindex, nofollow"')
    s = re.sub(r'<link rel="canonical"[^>]*>\n', '', s, count=1)
    s, k = re.subn(r'https://mtgtribe\.com/parity/img/' + re.escape(W.ART['team']['og_file']) + r'\?v=\w+', root + SLUG + '/og.jpg', s); assert k == 3
    sub('<a class="brand" href="/parity/" aria-label="Parity Arbitrage, MTG\'s Parity page">', f'<a class="brand" href="../" aria-label="Parity Arbitrage, {N}\'s Parity page">')
    sub('href="/assets/favicon-32.png?v=2"', 'href="/parity/img/app-192.png"')
    return s
