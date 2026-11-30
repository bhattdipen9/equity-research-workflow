"""Trailing-4Q GAAP diluted EPS from SEC companyfacts (Q4 = FY - Q1..Q3) and monthly
price -> trailing P/E history. PROXY for valuation history (no free NTM-consensus series)."""
import json, sys, requests, pandas as pd, yfinance as yf, os
sys.path.insert(0, 'tools'); import sec_edgar as S
cik = S.cik_for('STRL')
j = S.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json").json()
f = j['facts']['us-gaap']['EarningsPerShareDiluted']['units']['USD/shares']
from datetime import date
q, a = {}, {}
for x in f:
    if x.get('form') not in ('10-K', '10-Q', '10-K/A', '10-Q/A') or not x.get('start'): continue
    d = (date.fromisoformat(x['end']) - date.fromisoformat(x['start'])).days
    tgt = q if 80 <= d <= 100 else a if 350 <= d <= 380 else None
    if tgt is None: continue
    if x['end'] not in tgt or x['filed'] > tgt[x['end']][1]: tgt[x['end']] = (x['val'], x['filed'])
# derive Q4
for fy_end, (v, _) in a.items():
    e = date.fromisoformat(fy_end)
    qs = sorted(k for k in q if 0 < (e - date.fromisoformat(k)).days < 300)
    if len(qs) == 3 and fy_end not in q:
        q[fy_end] = (round(v - sum(q[k][0] for k in qs), 4), 'derived')
s = pd.Series({pd.Timestamp(k): v[0] for k, v in q.items()}).sort_index()
ttm = s.rolling(4).sum().dropna()
px = yf.download('STRL', start='2017-01-01', interval='1mo', auto_adjust=False, progress=False)['Close'].squeeze()
pe = []
for d, p in px.items():
    e = ttm[ttm.index <= d - pd.Timedelta(days=45)]   # only EPS reported by then (~45d lag)
    if len(e) and e.iloc[-1] > 0: pe.append((d.date().isoformat(), float(p), float(e.iloc[-1]), float(p) / float(e.iloc[-1])))
df = pd.DataFrame(pe, columns=['month', 'price', 'ttm_eps', 'ttm_pe'])
df.to_csv('research/STRL/2026-11-27/01_data/ttm_pe_history.csv', index=False)
z = df[df.month >= '2019-01-01']
print(df.tail(14).to_string(index=False))
print('since 2019: mean %.1f median %.1f min %.1f max %.1f n %d' % (z.ttm_pe.mean(), z.ttm_pe.median(), z.ttm_pe.min(), z.ttm_pe.max(), len(z)))
for y in range(2019, 2027):
    w = z[z.month.str.startswith(str(y))]
    print(y, 'mean ttm P/E %.1f range %.1f-%.1f' % (w.ttm_pe.mean(), w.ttm_pe.min(), w.ttm_pe.max()))
print('quarterly EPS series tail:', s.tail(10).to_dict())
# summary statistics (percentile of the latest month vs history) -> calc/pe_history_stats.json
st = {"source": "01_data/ttm_pe_history.csv (trailing GAAP P/E proxy; SEC EPS, Yahoo monthly closes)", "latest_month": df['month'].iloc[-1],
      "latest_pe": float(df['ttm_pe'].iloc[-1]),
      "by_window": {}}
for lab, a, b in [("2019-2023", "2019-01-01", "2023-12-31"), ("2024-2026", "2024-01-01", "2026-12-31"), ("all", "2017-01-01", "2026-12-31")]:
    x = df[(df['month'] >= a) & (df['month'] <= b)]['ttm_pe']
    st["by_window"][lab] = {"n": int(len(x)), "mean": float(x.mean()), "median": float(x.median()), "min": float(x.min()), "max": float(x.max()),
                            "latest_percentile": float((x < st["latest_pe"]).mean())}
json.dump(st, open('research/STRL/2026-11-27/calc/pe_history_stats.json', 'w'), indent=1); print(json.dumps(st, indent=1))
