"""Consensus-implied FY2027 Data Center margin (v4), same method as E753 (01_data/agents/ph4_a22_calc.py):
(consensus FY2027 non-GAAP operating income - non-DC revenue x 21% non-DC margin) / consensus-implied DC revenue.
Non-DC revenue and implied DC revenue from calc/consensus_implied_dc.json (v4 proxy)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); RUN = os.path.dirname(HERE)
a22 = json.load(open(os.path.join(RUN, "01_data/agents/ph4_a22_calc_out.json")))
cd = json.load(open(os.path.join(HERE, "consensus_implied_dc.json")))
oi = a22["consensus"]["oi_M"]; nondc_m = 0.21
m = (oi - cd["nondc27_proxy"] * nondc_m) / cd["implied_dc27"]
out = dict(consensus_oi_m=oi, nondc_rev_m=cd["nondc27_proxy"], nondc_margin=nondc_m, implied_dc_rev_m=cd["implied_dc27"], implied_dc_margin=m,
           v3_value=a22["implied_dc_margin_by_nondc_margin"]["21%"])
json.dump(out, open(os.path.join(HERE, "consensus_implied_margin.json"), "w"), indent=1); print(out)
