"""Points every mtgtribe.com page at the videos on https://media.mtgtribe.com (4 Dec 2026). Idempotent: run it as often as you like.

  python3 tools/media/rewrite.py            rewrite every published page, feed and list that names a video in FOLDERS
  python3 tools/media/rewrite.py --check    say what would change (exit 1 if something still points at a local video)

GitHub Pages no longer publishes FOLDERS (`_config.yml`), so a page that still says /jetup/media/x.mp4 (or a relative media/x.mp4,
or https://mtgtribe.com/jetup/media/x.mp4) would show a broken video: every form is rewritten to https://media.mtgtribe.com/jetup/media/x.mp4,
keeping its ?v=. A link with a download attribute gets the saving copy at download/<path>. The JetUP and MoveMint builders call
this at the end of every build (`rewrite.main()`), so a rebuilt page keeps the new addresses."""
import os, posixpath, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2media import BASE, DOWNLOADS, FOLDERS, TYPES

TEXT = ('.html', '.xml', '.txt', '.json', '.js', '.webmanifest')
SKIP_DIRS = {'tools', '.git', '.github', '.claude', 'node_modules'}
URL = re.compile(r'(?P<u>(?:https?://(?:www\.)?mtgtribe\.com)?(?:/|\.\./|\./)?[A-Za-z0-9_./-]*?(?:' + '|'.join(re.escape(f) for f in FOLDERS)
                 + r'|media)/[A-Za-z0-9_.-]+\.(?:mp4|webm|mp3|m4a))(?P<q>\?[A-Za-z0-9=&._-]*)?')


def moved():
    out = set()
    for d in FOLDERS:
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            out |= {f'{d}/{n}' for n in os.listdir(p) if os.path.splitext(n)[1].lower() in TYPES}
    return out


def pages():
    for dp, dns, fns in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT)
        # only the private tools/ at the root is skipped: the guides have public /tools/ pages too (calculators, missed until 1 Jan 2027)
        dns[:] = [d for d in dns if not (d in SKIP_DIRS and (rel == '.' or d != 'tools')) and not d.startswith(('_', '.'))]
        if rel != '.' and (rel.split(os.sep)[0] in SKIP_DIRS): continue
        for fn in fns:
            if fn.endswith(TEXT) and not fn.startswith(('_', '.')): yield os.path.join(dp, fn)


def in_download_link(text, i):
    a = text.rfind('<', 0, i); b = text.find('>', i)
    tag = text[a:b + 1] if a >= 0 and b >= 0 else ''
    return tag.startswith('<a') and re.search(r'\sdownload(\s|=|>)', tag) is not None


def fix(path, text, have):
    page_dir = '/' + os.path.relpath(os.path.dirname(path), ROOT).replace(os.sep, '/').strip('.') + '/'
    page_dir = page_dir.replace('//', '/')
    out, last, n = [], 0, 0
    for m in URL.finditer(text):
        u = m.group('u')
        if u.startswith(BASE.rstrip('/')) or text[max(0, m.start() - len('media.mtgtribe.com/')):m.start()].endswith('media.mtgtribe.com/'):
            continue
        p = re.sub(r'^https?://(?:www\.)?mtgtribe\.com', '', u)
        p = posixpath.normpath(p if p.startswith('/') else posixpath.join(page_dir, p)).lstrip('/')
        if p not in have: continue
        dl = 'download/' if (p in DOWNLOADS and in_download_link(text, m.start())) else ''
        out.append(text[last:m.start()]); out.append(BASE + dl + p + (m.group('q') or '')); last = m.end(); n += 1
    out.append(text[last:])
    return ''.join(out), n


def main(check=False):
    have = moved(); total, files = 0, []
    for path in pages():
        try: text = open(path, encoding='utf-8').read()
        except UnicodeDecodeError: continue
        new, n = fix(path, text, have)
        if n:
            total += n; files.append(os.path.relpath(path, ROOT))
            if not check: open(path, 'w', encoding='utf-8').write(new)
    verb = 'would change' if check else 'changed'
    print(f'media rewrite: {verb} {total} video address(es) in {len(files)} file(s)' + (f': {", ".join(files[:8])}{" ..." if len(files) > 8 else ""}' if files else ''))
    return total


if __name__ == '__main__':
    c = '--check' in sys.argv
    sys.exit(1 if (main(check=c) and c) else 0)
