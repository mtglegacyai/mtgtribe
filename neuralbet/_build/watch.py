#!/usr/bin/env python3
"""Turns a recording of live prices (one JSON line per reading: the best price to buy YES and NO on each exchange, both order books read within
the same half second) into watch.json, the measured gaps on "How Does Neural Bet Work?". Use: watch.py recording.jsonl
Fees: Kalshi 0.07, Polymarket 0.05 (15 minute Bitcoin), times price x (1 - price), as on the fees page."""
import json, os, sys, datetime as D
f = lambda r, p: r * p * (1 - p)
rows, skip = [], 0
for l in open(sys.argv[1]):
    r = json.loads(l)
    if r.get('err') or not all(r.get(k) for k in ('k_yes', 'k_no', 'p_yes', 'p_no')) or r['spread_s'] > 1.5: skip += 1; continue
    ky, kn, py, pn = (r[k][0] for k in ('k_yes', 'k_no', 'p_yes', 'p_no'))
    ways = [(ky + pn, f(.07, ky) + f(.05, pn), min(r['k_yes'][1], r['p_no'][1])), (py + kn, f(.05, py) + f(.07, kn), min(r['p_yes'][1], r['k_no'][1]))]
    cost = min(w[0] for w in ways); left, sz = max((1 - w[0] - w[1], w[2]) for w in ways)
    rows.append(dict(t=r['t'], cost=cost, left=left, sz=sz, one=py + pn, py=py, pn=pn, s=r['s']))
n = len(rows); under = sum(x['cost'] < .99999 for x in rows); after = sum(x['left'] > .00001 for x in rows); best = max(rows, key=lambda x: x['left'])
hrs = (rows[-1]['t'] - rows[0]['t']) / 3600; avg = sum(x['cost'] for x in rows) / n
assert min(x['one'] for x in rows) > .9999, 'one exchange sold the pair under $1.00: change the words on the "How Do You Read A Price?" page'
m = min(rows, key=lambda x: abs(x['py'] - .45) + (0 if .30 < x['py'] < .7 else 9)); c = lambda v: f'{v*100:.1f}'.replace('.0', ''); sa = D.timezone(D.timedelta(hours=2)); hm = lambda s: D.datetime.fromtimestamp(s, sa).strftime('%H:%M')
span = 'two hours' if 1.9 < hrs < 2.2 else f'{round(hrs*60/5)*5} minutes'
line = (f'On average the pair cost {avg*100:.1f}\u00a2. ' + (f'The best single moment left {best["left"]*100:.2f}\u00a2 a pair, and {best["sz"]:,.0f} pairs were on offer at that price.' if after else 'In no reading was anything left.'))
by = {}
for x in rows: by.setdefault(int(x['t'] // 60), []).append(x['left'] * 100)
mins = [[hm(k * 60), round(max(v), 3)] for k, v in sorted(by.items())]
out = dict(mins=mins, n=n, skipped=skip, under=under, after=after, best_left=best['left'], best_size=best['sz'], avg=avg, span=span, line=line, first=rows[0]['t'], last=rows[-1]['t'],
           live=dict(q=f'Will Bitcoin be higher at {hm(m["s"]+900)} than it was at {hm(m["s"])}?', y=c(m['py']), n=c(m['pn']), s=c(m['one'])))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'watch.json'), 'w'), indent=1, ensure_ascii=False); print({k: v for k, v in out.items() if k != 'mins'}, len(mins), 'minutes')
