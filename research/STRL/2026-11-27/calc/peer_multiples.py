"""Peers-only multiple statistics from 01_data/comps.json (provider definitions; fwd P/E is FY-based, not NTM)."""
import json, statistics as st
d = json.load(open("01_data/comps.json")); rows = [r for r in d["rows"] if r["ticker"] != "STRL"]
out = {"source": "01_data/comps.json", "retrieved_utc": d["retrieved_utc"], "peers": [r["ticker"] for r in rows]}
for k in ("fwd_pe", "ttm_pe", "ev_ebitda", "ev_sales", "op_margin"):
    v = sorted(r[k] for r in rows if r.get(k) is not None)
    q = st.quantiles(v, n=4)
    out[k] = {"n": len(v), "q1": q[0], "median": st.median(v), "q3": q[2], "min": v[0], "max": v[-1]}
strl = [r for r in d["rows"] if r["ticker"] == "STRL"][0]
out["STRL"] = {k: strl.get(k) for k in ("fwd_pe", "ttm_pe", "ev_ebitda", "ev_sales", "op_margin")}
json.dump(out, open("calc/peer_multiples.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "peers"}, indent=0))
