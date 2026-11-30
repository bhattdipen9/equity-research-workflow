"""FY2027 break-even revenue per GW: the gross revenue per GW at which our 2.42 GW gives the consensus-implied
Data Center revenue (v4 proxy, calc/consensus_implied_dc.json). Supersedes the v3 figure in E923 ($15.6bn on the v3 proxy).
Writes calc/fy27_breakeven.json."""
import json, os
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfb = json.load(open(os.path.join(RUN, "calc/critical_factor_build.json")))
ci = json.load(open(os.path.join(RUN, "calc/consensus_implied_dc.json")))["implied_dc27"]
b = cfb["cases"]["base"]; contra = cfb["inputs"]["contra_per_gw_m"]
ai = ci - b["server_m"]
net = ai / b["gw"]
out = {"calc": "FY2027 break-even revenue per GW", "consensus_implied_dc27_m": round(ci, 1), "server27_m": b["server_m"],
       "consensus_implied_ai27_m": round(ai, 1), "our_gw": b["gw"], "breakeven_net_per_gw_m": round(net, 1),
       "breakeven_gross_per_gw_m": round(net + contra, 1), "our_gross_per_gw_m": b["rev_per_gw_m"],
       "gw_needed_at_our_rev_per_gw": round(ai / (b["rev_per_gw_m"] - contra), 2),
       "sources": ["calc/consensus_implied_dc.json", "calc/critical_factor_build.json"]}
json.dump(out, open(os.path.join(RUN, "calc/fy27_breakeven.json"), "w"), indent=1); print(out)
