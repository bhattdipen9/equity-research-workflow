#!/usr/bin/env python3
"""
sec_edgar.py — primary-source data from SEC EDGAR (US filers only).

Uses the public EDGAR APIs (data.sec.gov). SEC asks automated clients to send a
User-Agent with contact details. Set your own:
    export SEC_USER_AGENT="Your Name your.email@domain.com"
If unset, a generic research-tool User-Agent is used (requests may be throttled).
Rate limit: <=10 requests/second; this tool sleeps between calls.

Subcommands
  filings  TICKER [--forms 10-K,10-Q,8-K] [--n 20]   list filings with dates + URLs
  profile  TICKER [--out DIR]                           SIC code, incorporation, FY end, former names
  facts    TICKER [--out DIR]                           standardized annual & quarterly
                                                        financials from XBRL companyfacts
  fetch    TICKER --form 10-K [--index 0] [--out DIR]   download a filing's primary doc as text
  riskdiff TICKER [--form 10-K] [--out DIR]             diff Item 1A Risk Factors between the
                                                        two most recent filings of that form
                                                        (HELP step "E": what changed?)
Non-US issuers: use the company's home-regulator filings / annual report instead and
record that in the evidence log.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
import time
from html import unescape

import requests

UA = os.environ.get("SEC_USER_AGENT", "EquityResearchWorkflow/1.0 research-tool")
H = {"User-Agent": UA, "Accept-Encoding": "gzip, deflate"}

CONCEPTS = {  # label: candidate us-gaap tags in priority order
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax",
                "SalesRevenueNet", "RevenueFromContractWithCustomerIncludingAssessedTax"],
    "operating_income": ["OperatingIncomeLoss"],
    "pretax_income": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
                      "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"],
    "income_tax": ["IncomeTaxExpenseBenefit"],
    "net_income": ["NetIncomeLoss"],
    "eps_diluted": ["EarningsPerShareDiluted"],
    "diluted_shares": ["WeightedAverageNumberOfDilutedSharesOutstanding"],
    "interest_expense": ["InterestExpense", "InterestExpenseNonoperating"],
    "d_and_a": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization"],
    "cfo": ["NetCashProvidedByUsedInOperatingActivities"],
    "capex": ["PaymentsToAcquirePropertyPlantAndEquipment"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue"],
    "lt_debt": ["LongTermDebtNoncurrent", "LongTermDebt"],
    "st_debt": ["LongTermDebtCurrent", "DebtCurrent"],
    "equity": ["StockholdersEquity"],
    "buybacks": ["PaymentsForRepurchaseOfCommonStock"],
    "dividends": ["PaymentsOfDividends", "PaymentsOfDividendsCommonStock"],
    "sbc": ["ShareBasedCompensation"],
}


def get(url: str):
    time.sleep(0.15)
    r = requests.get(url, headers=H, timeout=30)
    r.raise_for_status()
    return r


def cik_for(ticker: str) -> str:
    j = get("https://www.sec.gov/files/company_tickers.json").json()
    for row in j.values():
        if row["ticker"].upper() == ticker.upper():
            return str(row["cik_str"]).zfill(10)
    sys.exit(f"{ticker}: not found in SEC ticker list (non-US issuer or delisted?)")


def filings(ticker: str, forms: list[str], n: int) -> list[dict]:
    cik = cik_for(ticker)
    sub = get(f"https://data.sec.gov/submissions/CIK{cik}.json").json()
    rec = sub["filings"]["recent"]
    out = []
    for i, form in enumerate(rec["form"]):
        if forms and form not in forms:
            continue
        acc = rec["accessionNumber"][i].replace("-", "")
        out.append({"form": form, "filed": rec["filingDate"][i],
                    "period": rec["reportDate"][i], "accession": rec["accessionNumber"][i],
                    "url": f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc}/{rec['primaryDocument'][i]}"})
        if len(out) >= n:
            break
    return out


def profile(ticker: str) -> dict:
    """Official classification and identity from the SEC submissions record: SIC code
    and description (the regulator's own industry code, a starting point for industry
    definition, not a substitute for segment analysis), incorporation state, fiscal
    year end, exchanges and former names (reclassification / business-change clues)."""
    cik = cik_for(ticker)
    sub = get(f"https://data.sec.gov/submissions/CIK{cik}.json").json()
    keys = ["name", "sic", "sicDescription", "ownerOrg", "category", "stateOfIncorporation",
            "fiscalYearEnd", "exchanges", "tickers", "formerNames", "entityType"]
    return {"cik": cik, **{k: sub.get(k) for k in keys},
            "source": f"https://data.sec.gov/submissions/CIK{cik}.json",
            "note": "SIC is a single-code taxonomy (one industry per filer). Map multi-segment "
                    "companies segment by segment from the 10-K segment note."}


def facts(ticker: str) -> dict:
    cik = cik_for(ticker)
    j = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json").json()
    g = j.get("facts", {}).get("us-gaap", {})
    annual, quarterly, used = {}, {}, {}
    for label, tags in CONCEPTS.items():
        # Iterate tags in REVERSE priority so higher-priority tags overwrite per period, while
        # periods only reported under a lower-priority tag (companies switch tags) are kept.
        for prio, tag in reversed(list(enumerate(tags))):
            if tag not in g:
                continue
            units = g[tag]["units"]
            unit = "USD/shares" if "USD/shares" in units else ("shares" if "shares" in units else
                                                               "USD" if "USD" in units else next(iter(units)))
            used.setdefault(label, [])
            used[label].append(f"us-gaap:{tag} [{unit}]")
            for f in units[unit]:
                if f.get("form") not in ("10-K", "10-Q", "10-K/A", "10-Q/A"):
                    continue
                key = f.get("end")
                dur_days = None
                if f.get("start"):
                    from datetime import date
                    s, e = date.fromisoformat(f["start"]), date.fromisoformat(f["end"])
                    dur_days = (e - s).days
                rec = {"val": f["val"], "filed": f.get("filed"), "form": f.get("form"),
                       "fy": f.get("fy"), "fp": f.get("fp"), "prio": prio, "tag": tag}
                if dur_days is None:            # instant (balance sheet)
                    tgt = annual if f.get("fp") == "FY" else quarterly
                elif 350 <= dur_days <= 380:
                    tgt = annual
                elif 80 <= dur_days <= 100:
                    tgt = quarterly
                else:
                    continue
                prev = tgt.setdefault(key, {}).get(label)
                # higher-priority tag wins; within a tag the latest filing wins (restatements)
                if prev is None or rec["prio"] < prev["prio"] or \
                        (rec["prio"] == prev["prio"] and (rec["filed"] or "") > (prev["filed"] or "")):
                    tgt[key][label] = rec
    def tidy(d, k):
        rows = []
        for end in sorted(d)[-k:]:
            rows.append({"period_end": end, **{lab: v["val"] for lab, v in d[end].items()}})
        return rows
    return {"ticker": ticker.upper(), "cik": cik, "entity": j.get("entityName"),
            "source": "SEC EDGAR XBRL companyfacts (as-reported, latest filing per period)",
            "retrieved_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "tags_used": used, "annual": tidy(annual, 10), "quarterly": tidy(quarterly, 12),
            "caveats": ["Quarterly Q4 is usually NOT filed as a 3-month fact: derive Q4 = FY - 9M.",
                        "Values are GAAP as-reported; provider consensus is often adjusted.",
                        "Check segment data and non-GAAP reconciliations in the filing text."]}


def html_to_text(html: str) -> str:
    html = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", html)
    html = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</tr>|</h\d>", "\n", html)
    txt = unescape(re.sub(r"<[^>]+>", " ", html))
    txt = re.sub(r"[ \t\xa0]+", " ", txt)
    return re.sub(r"\n\s*\n+", "\n\n", txt).strip()


def fetch(ticker: str, form: str, index: int) -> tuple[dict, str]:
    fl = filings(ticker, [form], index + 1)
    if len(fl) <= index:
        sys.exit(f"no {form} #{index} for {ticker}")
    f = fl[index]
    return f, html_to_text(get(f["url"]).text)


_ITEM = r"i\s?t\s?e\s?m"   # HTML often splits headings, e.g. "I tem 1A"


def risk_section(txt: str) -> str:
    """Return the longest 'Item 1A Risk Factors' body (the table-of-contents hit is short).
    Returns '' if no plausible section (>2,000 chars) is found."""
    best = ""
    for m in re.finditer(rf"(?i){_ITEM}\s*1\s?a\.?\s*[-—:]?\s*risk\s*factors", txt):
        s = m.start()
        e = re.search(rf"(?i){_ITEM}\s*(1\s?b|1\s?c|2)\.?\s", txt[s + 50:])
        body = txt[s: s + 50 + e.start()] if e else txt[s: s + 200000]
        if len(body) > len(best):
            best = body
    return best if len(best) > 2000 else ""


def riskdiff(ticker: str, form: str) -> dict:
    a_meta, a = fetch(ticker, form, 0)
    b_meta, b = fetch(ticker, form, 1)
    def norm(t: str) -> str:   # strip page-break artifacts so they don't create false diffs
        t = re.sub(r"(?i)\n\s*\d{1,3}\s*\n\s*table of contents\s*\n", " ", t)
        t = re.sub(r"(?i)table of contents", " ", t)
        return re.sub(r"\s+", " ", t)
    ra, rb = norm(risk_section(a)), norm(risk_section(b))
    _req = ra and rb
    if not _req:
        return {"current": a_meta, "prior": b_meta, "error": "Item 1A not located in one filing; "
                "read both Risk Factors sections manually."}
    sa = [s.strip() for s in re.split(r"(?<=[.!?])\s+", ra) if len(s.strip()) > 40]
    sb = [s.strip() for s in re.split(r"(?<=[.!?])\s+", rb) if len(s.strip()) > 40]
    setb, seta = set(sb), set(sa)
    added = [s for s in sa if s not in setb]
    removed = [s for s in sb if s not in seta]
    return {"current": a_meta, "prior": b_meta, "added_sentences": added[:300],
            "removed_sentences": removed[:300], "n_added": len(added), "n_removed": len(removed),
            "note": "Sentence-level diff of Item 1A. New/removed risk language is a candidate "
                    "EMERGING factor — test it with EPIC; boilerplate edits are noise."}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("filings"); a.add_argument("ticker"); a.add_argument("--forms", default="10-K,10-Q,8-K")
    a.add_argument("--n", type=int, default=20)
    a = sp.add_parser("facts"); a.add_argument("ticker"); a.add_argument("--out")
    a = sp.add_parser("profile"); a.add_argument("ticker"); a.add_argument("--out")
    a = sp.add_parser("fetch"); a.add_argument("ticker"); a.add_argument("--form", default="10-K")
    a.add_argument("--index", type=int, default=0); a.add_argument("--out")
    a = sp.add_parser("riskdiff"); a.add_argument("ticker"); a.add_argument("--form", default="10-K")
    a.add_argument("--out")
    x = p.parse_args(argv)
    out = getattr(x, "out", None)
    if x.cmd == "filings":
        print(json.dumps(filings(x.ticker, [f for f in x.forms.split(",") if f], x.n), indent=2))
    elif x.cmd == "profile":
        r = profile(x.ticker)
        s = json.dumps(r, indent=2)
        if out:
            os.makedirs(out, exist_ok=True)
            open(os.path.join(out, f"profile_{x.ticker.upper()}.json"), "w").write(s)
        print(s)
    elif x.cmd == "facts":
        r = facts(x.ticker)
        s = json.dumps(r, indent=2)
        if out:
            os.makedirs(out, exist_ok=True)
            open(os.path.join(out, f"facts_{x.ticker.upper()}.json"), "w").write(s)
            import csv
            for kind in ("annual", "quarterly"):
                rows = r[kind]
                cols = sorted({c for row in rows for c in row} - {"period_end"})
                with open(os.path.join(out, f"facts_{x.ticker.upper()}_{kind}.csv"), "w", newline="") as fh:
                    w = csv.DictWriter(fh, ["period_end"] + cols); w.writeheader(); w.writerows(rows)
            print(f"saved to {out}")
        print(s[:15000])
    elif x.cmd == "fetch":
        meta, txt = fetch(x.ticker, x.form, x.index)
        if out:
            os.makedirs(out, exist_ok=True)
            fn = os.path.join(out, f"{x.ticker.upper()}_{x.form.replace(' ', '')}_{meta['filed']}.txt")
            open(fn, "w").write(txt)
            print(json.dumps({**meta, "saved": fn, "chars": len(txt)}, indent=2))
        else:
            print(json.dumps(meta, indent=2)); print(txt[:5000])
    elif x.cmd == "riskdiff":
        r = riskdiff(x.ticker, x.form)
        s = json.dumps(r, indent=2)
        if out:
            os.makedirs(out, exist_ok=True)
            open(os.path.join(out, f"riskdiff_{x.ticker.upper()}.json"), "w").write(s)
        print(s[:15000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
