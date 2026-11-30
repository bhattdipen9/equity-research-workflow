"""Merge this run's evidence rows into 04_evidence_log.csv. Id blocks (agent id -> E id, kept in calc/evidence_id_map.json):
E101+ company filings (FC), E201+ governance filings (FG), E301+ AI-accelerator industry (IA), E401+ CPU industry (IC),
E501+ news (same ids as 01_data/news_log.csv), E601+ Phase 4 evidence (extra CSVs passed as name:start), our estimates from calc/our_estimates.csv."""
import csv, os, sys, json
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AG = os.path.join(RUN, "01_data", "agents")
COLS = ["id","date_accessed","source","location","source_type","claim_type","critical_factor","assumption","finding","direction","independence_group","confidence"]
SRC = {"OUR_ESTIMATE": "OURS", "OUR ESTIMATE": "OURS"}
DIR = {"supports":"SUPPORTS","contradicts":"CONTRADICTS","neutral":"NEUTRAL","mixed":"NEUTRAL"}
CONF = {"high":"H","medium":"M","low":"L","h":"H","m":"M","l":"L"}
def norm(r):
    r = {k: (r.get(k) or "").strip() for k in COLS}
    r["direction"] = DIR.get(r["direction"].lower(), r["direction"].upper())
    r["source_type"] = SRC.get(r["source_type"], r["source_type"])
    r["confidence"] = CONF.get(r["confidence"].lower(), r["confidence"])
    return r
out, idmap = [], {}
blocks = [("filings_company_evidence", 101), ("filings_governance_evidence", 201), ("industry_ai_accel_evidence", 301),
          ("industry_cpu_evidence", 401), ("news_evidence", 501)]
blocks += [(a.split(":")[0], int(a.split(":")[1])) for a in sys.argv[1:]]
for name, start in blocks:
    p = os.path.join(AG, name + ".csv")
    if not os.path.exists(p): continue
    for i, r in enumerate(csv.DictReader(open(p))):
        old = (r.get("id") or "").strip(); r = norm(r); r["id"] = f"E{start + i}"; idmap[old] = r["id"]; out.append(r)
ours = os.path.join(RUN, "calc", "our_estimates.csv")
if os.path.exists(ours):
    for r in csv.DictReader(open(ours)): out.append(norm(r))
ids = [r["id"] for r in out]; assert len(ids) == len(set(ids)), "duplicate ids"
w = csv.DictWriter(open(os.path.join(RUN, "04_evidence_log.csv"), "w", newline=""), fieldnames=COLS); w.writeheader(); w.writerows(out)
nr = list(csv.DictReader(open(os.path.join(AG, "news_rows.csv"))))
NC = ["id","date_published","outlet","tier","topic","headline","url","independence_group","finding"]
w = csv.DictWriter(open(os.path.join(RUN, "01_data", "news_log.csv"), "w", newline=""), fieldnames=NC); w.writeheader()
for i, r in enumerate(nr):
    r = {k: (r.get(k) or "").strip() for k in NC}; idmap[r["id"]] = f"E{501 + i}"; r["id"] = f"E{501 + i}"; w.writerow(r)
json.dump(idmap, open(os.path.join(RUN, "calc", "evidence_id_map.json"), "w"), indent=0)
print(len(out), "evidence rows;", len(nr), "news rows")
