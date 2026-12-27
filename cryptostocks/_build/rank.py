"""Adds ATH, ATL, key facts and the Radar score to every stock in cryptostocks/data.json (MTG, 20 Dec 2026: "I want to clearly
and easily see all stocks ALL TIME HIGHS and ALL TIME LOWS prices, just like how we did the tokens and coins ... add any other relevant
and important information ... sort all the stocks in descending order from the best stocks/companies with great potential ... to the
most risky ones at the bottom").

python3 cryptostocks/_build/rank.py      (no packages needed; then rebuild the report with report.py)

facts.json holds the research of 18 to 20 Dec 2026, one entry per ticker:
  ath, atl     {p: price in the share's own units (like px), d: date (YYYY-MM-DD, or YYYY-MM when only the month is known),
                b: c close, i intraday, m monthly close, x derived; src, u}. Prices are adjusted for splits.
  era          {d, w}: the company changed business (crypto pivot, reverse merger, rename). ath and atl then count from that date,
                and all: {ath, atl, w} keeps the older record of the same listing, which came from the earlier business.
  athNote, atlNote, spl [[date, what]], rs {d, r}: a reverse split still to come (prices get multiplied by r from that day).
  fin          {q quarter end, cash (without crypto), debt (loans and convertible notes), rev (revenue, last 12 months), revG (% a year),
                ni (profit or loss, last 12 months), src, u, gross: revenue counts the full value of crypto sold}. US dollars.
  fin.debtNc true: debt could not be confirmed, so the money part scores 8, never "No real debt".
  gc true      the latest filing warns it may not keep going without new money. nx {d, w}: the next dated event.

The score (0 to 100) is plain arithmetic on the research figures, so anyone can check it. Five parts of up to 20 points each,
minus warning points. It is research, not advice, and it is worked out again every time this script runs.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data.json")
FACTS = os.path.join(HERE, "facts.json")
FXR = {"USD": 1, "HKD": 7.83, "JPY": 161.4, "CAD": 1.44, "ZAR": 17.63, "GBP": 1 / 1.29}   # research-day rates, like radar.js

D = json.load(open(DATA, encoding="utf-8"))
F = json.load(open(FACTS, encoding="utf-8"))
coin = {c["k"]: c.get("px") for c in D["coins"]}

def usd_px(s):
    return s["px"] / (s.get("unit") or 1) / FXR[s["cur"]]

def mc_usd(s):
    return s["mc"] / FXR[s["cur"]] if s["cur"] != "GBP" else s["mc"] * 1.29

def coins_usd(s):
    if s.get("coin") and s.get("held") and coin.get(s["coin"]):
        return s["held"] * coin[s["coin"]]
    return 0

def score(s, f):
    fin = f.get("fin") or {}
    mc = mc_usd(s)
    cash = fin.get("cash")
    if cash is None and s.get("cashUsd"): cash = s["cashUsd"]
    debt = fin.get("debt")
    if debt is None and s.get("debtUsd") is not None: debt = s["debtUsd"]
    if debt is None and "nodebt" in s["flags"]: debt = 0
    liquid = (cash or 0) + coins_usd(s)
    parts, why = {}, {}

    # 1. Money and debt: what it owns in cash (and coins, for treasury companies) against what it owes
    if debt is None and cash is None:
        b, w = 8, "Cash and debt not confirmed"
    elif debt is None and fin.get("debtNc"):
        b, w = 8, "Debt not confirmed"
    elif not debt or debt <= 0.02 * mc:
        b, w = 20, "No real debt"
    else:
        cov = liquid / debt
        b = 16 if cov >= 2 else 12 if cov >= 1 else 8 if cov >= 0.5 else 4 if cov >= 0.25 else 0
        w = f"Cash{' and coins' if coins_usd(s) else ''} cover {cov:.1f}x its debt"
    parts["b"], why["b"] = b, w

    # 2. Business results: profit, and revenue growth over a year
    ni, rev, g = fin.get("ni"), fin.get("rev"), fin.get("revG")
    if ni is None: r1, w1 = 3, "profit not confirmed"
    elif ni > 0: r1, w1 = 10, "profitable over 12 months"
    elif rev and abs(ni) < 0.25 * rev: r1, w1 = 5, "small loss"
    else: r1, w1 = 0, "loss-making"
    if g is None: r2, w2 = 3, "growth not confirmed"
    elif g > 300 and (rev or 0) < 1e8: r2, w2 = 4, f"revenue +{g:.0f}% a year, from a small start"
    elif g >= 50: r2, w2 = 10, f"revenue +{g:.0f}% a year"
    elif g >= 20: r2, w2 = 7, f"revenue +{g:.0f}% a year"
    elif g >= 0: r2, w2 = 4, f"revenue +{g:.0f}% a year"
    else: r2, w2 = 0, f"revenue {g:.0f}% a year"
    parts["r"], why["r"] = r1 + r2, (w1 + ", " + w2)[:1].upper() + (w1 + ", " + w2)[1:]

    # 3. Size: big companies survive bad years more easily
    z = 20 if mc >= 50e9 else 17 if mc >= 10e9 else 14 if mc >= 2e9 else 11 if mc >= 500e6 else 8 if mc >= 100e6 else 5 if mc >= 25e6 else 2
    parts["z"], why["z"] = z, "Market value " + (f"${mc/1e9:.1f}bn" if mc >= 1e9 else f"${mc/1e6:.0f}m")

    # 4. Share count: new shares shrink every holder's slice
    gr = (s.get("so") or {}).get("g")
    if gr is None: d, w = 10, "Share count change not confirmed"
    else:
        d = 20 if gr <= 0 else 17 if gr <= 5 else 14 if gr <= 15 else 10 if gr <= 30 else 6 if gr <= 100 else 2
        w = f"Shares {'+' if gr > 0 else ''}{gr:.0f}% in about a year"
    parts["d"], why["d"] = d, w

    # 5. Catalysts: what could lift it
    c, cw = 0, []
    if "contracts" in s["flags"] or s.get("contract"):
        c += 8; cw.append("signed AI contracts")
        if s.get("contract") and s["contract"] >= mc: c += 4; cw.append("worth more than the company")
    if g is not None and g >= 30 and (g <= 300 or (rev or 0) >= 1e8): c += 4; cw.append("fast growth")
    if ni is not None and ni > 0: c += 2; cw.append("profits")
    if cash and cash >= 0.5 * mc: c += 3; cw.append("cash is half its value or more")
    cv = coins_usd(s)
    if cv and mc < cv and (debt or 0) < 0.25 * cv: c += 3; cw.append("shares cost less than its coins")
    parts["c"], why["c"] = min(20, c), ("; ".join(cw) or "No clear catalyst in the research")[:1].upper() + ("; ".join(cw) or "No clear catalyst in the research")[1:]

    # warning points
    pen = []
    if f.get("gc"): pen.append(["Going concern warning", 15])
    if usd_px(s) < 1: pen.append(["Share under $1", 6])
    spl = [x for x in f.get("spl", []) if "reverse" in x[1] or "consolidation" in x[1]]
    if any(x[0] >= "2025-01" for x in spl) or f.get("rs"): pen.append(["Reverse split since 2025", 4])
    if "gov" in s["flags"]: pen.append(["Governance trouble", 8])
    if "highcost" in s["flags"]: pen.append(["Mining cost above the bitcoin price", 4])
    if "pref" in s["flags"]: pen.append(["Costly preferred dividends", 3])
    atl = f.get("atl")
    if atl and atl.get("p") and s["px"] <= atl["p"] * 1.15: pen.append(["Trading near its ATL", 3])
    total = sum(parts.values()) - sum(p for _, p in pen)
    total = max(0, min(100, total))
    return {"s": total, "p": parts, "w": why, "pen": pen}

def label(v):
    return "Strongest" if v >= 75 else "Solid" if v >= 60 else "Mixed" if v >= 45 else "Risky" if v >= 30 else "Highest risk"

for s in D["stocks"]:
    f = F[s["t"]]
    for k in ("ath", "atl", "era", "all", "athNote", "atlNote", "spl", "rs", "fin", "gc", "nx"):
        if f.get(k) is not None: s[k] = f[k]
        else: s.pop(k, None)
    s["sc"] = score(s, f)
    s["sc"]["l"] = label(s["sc"]["s"])

# rank: score first, then market value, so ties are stable; the rank number is shown on every card
order = sorted(D["stocks"], key=lambda s: (-s["sc"]["s"], -mc_usd(s)))
for i, s in enumerate(order, 1): s["sc"]["n"] = i
D["scored"] = "2026-12-20"
def dump(d):
    # the layout data.json already uses: one top-level key a line, one list item (or group) a line
    j = lambda v: json.dumps(v, ensure_ascii=False)
    out = []
    for k, v in d.items():
        if k == "stocks":   # one field a line, so a change to one fact is a one-line diff
            out.append(f'{j(k)}: [\n' + ",\n".join("{" + ",\n ".join(f"{j(a)}: {j(b)}" for a, b in x.items()) + "}" for x in v) + "\n]")
        elif isinstance(v, list):
            out.append(f'{j(k)}: [\n' + ",\n".join("  " + j(x) for x in v) + "\n]")
        elif isinstance(v, dict) and v and all(isinstance(x, dict) for x in v.values()):
            out.append(f'{j(k)}: {{\n' + ",\n".join(f"  {j(a)}: {j(b)}" for a, b in v.items()) + "\n}")
        else:
            out.append(f"{j(k)}: {j(v)}")
    return "{\n" + ",\n".join(out) + "\n}\n"
open(DATA, "w", encoding="utf-8").write(dump(D))
for s in order:
    print(f"{s['sc']['n']:>2} {s['sc']['s']:>3} {s['sc']['l']:<12} {s['t']:<5} {s['g']:<9} {s['sc']['p']} {s['sc']['pen']}")
