"""LTM cash-flow and balance items to 2026-09-30 from filed figures ($m): LTM = FY2025 + 9M-2026 - 9M-2025."""
import json
fy25 = {"cfo": 439.988, "capex": 77.312, "ni_incl_nci": 309.725}           # 10-K FY2025 (XBRL facts)
m26 = {"cfo": 427.095, "capex": 115.458, "ni_incl_nci": 502.090}           # 10-Q Q3-2026 cash flow / income statement
m25 = {"cfo": 253.937, "capex": 50.923, "ni_incl_nci": 218.028}            # 10-Q Q3-2026 comparatives
ltm = {k: fy25[k] + m26[k] - m25[k] for k in fy25}
ltm["fcf"] = ltm["cfo"] - ltm["capex"]
bs = {"debt": 95.270, "leases": 14.743 + 55.793, "cash": 216.937, "cash_generally_available": 16.807, "nci": 47.000}  # 2026-09-30
bs["net_debt_incl_nci"] = bs["debt"] - bs["cash"] + bs["nci"]
bs["debt_incl_leases"] = bs["debt"] + bs["leases"]
bs["net_debt_jv_cash_excluded_incl_nci"] = bs["debt"] - bs["cash_generally_available"] + bs["nci"]
out = {"ltm_to": "2026-09-30", "ltm": ltm, "balance_2026_09_30": bs}
json.dump(out, open("research/STRL/2026-11-27/calc/ltm.json", "w"), indent=1); print(json.dumps(out, indent=1))
