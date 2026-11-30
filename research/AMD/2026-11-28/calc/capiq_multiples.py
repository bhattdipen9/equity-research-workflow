"""Parses the Capital IQ monthly multiples export (01_data/capiq/multiples_history.xls) into
01_data/capiq/ntm_multiples_monthly.csv and writes calc/ntm_pe_history.json (calc "NTM multiple history")."""
import csv, json, os, statistics, warnings, xlrd
run = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(run, "01_data/capiq/multiples_history.xls")
wb = xlrd.open_workbook(src, logfile=open(os.devnull, "w"))
sh = wb.sheet_by_name("Multiples")
hdr = next(r for r in range(sh.nrows) if "Month Ending" in str(sh.cell_value(r, 0)))
cols = [c for c in range(2, sh.ncols) if isinstance(sh.cell_value(hdr, c), float)]
dates = [xlrd.xldate_as_datetime(sh.cell_value(hdr, c), 0).date().isoformat() for c in cols]
def block(name):
    r0 = next(r for r in range(hdr, sh.nrows) if str(sh.cell_value(r, 0)).strip() == name)
    out = {}
    for r in range(r0, r0 + 4):
        kind = str(sh.cell_value(r, 1)).strip()
        out[kind] = [sh.cell_value(r, c) if isinstance(sh.cell_value(r, c), float) else None for c in cols]
    return out
pe, ev = block("P/NTM EPS"), block("TEV/NTM EBITDA")
rows = list(zip(dates, pe["Close"], pe["Average"], ev["Close"]))
with open(os.path.join(run, "01_data/capiq/ntm_multiples_monthly.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["month_end", "pe_ntm_close", "pe_ntm_avg", "ev_ebitda_ntm_close"]); w.writerows(rows)
def stats(series, label):
    v = [x for x in series if x is not None and x > 0]
    cur = series[-1]
    s = sorted(v)
    pct = sum(1 for x in s if x <= cur) / len(s)
    since = lambda yr: [x for d, x in zip(dates, series) if x and d >= f"{yr}-01-01"]
    return {"label": label, "current": cur, "current_month": dates[-1], "n_months": len(v),
            "median": statistics.median(v), "mean": statistics.mean(v), "min": min(v), "max": max(v),
            "percentile_now": pct, "median_since_2022": statistics.median(since(2022)),
            "median_2016_2021": statistics.median([x for d, x in zip(dates, series) if x and d < "2022-01-01"])}
res = {"source": "S&P Capital IQ, Financials > Multiples (monthly close), exported by the user", "range": [dates[0], dates[-1]],
       "pe_ntm": stats(pe["Close"], "P/NTM EPS"), "ev_ebitda_ntm": stats(ev["Close"], "TEV/NTM EBITDA")}
json.dump({"calc": "NTM multiple history", "result": res}, open(os.path.join(run, "calc/ntm_pe_history.json"), "w"), indent=2)
print(json.dumps(res, indent=1))
