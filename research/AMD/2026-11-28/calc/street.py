"""Writes calc/street.json (calc "Street positioning") from the provider snapshot: ratings, price
targets, FY2027 EPS revisions over 90 days, and ownership."""
import json, os, glob
run = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(glob.glob(os.path.join(run, "01_data/snapshot_*.json"))[0]))
rec = s["recommendations"]["0"]
buys = rec["strongBuy"] + rec["buy"]
n = buys + rec["hold"] + rec["sell"] + rec["strongSell"]
t = s["analyst_price_targets"]
tr = s["eps_trend"]["+1y"]
mh = s["major_holders"]
out = {"provider": s["provider"], "retrieved_utc": s["retrieved_utc"],
       "ratings": {"buy": buys, "hold": rec["hold"], "sell": rec["sell"] + rec["strongSell"], "total": n,
                   "buy_share": buys / n},
       "targets": {"mean": t["mean"], "median": t["median"], "low": t["low"], "high": t["high"],
                   "price": t["current"], "mean_vs_price": t["mean"] / t["current"] - 1,
                   "low_vs_price": t["low"] / t["current"] - 1},
       "fy2_eps_revision": {"now": tr["current"], "30d": tr["30daysAgo"], "90d": tr["90daysAgo"],
                            "change_90d": tr["current"] / tr["90daysAgo"] - 1,
                            "change_30d": tr["current"] / tr["30daysAgo"] - 1},
       "ownership": {"institutions": mh["institutionsPercentHeld"]["Value"],
                     "insiders": mh["insidersPercentHeld"]["Value"], "institutions_count": mh["institutionsCount"]["Value"]}}
json.dump({"calc": "Street positioning", "result": out}, open(os.path.join(run, "calc/street.json"), "w"), indent=2)
print(json.dumps(out, indent=1))
