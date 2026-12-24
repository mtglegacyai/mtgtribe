"""words.py FILM [site|mtg]: the narration with the second of every word, to time the pictures on."""
import json,sys,os
v=json.loads(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',sys.argv[1],'words.js')).read().split('=',1)[1].rstrip().rstrip(';'))[sys.argv[2] if len(sys.argv)>2 else 'site']
l=''
for a,b,c in v['words']:
    l+=f'{a}@{b:.1f} '
    if a[-1] in '.?!': print(l); l=''
print('end',v['end'])
