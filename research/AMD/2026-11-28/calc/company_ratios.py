"""Ratios quoted in 01_company.md, from filed figures (E107, E109, E113)."""
import json, os
f = lambda a, b: round(a / b * 100, 1)
nine = {"dc": 21039, "client": 8896, "gaming": 2272, "cg": 11168, "em": 2959, "tot": 35166}
prior9 = {"dc": 11255, "client": 7543, "gaming": 3067, "cg": 10610, "em": 2504, "tot": 24369}
fy25 = {"dc": 16635, "cg": 14550, "em": 3454, "tot": 34639}
oi25 = {"dc": 3603, "cg": 2855, "em": 1243, "tot": 3694}
oi9 = {"dc": 6584, "cg": 1730, "em": 1177}
geo = {"US": 11363, "China": 7751, "Taiwan": 5186, "Singapore": 4284, "Other": 6055}
out = {"growth_9m_pct": {k: round((nine[k] / prior9[k] - 1) * 100, 1) for k in nine},
       "share_9m_pct": {k: f(nine[k], nine["tot"]) for k in ("dc", "client", "gaming", "em")},
       "share_fy25_pct": {k: f(fy25[k], fy25["tot"]) for k in ("dc", "cg", "em")},
       "margin_fy25_pct": {k: f(oi25[k], fy25[k]) for k in oi25},
       "dc_share_of_segment_oi_9m_pct": f(oi9["dc"], sum(oi9.values())), "segment_oi_9m_total": sum(oi9.values()),
       "geo_fy25_pct": {k: f(v, sum(geo.values())) for k, v in geo.items()}}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "company_ratios.json"), "w"), indent=1)
print(json.dumps(out))
