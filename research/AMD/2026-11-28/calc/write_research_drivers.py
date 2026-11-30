"""Writes the research view into the model of record's driver input (FMW data/amd/research_drivers.json) and
calc/critical_drivers.json. FY2027 values from calc/critical_factor_build.json; FY2028-30 fade = OUR_ESTIMATE.
Data Center growth is computed against the model's FY2026E Data Center revenue (9M actual + Q4 guide split)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
FMW = os.path.expanduser("~/Documents/Financial Modeling Workflow/data/amd/research_drivers.json")
cfb = json.load(open(os.path.join(HERE, "critical_factor_build.json")))
DC26 = 21039.0 + round(8546.0 * 1.50, 1)            # model FY2026E: 9M actual + Q4 (~+50% q/q per the Q3-26 guide)
g = {c: round(cfb["cases"][c]["dc_rev_m"] / DC26 - 1, 4) for c in ("base", "best", "worst")}
fy = json.load(open(os.path.join(HERE, "fy28_30_dc_build.json")))  # FY2028-30 build (contracts, then market share)
g3 = {c: [fy["cases"][c]["dc_growth"][y] for y in ("2028", "2029", "2030")] for c in ("base", "best", "worst")}
rv = {"_source": "research/AMD/2026-11-28/calc/critical_factor_build.json (FY2027); calc/fy28_30_dc_build.json (FY2028-30: contracts for FY2028, then FY2028 share of the accelerator market +0.5pt/yr; neutral judgement inputs). Vectors are FY2027-FY2030.",
      "rg_dc": {c: [g[c]] + g3[c] for c in ("base", "best", "worst")},
      "m_dc": {"base": [cfb["cases"]["base"]["dc_margin"], 0.365, 0.37, 0.37], "best": [cfb["cases"]["best"]["dc_margin"], 0.39, 0.40, 0.40], "worst": [cfb["cases"]["worst"]["dc_margin"], 0.30, 0.31, 0.31]}}
json.dump(rv, open(FMW, "w"), indent=1)
yrs = ["2027", "2028", "2029", "2030"]
vec = lambda v: dict(zip(yrs, v))
cd = {"drivers": {
        "rg_dc": {"critical_factor": "F1 FY2027 Data Center AI GPU revenue (GW recognised x revenue per GW)",
                  "values": vec(rv["rg_dc"]["base"]), "best": vec(rv["rg_dc"]["best"]), "worst": vec(rv["rg_dc"]["worst"]),
                  "evidence": "E601-E626,E651-E671,E703,E707,E801,E802,E605,E809; FY2028-30: E1001-E1030,E1101-E1135,E1201-E1223; 05_insight_plan.md H1,H2; 09_red_team.md", "build": "calc/critical_factor_build.json F1; calc/fy28_30_dc_build.json"},
        "m_dc": {"critical_factor": "Secondary (F2, watch): FY2027 Data Center operating margin incl. contra-revenue; 0.65x Magic Number alone (after red team)",
                 "values": vec(rv["m_dc"]["base"]), "best": vec(rv["m_dc"]["best"]), "worst": vec(rv["m_dc"]["worst"]),
                 "evidence": "E701-E716,E751-E771; 05_insight_plan.md H3,H4", "build": "calc/critical_factor_build.json F2"}},
      "scenarios": {"metric": "eps", "basis": "adjusted", "year": 2028, "cases": {"Downside": "worst", "Base": "base", "Upside": "best"}},
      "consensus_implied": {"dc_rev_2027_m": cfb["inputs"]["consensus_dc27_m"], "dc_margin_2027": cfb["consensus_implied"]["dc_margin"],
                            "source": "calc/consensus_implied_dc.json; 01_data/agents/ph4_a22_calc_out.json"},
      "fy26_dc_base_m": DC26}
json.dump(cd, open(os.path.join(HERE, "critical_drivers.json"), "w"), indent=1)
print(json.dumps(rv))
