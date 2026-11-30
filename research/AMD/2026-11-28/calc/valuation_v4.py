"""Valuation inputs v4 (2026-11-29, after the v3 red team, 01_data/agents/red_team_v3.md):
- NTM EPS = sum of four quarters of S&P Capital IQ quarterly consensus (Q4-26..Q3-27 now; Q4-27..Q3-28 one year out), the same
  definition as Capital IQ's P/NTM history, replacing the 'Q4 + 3/4 FY27' approximation that overstated NTM EPS by ~7%.
- Our NTM EPS uses our annual EPS phased by consensus's quarterly shares (Q4-26 ours = FY2026 model less 9M actual non-GAAP EPS).
- One multiple basis for all three scenarios (Capital IQ forward P/E): Downside = AMD's lowest month-end forward P/E since 2022;
  Base = today's; Upside = AMD's median since 2022. Converted to FY2028 EPS by our NTM-Y2 / FY2028 ratio.
Writes calc/ntm_y2_basis.json, calc/scenario_inputs_note.json, calc/scenarios_input.json."""
import csv, json, os, statistics, xlrd
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda p: json.load(open(os.path.join(RUN, p)))
ex = J("calc/model_export.json")["result"]
IS = ex["statements"]["income_statement"]; aeps = IS["is_aeps"]["values"]; cs = ex["case_snapshots"]
adj28 = aeps["2028"] - cs["base"]["eps"]["2028"]
fy28 = {c: cs[c]["eps"]["2028"] + adj28 for c in ("worst", "base", "best")}
ours26, ours27, ours28 = aeps["2026"], aeps["2027"], aeps["2028"]
sh = xlrd.open_workbook(os.path.join(RUN, "01_data/capiq/estimates_report.xls"), logfile=open(os.devnull, "w")).sheet_by_name("Consensus")
h = [str(sh.cell_value(279, c)) for c in range(sh.ncols)]
q = {h[c][:8]: float(sh.cell_value(280, c)) for c in range(sh.ncols) if h[c].startswith("FQ") and any(y in h[c][:8] for y in ("2026", "2027", "2028"))}
ah = [str(sh.cell_value(33, c)) for c in range(sh.ncols)]
cons_fy = {y: float(sh.cell_value(34, ah.index(f"{y}.0"))) for y in (2027, 2028)}
nine = [1.37, 1.66, 2.09]                       # 9M-26 actual non-GAAP EPS (releases; Capital IQ quarterly actuals agree)
assert [round(q[f"FQ{i} 2026"], 2) for i in (1, 2, 3)] == nine
cy1 = q["FQ4 2026"] + q["FQ1 2027"] + q["FQ2 2027"] + q["FQ3 2027"]
cy2 = q["FQ4 2027"] + q["FQ1 2028"] + q["FQ2 2028"] + q["FQ3 2028"]
s27 = sum(q[f"FQ{i} 2027"] for i in range(1, 5)); s28 = sum(q[f"FQ{i} 2028"] for i in range(1, 5))
oq4 = ours26 - sum(nine)
oy1 = oq4 + ours27 * (q["FQ1 2027"] + q["FQ2 2027"] + q["FQ3 2027"]) / s27
oy2 = ours27 * q["FQ4 2027"] / s27 + ours28 * (q["FQ1 2028"] + q["FQ2 2028"] + q["FQ3 2028"]) / s28
price = 424.54
cur = price / cy1
rows = [r for r in csv.DictReader(open(os.path.join(RUN, "01_data/capiq/ntm_multiples_monthly.csv"))) if r["pe_ntm_close"] not in ("", "None")]
since22 = [float(r["pe_ntm_close"]) for r in rows if r["month_end"] >= "2022-01-01"]
low22, med22 = min(since22), statistics.median(since22)
low_month = next(r["month_end"] for r in rows if r["month_end"] >= "2022-01-01" and float(r["pe_ntm_close"]) == low22)
conv = oy2 / ours28
chosen = {"Downside": low22, "Base": cur, "Upside": med22}
mult28 = {k: v * conv for k, v in chosen.items()}
ntm = dict(definition="NTM = sum of four quarters of Capital IQ quarterly consensus normalized EPS; ours phased by consensus quarterly shares",
           cons_quarters=q, cons_ntm_y1=cy1, cons_ntm_y2=cy2, ours_q4_26=oq4, ours_ntm_y1=oy1, ours_ntm_y2=oy2,
           ours_fy27=ours27, ours_fy28=ours28, cons_fy27=cons_fy[2027], cons_fy28=cons_fy[2028],
           current_ntm_multiple=cur, capiq_ntm_pe_now=J("calc/ntm_pe_history.json")["result"]["pe_ntm"]["current"],
           cons_ntm_growth_one_year=cy2 / cy1 - 1, ours_vs_cons_y2=oy2 / cy2 - 1, ours_vs_cons_y1=oy1 / cy1 - 1,
           previous_basis_note="v3 used Q4-26 + 3/4 FY2027 = $16.14 for consensus NTM, 7% above the quarterly sum")
json.dump(ntm, open(os.path.join(RUN, "calc/ntm_y2_basis.json"), "w"), indent=1)
vi = J("calc/valuation_inputs.json"); nvda = vi["peer_fwd_pe"]["NVDA"]; peer_med = vi["peer_fwd_pe_stats"]["median"]
D = 1682.2 / (1682.2 + 320.0); T1 = 1682.2 / (1682.2 + 53.3)
sens = {"base_at_peer_median_nextfy": fy28["base"] * peer_med * conv, "loss_path_worst_eps_at_nvda": fy28["worst"] * nvda * conv,
        "base_fully_diluted_320m": fy28["base"] * mult28["Base"] * D, "upside_fully_diluted_320m": fy28["best"] * mult28["Upside"] * D,
        "base_first_tranches": fy28["base"] * mult28["Base"] * T1, "dilution_factor_320m": D}
for k in [k for k in sens if k != "dilution_factor_320m"]:
    sens[k + "_return"] = sens[k] / price - 1
note = {"fy28_adj_eps": fy28, "base_adj_per_share_2028": adj28, "ntm_to_fy28_conversion": conv, "multiples_ntm_basis": chosen,
        "multiples_on_fy28": mult28, "downside_multiple_month": low_month, "sensitivities": sens,
        "rationale": {"Downside": f"AMD's lowest month-end forward P/E since 2022 ({low22:.1f}x, {low_month}, Capital IQ)",
                      "Base": "today's forward P/E on Capital IQ's quarterly NTM consensus, held flat",
                      "Upside": f"AMD's median month-end forward P/E since 2022 ({med22:.1f}x, Capital IQ)"},
        "note": "All three multiples on one basis (Capital IQ forward P/E). Peer median (Yahoo next-FY basis) kept only as a labelled sensitivity. Dilution: model FY2028 diluted shares 1,682.2M; first tranches 53.3M (1/6 of 320M, OUR_ESTIMATE)."}
json.dump(note, open(os.path.join(RUN, "calc/scenario_inputs_note.json"), "w"), indent=1)
json.dump({"price": price, "dividend": 0, "cases": [{"name": k, "metric": fy28[c], "multiple": mult28[k]}
          for k, c in (("Downside", "worst"), ("Base", "base"), ("Upside", "best"))]}, open(os.path.join(RUN, "calc/scenarios_input.json"), "w"), indent=1)
print(f"ARGS --price {price} --cons-y1 {cy1} --cons-y2 {cy2} --analyst-y2 {oy2} --mkt-mult {cur}")
print(json.dumps({"cy1": cy1, "cy2": cy2, "oy1": oy1, "oy2": oy2, "cur": cur, "low22": low22, "low_month": low_month, "med22": med22,
                  "conv": conv, "fy28": fy28, "mult28": mult28, "sens": {k: round(v, 2) for k, v in sens.items()}}, indent=1))
