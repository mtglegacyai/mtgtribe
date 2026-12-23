"""Buy buttons for the REAL share of every Radar stock (MTG, 20 Dec 2026: "include the buy button or buttons for where real stocks can
be purchased, besides on Binance, because I think some people would prefer to buy the actual stock, not the tokenized version of the
stock ... if they are available on 2 or up to 3 platforms ... just do that and publish").

python3 cryptostocks/_build/platforms.py      (no packages needed)

platforms.json is the evidence, checked 20 Dec 2026: for each ticker, the platforms whose OWN public page shows that exact company
(eToro and XTB pages per share; EasyEquities has no public page per share, so only where its own posts name the share, plus every
JSE share). This script copies it into data.json as "real": [[platform, url, optional label], ...] in the page order EasyEquities, eToro, XTB (at
most 3), and "realChecked". radar.js draws the buttons (RP, realBtns); report.py writes the report's table from the same field.
Never add a platform for a stock without checking the platform's own page for that company. Plain links, no referral codes.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data.json")
P = json.load(open(os.path.join(HERE, "platforms.json"), encoding="utf-8"))
D = json.load(open(DATA, encoding="utf-8"))
ORDER = ["ee", "etoro", "xtb"]
for s in D["stocks"]:
    e = P.get(s["t"], {})
    s["real"] = [[k, e[k]["u"]] + ([e[k]["label"]] if e[k].get("label") else []) for k in ORDER if k in e][:3]   # label: a note on the button, like an OTC line
    if e.get("_checked"): s["realChecked"] = e["_checked"]   # added after the main check: its own date
    else: s.pop("realChecked", None)
D["realChecked"] = P["_checked"]

def dump(d):
    # the layout data.json already uses (same as rank.py): one top-level key a line, one stock field a line
    j = lambda v: json.dumps(v, ensure_ascii=False)
    out = []
    for k, v in d.items():
        if k == "stocks":
            out.append(f'{j(k)}: [\n' + ",\n".join("{" + ",\n ".join(f"{j(a)}: {j(b)}" for a, b in x.items()) + "}" for x in v) + "\n]")
        elif isinstance(v, list):
            out.append(f'{j(k)}: [\n' + ",\n".join("  " + j(x) for x in v) + "\n]")
        elif isinstance(v, dict) and v and all(isinstance(x, dict) for x in v.values()):
            out.append(f'{j(k)}: {{\n' + ",\n".join(f"  {j(a)}: {j(b)}" for a, b in v.items()) + "\n}")
        else:
            out.append(f"{j(k)}: {j(v)}")
    return "{\n" + ",\n".join(out) + "\n}\n"
open(DATA, "w", encoding="utf-8").write(dump(D))
n = [len(s["real"]) for s in D["stocks"]]
print(f"{len(n)} stocks: {sum(1 for x in n if x >= 2)} with 2 or 3 platforms, {n.count(1)} with 1, {n.count(0)} with none")
