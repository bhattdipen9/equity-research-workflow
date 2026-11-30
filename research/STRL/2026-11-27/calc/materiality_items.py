"""Pre-tax impacts of candidate factors for FY2027, from model-of-record sensitivities (calc/model_sizing.json)
and filed figures. Writes calc/materiality_items.json for er_calc materiality --items."""
import json
s = json.load(open("calc/model_sizing.json")); f = {x["name"]: x for x in s["flex"]}
pm = f["E-Infra margin +1pt"]["d_ebt"]                      # pre-tax per 1pt of FY2027 E-Infra margin
inc = s["derived"]["incremental_margin_ei_growth"]          # pre-tax per $ of E-Infra revenue (volume)
est_9m26, rev_9m26 = 245.1, 3557.781                        # favourable estimate changes and revenue, $m (10-Q Q3-26 Note 4)
est_fy23, rev_fy23 = 58.827, 1972.229                       # FY2023 (10-K FY2023 Note 4) - the pre-data-center share of revenue
est_fy25, rev_fy25 = 168.4, 2490.049
items = [
 {"name": "F1 E-Infra FY27 op margin -2pt vs consensus-implied", "pretax": round(2 * pm, 1)},
 {"name": "F1 E-Infra FY27 op margin -3pt vs consensus-implied", "pretax": round(3 * pm, 1)},
 {"name": "F1b estimate changes fall from the 9M-26 share of revenue to the FY2025 share, on FY27 consensus revenue", "pretax": round((est_9m26 / rev_9m26 - est_fy25 / rev_fy25) * s["consensus_implied"]["cons_rev"], 1)},
 {"name": "F1b estimate changes fall from the 9M-26 share of revenue to the FY2023 share, on FY27 consensus revenue", "pretax": round((est_9m26 / rev_9m26 - est_fy23 / rev_fy23) * s["consensus_implied"]["cons_rev"], 1)},
 {"name": "F2 E-Infra FY27 revenue -$500m (e.g. half of ~$1.0bn Texas CEC LOIs slip) at incremental margin", "pretax": round(500 * inc, 1)},
 {"name": "F2 E-Infra FY27 revenue -$750m at incremental margin", "pretax": round(750 * inc, 1)},
 {"name": "F3 cash conversion: interest on +$300m revolver at 6%", "pretax": round(300 * 0.06, 1)},
 {"name": "F4 Transportation op income -20% (FY2025 $77.8m)", "pretax": round(77.81 * 0.2, 1)},
 {"name": "F5 Building op income -50% (FY2025 $39.1m)", "pretax": round(39.07 * 0.5, 1)},
 {"name": "F6 NCI expense +$25m", "pretax": 25.0},
 {"name": "F7 corporate G&A +0.3pt of FY27 consensus revenue", "pretax": round(0.003 * s["consensus_implied"]["cons_rev"], 1)},
]
json.dump(items, open("calc/materiality_items.json", "w"), indent=1); print(json.dumps(items, indent=1))
