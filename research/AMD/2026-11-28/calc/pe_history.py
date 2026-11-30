"""AMD trailing-12-month non-GAAP P/E at each earnings release (Q2-22..Q3-26): price = close on the release date (Yahoo, adjusted),
TTM EPS = sum of the last four quarterly non-GAAP diluted EPS figures as printed in each 8-K EX-99.1 (01_data/8k_earnings/)."""
import re, glob, json, csv, os, statistics
import yfinance as yf
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(RUN, "01_data/8k_earnings/*EX-99.1.txt"))) + [os.path.join(RUN, "01_data/AMD_8-K_EX99.1_2026-11-03.txt")]
q = {}
for f in files:
    d = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f)).group(1)
    m = re.search(r"Non-GAAP net income / (?:diluted )?earnings per share([^\n]*)", open(f, errors="ignore").read())
    if m: q[d] = float(re.findall(r"([0-9][0-9,]*\.[0-9]{2})(?!\d)", m.group(1))[0])
dates = sorted(q)
px = yf.download("AMD", start="2022-04-01", end="2026-11-28", progress=False, auto_adjust=True)["Close"]
if hasattr(px, "columns"): px = px.iloc[:, 0]
rows = []
for i in range(3, len(dates)):
    ttm = sum(q[d] for d in dates[i-3:i+1]); d = dates[i]
    p = float(px[px.index >= d].iloc[0])
    rows.append(dict(date=d, pe=round(p / ttm, 2), basis="Trailing non-GAAP P/E", ttm_eps=round(ttm, 2), price=round(p, 2)))
ttm_now = sum(q[d] for d in dates[-4:])
rows.append(dict(date="2026-11-27", pe=round(424.54 / ttm_now, 2), basis=rows[-1]["basis"], ttm_eps=round(ttm_now, 2), price=424.54))
with open(os.path.join(RUN, "01_data/pe_history.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["date", "pe", "basis", "ttm_eps", "price"]); w.writeheader(); w.writerows(rows)
pes = [r["pe"] for r in rows]
cur = pes[-1]
stats = dict(n=len(pes), mean=round(statistics.mean(pes), 2), median=round(statistics.median(pes), 2), min=min(pes), max=max(pes),
             current=cur, pctile=round(sum(1 for x in pes if x <= cur) / len(pes), 3),
             z=round((cur - statistics.mean(pes)) / statistics.pstdev(pes), 2), quarterly_eps=q)
json.dump(stats, open(os.path.join(RUN, "calc/pe_history_stats.json"), "w"), indent=1); print(json.dumps({k: v for k, v in stats.items() if k != "quarterly_eps"})); print(rows[-6:])
