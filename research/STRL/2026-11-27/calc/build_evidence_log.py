"""Merge evidence: prior run rows (E1-E87, 2026-11-23, carried forward with original access dates) + this run's agent rows.
Id blocks: E101+ company filings, E151+ governance filings, E201+ E-Infra industry, E251+ Transportation/Building industry,
E301+ news (same ids as 01_data/news_log.csv), E401+ Phase 4 evidence hunters, E501+ our own estimates."""
import csv, os, sys
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AG = os.path.join(RUN, "01_data", "agents")
COLS = ["id","date_accessed","source","location","source_type","claim_type","critical_factor","assumption","finding","direction","independence_group","confidence"]
SRC = {"OUR_ESTIMATE": "OURS", "OUR ESTIMATE": "OURS"}
CFMAP = {"F1 E-Infra 2027 revenue": "F2", "F2 E-Infra 2027 margin": "F1", "MARGINS": "F1", "BACKLOG": "F2", "n/a": "COMPANY"}
DIR = {"supports":"SUPPORTS","contradicts":"CONTRADICTS","neutral":"NEUTRAL","mixed":"NEUTRAL"}
CONF = {"high":"H","medium":"M","low":"L","h":"H","m":"M","l":"L"}
def norm(r):
    r = {k: (r.get(k) or "").strip() for k in COLS}
    r["direction"] = DIR.get(r["direction"].lower(), r["direction"].upper())
    # factor labels: the 2026-11-23 run numbered revenue F1 and margin F2; this run uses F1 = margin, F2 = revenue
    r["critical_factor"] = CFMAP.get(r["critical_factor"], r["critical_factor"])
    r["source_type"] = SRC.get(r["source_type"], r["source_type"])
    r["confidence"] = CONF.get(r["confidence"].lower(), r["confidence"])
    return r
out = []
prior = os.path.join(os.path.dirname(RUN), "2026-11-23", "04_evidence_log.csv")
for r in csv.DictReader(open(prior)):
    r = norm(r); r["source"] = r["source"] + " [carried from run 2026-11-23]"; out.append(r)
blocks = [("filings_company_evidence", 101), ("filings_governance_evidence", 151), ("industry_einfra_evidence", 201),
          ("industry_transbuild_evidence", 251), ("news_evidence", 301)]
extra = [a for a in sys.argv[1:]]          # extra CSVs as name:start
blocks += [(a.split(":")[0], int(a.split(":")[1])) for a in extra]
for name, start in blocks:
    p = os.path.join(AG, name + ".csv")
    if not os.path.exists(p): continue
    for i, r in enumerate(csv.DictReader(open(p))):
        r = norm(r); r["id"] = f"E{start + i}"; out.append(r)
ours = os.path.join(RUN, "calc", "our_estimates.csv")
if os.path.exists(ours):
    for r in csv.DictReader(open(ours)): out.append(norm(r))
ids = [r["id"] for r in out]; assert len(ids) == len(set(ids)), "duplicate ids"
w = csv.DictWriter(open(os.path.join(RUN, "04_evidence_log.csv"), "w", newline=""), fieldnames=COLS); w.writeheader(); w.writerows(out)
# news log: same ids as the news evidence rows
nr = list(csv.DictReader(open(os.path.join(AG, "news_rows.csv"))))
NC = ["id","date_published","outlet","tier","topic","headline","url","independence_group","finding"]
w = csv.DictWriter(open(os.path.join(RUN, "01_data", "news_log.csv"), "w", newline=""), fieldnames=NC); w.writeheader()
for i, r in enumerate(nr):
    r = {k: (r.get(k) or "").strip() for k in NC}; r["id"] = f"E{301 + i}"; w.writerow(r)
print(len(out), "evidence rows;", len(nr), "news rows")
