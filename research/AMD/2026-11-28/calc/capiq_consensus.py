"""Reads S&P Capital IQ consensus means (01_data/capiq/estimates_report.xls, sheet Consensus) into calc/capiq_consensus.json
and fills the estimates-table consensus gaps (EBITDA FY2026-FY2028; FY2028 revenue and EPS) in calc/estimates_input.json."""
import json, os, xlrd
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sh = xlrd.open_workbook(os.path.join(RUN, "01_data/capiq/estimates_report.xls"), logfile=open(os.devnull, "w")).sheet_by_name("Consensus")
hdr = [str(sh.cell_value(33, c)) for c in range(sh.ncols)]
def row(label, start=33, stop=279):
    r = next(r for r in range(start, stop) if str(sh.cell_value(r, 0)).strip() == label)
    n = [str(sh.cell_value(r + k, 0)).strip() for k in range(8)].index("No. of Estimates")
    out = {}
    for y in range(2025, 2031):
        c = hdr.index(f"{y}.0"); v = sh.cell_value(r, c)
        out[str(y)] = {"mean": float(v) if isinstance(v, float) or str(v).replace('.', '', 1).replace('-', '', 1).isdigit() else None,
                       "n": str(sh.cell_value(r + n, c))}
    return out
res = {k: row(k) for k in ("EPS Normalized", "EPS (GAAP)", "Revenue", "EBITDA", "EBIT", "Free Cash Flow", "Gross Margin %")}
res["source"] = "S&P Capital IQ Estimates Report, Consensus sheet (exported by the user 2026-11-29); FY2025 column = actuals"
json.dump({"calc": "Capital IQ consensus", "result": res}, open(os.path.join(RUN, "calc/capiq_consensus.json"), "w"), indent=1)
ei = json.load(open(os.path.join(RUN, "calc/estimates_input.json")))
for y in ei["years"]:
    yr = y["label"][2:6]
    c = y["consensus"]
    c["ebitda"] = c["ebitda"] if c.get("ebitda") is not None else res["EBITDA"][yr]["mean"]
    if c.get("revenue") is None: c["revenue"] = res["Revenue"][yr]["mean"]
    if c.get("eps") is None: c["eps"] = res["EPS Normalized"][yr]["mean"]
ei["note"] = ("ours = model of record (calc/model_export.json); consensus FY2026-FY2027 revenue and EPS from the Yahoo snapshot "
              "(identical to Capital IQ means); EBITDA FY2026-FY2028 and FY2028 revenue and EPS from S&P Capital IQ (calc/capiq_consensus.json)")
json.dump(ei, open(os.path.join(RUN, "calc/estimates_input.json"), "w"), indent=2)
print({k: {y: v[y]["mean"] for y in ("2026", "2027", "2028")} for k, v in res.items() if k != "source"})
