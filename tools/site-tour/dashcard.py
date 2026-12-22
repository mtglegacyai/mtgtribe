"""Switches the site tour card at the top of mtgtribe.com/dashboard between "coming soon" and "live".

  python3 tools/site-tour/dashcard.py soon                    the cover with a small "Video coming soon" label, no play
                                                              button, no video structured data, no video sitemap entry
  python3 tools/site-tour/dashcard.py live SECONDS DATE       the pulsing play button, the duration, then seo.py
                                                              (VideoObject and video sitemap), e.g. live 271.4 2026-12-04

MTG (1 Dec 2026): ChatGPT's thumbnail is the cover; "put it there as a placeholder with a small label saying video coming soon.
Once I have HeyGen credits, finish and publish the video, tell me when it is live." """
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = ROOT / 'dashboard/index.html'; SM = ROOT / 'sitemap-home.xml'
s = P.read_text()
mode = sys.argv[1]
BTN = re.compile(r'<button type="button" class="vplay pulse" data-play="tour"[^>]*>.*?</button>|<div class="vsoon" data-tour-soon>.*?</div>', re.S)
CAP = re.compile(r'<figcaption class="vcap"><span class="vct"><b>[^<]*</b><small>.*?</small></span></figcaption></figure><!-- /site-tour -->', re.S)
BAR = re.compile(r'(<figure class="vid mtgp" id="tour">.*?<span class="pl-r"><span class="pl-tx">)(.*?)(</span>)', re.S)
TIMER = '<symbol id="i-timer" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2M10 2h4"/></symbol>'
if 'id="i-timer"' not in s:
    s = s.replace('<symbol id="i-pf"', TIMER + '<symbol id="i-pf"', 1)
assert len(BTN.findall(s)) == 1 and len(CAP.findall(s)) == 1 and len(BAR.findall(s)) == 1, 'the tour card markup has changed: look first'

if mode == 'soon':
    s = BTN.sub('<div class="vsoon" data-tour-soon><span class="vs-in"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-timer"/></svg><b>Video coming soon</b></span></div>', s)
    s = BAR.sub(r'\g<1>Coming soon\g<3>', s)
    s = CAP.sub('<figcaption class="vcap"><span class="vct"><b>Your website tour, tap by tap</b><small>MTG shows you around · Video coming soon</small></span></figcaption></figure><!-- /site-tour -->', s)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    ld = json.loads(m.group(1)); ld['@graph'] = [n for n in ld['@graph'] if n.get('@id') != 'https://mtgtribe.com/dashboard/#tour']
    s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
    P.write_text(s)
    x = SM.read_text(); i = x.index('<url><loc>https://mtgtribe.com/dashboard/</loc>'); j = x.index('</url>', i)
    SM.write_text(x[:i] + re.sub(r'<video:video>.*?</video:video>', '', x[i:j], flags=re.S) + x[j:])
    print('tour card: coming soon')
elif mode == 'live':
    secs = round(float(sys.argv[2])); mmss = f'{secs // 60}:{secs % 60:02d}'
    s = BTN.sub('<button type="button" class="vplay pulse" data-play="tour" aria-label="Play: How to find everything on the MTG TRIBE website, tap by tap"><span class="pbtn"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-pf"/></svg></span></button>', s)
    s = BAR.sub(r'\g<1><span data-tour-d>' + mmss + r'</span>\g<3>', s)
    s = CAP.sub('<figcaption class="vcap"><span class="vct"><b>New here? Watch this first</b><small>MTG shows you around, tap by tap · <span data-tour-d>' + mmss + '</span></small></span></figcaption></figure><!-- /site-tour -->', s)
    P.write_text(s)
    subprocess.run([sys.executable, str(Path(__file__).with_name('seo.py')), sys.argv[2], sys.argv[3]], check=True)
    print('tour card: live', mmss)
