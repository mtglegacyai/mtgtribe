"""The video dashboard, second design (MTG, 23 Dec 2026): mtgtribe.com/parity/videos/.

MTG: "much more beautiful, much more easier to navigate ... Much more easier to see video 1, 2, 3, 4, 5 ... the top section that lists all the
explainer videos, and then the second section with the big title, will list the step-by-step tutorial videos ... simple to scan ... easy to navigate
between the sections, between the videos, and up and down the dashboard itself."

So: two sections with big titles, each with its own numbers (Explainers 1 to 9, Tutorials Step 1 to 3). At the top two doors, one per section, with what is inside
and how much of it this visitor has watched. Each section opens with its first video in the big laptop, the rest is a list the eye can run down: number, a
small laptop with the cover, title, length. The whole row plays the video. The app's bottom bar (the main page's) holds both sections, so any place on the
page is one tap from the other section. One column on every screen, like the rest of the Parity site. Progress stays in the visitor's browser only.
Words: CARD in watch.py for the titles, SHORT here for the one line of a row. No em or en dashes."""
import json

SECTIONS = [
 dict(id='explainers', name='Explainer Videos', door='Understand Parity', c='xp', unit='Explainer', tab='Explainers', icon='play',
      line='Understand Parity first. Watch them in order, or pick the one that answers your question.',
      keys=['explainer', 'predict', 'arb', 'diff', 'luck', 'game', 'whynow', 'week', 'timing', 'plan', 'lead', 'invite'], fan=['predict', 'week', 'plan']),
 dict(id='tutorials', name='Step-By-Step Tutorials', nh='<span class="nw">Step-By-Step</span> Tutorials', door='Follow every tap', c='tu', unit='Step', tab='Tutorials', icon='steps',
      line="Already joined? Follow along on your own phone, one tap at a time, in MTG's voice.",
      keys=['twofa', 'deposit', 'proof'], fan=['twofa', 'deposit', 'proof']),
]
SHORT = {
 'explainer': "Same event, two prices, and the gap Parity's technology looks for.",
 'predict': 'YES or NO questions with a price',
 'arb': 'One street, two prices, and the gap',
 'diff': 'Guessing a price or measuring a gap',
 'luck': 'A roulette wheel and one coin',
 'game': 'One basketball shot, two prices',
 'whynow': 'The road that grew, and JD Osorio',
 'week': 'If you can catch a flight, you can do this',
 'timing': 'Three days, just like a good bakery',
 'plan': 'Optional: one voice teaches 10',
 'lead': 'Seven steps, one small seed',
 'invite': 'The exact words, in six steps',
 'twofa': 'Protect your account and your withdrawals with Google Authenticator.',
 'deposit': 'A real $1,000 deposit, every tap shown',
 'proof': 'So Parity can verify and credit your deposit',
}

# his own words where they differ (MTG, 30 Dec 2026: his pages speak as him); the client copies' app parts keep SECTIONS' and SHORT's
LINES_MINE = {'explainers': "These explain Parity, one idea at a time. Watch them in order, or pick the one that answers your question.",
              'tutorials': "Already joined? Follow along on your own phone, one tap at a time. I'll talk you through every step."}
SHORT_MINE = {'deposit': 'My own $1,000, every tap shown', 'lead': 'My seven steps, and one small seed'}


def line(B, s): return B.say(LINES_MINE[s['id']], s['line'])
def short(B, k): return B.say(SHORT_MINE.get(k, SHORT[k]), SHORT[k])


CSS = """
body{padding-bottom:calc(var(--foot) + env(safe-area-inset-bottom,0px) + 26px)}
.wv.vb{padding-top:14px}
.vh{display:grid;justify-items:center;text-align:center;padding:16px 0 8px}
.wv .vh h1{margin:0;font-size:clamp(1.8rem,8.2vw,3.3rem);line-height:1.04;letter-spacing:-.035em}
.vh .wl{margin:12px auto 0;max-width:30em;text-wrap:balance}
.doors{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;width:100%;margin:22px 0 0}
.door{--c:var(--teal);position:relative;display:flex;flex-direction:column;align-items:center;padding:18px 10px 16px;border-radius:26px;overflow:hidden;text-align:center;text-decoration:none;color:#fff;
 background:radial-gradient(110% 62% at 50% 0,color-mix(in srgb,var(--c) 24%,transparent),transparent 72%),linear-gradient(180deg,#123140,#081a23);
 box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 55%,transparent),0 26px 44px -26px rgba(0,0,0,.95);transition:transform .35s var(--ease)}
.door.tu{--c:var(--gold)}
.door:hover{transform:translateY(-3px)}.door:active{transform:scale(.985)}
.door:focus-visible,.vf-k:focus-visible,.vr-k:focus-visible{outline:3px solid #fff;outline-offset:3px}
.fan{position:relative;width:132px;height:112px;margin:2px 0 14px}
.fan img{position:absolute;left:50%;top:4px;width:57px;height:101px;margin-left:-28.5px;border-radius:9px;object-fit:cover;box-shadow:0 0 0 2px #05090c,0 0 0 3px color-mix(in srgb,var(--c) 75%,#fff 5%),0 12px 20px -6px rgba(0,0,0,.85);
 transition:transform .45s var(--ease)}
.fan img:nth-child(1){transform:translateX(-35px) rotate(-11deg) scale(.9)}.fan img:nth-child(2){transform:translateX(35px) rotate(11deg) scale(.9)}
.door:hover .fan img:nth-child(1){transform:translateX(-43px) rotate(-14deg) scale(.92)}.door:hover .fan img:nth-child(2){transform:translateX(43px) rotate(14deg) scale(.92)}
.door b{font-size:clamp(1.06rem,4.7vw,1.5rem);line-height:1.12;letter-spacing:-.02em;text-wrap:balance}
.nw{white-space:nowrap}
.door .dm{margin-top:6px;font-size:.86rem;line-height:1.35;color:var(--soft)}
.door .dn{margin-top:8px;font-weight:800;font-size:.84rem;line-height:1.3;color:var(--c)}
.pips{display:flex;justify-content:center;gap:4px;width:100%;margin-top:auto;padding-top:12px}
.pips i{flex:0 1 20px;height:5px;border-radius:9px;background:rgba(255,255,255,.17)}
.pips i.on{background:var(--c)}
.door .go{white-space:nowrap;display:inline-flex;align-items:center;gap:7px;margin-top:12px;padding:10px 18px;border-radius:99px;font-weight:800;font-size:.92rem;line-height:1.1;color:#071821;background:var(--c)}
.door .go .ic{width:16px;height:16px;stroke-width:2.8;transform:rotate(90deg)}
.cont{display:grid;gap:12px;width:100%;margin:18px 0 0;padding:14px;border-radius:22px;text-align:left;background:linear-gradient(180deg,#102c39,#081a23);box-shadow:inset 0 0 0 1px var(--line2)}
.cont[hidden]{display:none}
.cont p{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 12px;margin:0;font-size:.92rem;color:var(--soft)}
.cont p b{color:#fff}
.cont .mini{width:100%;margin:0;justify-content:center;text-align:center}
.vreset{min-height:32px;padding:4px 2px;border:0;background:none;cursor:pointer;font-weight:600;font-size:.84rem;color:var(--muted);text-decoration:underline;text-underline-offset:3px}
.vreset:focus-visible{outline:3px solid #fff;outline-offset:3px}
.vs{--c:var(--teal);margin:26px -8px 0;padding:32px 14px 12px;border-radius:32px;scroll-margin-top:84px;
 background:radial-gradient(100% 300px at 50% 0,color-mix(in srgb,var(--c) 17%,transparent),transparent 100%),linear-gradient(180deg,rgba(15,40,51,.92),rgba(6,20,27,.94));
 box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 30%,transparent),inset 0 1px 0 rgba(255,255,255,.06),0 34px 80px -46px rgba(0,0,0,.95)}
.vs.tu{--c:var(--gold)}
.vsh{display:grid;justify-items:center;text-align:center}
.vsh .cnt{display:inline-flex;align-items:center;gap:8px;margin:0 0 12px;padding:7px 14px;border-radius:99px;font-weight:800;font-size:.84rem;line-height:1.1;color:var(--c);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 55%,transparent)}
.vsh .cnt .ic{width:16px;height:16px}
.wv .vsh h2{margin:0;max-width:none;font-size:clamp(2rem,8.8vw,3.1rem);line-height:1.03;letter-spacing:-.035em;text-align:center}
.vsh p.sl{margin:12px 0 0;max-width:32em;color:var(--soft);line-height:1.5;text-wrap:balance}
.vl{margin:20px 0 0;padding:0;list-style:none}
.vf{position:relative;padding:0 0 20px}
.vf .pl{margin:0}
.vf-t{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 13px;align-items:center;margin:16px 0 0}
.no{display:grid;place-items:center;flex:none;width:42px;height:42px;border-radius:50%;padding:0;font-weight:800;font-size:1.2rem;line-height:1;letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:#fff;
 background:#0b2430;box-shadow:inset 0 0 0 2px var(--c)}
.tu .no{color:#1d1400;background:linear-gradient(180deg,#ffe08a,#e9b04a);box-shadow:none}
.wv .vf h3{margin:0;font-size:1.3rem;line-height:1.2;letter-spacing:-.02em}
.vf-l{grid-column:2;margin:0;font-size:.95rem;line-height:1.5;color:var(--soft)}
.vm{display:flex;flex-wrap:wrap;align-items:center;gap:0 14px;font-size:.86rem}
.vf .vm{grid-column:2}
.vm .du{display:inline-flex;align-items:center;gap:6px;font-weight:800;color:var(--c);font-variant-numeric:tabular-nums}
.vm .du .ic{width:12px;height:12px}
.vr-k,.vf-k{position:relative;z-index:2;display:inline-flex;align-items:center;min-height:34px;font-weight:600;color:var(--muted);text-decoration:underline;text-decoration-color:rgba(157,179,195,.45);text-underline-offset:4px}
.vr-k:hover,.vf-k:hover{color:#fff}
.vr{position:relative;display:grid;grid-template-columns:42px minmax(64px,min(118px,100% - 66px - 8.2em)) minmax(0,1fr);gap:0 12px;align-items:center;margin:0 -8px;padding:15px 8px 11px;border-top:1px solid rgba(150,205,215,.15);border-radius:0;transition:background .25s}
.vr:hover{background:rgba(255,255,255,.035)}
.wv .vr h3{margin:0;font-size:1.03rem;line-height:1.24;letter-spacing:-.012em}
.vr h3 button{display:inline;padding:0;border:0;background:none;color:inherit;font:inherit;letter-spacing:inherit;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent}
.vr h3 button:after{content:"";position:absolute;inset:0;z-index:1;border-radius:14px}
.vr h3 button:focus-visible{outline:none}.vr h3 button:focus-visible:after{outline:3px solid #fff;outline-offset:-3px}
.vr:active .th i{transform:translate(-50%,-50%) scale(.9)}
.vr-l{display:block;margin:3px 0 0;font-size:.84rem;line-height:1.36;color:var(--soft)}
.th{position:relative;display:block;padding:3px;border-radius:9px 9px 4px 4px;background:#05090c;box-shadow:0 0 0 1px #b98a3e,0 12px 20px -10px rgba(0,0,0,.9)}
.th:after{content:"";position:absolute;left:-5px;right:-5px;bottom:-5px;height:5px;border-radius:1px 1px 7px 7px;background:linear-gradient(180deg,#e2b264,#7d5a22)}
.th img{display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:6px 6px 2px 2px;object-fit:cover}
.th i{position:absolute;left:50%;top:50%;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;transform:translate(-50%,-50%);color:#1d1400;background:linear-gradient(180deg,#ffe08a,#e9a93c);box-shadow:0 0 0 3px rgba(5,9,12,.45),0 4px 10px rgba(0,0,0,.6);transition:transform .25s var(--ease)}
.vr:hover .th i{transform:translate(-50%,-50%) scale(1.1)}
.th i .ic{width:14px;height:14px;margin-left:2px}
.wst{display:none;align-items:center;gap:5px;font-weight:800}
.wst .ic{width:15px;height:15px;stroke-width:3}
.seen .wst.w{display:inline-flex;color:#6fe6b8}
.next .wst.n{display:inline-flex;padding:4px 9px;border-radius:99px;font-size:.76rem;line-height:1.1;color:#071821;background:var(--c)}
.vr .wst.n{position:absolute;left:62px;top:-10px;z-index:3}
.vr.next{border-radius:16px;border-top-color:transparent;background:color-mix(in srgb,var(--c) 11%,transparent);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 70%,transparent)}
.seen .th img{filter:saturate(.6) brightness(.72)}
/* the tutorials are a road: a gold line runs from Step 1 to Step 3, behind the numbers */
.tu .vr:before{content:"";position:absolute;left:28px;top:-1px;bottom:0;width:2px;background:rgba(233,189,102,.42)}
.tu .vr:last-child:before{bottom:50%}
.tu .vr .no{position:relative}
.stp{display:block;font-weight:800;font-size:.8rem;line-height:1.2;color:var(--c)}
.hand{display:grid;justify-items:center;gap:14px;margin:26px 0 0;padding:4px 10px;text-align:center}
.wv .hand h2{margin:0;font-size:1.5rem;line-height:1.15}
.hand p{margin:-4px 0 0;max-width:28em;color:var(--soft);text-wrap:balance}
.vb .end{margin-top:30px}
.vlinks{display:grid;justify-items:center;gap:0;margin-top:14px;text-align:center}
@media (max-width:359px){.door .go{padding:10px 14px;font-size:.86rem}.vr{grid-template-columns:36px minmax(64px,min(98px,100% - 56px - 8.2em)) minmax(0,1fr);gap:0 10px}.vr .no{width:36px;height:36px;font-size:1.05rem}.tu .vr:before{left:25px}.fan{transform:scale(.88);margin:-6px 0 6px}}
@media (max-width:599px){.vr .wst.w b{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.vr .vm{gap:0 8px;font-size:.82rem}.vr .th i{width:28px;height:28px}.vr .th i .ic{width:12px;height:12px}}
@media (min-width:600px){.doors{gap:18px;margin-top:28px}.door{padding:26px 18px 22px}.fan{transform:scale(1.25);margin:14px 0 28px}
 .vs{margin-top:36px;padding:44px 34px 20px;border-radius:36px}.vl{margin-top:26px}
 .vr{grid-template-columns:48px 196px minmax(0,1fr);gap:0 20px;padding:20px 8px 18px}.no{width:48px;height:48px;font-size:1.35rem}.tu .vr:before{left:31px}
 .wv .vr h3{font-size:1.26rem}.vr-l{margin-top:5px;font-size:.97rem}.vm{margin-top:3px;font-size:.92rem}.th i{width:42px;height:42px}.th i .ic{width:18px;height:18px}
 .wv .vf h3{font-size:1.55rem}.cont{grid-template-columns:1fr;padding:18px 20px}}
@media (prefers-reduced-motion:reduce){.door,.fan img,.th i,.vr{transition:none}}
@media print{.dock{display:none}}
"""

# the bottom bar lights up the section on screen, the sky rests while a video plays or the page scrolls (the downloads page uses it too)
NAV = """function busy(){h.classList.toggle('vid-on',A.call(d.querySelectorAll('video')).some(function(v){return !v.paused&&!v.ended}))}
['play','playing','pause','ended','emptied'].forEach(function(t){d.addEventListener(t,function(e){if(e.target.tagName==='VIDEO')busy()},true)});
var tabs=A.call(d.querySelectorAll('.dock a[data-k]')),t=0,last=0;
function spot(){t=0;var y=w.pageYOffset||0,k='';tabs.forEach(function(a){var s=d.getElementById(a.getAttribute('data-k')),r=s.getBoundingClientRect();if(r.top<=innerHeight*.45&&r.bottom>innerHeight*.2)k=a.getAttribute('data-k')});
tabs.forEach(function(a){var on=a.getAttribute('data-k')===k;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});
h.classList.toggle('scrolled',y>8)}
w.addEventListener('scroll',function(){h.classList.add('scrl');clearTimeout(last);last=setTimeout(function(){h.classList.remove('scrl')},160);if(!t){t=1;requestAnimationFrame(spot)}},{passive:true});w.addEventListener('resize',spot);"""

JS = """(function(){var d=document,w=window,h=d.documentElement,K='parity-videos-watched',W={},cur=null;try{W=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}
var A=[].slice,T=__T__,items=A.call(d.querySelectorAll('[data-k][data-i]')),cont=d.getElementById('cont'),go=d.getElementById('vgo'),gt=d.getElementById('vgo-t');
function save(){try{localStorage.setItem(K,JSON.stringify(W))}catch(e){}}
function paint(){var n=0,nx=null;items.forEach(function(c){var k=c.getAttribute('data-k'),s=!!W[k];if(s)n++;c.classList.toggle('seen',s);c.classList.remove('next');if(!s&&!nx)nx=c});
if(nx&&n)nx.classList.add('next');
A.call(d.querySelectorAll('.pips i')).forEach(function(p){p.classList.toggle('on',!!W[p.getAttribute('data-p')])});
A.call(d.querySelectorAll('[data-sn]')).forEach(function(x){var ks=x.getAttribute('data-sn').split(','),c=ks.filter(function(k){return W[k]}).length;x.textContent=c?c+' of '+ks.length+' watched':x.getAttribute('data-t')});
cont.hidden=!n;d.getElementById('vn').textContent=n;var k=(nx||items[0]).getAttribute('data-k'),wide=T[k][2]==='h';
go.removeAttribute(wide?'data-play':'data-start');go.setAttribute(wide?'data-start':'data-play',k);gt.textContent=(nx?'Up next: ':'Watch again: ')+T[k][0]+' ('+T[k][1]+')'}
d.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-play],[data-start],.vplay[data-code]');if(b)cur=b.getAttribute('data-play')||b.getAttribute('data-start')||b.getAttribute('data-code')},true);
d.addEventListener('click',function(e){var s=e.target.closest&&e.target.closest('[data-start]');if(!s)return;var c=d.querySelector('[data-k="'+s.getAttribute('data-start')+'"] .vplay');
if(c){var r=c.getBoundingClientRect();scrollBy(0,r.top+r.height/2-innerHeight/2);c.click()}});
function mark(e){var v=e.target;if(!cur||!v||v.tagName!=='VIDEO')return;if(e.type==='ended'||(v.duration&&v.currentTime/v.duration>.9)){if(!W[cur]){W[cur]=1;save();paint()}}}
d.addEventListener('timeupdate',mark,true);d.addEventListener('ended',mark,true);
d.getElementById('vreset').addEventListener('click',function(){W={};save();paint();var m=d.getElementById('h-dash');m.setAttribute('tabindex','-1');m.focus({preventScroll:true})});
__NAV__
paint();spot()})();"""


# a phone with a check: the tutorials
PHONE = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="m9.4 12.2 1.9 1.9 3.5-3.9"/></svg>'

# the dashboard's and the downloads page's own spacing: it used to reach them from the main page's old rules, which went with its facelift (23 Dec 2026)
BASE = """
.vh{display:flex;align-items:center;gap:10px;margin:0 0 14px;font-weight:800;font-size:1.2rem;line-height:1.2}
.vh .ic{width:18px;height:18px;padding:6px;box-sizing:content-box;border-radius:50%;stroke-width:3}
.vs{position:relative;display:grid;gap:14px;max-width:880px;margin:28px auto 0}
.faq{display:grid;gap:10px;max-width:760px;margin:12px auto 0}
"""


def squeeze(B, css): return B.re.sub(r'\s*\n\s*', '', B.re.sub(r'/\*.*?\*/', '', css, flags=B.re.S))


def dock(B, H, base='', here=''):
    """the dashboard's bottom bar; on a video's own page it leads to the dashboard's sections (base) and lights up the one the video is in (here)"""
    ic = B.ic; e, t = SECTIONS
    def tab(s): return (f'<a href="{base}#{s["id"]}"' + ('' if base else f' data-k="{s["id"]}"') + (' class="on"' if here == s['id'] else '')
                        + f'>{PHONE if s["c"] == "tu" else ic(s["icon"])}<span>{s["tab"]}</span></a>')
    return (f'<nav class="dock" aria-label="Quick links"><a href="/parity/">{ic("home")}<span>Parity</span></a>{tab(e)}'
            f'<a class="go" {H["R"]} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><span class="disc">{ic("userplus")}</span><span>Join</span></a>'
            f'{tab(t)}<a href="/parity/downloads/">{ic("download")}<span>Download</span></a></nav>')


def build(B, W, H):
    """H: the helpers of watch.write_all. Returns (body, window.MTGV entries, script, the order of the videos, minutes)."""
    esc, ic, a = B.esc, B.ic, B.a
    nh = lambda s: s.get('nh') or esc(s['name'])
    sic = lambda s: PHONE if s['c'] == 'tu' else ic(s['icon'])
    order = [k for s in SECTIONS for k in s['keys']]
    assert sorted(order) == sorted(W.SLUG), 'every video on the dashboard, once'
    mins = lambda ks: round(sum(B.VIDEOS[k]['sec'] for k in ks) / 60)
    small = lambda k: '/parity/img/' + W.THUMBS[k]
    dv, secs = {}, []
    for k in order:
        v = B.VIDEOS[k]
        dv[k] = {'t': v['t'], 'bar': v['bar'], 'd': v['d'], 'o': v['o'], 's': B.med(v['file']), 'h': B.med(v['hd']),
                 'p': a(B.poster(v)) if v['o'] == 'v' else a(H['cover_img'](k)[1]), **H['lite_of'](v)}
    status = f'<span class="wst n">Up Next</span><span class="wst w">{ic("check")}<b>Watched</b></span>'
    for si, s in enumerate(SECTIONS):
        items = []
        for i, k in enumerate(s['keys']):
            v = B.VIDEOS[k]; title = W.CARD[k][0]; n = i + 1; tut = s['c'] == 'tu'
            page = f'/parity/videos/{W.SLUG[k]}/'
            what = f'{s["unit"]} {n}: {title} ({v["d"]})'
            step = f'<span class="stp">Step {n}<span class="sr">: </span></span>' if tut else ''
            meta = f'<span class="du">{ic("pf")}{v["d"]}</span>{status}'
            if i == 0:                    # the first video of a section in the big laptop
                im = H['cover_img'](k, '(max-width:760px) 92vw, 652px', si == 0, f'{title}: the video cover')[0]
                if v['o'] == 'v':
                    btn = f'<button type="button" class="vplay pulse" data-play="{k}" aria-label="{esc("Play " + what)}"><span class="pbtn">{ic("pf")}</span></button>'
                else:
                    btn = (f'<button type="button" class="vplay pulse" data-code="{k}" data-src="{B.med(v["file"])}" data-src-hd="{B.med(v["hd"])}"{B.lite_attr(v["file"])} '
                           f'aria-label="{esc("Play " + what)}"><span class="pbtn">{ic("pf")}</span></button>')
                items.append(f'<li class="vf" data-k="{k}" data-i="{n}"><div class="pl pl-h"><div class="pl-dev">{B.bar(v["bar"], v["d"])}<div class="pl-scr">{im}{btn}</div></div>'
                             f'<i class="pl-deck" aria-hidden="true"><i></i></i></div><div class="vf-t"><span class="no" aria-hidden="true">{n}</span><h3>{step}{esc(title)}</h3>'
                             f'<p class="vf-l">{esc(short(B, k))}</p><div class="vm">{meta}<a class="vf-k" href="{page}" aria-label="{esc("Key moments and transcript: " + title)}">Key Moments</a></div></div></li>')
            else:
                items.append(f'<li class="vr" data-k="{k}" data-i="{n}"><span class="no" aria-hidden="true">{n}</span>'
                             f'<span class="th" aria-hidden="true"><img src="{a(small(k))}" width="400" height="225" loading="lazy" decoding="async" alt=""><i>{ic("pf")}</i></span>'
                             f'<div class="vr-t"><h3>{step}<button type="button" data-play="{k}" aria-label="{esc("Play " + what)}">{esc(title)}</button></h3><span class="vr-l">{esc(short(B, k))}</span>'
                             f'<div class="vm">{meta}<a class="vr-k" href="{page}" aria-label="{esc("Key moments and transcript: " + title)}">Key Moments</a></div></div></li>')
        secs.append(f'<section class="vs {s["c"]}" id="{s["id"]}" aria-labelledby="h-{s["id"]}"><div class="vsh"><p class="cnt">{sic(s)}{len(s["keys"])} videos, {mins(s["keys"])} minutes</p>'
                    f'<h2 id="h-{s["id"]}">{nh(s)}</h2><p class="sl">{esc(line(B, s))}</p></div><ol class="vl">' + ''.join(items) + '</ol></section>')
    def door(s):
        ks = s['keys']; t = f'{len(ks)} videos, {mins(ks)} minutes'
        l, m, r = s['fan']
        return (f'<a class="door {s["c"]}" href="#{s["id"]}"><span class="fan" aria-hidden="true">'
                + ''.join(f'<img src="{a("/parity/img/" + W.FANS[k])}" width="171" height="304" decoding="async" alt="">' for k in (l, r, m)) + '</span>'
                f'<b>{nh(s)}</b><span class="dm">{esc(s["door"])}</span>'
                f'<span class="pips" aria-hidden="true">' + ''.join(f'<i data-p="{k}"></i>' for k in ks) + f'</span><span class="dn" data-sn="{",".join(ks)}" data-t="{t}">{t}</span><span class="go">See All {len(ks)}{ic("arrow")}</span></a>')
    hero = ('<section class="vh" id="top" aria-labelledby="h-dash"><h1 id="h-dash">Parity Arbitrage Videos</h1>'
            '<p class="wl">I put these videos in the order I would show them to you myself. Choose a section, then tap any video. It plays right here.</p>'
            f'<div class="cont" id="cont" hidden><p><span><b id="vn">0</b> of {len(order)} videos watched</span><button type="button" class="vreset" id="vreset">Start over</button></p>'
            f'<button type="button" class="mini" id="vgo" data-start="{order[0]}">{ic("pf")}<span id="vgo-t">Up next</span></button></div>'
            '<nav class="doors" aria-label="Sections">' + ''.join(door(s) for s in SECTIONS) + '</nav></section>')
    hand = (f'<div class="hand"><h2>Ready To Start?</h2><p>Join Parity first, then follow the tutorials below, step by step.</p>'
            f'<a class="cta" {H["R"]}>Join Parity Now{H["NT"]} {ic("arrow", "go")}</a></div>')
    links = (f'<div class="vlinks"><a class="back" href="/parity/downloads/">{ic("download")}Download the videos to keep or share</a>'
             f'<a class="back" href="/parity/">{ic("home")}Back to the full Parity Arbitrage page</a></div>')
    dock_ = dock(B, H)
    js = JS.replace('__NAV__', NAV).replace('__T__', json.dumps({k: [W.CARD[k][0], B.VIDEOS[k]['d'], B.VIDEOS[k]['o']] for k in order}, separators=(',', ':')))
    return hero + secs[0] + hand + secs[1] + H['join'] + links, dock_, dv, js, order
