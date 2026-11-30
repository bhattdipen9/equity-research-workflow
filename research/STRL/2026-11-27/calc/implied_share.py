"""Implied market share of the E-Infrastructure forecast (01_industry.md hand-off 4)."""
import json
m = json.load(open("calc/model_export.json"))["result"]
ei = {y: m["statements"]["income_statement"] for y in []}
st = m["case_snapshots"]["base"]["revenue"]
# segment revenue from the drivers: rebuild E-Infra revenue path from the model's growth driver and FY2025 actual
g = m["drivers"]["rg_ei"]["values"]; rev = {"2025": 1466.777}
for y in ["2026", "2027", "2028"]:
    rev[y] = rev[str(int(y) - 1)] * (1 + g[y])
sizes = {"dc_2025": 49737.0, "dc_plus_mfg_2025": 263557.0, "dc_saar_sep2026": 96462.0}   # Census C30 [E201][E204][E205]
out = {"ei_rev": rev, "share": {
    "2025_vs_dc_2025": rev["2025"] / sizes["dc_2025"], "2025_vs_dc_mfg_2025": rev["2025"] / sizes["dc_plus_mfg_2025"],
    "2027_vs_dc_saar_sep2026": rev["2027"] / sizes["dc_saar_sep2026"],
    "2027_vs_dc_saar_plus_mfg_2025": rev["2027"] / (sizes["dc_saar_sep2026"] + 213820.0)}, "sizes": sizes,
    "note": "Industry size held at the Sep-2026 SAAR (no 2027 forecast in a cited source); whole-project value, so shares understate STRL's share of site/electrical work."}
json.dump(out, open("calc/implied_share.json", "w"), indent=1); print(json.dumps(out, indent=1))
