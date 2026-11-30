"""Valuation inputs v3 (2026-11-29): model v3 (server doubling, calc/critical_factor_build.json), FY2028 consensus from
S&P Capital IQ (no longer proxied), upside multiple = AMD's median forward P/E since 2022 (Capital IQ monthly NTM history)
converted to our NTM basis. Writes calc/ntm_y2_basis.json, calc/scenario_inputs_note.json and calc/scenarios_input.json;
the er_calc commands that follow are printed and run by the shell."""
import json, os, xlrd
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda p: json.load(open(os.path.join(RUN, p)))
ex = J("calc/model_export.json")["result"]
IS = ex["statements"]["income_statement"]
aeps = IS["is_aeps"]["values"]; geps = IS["is_eps"]["values"]
cs = ex["case_snapshots"]
adj28 = aeps["2028"] - cs["base"]["eps"]["2028"]
fy28 = {c: cs[c]["eps"]["2028"] + adj28 for c in ("worst", "base", "best")}
ours27, ours28 = aeps["2027"], aeps["2028"]
# Capital IQ consensus (normalized EPS mean), Consensus sheet
sh = xlrd.open_workbook(os.path.join(RUN, "01_data/capiq/estimates_report.xls"), logfile=open(os.devnull, "w")).sheet_by_name("Consensus")
hdr = [str(sh.cell_value(33, c)) for c in range(sh.ncols)]
row = next(r for r in range(33, 60) if str(sh.cell_value(r, 0)).strip() == "EPS Normalized")
ciq = {y: float(sh.cell_value(row, hdr.index(f"{y}.0"))) for y in (2026, 2027, 2028)}
snap = J("01_data/snapshot_AMD.json")
q4 = snap["consensus_eps"]["0q"]["avg"]; cons27 = snap["consensus_eps"]["+1y"]["avg"]
assert abs(cons27 - ciq[2027]) < 0.01, "Yahoo and Capital IQ FY2027 consensus differ"
price = 424.54
cons_y1 = q4 + 0.75 * cons27
cons_y2 = 0.25 * cons27 + 0.75 * ciq[2028]
ours_y2 = 0.25 * ours27 + 0.75 * ours28
cur = price / cons_y1
conv = ours_y2 / ours28
nh = J("calc/ntm_pe_history.json")["result"]["pe_ntm"]
basis_ratio = cur / nh["current"]                     # our NTM P/E / Capital IQ NTM P/E today (definition difference)
vi = J("calc/valuation_inputs.json")
peer_med = vi["peer_fwd_pe_stats"]["median"]; peer_q1 = vi["peer_fwd_pe_stats"]["q1"]; nvda = vi["peer_fwd_pe"]["NVDA"]
upside_ntm = nh["median_since_2022"] * basis_ratio
chosen = {"Downside": peer_med, "Base": cur, "Upside": upside_ntm}
mult28 = {k: v * conv for k, v in chosen.items()}
ntm = dict(ours_fy27=ours27, ours_fy28=ours28, our_fy28_growth=ours28 / ours27 - 1, cons_fy27=cons27, cons_fy28=ciq[2028],
           cons_fy28_source="S&P Capital IQ consensus mean, normalized EPS, 35 of 36 estimates (01_data/capiq/estimates_report.xls) [E901]",
           cons_fy28_growth=ciq[2028] / cons27 - 1, cons_ntm_y1=cons_y1, cons_ntm_y2=cons_y2, ours_ntm_y2=ours_y2,
           ntm_y2_definition="NTM one year out (to ~2027-11-27) = 1/4 FY2027 + 3/4 FY2028", current_ntm_multiple=cur,
           capiq_ntm_pe_now=nh["current"], basis_ratio_ours_to_capiq=basis_ratio,
           market_eps_growth_proxy=J("calc/ntm_y2_basis.json").get("market_eps_growth_proxy"))
json.dump(ntm, open(os.path.join(RUN, "calc/ntm_y2_basis.json"), "w"), indent=1)
D = 1682.2 / (1682.2 + 320.0); T1 = 1682.2 / (1682.2 + 53.3)
sens = {"loss_path_worst_eps_at_peer_q1": fy28["worst"] * peer_q1 * conv, "loss_path_worst_eps_at_nvda": fy28["worst"] * nvda * conv,
        "base_at_peer_median": fy28["base"] * peer_med * conv, "upside_fully_diluted_320m": fy28["best"] * mult28["Upside"] * D,
        "base_first_tranches_3pct": fy28["base"] * mult28["Base"] * T1, "dilution_factor_320m": D}
for k in list(sens):
    if k != "dilution_factor_320m":
        sens[k + "_return"] = sens[k] / price - 1
note = {"fy28_adj_eps": fy28, "base_adj_per_share_2028": adj28, "ntm_to_fy28_conversion": conv, "multiples_ntm_basis": chosen,
        "multiples_on_fy28": mult28, "sensitivities": sens,
        "rationale": {"Downside": "peers-only median forward P/E (Yahoo next-FY basis)", "Base": "today's NTM P/E held flat",
                      "Upside": f"AMD's median forward P/E since 2022 ({nh['median_since_2022']:.1f}x, Capital IQ) x our-to-Capital-IQ NTM basis ratio ({basis_ratio:.3f})"},
        "note": "Multiples on FY2028 = NTM-basis multiple x (our NTM-Y2 EPS / our FY2028 EPS). Dilution: model FY2028 diluted shares 1,682.2M; first tranches 53.3M (1/6 of 320M, OUR_ESTIMATE)."}
json.dump(note, open(os.path.join(RUN, "calc/scenario_inputs_note.json"), "w"), indent=1)
json.dump({"price": price, "dividend": 0, "cases": [{"name": k, "metric": fy28[c], "multiple": mult28[k]}
          for k, c in (("Downside", "worst"), ("Base", "base"), ("Upside", "best"))]},
          open(os.path.join(RUN, "calc/scenarios_input.json"), "w"), indent=1)
print(f"--price {price} --cons-y1 {cons_y1} --cons-y2 {cons_y2} --analyst-y2 {ours_y2} --mkt-mult {cur}")
print(json.dumps({"ours27": ours27, "ours28": ours28, "cons28": ciq[2028], "fy28": fy28, "mult28": mult28, "conv": conv, "upside_ntm": upside_ntm}, indent=1))
