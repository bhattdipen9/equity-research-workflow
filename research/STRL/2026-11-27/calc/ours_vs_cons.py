"""Ours vs consensus differences for 06_model.md / REPORT (FY2027), with a sensitivity-based EPS attribution."""
import json
sz = json.load(open("calc/model_sizing.json")); sm = json.load(open("calc/scenario_metrics.json")); cf = json.load(open("calc/critical_factor_build.json"))
snap = json.load(open("01_data/snapshot_STRL.json"))
c = sz["consensus_implied"]; b = sm["base_lines"]["2027"]
ours_m, ours_g = cf["F1"]["base"]["ei_margin"], cf["F2"]["base"]["rg_ei_2027"]
out = {
 "eps_diff_pct": b["adj_eps"] / c["cons_eps"] - 1, "rev_diff_pct": b["revenue"] / c["cons_rev"] - 1,
 "ei_margin_diff_pts": (ours_m - c["m_ei"]) * 100, "group_margin_ours": b["op_margin"], "group_margin_cons": c["m_ebit"],
 "group_margin_diff_pts": (b["op_margin"] - c["m_ebit"]) * 100, "ei_growth_diff_pts": (ours_g - c["rg_ei"]) * 100,
 "attrib_eps_margin": (ours_m - c["m_ei"]) * 100 * sz["derived"]["aeps_per_1pt_ei_margin"],
 "attrib_eps_growth": (ours_g - c["rg_ei"]) * 10 * sz["derived"]["aeps_per_10pt_ei_growth"],
 "eps_gap": b["adj_eps"] - c["cons_eps"],
 "cons_growth_fy27_vs_fy26_cons": snap["consensus_eps"]["+1y"]["avg"] / snap["consensus_eps"]["0y"]["avg"] - 1,
}
out["attrib_residual"] = out["eps_gap"] - out["attrib_eps_margin"] - out["attrib_eps_growth"]
json.dump(out, open("calc/ours_vs_cons.json", "w"), indent=1); print(json.dumps(out, indent=1))
