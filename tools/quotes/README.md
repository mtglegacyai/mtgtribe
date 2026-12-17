# quotes.mtgtribe.com: live prices for the Crypto Stocks Radar

MTG, 12 Dec 2026: "make sure that it updates in real time. It gives me the up-to-date numbers at all times."

A small Cloudflare Worker (`mtgtribe-quotes`, Mtglegacyai account) that reads Yahoo Finance and answers the dashboard at
mtgtribe.com/cryptostocks/. It caches at Cloudflare's edge, so many visitors cost one Yahoo call a minute.

- `GET /quotes?s=WYFI,BTC-USD,ZAR=X` : `{asOf, src, q:{SYM:{p, pc, ch, t}}, miss:[]}` (price, previous close, change %, time). 1 to 100 symbols, cached 60 s.
- `GET /chart?s=WYFI&r=1y` : the price history for the stock drawer (`1mo`, `6mo`, `1y`, `5y`), cached 15 minutes.
- Answers only pages on mtgtribe.com and musathegiant.com (CORS), noindex, robots Disallow.
- Coins Yahoo does not carry come from Kraken's public ticker (`KRAKEN` in worker.js): `CC-USD` is Canton Coin (for CNTN, 12 Dec 2026).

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
- `"feature": true` puts a company in the "In focus" card at the top of the Overview and first in its group (CNTN since 12 Dec 2026,
  MTG: "my number one priority"). CNTN counts 218.4m shares (81.6m common plus about 137.6m pre-funded warrants), as its own
  per-share figures do; update `mc`, `held` and `shares` after each quarterly report.
- **Links (MTG, 12 Dec 2026: "include and link the official websites ... make it easy to go to the buy page"):** each company has `web`
  (official website) and, where it has one, `ir` (investor relations); each ETF `web` (fund page); each coin `buy`, a list of
  [label, url, sponsored] (CC first to MTG's /cc guide; VALR and Binance use his invite links, so `true` adds `rel="sponsored"`).
  The drawer shows Buy, Official website and Investor relations at the top and a "Buy TICKER from South Africa" block (the platforms
  come from `plats()` in radar.js, by exchange); the Buy view has the coins (`#coins` opens it there) and a button per platform
  (`ROUTES`). The report's "Official websites, and where to buy each one" section is written from the same data by report.py.
  Every link and button is checked with a click audit: the views' subtitle attribute is `data-sub` (never `data-s`, which opens a
  company), and the page's click handler lets every real link through.
- **Shares outstanding (MTG, 17 Dec 2026: "Include shares outstanding on all the radar stocks"):** each company and ETF has `so`:
  `n` (the count), `d` (its date), `src` and `u` (the filing), and where known `p` on `pd` (about a year earlier) and `g` (the change in %).
  Class A and B are added; warrants, options and preference shares are not; `avg` marks a quarterly average; `na` explains a missing ETF count.
  The Screener has a Shares column (sort "New shares in a year, most first"), every card a Shares outstanding line (red at 20% a year or
  more, green when the count fell), the drawer the count, the change and the source, and the report a Shares section (report.py).
  After each quarterly filing, update `so` for that company. `so` does not change the market value, which still uses `mc` / `px`.
- GRAM (Toncoin) has no reliable Yahoo feed: `noLive` in data.json, TONX shows its research mNAV.

## Peaks never go stale (MTG, 12 Dec 2026)

Every "below its peak" line (the overview headline, the Bitcoin box, the CNTN card) comes from `peakOf()` and `peakTxt()` in
`cryptostocks/radar.js`. The peak is the highest of: `peak` in data.json, the highest weekly close in the last 5 years from the
Worker's `/chart?r=5y` (coins with a Yahoo chart, so Bitcoin), and the live price. Above the peak the page says "at a new high";
within 1% it says "within 1% of". Canton Coin has no Yahoo history (its price is from Kraken): after a new CC high, set its
`peak` and `peakDate` in data.json by hand.

## Tokenized stocks (MTG, 16 Dec 2026: "Add QNTB to the Crypto Stocks Radar")

Group `tokenized` in data.json, its own view (#tokenized). A stock with a `tok` object ({t, y, n, on, since, trade, join, issuer})
shows the real share and the token side by side, live (the token's Yahoo symbol goes into the 60 second refresh), and
#s-QNTB opens Quantinuum. Tokenized stocks are not crypto companies: `core()` leaves them out of the "small crypto stocks"
counts. The Binance account button uses MTG's invite link (sponsored). To add another bStock, add a stock with `g: "tokenized"`
and a `tok` object.
