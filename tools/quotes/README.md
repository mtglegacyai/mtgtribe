# quotes.mtgtribe.com: live prices for the Crypto Stocks Radar

MTG, 12 Dec 2026: "make sure that it updates in real time. It gives me the up-to-date numbers at all times."

A small Cloudflare Worker (`mtgtribe-quotes`, Mtglegacyai account) that reads Yahoo Finance and answers the dashboard at
mtgtribe.com/cryptostocks/. It caches at Cloudflare's edge, so many visitors cost one Yahoo call a minute.

- `GET /quotes?s=WYFI,BTC-USD,ZAR=X` : `{asOf, src, q:{SYM:{p, pc, ch, t}}, miss:[]}` (price, previous close, change %, time). 1 to 100 symbols, cached 60 s.
- `GET /chart?s=WYFI&r=1y` : the price history for the stock drawer (`1mo`, `6mo`, `1y`, `5y`), cached 15 minutes.
- Answers only pages on mtgtribe.com and musathegiant.com (CORS), noindex, robots Disallow.

Deploy (the session's Cloudflare connection; no keys in files):

```bash
python3 tools/quotes/deploy.py worker
```

```bash
python3 tools/quotes/deploy.py domain
```

```bash
python3 tools/quotes/deploy.py test
```

`domain` is needed only once (an originless proxied AAAA 100:: record and the route quotes.mtgtribe.com/*, like preview.mtgtribe.com).

## The dashboard

- `cryptostocks/index.html`, `radar.css`, `radar.js`: the page (9 views, the stock drawer, the cost calculator).
- `cryptostocks/data.json`: every company (research facts of 11 Dec 2026, Yahoo symbol `y`, currency, share price unit). Edit it to add,
  remove or correct a company; the page reads it on every visit. Live market value = live price x the share count implied on 11 Dec
  (`mc` / `px`), so after a big share issue or split, update `px` and `mc` together.
- `cryptostocks/_build/report.py` builds `/cryptostocks/report/` from `_build/report.md` (`pip install markdown`).
- Social previews: `crypto-stocks-radar` and `crypto-stocks-report` in `tools/og/make_og.py`.
- GRAM (Toncoin) has no reliable Yahoo feed: `noLive` in data.json, TONX shows its research mNAV.
