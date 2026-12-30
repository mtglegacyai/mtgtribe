"""mtgtribe.com's videos on Cloudflare R2 (4 Dec 2026): the site had reached 872 MB of GitHub Pages' 1 GB, 794 MB of it videos.

The MP4s stay in the repository (the page builders read them), but GitHub Pages leaves the folders below out of the website
(`_config.yml` exclude), and the pages load them from https://media.mtgtribe.com/<same path> (bucket `mtgtribe-media` on MTG's
Mtglegacyai Cloudflare account, the domain mtgtribe.com is on that account since 4 Dec 2026).

  python3 tools/media/r2media.py dry      what would be uploaded (changes nothing)
  python3 tools/media/r2media.py sync     upload new or changed videos (MD5 checked), then check the bucket against the files
  python3 tools/media/r2media.py sync --force-downloads   also upload the download copies again (after a header change)

A video that a page offers with a Download button also gets a copy at download/<path> that the browser saves instead of
playing (Content-Disposition: attachment): DOWNLOADS below. Run `sync` whenever a video in these folders is added or changed,
before the pull request that uses it goes live. The API token is the one saved on MTG's Default cloud environment."""
import hashlib, json, os, subprocess, sys, urllib.request

API = 'https://api.cloudflare.com/client/v4'
ACCOUNT = '8d9ff9dc58dffd8b2e6c4cf78df823f3'   # Mtglegacyai@gmail.com's Account
BUCKET = 'mtgtribe-media'
BASE = 'https://media.mtgtribe.com/'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FOLDERS = ['jetup/media', 'altruva/media', 'mint/media', 'cntn/media', 'parity/media', 'neuralbet/media', 'private-alpha/media']
TYPES = {'.mp4': 'video/mp4', '.webm': 'video/webm', '.mp3': 'audio/mpeg', '.m4a': 'audio/mp4'}
# the videos offered with a Download button (found 4 Dec 2026): a saving copy at download/<path>
DOWNLOADS = ['jetup/media/jetup-tag-markets-signup-training-mtg-v4-4.mp4', 'jetup/media/jetup-profit-share-explained.mp4',
             'jetup/media/jetup-5-checks-mtg-v5-3.mp4'] + [f'altruva/media/{n}' for n in (
    'altruva-explainer-1-where-every-dollar-goes.mp4', 'altruva-explainer-2-global-leg.mp4', 'altruva-explainer-3-working-levels.mp4',
    'altruva-explainer-4-level-matching.mp4', 'altruva-explainer-5-ranks-lucky-tickets.mp4', 'altruva-explainer-6-withdraw-reinvest.mp4',
    'altruva-explainer-7-first-72-hours.mp4', 'altruva-tool-training-1-usdt-to-rand-converter.mp4',
    'altruva-tool-training-2-withdraw-split-calculator.mp4', 'altruva-tool-training-3-working-level-calculator.mp4',
    'altruva-tool-training-4-matching-calculator.mp4', 'altruva-tool-training-5-72-hour-clock.mp4',
    'altruva-tutorial-1-safepal-wallet-setup.mp4', 'altruva-tutorial-2-fund-wallet-bnb-swap-usdt.mp4',
    'altruva-tutorial-3-join-altruva-safepal.mp4', 'altruva-tutorial-4-claim-lucky-ticket-prize.mp4',
    'altruva-tutorial-5-claim-withdraw-to-safepal.mp4', 'altruva-tutorial-6-cash-out-usdt-to-bank.mp4',
    'altruva-tutorial-7-dashboard-tour.mp4')]
# the Parity downloads page (mtgtribe.com/parity/downloads/, 21 Dec 2026): parity/_build/downloads.py writes the list of its files at every build
_PD = os.path.join(ROOT, 'parity', '_build', 'downloads.json')
if os.path.isfile(_PD): DOWNLOADS += ['parity/media/' + n for n in json.load(open(_PD))]


def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def local():
    out = {}
    for d in FOLDERS:
        if not os.path.isdir(os.path.join(ROOT, d)): continue      # neuralbet/media is not in the repository: it only exists where the video was made
        for n in sorted(os.listdir(os.path.join(ROOT, d))):
            if os.path.splitext(n)[1].lower() in TYPES: out[f'{d}/{n}'] = os.path.join(ROOT, d, n)
    return out


def stored():
    have, cur = {}, None
    while True:
        u = f'{API}/accounts/{ACCOUNT}/r2/buckets/{BUCKET}/objects?per_page=1000' + (f'&cursor={cur}' if cur else '')
        r = json.load(urllib.request.urlopen(u, timeout=60))
        if not r.get('success'): sys.exit(f'cannot list the bucket: {r.get("errors")}')
        for o in r['result']: have[o['key']] = o.get('etag', '').strip('"')
        info = r.get('result_info') or {}
        if not info.get('is_truncated'): return have
        cur = info.get('cursor')


def put(key, path, attach=False):
    ext = os.path.splitext(path)[1].lower()
    cmd = ['curl', '-s', '-X', 'PUT', f'{API}/accounts/{ACCOUNT}/r2/buckets/{BUCKET}/objects/{key}', '-H', f'Content-Type: {TYPES[ext]}',
           '--data-binary', '@' + path, '--max-time', '900']
    if attach: cmd[5:5] = ['-H', f'Content-Disposition: attachment; filename="{os.path.basename(path)}"']   # before the Content-Type header pair
    r = json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout or '{}')
    if not r.get('success'): sys.exit(f'upload failed for {key}: {r.get("errors") or r}')


def main():
    step = sys.argv[1] if len(sys.argv) > 1 else 'dry'
    files = local(); want = {k: (p, False) for k, p in files.items()}
    for k in DOWNLOADS:
        if k in files: want['download/' + k] = (files[k], True)
    have = stored()
    sums = {p: md5(p) for p in files.values()}
    force = '--force-downloads' in sys.argv
    todo = [(k, p, att) for k, (p, att) in sorted(want.items()) if have.get(k) != sums[p] or (force and att)]
    mb = sum(os.path.getsize(p) for _, p, _ in todo) / 2**20
    print(f'{len(want)} objects wanted ({len(files)} videos, {len(want) - len(files)} download copies); {len(todo)} to upload ({mb:.0f} MB)')
    if step != 'sync': return
    for i, (k, p, att) in enumerate(todo, 1):
        put(k, p, att); print(f'  {i}/{len(todo)} {k}', flush=True)
    after = stored()
    bad = [k for k, (p, _) in want.items() if after.get(k) != sums[p]]
    print('checked against the bucket:', 'all objects match' if not bad else f'{len(bad)} differ: {bad[:5]}')
    if bad: sys.exit(1)


if __name__ == '__main__':
    main()
