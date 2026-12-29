"""Standalone copies of MTG's Parity page, mtgtribe.com/parity (MTG, 18 Dec 2026: a friend asked for the page's HTML files to share on
GitHub; MTG: "Yes, make the standalone copy with his invitation link"). Since 20 Dec 2026 it is the template's own-hosting export
(copykit.py: the same page as the hosted copies, with the copies' videos).

    python3 parity/_build/standalone.py <slug> [out_dir]

reads parity/_build/copies/<slug>.json (or a .json path) and writes a folder that works on its own on any host (GitHub Pages, any web host, a
sub-folder): index.html, img/, media/, fonts/, assets/, manifest.webmanifest, README.md, .nojekyll. Default out_dir: /home/user/parity-<slug>
(outside this repo: the folder holds every video and becomes its own repository).

The json: name (12 letters or less), ref (https://parity.club/join?ref=CODE), whatsapp (digits with the country code), optional photo (a
picture file), site (the address the copy will live at, for the link preview), placeholder (true: YOURCODE, 10000000000, Your Name).

The page is copykit.base(): MTG's page with every video swapped for its copy cut (build.COPY: no MTG name, voice introduction, theme song,
signature or address), then copykit.personalise() in standalone mode (every file from the copy's own folders). Every picture and video the
page names is copied, so a new video on MTG's page is in the next standalone copy without a change here. It is a snapshot: make it again
after MTG's page changes. The build stops if anything of MTG is left. Needs Playwright, Pillow and npx (terser). No em or en dashes.
"""
import glob, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import copykit  # noqa: E402
from copykit import REPO, sub, terser  # noqa: E402

slug = sys.argv[1]
cfg_path = slug if slug.endswith('.json') else os.path.join(HERE, 'copies', slug + '.json')
c = copykit.load(cfg_path)
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join('/home/user', 'parity-' + c['slug']))
s = copykit.personalise(copykit.base(), c, 'standalone')

# ---- write the folder
if os.path.isdir(OUT):
    for p in os.listdir(OUT):
        if p == '.git': continue
        q = os.path.join(OUT, p)
        shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
for d in ('img', 'media', 'fonts', 'assets'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
w = copykit.fit(s, os.path.join(OUT, 'index.html'), 'file://' + os.path.join(OUT, 'index.html'))
print(f"top bar: {c['name']} shown from {w + 1 if w else 320} px wide" + (', initial or photo only below' if w else ''))
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
P = lambda *a: os.path.join(REPO, *a)
page = open(os.path.join(OUT, 'index.html'), encoding='utf-8').read() + open(copykit.dashboard(c, OUT, hosted=False), encoding='utf-8').read()     # and their dashboard
imgs = set(re.findall(r'img/([A-Za-z0-9._-]+\.(?:webp|png|jpg|svg))', page)) | {'app-192.png', 'app-512.png', 'app-maskable-512.png', 'app-apple-180.png'}
for f in sorted(imgs - {'og-parity.jpg', 'inviter-96.webp', 'inviter-192.webp'}):
    shutil.copy2(P('parity', 'img', f), os.path.join(OUT, 'img', f))
vids = set(re.findall(r'media/([A-Za-z0-9._-]+\.mp4)', page))
for f in sorted(vids):
    shutil.copy2(P('parity', 'media', f), os.path.join(OUT, 'media', f))
shutil.copy2(P('prenet', 'fonts', 'manrope-latin.woff2'), os.path.join(OUT, 'fonts', 'manrope-latin.woff2'))
player = open(P('assets', 'tribe', 'mtg-player.js'), encoding='utf-8').read()
player = sub(player, 'On mtgtribe.com it plays right here, in this laptop.', 'On the live page it plays right here, in this laptop.', 1)
vr = open(P('assets', 'video-return.js'), encoding='utf-8').read()
vr = sub(vr, 's.src="/assets/updown.js?v=1"', 's.src="assets/updown.js"', 1)
for f, js in [('player.js', player), ('video-return.js', vr), ('updown.js', open(P('assets', 'updown.js'), encoding='utf-8').read())]:
    open(os.path.join(OUT, 'assets', f), 'w', encoding='utf-8').write(terser(js) + '\n')
copykit.manifest(os.path.join(OUT, 'manifest.webmanifest'), '')
if c['photo']: copykit.photo(c, os.path.join(OUT, 'img', 'inviter-96.webp'))
copykit.og(c, os.path.join(OUT, 'img', 'og-parity.jpg'), re.sub(r'^https?://|/$', '', c['site']) if c['site'] and not c['ph'] else 'Join Parity Today')

PH_README = f"""# Parity Arbitrage: a one-page website, ready to publish

A one-page website for Parity Arbitrage (parity.club). It works on its own: every picture, video, font and script is in this
repository. It comes with placeholders: put in your own invitation link, WhatsApp number and name before you share it.

## 1. Put in your details (about 5 minutes)

On this repository's page on GitHub, press the **.** key (full stop): GitHub opens its editor in the browser. Open `index.html`,
open **Find and Replace** (Ctrl+H on Windows, Cmd+Option+F on a Mac), and replace each placeholder with **Replace All**:

| Find | Replace with | Example |
|---|---|---|
| `YOURCODE` | your Parity invitation code: the part after `ref=` in your invitation link | `ABC123DEF456` |
| `10000000000` | your WhatsApp number: country code and number, digits only | `447700900123` |
| `Your Name` | the name visitors see (a first name works best) | `David` |
| `aria-hidden="true">Y</span>` | the same, with your first initial in place of Y (the round badges: the top bar and beside each WhatsApp link) | `aria-hidden="true">D</span>` |

Then open **Source Control** (the branch icon on the left), type a short message and tap **Commit and Push**.

Optional, a photo instead of the initial: upload a small square picture (192 pixels or more) as `img/photo.webp`, then replace every
`<span class="pf ini" aria-hidden="true">D</span>` with `<img class="pf" src="img/photo.webp" width="44" height="44" alt="">` (Replace All).

## 2. Publish it free on GitHub Pages

1. GitHub Pages is free for **public** repositories: **Settings**, **General**, scroll to **Danger Zone**, **Change visibility**, **Public**.
2. **Settings**, then **Pages** (in the menu on the left).
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, **Branch** to **main** and the folder to **/ (root)**. Tap **Save**.
4. Wait a minute or two and refresh: the page's address appears at the top of that screen.

The link preview (the picture people see when the link is pasted on WhatsApp or Facebook) is set for {c['site'] or 'this repository on GitHub Pages'}.
If the page lives at another address, replace `{c['site'] or 'img/og-parity.jpg'}` in `index.html` with the new address (keep the ending slash).
You can also upload everything to any other web host.

## Good to know

- The page tells search engines not to list it (noindex), on purpose.
- Every video of the page is in `media/`: Parity's own explainer, the explainers, and step by step tutorials for 2FA and the proof of payment.
- The words make no income promises and show no returns. Keep it that way if you edit them.
"""
open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write(PH_README if c['ph'] else f"""# Parity Arbitrage page: {c['name']}

A one-page website for Parity Arbitrage (parity.club), ready to publish. Every Join button opens {c['name']}'s Parity invitation link,
and every help button opens {c['name']}'s WhatsApp. It works on its own: every picture, video, font and script is in this folder.

## Publish it free on GitHub Pages

1. Open this repository on GitHub.
2. Tap **Settings**, then **Pages** (in the menu on the left).
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, **Branch** to **main** and the folder to **/ (root)**. Tap **Save**.
4. Wait a minute or two and refresh: the page's address appears at the top of that screen.

GitHub Pages is free for public repositories. You can also upload the whole folder to any other web host.

## Change your details

- Invitation link: in `index.html`, search for `{c['ref']}` and replace every match with the new link.
- WhatsApp number: search for `wa.me/{c['wa']}` and replace the number (country code, digits only).
- Name: search for `{c['name']}`.

## Good to know

- The page tells search engines not to list it (noindex), on purpose.
- Every video of the page is in `media/`: Parity's own explainer, the explainers, and step by step tutorials for 2FA and the proof of payment.
- The words make no income promises. Keep it that way if you edit them.
""")


# ---- nothing of MTG may be left, and no address may point at the site root
bad = []
for f in glob.glob(os.path.join(OUT, '**', '*'), recursive=True):
    if not re.search(r'\.(html|js|css|json|webmanifest|md)$', f): continue
    bad += [os.path.relpath(f, OUT) + ': ' + b for b in copykit.check(f, False)]
if bad:
    print('\n'.join(bad[:40])); sys.exit(f'STOPPED: {len(bad)} traces of MTG or root paths left in {OUT}')
size = sum(os.path.getsize(f) for f in glob.glob(os.path.join(OUT, '**', '*'), recursive=True) if os.path.isfile(f))
print(f"{OUT}: {c['name']}, {c['ref']}, WhatsApp +{c['wa']}; {len(vids)} videos, {size / 1e6:.1f} MB; nothing of MTG left")
