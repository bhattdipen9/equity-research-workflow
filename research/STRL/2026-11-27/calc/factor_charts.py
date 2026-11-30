"""Writes calc/factor_charts.json (calc "Factor charts") for STRL from run files only."""
import json, os
run = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cf = json.load(open(os.path.join(run, "calc/critical_factor_build.json")))
f1, f2, ci = cf["F1"], cf["F2"], cf["consensus_implied"]
cases = [("Downside", "worst"), ("Base", "base"), ("Upside", "best")]
charts = [
    {"id": "factor_einfra", "type": "cases",
     "title": "STRL: consensus needs a flat E-Infrastructure margin; mix pulls ours slightly lower",
     "subtitle": "FY2027 E-Infrastructure margin, revenue growth and CEC share of the segment by scenario; dashed line = consensus-implied",
     "panels": [
        {"title": "E-Infrastructure margin (%)", "fmt": "{:.1f}",
         "bars": [{"label": l, "value": f1[k]["ei_margin"] * 100, "emphasis": k == "base"} for l, k in cases],
         "reference": {"label": "Consensus", "value": ci["m_ei"] * 100}},
        {"title": "E-Infrastructure growth (%)", "fmt": "{:.1f}",
         "bars": [{"label": l, "value": f2[k]["rg_ei_2027"] * 100, "emphasis": k == "base"} for l, k in cases],
         "reference": {"label": "Consensus", "value": ci["rg_ei"] * 100}},
        {"title": "CEC share of segment (%)", "fmt": "{:.0f}",
         "bars": [{"label": l, "value": f1[k]["cec_share"] * 100, "emphasis": k == "base"} for l, k in cases],
         "reference": {"label": "FY2026", "value": cf["fy26_cec_share"] * 100}}],
     "source_note": "Company filings; Independent Equity Research estimates; consensus implied from Yahoo Finance totals",
     "sources": ["calc/critical_factor_build.json"]}]
json.dump({"calc": "Factor charts", "result": {"charts": charts}},
          open(os.path.join(run, "calc/factor_charts.json"), "w"), indent=2)
print("saved -> calc/factor_charts.json")
