# stage.html = common.css + scenes.css + body.html + scenes.js (edit the parts, then run this)
import os
D = os.path.dirname(os.path.abspath(__file__)); r = lambda f: open(os.path.join(D, f)).read()
html = '<!doctype html>\n<html><head><meta charset="utf-8">\n<style>' + r('common.css') + '\n' + r('scenes.css') + '\n</style></head><body>\n' + r('body.html') + '<script src="timeline.js"></script>\n<script>\n' + r('scenes.js') + '</script></body></html>\n'
open(os.path.join(D, 'stage.html'), 'w').write(html)
