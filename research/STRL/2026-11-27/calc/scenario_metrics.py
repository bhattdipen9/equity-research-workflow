"""Scenario metrics from the model of record (calc/model_export.json): FY2027 adjusted EPS per case = case GAAP EPS +
the Base case's adjustment per share (bridge G8 convention); plus base-case line items for 06_model.md."""
import json
r = json.load(open("calc/model_export.json"))["result"]
st, cs = r["statements"]["income_statement"], r["case_snapshots"]
g = lambda k, y: st[k]["values"][y] if isinstance(st[k], dict) and "values" in st[k] else st[k][y]
y = "2027"
adj_ps = g("is_aeps", y) - g("is_eps", y)
out = {"year": 2027, "base_adj_per_share": adj_ps, "cases": {}}
for c in ("worst", "base", "best"):
    out["cases"][c] = {"gaap_eps": cs[c]["eps"][y], "adj_eps": cs[c]["eps"][y] + adj_ps, "revenue": cs[c]["revenue"][y],
                       "net_income": cs[c]["net_income"][y], "dcf": cs[c]["dcf"]}
out["base_lines"] = {yy: {"revenue": g("rev_tot", yy), "ebit": g("is_ebit", yy), "op_margin": g("is_ebit", yy) / g("rev_tot", yy),
                          "ni": g("is_ni", yy), "eps": g("is_eps", yy), "adj_eps": g("is_aeps", yy), "shares": g("is_sh", yy)}
                     for yy in ("2025", "2026", "2027", "2028")}
cf = r["statements"]["cash_flow"]
out["cash_flow_keys"] = list(cf.keys())
json.dump(out, open("calc/scenario_metrics.json", "w"), indent=1); print(json.dumps(out, indent=1))
