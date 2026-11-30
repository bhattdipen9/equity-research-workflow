"""Writes calc/quarterly_input.json: our Q4-26 and Q1-27 estimates vs Yahoo Finance quarterly consensus.
Q4-26 ours = FY2026 (model of record) less 9M-26 actuals (revenue and adjusted diluted EPS from the
Q3-26 earnings release). Q1-27 ours = our FY2027 x consensus's Q1 share of FY2027."""
import json, os, re, glob
run = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ex = json.load(open(os.path.join(run, "calc/model_export.json")))["result"]
snap = json.load(open(glob.glob(os.path.join(run, "01_data/snapshot_*.json"))[0]))
rel = open(os.path.join(run, "01_data/STRL_8-K_EX99.1_2026-10-28.txt")).read()
m = re.search(r"Adjusted net income per share[^\n]*\nBasic[^\n]*\nDiluted \$ [0-9.]+ \$ [0-9.]+ \$ ([0-9.]+)", rel)
eps9 = float(m.group(1))
rev9 = 3557.781        # 9M-26 revenue, 10-Q Q3-26 Note 17 [E109] (REPORT.md Appendix B, $k 3,557,781)
IS = ex["statements"]["income_statement"]
fy26_rev, fy26_eps = IS["rev_tot"]["values"]["2026"], IS["is_aeps"]["values"]["2026"]
fy27_rev, fy27_eps = IS["rev_tot"]["values"]["2027"], IS["is_aeps"]["values"]["2027"]
ce, cr = snap["consensus_eps"], snap["consensus_revenue"]
q1_share_rev = cr["+1q"]["avg"] / cr["+1y"]["avg"]
q1_share_eps = ce["+1q"]["avg"] / ce["+1y"]["avg"]
out = {"periods": [{"label": "Q4-26E"}, {"label": "Q1-27E"}],
       "lines": [
           {"label": "Revenue, ours ($m)", "values": [fy26_rev - rev9, fy27_rev * q1_share_rev]},
           {"label": "Revenue, consensus ($m)", "values": [cr["0q"]["avg"] / 1e6, cr["+1q"]["avg"] / 1e6]},
           {"label": "Consensus range ($m)", "text": [f"{cr['0q']['low']/1e6:,.0f}–{cr['0q']['high']/1e6:,.0f}",
                                                       f"{cr['+1q']['low']/1e6:,.0f}–{cr['+1q']['high']/1e6:,.0f}"]},
           {"label": "Adjusted EPS, ours", "unit": "$", "values": [fy26_eps - eps9, fy27_eps * q1_share_eps]},
           {"label": "Adjusted EPS, consensus", "unit": "$", "values": [ce["0q"]["avg"], ce["+1q"]["avg"]]},
           {"label": "Analysts (EPS)", "values": [ce["0q"]["numberOfAnalysts"], ce["+1q"]["numberOfAnalysts"]]}],
       "method": "Q4-26 = FY2026 model less 9M-26 actuals; Q1-27 = our FY2027 x consensus Q1 share of FY2027",
       "inputs": {"eps_9m": eps9, "rev_9m": rev9, "q1_share_rev": q1_share_rev, "q1_share_eps": q1_share_eps},
       "consensus_source": f"{snap['provider']} retrieved {snap['retrieved_utc']}",
       "sources": ["01_data/STRL_8-K_EX99.1_2026-10-28.txt", "calc/model_export.json", "01_data/snapshot_STRL.json"]}
json.dump({"calc": "Quarterly estimates input", "result": out}, open(os.path.join(run, "calc/quarterly_input.json"), "w"), indent=2)
print(json.dumps(out["lines"], indent=1)[:900])
