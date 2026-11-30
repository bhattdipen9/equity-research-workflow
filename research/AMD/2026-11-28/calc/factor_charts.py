"""Writes calc/factor_charts.json (calc "Factor charts") for AMD from run files only."""
import json, os
run = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gw = json.load(open(os.path.join(run, "01_data/agents/ph4_a11_gw_calc.json")))
cf = json.load(open(os.path.join(run, "calc/critical_factor_build.json")))
short = {"OpenAI": "OpenAI (incl. partners)", "Meta": "Meta", "Anthropic": "Anthropic", "HUMAIN": "HUMAIN",
         "Vultr": "Vultr", "Oracle": "Oracle, Microsoft, others"}
items = []
for k, v in gw["bottom_up_cy27_gw"].items():
    lab = next(s for p, s in short.items() if k.startswith(p))
    items.append({"label": lab, "low": v["low"], "high": v["high"]})
tot = gw["bottom_up_total"]
items.append({"label": "Total, public schedules", "low": tot["low"], "high": tot["high"], "emphasis": True})
c = cf["cases"]
charts = [
    {"id": "factor_gw", "type": "ranges",
     "title": "AMD: consensus needs somewhat more GW than we forecast, inside the range customers have scheduled",
     "subtitle": "Calendar-2027 AI GPU deployments by customer (GW, low-high), against our FY2027 base and the consensus-implied level",
     "items": items, "unit": "Gigawatts (GW)",
     "markers": [{"label": "Ours", "value": c["base"]["gw"]},
                 {"label": "Consensus-implied", "value": cf["consensus_implied"]["gw_at_base_net_per_gw"]}],
     "source_note": "Company and customer disclosures; supplier commentary; Independent Equity Research estimates",
     "sources": ["01_data/agents/ph4_a11_gw_calc.json", "calc/critical_factor_build.json"]},
    {"id": "factor_dc", "type": "cases",
     "title": "AMD: our Data Center revenue and margin both sit below consensus",
     "subtitle": "FY2027 Data Center revenue ($bn) and operating margin (%) by scenario; dashed line = consensus-implied",
     "panels": [
        {"title": "Data Center revenue, FY2027 ($bn)", "fmt": "{:.1f}",
         "bars": [{"label": "Downside", "value": c["worst"]["dc_rev_m"] / 1000},
                  {"label": "Base", "value": c["base"]["dc_rev_m"] / 1000, "emphasis": True},
                  {"label": "Upside", "value": c["best"]["dc_rev_m"] / 1000}],
         "reference": {"label": "Consensus", "value": cf["inputs"]["consensus_dc27_m"] / 1000}},
        {"title": "Data Center operating margin, FY2027 (%)", "fmt": "{:.1f}",
         "bars": [{"label": "Downside", "value": c["worst"]["dc_margin"] * 100},
                  {"label": "Base", "value": c["base"]["dc_margin"] * 100, "emphasis": True},
                  {"label": "Upside", "value": c["best"]["dc_margin"] * 100}],
         "reference": {"label": "Consensus", "value": cf["consensus_implied"]["dc_margin"] * 100}}],
     "source_note": "Independent Equity Research estimates; consensus implied from S&P Capital IQ totals",
     "sources": ["calc/critical_factor_build.json"]}]
dcx = json.load(open(os.path.join(run, "calc/differentiation_check.json")))["eps_by_lean"]
lab = {"cautious": "Cautious", "neutral": "Neutral", "generous": "Generous"}
charts.append(
    {"id": "factor_lean", "type": "cases",
     "title": "AMD: our below-consensus EPS depends on judgement, so it is not an edge",
     "subtitle": "Adjusted EPS ($), every judgement at one end of its range; orange = our base; dashed = consensus",
     "panels": [{"title": f"FY{y} adjusted EPS ($)", "fmt": "{:.2f}",
                 "bars": [{"label": lab[l], "value": dcx[l][y]["eps"], **({"emphasis": True} if l == "neutral" else {})}
                          for l in ("cautious", "neutral", "generous")],
                 "reference": {"label": "Consensus", "value": dcx["neutral"][y]["consensus"]}} for y in ("2028", "2029", "2030")],
     "source_note": "Independent Equity Research estimates; S&P Capital IQ consensus",
     "sources": ["calc/differentiation_check.json", "calc/fy28_30_dc_build.json"]})
json.dump({"calc": "Factor charts", "result": {"charts": charts}},
          open(os.path.join(run, "calc/factor_charts.json"), "w"), indent=2)
print("saved -> calc/factor_charts.json")
