"""Consensus-implied FY2027 Data Center revenue (v4, 2026-11-29). No segment consensus is available (Capital IQ export has none).
Implied DC = consensus FY2027 revenue - non-DC proxy. Non-DC proxy (OUR_ESTIMATE) = FY2026E Client & Gaming x 0.85 (management plans
for PC units to fall by a double-digit percentage in 2027 [E913]) + FY2026E Embedded x 1.10. FY2026E segments = 9M actuals + Q4 split
from the Q3-26 guide (data center ~+50% q/q, client & gaming down >20%, embedded the rest) [E913]."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
snap = json.load(open(os.path.join(os.path.dirname(HERE), "01_data/snapshot_AMD.json")))
cr = snap["consensus_revenue"]
q4 = {"dc": round(8546.0 * 1.50, 1), "cg": round(3722.0 * 0.79, 1)}; q4["em"] = 17000.0 - q4["dc"] - q4["cg"]
fy26 = {"dc": 21039.0 + q4["dc"], "cg": 11168.0 + q4["cg"], "em": 2959.0 + q4["em"]}
nondc = fy26["cg"] * 0.85 + fy26["em"] * 1.10
c27, lo, hi, c26 = cr["+1y"]["avg"] / 1e6, cr["+1y"]["low"] / 1e6, cr["+1y"]["high"] / 1e6, cr["0y"]["avg"] / 1e6
out = dict(fy27_cons_rev=c27, fy27_low=lo, fy27_high=hi, fy26_cons_rev=c26, fy26_segments_est=fy26, q4_split=q4, nondc27_proxy=nondc,
           implied_dc27=c27 - nondc, implied_dc27_growth=(c27 - nondc) / fy26["dc"] - 1, implied_dc27_low=lo - nondc,
           implied_dc27_high=hi - nondc, dc_share_of_rev=(c27 - nondc) / c27, total_growth=c27 / c26 - 1,
           note="v4: Client & Gaming x0.85 (was x1.05) and the guided Q4 split (was C&G $3.5bn, Embedded $1.15bn); v3 values in critical_factor_build_v2/v3 files")
json.dump(out, open(os.path.join(HERE, "consensus_implied_dc.json"), "w"), indent=1); print(json.dumps(out, indent=1))
