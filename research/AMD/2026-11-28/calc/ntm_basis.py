"""NTM basis (v4): consensus NTM EPS and revenue = sum of Capital IQ quarterly consensus Q4-26..Q3-27; margins as before (Q4 guide
non-GAAP operating margin; Q2->Q3-26 incremental margin). Writes calc/ntm_basis.json for er_calc materiality."""
import json, os, xlrd
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sh = xlrd.open_workbook(os.path.join(RUN, "01_data/capiq/estimates_report.xls"), logfile=open(os.devnull, "w")).sheet_by_name("Consensus")
h = [str(sh.cell_value(279, c))[:8] for c in range(sh.ncols)]
rev_r = next(r for r in range(279, 400) if str(sh.cell_value(r, 0)).strip() == "Revenue")
Q = ["FQ4 2026", "FQ1 2027", "FQ2 2027", "FQ3 2027"]
eps = sum(float(sh.cell_value(280, h.index(q))) for q in Q)
rev = sum(float(sh.cell_value(rev_r, h.index(q))) for q in Q)
old = json.load(open(os.path.join(RUN, "calc/ntm_basis.json")))
out = {"basis": "NTM = sum of S&P Capital IQ quarterly consensus Q4-26..Q3-27 (normalized EPS; revenue)", "ntm_eps": eps, "ntm_revenue_m": rev,
       "q4_guided_nongaap_op_margin": old["q4_guided_nongaap_op_margin"], "incremental_margin_q3_vs_q2": old["incremental_margin_q3_vs_q2"],
       "incr_note": old["incr_note"], "previous": {"ntm_eps": old.get("ntm_eps"), "ntm_revenue_m": old.get("ntm_revenue_m")} if "previous" not in old else old["previous"]}
json.dump(out, open(os.path.join(RUN, "calc/ntm_basis.json"), "w"), indent=1); print(out["ntm_eps"], out["ntm_revenue_m"])
