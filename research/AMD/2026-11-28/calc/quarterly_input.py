"""Writes calc/quarterly_input.json: our Q4-26 and Q1-27 estimates vs Yahoo Finance quarterly consensus.
Q4-26 ours = FY2026 (model of record) less 9M-26 actuals (revenue from the 10-Q segment note; non-GAAP
EPS from the three 2026 earnings releases). Q1-27 ours = our FY2027 x consensus's Q1 share of FY2027
(we keep consensus's quarterly phasing; our view is on the annual total)."""
import json, os, re, glob
run = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ex = json.load(open(os.path.join(run, "calc/model_export.json")))["result"]
snap = json.load(open(glob.glob(os.path.join(run, "01_data/snapshot_*.json"))[0]))
rels = ["01_data/8k_earnings/AMD_8-K_2026-05-05_EX-99.1.txt", "01_data/8k_earnings/AMD_8-K_2026-08-04_EX-99.1.txt",
        "01_data/AMD_8-K_EX99.1_2026-11-03.txt"]
pat = re.compile(r"On a non-GAAP\(\*\) basis[^|]{0,200}?diluted earnings per share was \$([0-9]+\.[0-9]+)")
eps9 = [float(pat.search(open(os.path.join(run, f)).read()).group(1)) for f in rels]
rev9 = 35166.0          # 9M-26 revenue, 10-Q Q3-26 Note 4 [E109] (also REPORT.md Appendix B)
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
           {"label": "Adjusted EPS, ours", "unit": "$", "values": [fy26_eps - sum(eps9), fy27_eps * q1_share_eps]},
           {"label": "Adjusted EPS, consensus", "unit": "$", "values": [ce["0q"]["avg"], ce["+1q"]["avg"]]},
           {"label": "Analysts (EPS)", "values": [ce["0q"]["numberOfAnalysts"], ce["+1q"]["numberOfAnalysts"]]}],
       "method": "Q4-26 = FY2026 model less 9M-26 actuals; Q1-27 = our FY2027 x consensus Q1 share of FY2027",
       "inputs": {"eps_9m_quarters": eps9, "rev_9m": rev9, "q1_share_rev": q1_share_rev, "q1_share_eps": q1_share_eps},
       "consensus_source": f"{snap['provider']} retrieved {snap['retrieved_utc']}",
       "sources": rels + ["calc/model_export.json", "01_data/snapshot_AMD.json"]}
json.dump({"calc": "Quarterly estimates input", "result": out}, open(os.path.join(run, "calc/quarterly_input.json"), "w"), indent=2)
print(json.dumps(out["lines"], indent=1)[:900])
