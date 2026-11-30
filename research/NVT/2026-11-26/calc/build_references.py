"""Append a References section to REPORT_full.md, built from 04_evidence_log.csv
for every [E#] cited in the report. Re-running replaces the old section."""
import csv, re, os
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(RUN, "REPORT_full.md")
txt = open(path).read().split("\n## References")[0].rstrip() + "\n"
cited = set()
for m in re.finditer(r"\[E(\d+)\]", txt): cited.add(int(m.group(1)))
for a, b in re.findall(r"\[E(\d+)\]\s*[–-]\s*\[E(\d+)\]", txt): cited.update(range(int(a), int(b) + 1))
rows = {int(r["id"][1:]): r for r in csv.DictReader(open(os.path.join(RUN, "04_evidence_log.csv")))}
missing = sorted(i for i in cited if i not in rows)
assert not missing, f"cited but not in evidence log: {missing}"
TYPE = {"FILING": "SEC filing", "MGMT": "Company / management", "DATA": "Data (government, market or peer filing)",
        "MEDIA": "Media report", "THIRD_PARTY": "Third-party research or analysis", "OURS": "Our calculation"}
out = ["", "## References", "",
       "Every `[E#]` tag in this report maps to a row in `04_evidence_log.csv`.",
       "",
       "- **Claim type** separates facts from management claims, third-party views and our own estimates.",
       "- **Accessed** is the date the source was retrieved.",
       "- Local paths (`01_data/…`) are saved copies of the public documents in this run folder.",
       "",
       "### Primary documents",
       "- nVent Electric plc, Form 10-K for FY2025 (filed 2026-02-17): https://www.sec.gov/Archives/edgar/data/1720635/000162828026008608/nvt-20251231.htm",
       "- nVent Electric plc, Form 10-Q for Q3 2026 (filed 2026-10-30): https://www.sec.gov/Archives/edgar/data/1720635/000162828026068596/nvt-20260930.htm",
       "- nVent 10-K FY2024 (filed 2025-02-18) and 10-Qs filed 2025-05-02 to 2026-07-31: SEC EDGAR, CIK 1720635 (copies in 01_data/)",
       "- nVent full-year earnings releases, 8-K Exhibit 99, 2019–2026; Q3 2026 release and deck; call transcripts Q1 2025–Q3 2026; Investor Day release 2026-03-18: SEC EDGAR and nVent investor relations (copies in 01_data/)",
       "- Market data, consensus, comps and volume: Yahoo Finance via yfinance (unofficial), retrieved 2026-11-26/27 UTC (01_data/snapshot_NVT.json, comps.json, volume_NVT.json)",
       "",
       "### Evidence log entries cited",
       ""]
esc = lambda s: s.replace("|", "/").replace("\n", " ").replace("*", "\\*").replace("<", "&lt;").replace(">", "&gt;").replace("_", "\\_").strip()
for i in sorted(cited):
    r = rows[i]
    out.append(f"- **E{i}** — {esc(r['source'])}. Location: {esc(r['location'])}. *{TYPE.get(r['source_type'], r['source_type'])}; {r['claim_type']}; accessed {r['date_accessed']}.*")
open(path, "w").write(txt + "\n".join(out) + "\n")
print(f"{len(cited)} evidence rows cited; references written")
