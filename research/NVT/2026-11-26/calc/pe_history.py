"""Trailing-4Q GAAP diluted EPS from CONTINUING operations (SEC companyfacts; Q4 = FY - Q1..Q3) and monthly
close -> trailing P/E history. PROXY for valuation history (no free NTM-consensus series).
Basis: EarningsPerShareDiluted (as reported, incl. Thermal) through 2023; continuing-ops diluted EPS from 2024."""
import json, sys, pandas as pd, yfinance as yf
from datetime import date
sys.path.insert(0, 'tools'); import sec_edgar as S
R = 'research/NVT/2026-11-26'
cik = S.cik_for('NVT')
j = S.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json").json()['facts']['us-gaap']
def series(tag):
    q, a = {}, {}
    if tag not in j: return q, a
    for x in j[tag]['units']['USD/shares']:
        if x.get('form') not in ('10-K', '10-Q', '10-K/A', '10-Q/A') or not x.get('start'): continue
        d = (date.fromisoformat(x['end']) - date.fromisoformat(x['start'])).days
        tgt = q if 80 <= d <= 100 else a if 350 <= d <= 380 else None
        if tgt is None: continue
        if x['end'] not in tgt or x['filed'] > tgt[x['end']][1]: tgt[x['end']] = (x['val'], x['filed'])
    for fy_end, (v, _) in a.items():
        e = date.fromisoformat(fy_end)
        qs = sorted(k for k in q if 0 < (e - date.fromisoformat(k)).days < 300)
        if len(qs) == 3 and fy_end not in q:
            q[fy_end] = (round(v - sum(q[k][0] for k in qs), 4), 'derived')
    return q, a
qc, _ = series('IncomeLossFromContinuingOperationsPerDilutedShare')
qt, _ = series('EarningsPerShareDiluted')
# As-reported basis per period: total diluted EPS for quarters ending <= 2023-12-31 (the company then
# included Thermal Management); continuing-ops diluted EPS from 2024 (Thermal restated to discontinued).
merged = {k: (v[0], 'total') for k, v in qt.items() if k <= '2023-12-31'}
merged.update({k: (v[0], 'continuing') for k, v in qc.items() if k >= '2024-01-01'})
s = pd.Series({pd.Timestamp(k): v[0] for k, v in merged.items()}).sort_index()
src = {k: v[1] for k, v in merged.items()}
ttm = s.rolling(4).sum().dropna()
px = yf.download('NVT', start='2018-06-01', interval='1mo', auto_adjust=False, progress=False)['Close'].squeeze()
rows = []
for d, p in px.items():
    e = ttm[ttm.index <= d - pd.Timedelta(days=45)]
    if len(e) and e.iloc[-1] > 0: rows.append((d.date().isoformat(), round(float(p), 2), round(float(e.iloc[-1]), 4), round(float(p) / float(e.iloc[-1]), 2)))
df = pd.DataFrame(rows, columns=['month', 'price', 'ttm_eps', 'ttm_pe'])
df.to_csv(f'{R}/01_data/ttm_pe_history.csv', index=False)
z = df[df.month >= '2019-01-01']
out = {'since_2019': {'mean': round(z.ttm_pe.mean(), 2), 'median': round(z.ttm_pe.median(), 2), 'min': float(z.ttm_pe.min()), 'max': float(z.ttm_pe.max()), 'n': len(z),
       'current_percentile': round(float((z.ttm_pe <= z.ttm_pe.iloc[-1]).mean()), 3), 'current': float(z.ttm_pe.iloc[-1]), 'current_month': z.month.iloc[-1]},
       'annual_means': {y: round(float(z[z.month.str.startswith(str(y))].ttm_pe.mean()), 2) for y in range(2019, 2027)},
       'annual_ranges': {y: [float(z[z.month.str.startswith(str(y))].ttm_pe.min()), float(z[z.month.str.startswith(str(y))].ttm_pe.max())] for y in range(2019, 2027)},
       'quarterly_eps_tail': {k.date().isoformat(): [v, src[k.date().isoformat()]] for k, v in s.tail(12).items()},
       'caveat': 'Trailing GAAP continuing-ops P/E; 2020 includes impairment-depressed EPS; pre-2024 periods include Thermal Management. Monthly closes from Yahoo (price-only).'}
json.dump({'calc': 'trailing P/E history (proxy)', 'result': out}, open(f'{R}/calc/pe_history.json', 'w'), indent=2)
print(df.tail(14).to_string(index=False)); print(json.dumps(out, indent=1))
