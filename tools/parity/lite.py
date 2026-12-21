"""The light cut of every Parity video, for slow connections (MTG, 21 Dec 2026: "everything is going to load, it loads faster across all
internet connections ... all the videos").

python3 tools/parity/lite.py            makes parity/media/<name>-lite.mp4 for every video on the page (build.VIDEOS) and every copy cut (build.COPY)
                                        that has none yet, or whose 720p file is newer than its light cut
python3 tools/parity/lite.py --all      makes them all again

A light cut is 480 pixels on its short side, about 300 kbps in all (picture capped at 320 kbps, sound 48 kbps in mono), the picture taken from the
1080p file, ready to start at once (faststart). The page plays it only where the browser itself reports a slow connection or Save-Data (parity.js
and the video pages' script: Chrome on Android tells; iPhones do not, so they keep the 720p file). Its name is always the 720p name with -lite, which
is how build.py, the video pages and the copies find it: a copy cut gets its own light cut, never MTG's.
Then: python3 tools/media/r2media.py sync, and build the page. No em or en dashes."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
MEDIA = os.path.join(REPO, 'parity', 'media')
sys.path.insert(0, os.path.join(REPO, 'parity', '_build'))


def lite_name(f): return f[:-4] + '-lite.mp4'


def make(f, hd):
    src = os.path.join(MEDIA, hd if hd and os.path.isfile(os.path.join(MEDIA, hd)) else f)
    out = os.path.join(MEDIA, lite_name(f))
    vf = "scale='if(gt(iw,ih),-2,480)':'if(gt(iw,ih),480,-2)':flags=lanczos,fps=30"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', vf, '-c:v', 'libx264', '-preset', 'slow', '-crf', '28', '-maxrate', '320k',
                    '-bufsize', '960k', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-c:a', 'aac', '-b:a', '48k', '-ac', '1',
                    '-movflags', '+faststart', out], check=True)
    return out


if __name__ == '__main__':
    os.environ.setdefault('PARITY_COPIES', '0')
    import build as B
    every = '--all' in sys.argv
    todo = []
    for v in list(B.VIDEOS.values()) + list(B.COPY.values()):
        if (v['file'], v.get('hd')) not in todo: todo.append((v['file'], v.get('hd')))
    for f, hd in todo:
        src, out = os.path.join(MEDIA, f), os.path.join(MEDIA, lite_name(f))
        if not os.path.isfile(src): sys.exit('missing parity/media/' + f)
        if not every and os.path.isfile(out) and os.path.getmtime(out) >= os.path.getmtime(src):
            print('kept ', lite_name(f)); continue
        make(f, hd)
        print(f'made  {lite_name(f)}  {os.path.getsize(out) / 1e6:.1f} MB  (720p: {os.path.getsize(src) / 1e6:.1f} MB)', flush=True)
