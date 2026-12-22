# Build every page of the JetUP and TAG Markets guide (Python 3.12 or newer).
#   python3 jetup/_build/build.py
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pages_home import build_home
from pages_start import build_start
from pages_learn import build_checks, build_how, build_plan, build_promo, build_bix
from pages_tools import build_exposure, build_split, build_videos, build_downloads, build_faq, build_disclaimer, build_glossary
from layout import ORDER, ROOT
from extras import build_index
from pages_live import build_live   # JetUP live on Zoom, /jetup/zoom/ (MTG, 16 Nov 2026)

if __name__ == '__main__':
    for fn in (build_home, build_start, build_checks, build_how, build_plan, build_promo, build_bix,
               build_exposure, build_split, build_live, build_videos, build_downloads, build_faq, build_glossary, build_disclaimer):
        out = fn()
        print('wrote', os.path.relpath(out, os.path.join(os.path.dirname(__file__), '..', '..')), os.path.getsize(out), 'bytes')
    out, n, size = build_index(ROOT, ORDER)   # search the guide (MTG, 7 Nov 2026)
    print('wrote', os.path.relpath(out, ROOT), n, 'entries,', size, 'bytes')
    sys.path.insert(0, os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'), 'tools', 'media')); import rewrite; rewrite.main()   # the videos play from media.mtgtribe.com (4 Dec 2026)
