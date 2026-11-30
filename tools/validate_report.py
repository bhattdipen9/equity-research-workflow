#!/usr/bin/env python3
"""
validate_report.py — mechanical pre-publication gate for a research run folder.

Usage:  python3 tools/validate_report.py research/<TICKER>/<YYYY-MM-DD>

Exit code 0 = PASS (warnings allowed), 1 = FAIL (blocking issues). The quality-gate
skill must not mark a report final unless this passes. It checks what a machine can
check; it does NOT replace the ENTER / 10-question judgement review.

Checks (source in brackets):
  S1  required files exist                                   [workflow contract]
  S2  report metadata block: as-of date, price & date, consensus source/date,
      horizon, benchmark, rating/view, research basis       [Research Checklist]
  S3  ADViCE Level-1 sections present in order: Conclusion first, risks last [ADViCE template]
  S4  ticker in headline and within the first two sentences [ADViCE C]
  S5  price target / scenario prices in the report match calc/*.json outputs  [Examinable]
  S6  downside, base and upside scenarios each stated with a price  [ENTER R]
  S7  every [E#] citation resolves to the evidence log; Research section cites evidence [Examinable]
  S8  evidence log schema + claim types (fact / mgmt claim / third-party / our estimate) [ENTER E]
  S9  management reliance < 50% of evidence on critical factors; >=2 independent
      groups per critical factor (warn at 1, fail at 0)     [ADViCE V, ENTER T]
  S10 contradicting evidence recorded (confirmation-bias guard) [4.5, 2.3]
  S11 style: no "we think", no hype words, no false precision, view before mgmt [ADViCE style]
  S12 ENTER 13-item checklist fully answered; comms checklist score >= 32 [ENTER, Checklist card]
  S13 public-source-only disclosure if no live/primary-research evidence  [Research Guidance s.4]
  S14 differentiation: calc shows J or N above threshold, OR report is labelled a
      no-call / provisional view                             [ADViCE template Q3]
  S15 industry & competitive analysis (01_industry.md): all sections, five forces
      rated Low/Moderate/High, six PESTLE rows, six hand-offs, industry calc outputs,
      citations resolve, HHI ties to calc, no template placeholders  [CFA L1 Equities LM9]
      Blocking for runs dated on/after INDUSTRY_PHASE_FROM; a warning for older runs.
  S16 report format: the header declares 'Format: full research report (16 sections)'
      or 'Format: update note'. A full report must have the 16 numbered sections in
      order, a complete key data box and estimates table that tie to calc/key_data.json
      and calc/estimates.json, all three financial statements, a management and
      governance review, honest disclosures and no template placeholders.
      Blocking for runs dated on/after FULL_REPORT_FROM; a warning for older runs.
  S17 model of record (full reports): calc/model_export.json + calc/model_check.json from
      tools/model_bridge.py with verdict PASS; the estimates table's EPS equals the model's;
      the model's DCF value per share is shown in section 9 and its revenue in section 14.
      A research-only model is allowed only with 'Model of record: research-only — <reason>'
      in 06_model.md (warning).
  S18 company overview (01_company.md): all sections, no placeholders, citations resolve;
      calc/mix_check.json PASS with its totals shown; calc/news_coverage.json PASS, its
      independent-group count stated, every news_log id in the evidence log; in a full
      report, section 5 cites evidence and shows the segment total.
      Blocking for runs dated on/after COMPANY_PHASE_FROM; a warning for older runs.
  S19 management and governance (01_governance.md): all sections; eight areas each rated
      OK / Watch / Red flag; no placeholders; citations resolve and include the DEF 14A
      proxy; calc files for capital allocation, insider activity, accounting quality and
      guidance (or 'no guidance given'); the guidance hit rate is shown; in a full report,
      section 13 carries the same eight ratings.
      Blocking for runs dated on/after GOV_PHASE_FROM; a warning for older runs.
  S20 charts (full reports): calc/charts.json from tools/charts.py lists the five required
      exhibits (price vs benchmark, revenue and margin, estimates, scenarios, segment mix);
      each image exists, is embedded in REPORT.md as an 'Exhibit N' image, and its source
      files are unchanged since it was drawn (no stale charts); every embedded image exists.
  S21 export (full reports): calc/export.json from tools/export_report.py; the PDF and Word
      files exist and match their recorded SHA-256; the export was made from the CURRENT
      REPORT.md and charts (no stale export); the PDF has pages; the Word round trip kept
      every heading, table and image.
  S22 sum of the parts (when calc/sotp.json exists): the parts add up to the group metric
      (no 'PARTS DON'T ADD UP' flag); corporate costs are included; the SOTP value per share
      is shown in section 9 (full report) or the valuation section; a discount is explained in
      the report; the SOTP chart is embedded when it was drawn.
  S23 company report (full reports): calc/company_report.json from tools/company_report.py; the
      broker-format PDF exists and matches its SHA-256; it was built from the CURRENT REPORT.md,
      company_report.json, calc and data files, charts and publisher config (no stale build);
      the rating agrees with the report's View (no-call/provisional -> NR; a rated call -> a price
      target equal to calc/advice_target.json); every number in company_report.json traces to
      REPORT.md or thesis_log.md (or is a calc token).
      Blocking for runs dated on/after COMPANY_REPORT_FROM; a warning for older runs.
  S24 analytical tables (full reports): calc/report_tables.json from tools/report_tables.py; section 8
      shows the segment forecasts and financial summary, section 9 the DCF sensitivity grid and the
      EPS x multiple grid, all tying to the calc; the investment summary frames the key debates.
      A warning when the calc is missing; blocking when it exists and the report does not match.
"""
from __future__ import annotations

import csv
import glob
import json
import os
import re
import sys

REQ_FILES = ["00_brief.md", "02_critical_factors.md", "03_expectations.md",
             "04_evidence_log.csv", "07_valuation.md", "08_catalysts_entry.md",
             "09_red_team.md", "10_quality_gate.md", "REPORT.md"]
META_KEYS = ["As-of", "Price", "Consensus source", "Horizon", "Benchmark", "View",
             "Research basis"]
SECTIONS = [("Conclusion", "Our view"), ("Price target", "Valuation"), ("How we differ", "Where we differ"),
            ("Research", "evidence"), ("Quantif", "How much it matters"), ("Catalyst",),
            ("What could go wrong", "Risks")]          # alternatives: the plain-English headings also count
EVIDENCE_COLS = ["id", "date_accessed", "source", "location", "source_type", "claim_type",
                 "critical_factor", "finding", "direction", "independence_group", "confidence"]
SOURCE_TYPES = {"FILING", "MGMT", "THIRD_PARTY", "DATA", "MEDIA", "LIVE", "OURS"}
CLAIM_TYPES = {"FACT", "MGMT_CLAIM", "THIRD_PARTY_VIEW", "OUR_ESTIMATE"}
DIRECTIONS = {"SUPPORTS", "CONTRADICTS", "NEUTRAL"}
INDUSTRY_PHASE_FROM = "2026-11-27"         # runs before this date predate Phase 1b
INDUSTRY_SECTIONS = ["Classification", "Industry survey", "Five Forces", "moat", "PESTLE",
                     "Competitive position", "Hand-offs"]
FORCES = ["Threat of entrants", "Threat of substitutes", "Supplier power", "Customer power", "Rivalry"]
PESTLE = ["Political", "Economic", "Social", "Technological", "Legal", "Environmental"]
INDUSTRY_CALCS = {"Industry size and market share", "Herfindahl-Hirschman Index",
                  "Industry growth vs economy", "ROIC vs WACC (value creation)"}
FULL_REPORT_FROM = "2026-11-27"
COMPANY_REPORT_FROM = "2026-11-27"
COMPANY_PHASE_FROM = "2026-11-27"
GOV_PHASE_FROM = "2026-11-27"
GOV_SECTIONS = ["Ratings", "Guidance track record", "Capital allocation", "Incentives", "Insider activity",
                "Audit and accounting", "Board", "ESG", "Gaps", "Hand-offs"]
GOV_AREAS = ["Guidance track record", "Capital allocation", "Incentives", "Insider activity",
             "Audit and accounting", "Board and structure", "Management team", "ESG"]
COMPANY_SECTIONS = ["Business model", "Segments", "Revenue mix", "Concentration", "Footprint",
                    "Portfolio history", "KPIs", "What changed", "Recent developments", "Gaps", "Hand-offs"]
FULL_SECTIONS = [("Headline", "Our view"), "Key data", "Estimates", "Investment summary", "Company overview",
                 ("thesis", "evidence"), "Industry", ("Financial analysis", "Forecasts"), "Valuation", "Scenario",
                 "Catalyst", "Risk", "Management", "Financial statements", "Appendi", "Disclosure"]
KEY_DATA_ROWS = ["Market cap", "shares", "52-week", "volume", "Dividend", "Net debt", "Enterprise value"]
ESTIMATE_ROWS = [r"Revenue", r"EBITDA", r"EPS", r"P/E", r"EV\s*/\s*EBITDA"]
GOVERNANCE_TOPICS = ["guidance", "capital allocation", "incentive", "insider"]
HYPE = ["screaming buy", "poised for a break", "breakout", "revolutionary", "can't lose",
        "cannot lose", "no-brainer", "never-before-seen", "slam dunk", "to the moon",
        "guaranteed", "sure thing", "massive upside"]


class Result:
    def __init__(self):
        self.fail: list[str] = []
        self.warn: list[str] = []
        self.ok: list[str] = []

    def check(self, cond: bool, code: str, msg: str, blocking: bool = True):
        if cond:
            self.ok.append(f"{code} ok")
        elif blocking:
            self.fail.append(f"{code} FAIL: {msg}")
        else:
            self.warn.append(f"{code} WARN: {msg}")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def num_variants(x: float) -> set[str]:
    v = {f"{x:,.2f}", f"{x:.2f}", f"{x:,.0f}", f"{x:.0f}", f"{x:.1f}", f"{x:,.1f}"}
    return {s for s in v}


def contains_number(text: str, x: float) -> bool:
    """True if x appears as a standalone number (any accepted rounding), so that
    '$5.75' does not count as '75' and '174.80' does not count as '74.80'."""
    for s in num_variants(x):
        if re.search(rf"(?<![\d.,]){re.escape(s)}(?![\d]|[.,]\d)", text):
            return True
    return False


def section_text(md: str, name: str) -> str:
    """Body of the first level-2+ heading containing `name`, including its subsections
    (stops at the next heading of the same or a higher level)."""
    m = re.search(rf"(?im)^(#{{2,}})\s*[^\n]*{re.escape(name)}[^\n]*\n", md)
    if not m:
        return ""
    lvl = len(m.group(1))
    nxt = re.search(rf"(?m)^#{{1,{lvl}}}\s", md[m.end():])
    return md[m.end(): m.end() + nxt.start()] if nxt else md[m.end():]


def validate(run: str) -> Result:
    R = Result()
    for f in REQ_FILES:
        R.check(os.path.exists(os.path.join(run, f)), "S1", f"missing {f}")
    if not os.path.exists(os.path.join(run, "REPORT.md")):
        return R
    rep = read(os.path.join(run, "REPORT.md"))
    ticker = os.path.basename(os.path.dirname(os.path.abspath(run))).upper()

    # S2 metadata
    head = "\n".join(rep.splitlines()[:40])          # metadata block lives at the top
    for k in META_KEYS:
        R.check(re.search(rf"(?i)(^|[\s·|*])\W*{re.escape(k)}\s*:", head, re.M) is not None, "S2",
                f"metadata field '{k}:' missing from the header block")
    no_call = re.search(r"(?i)\bView\s*:[^\n·]*(no[- ]call|provisional|not rated|watch)", head) is not None

    # S3 sections & order
    pos = []
    for alts in SECTIONS:
        m = re.search(r"(?im)^#{2,}\s*[^\n]*(?:" + "|".join(re.escape(a) for a in alts) + ")", rep)   # not the H1 title
        R.check(m is not None, "S3", f"section heading containing '{' or '.join(alts)}' missing")
        pos.append(m.start() if m else None)
    found = [p for p in pos if p is not None]
    if pos[0] is not None:
        R.check(pos[0] == min(found), "S3", "Conclusion must be the first section")
    if pos[-1] is not None:
        R.check(pos[-1] == max(found), "S3", "'What could go wrong' must be the last ADViCE section")

    # S4 ticker placement
    h1 = re.search(r"(?m)^#\s+(.+)$", rep)
    R.check(bool(h1) and ticker in h1.group(1).upper(), "S4", f"headline must contain {ticker} and the view")
    concl = section_text(rep, "Conclusion")
    first2 = " ".join(re.split(r"(?<=[.!?])\s+", concl.strip())[:2])
    R.check(ticker in first2.upper(), "S4", f"{ticker} must appear within the first two sentences")

    # S5/S6 numbers tie to calc
    calc_files = glob.glob(os.path.join(run, "calc", "*.json"))
    R.check(bool(calc_files), "S5", "no calc/*.json outputs — numbers must come from tools/er_calc.py")
    for cf in calc_files:
        try:
            raw = json.load(open(cf))
        except Exception:  # noqa: BLE001
            R.check(False, "S5", f"unreadable calc file {cf}")
            continue
        if not (isinstance(raw, dict) and "calc" in raw and "result" in raw):
            continue                                   # an input file, not an er_calc output
        d = raw["result"]
        targets = []
        if "O_price_target" in d:
            targets.append(("base price target", d["O_price_target"]))
        if "inside_view_target" in d:
            targets.append(("relative P/E target", d["inside_view_target"]))
        for c in d.get("cases", []) if isinstance(d, dict) else []:
            targets.append((f"{c['name']} scenario", c["target"]))
        for label, val in targets:
            R.check(contains_number(rep, val), "S5",
                    f"{label} {val:,.2f} from {os.path.basename(cf)} not found in REPORT.md "
                    "(stale or hand-typed number?)")
    wcg = section_text(rep, "What could go wrong") + section_text(rep, "Scenario")
    for case in ("Downside", "Base", "Upside"):
        R.check(re.search(rf"(?is){case}[^\n]*\$?\d", wcg or rep) is not None, "S6",
                f"{case} scenario with a price not found")

    # S7/S8 evidence
    ev_path = os.path.join(run, "04_evidence_log.csv")
    ev = []
    if os.path.exists(ev_path):
        with open(ev_path, newline="", encoding="utf-8") as f:
            rd = csv.DictReader(f)
            cols = rd.fieldnames or []
            R.check(all(c in cols for c in EVIDENCE_COLS), "S8",
                    f"evidence log columns must include {EVIDENCE_COLS}")
            ev = list(rd)
        ids = {r.get("id", "").strip() for r in ev}
        for r in ev:
            R.check(r.get("source_type", "").strip() in SOURCE_TYPES, "S8",
                    f"{r.get('id')}: source_type '{r.get('source_type')}' not in {sorted(SOURCE_TYPES)}")
            R.check(r.get("claim_type", "").strip() in CLAIM_TYPES, "S8",
                    f"{r.get('id')}: claim_type '{r.get('claim_type')}' not in {sorted(CLAIM_TYPES)}")
            R.check(r.get("direction", "").strip() in DIRECTIONS, "S8",
                    f"{r.get('id')}: direction must be one of {sorted(DIRECTIONS)}")
            R.check(bool(r.get("date_accessed", "").strip()) and bool(r.get("location", "").strip()),
                    "S8", f"{r.get('id')}: date_accessed and location are mandatory")
        cited = set(re.findall(r"\[(E\d+)\]", rep))
        for c in sorted(cited):
            R.check(c in ids, "S7", f"citation [{c}] not in evidence log")
        research = section_text(rep, "Research") or section_text(rep, "evidence")
        R.check(bool(re.findall(r"\[(E\d+)\]", research)), "S7",
                "Research (evidence) section cites no evidence ids")

        # S9 reliance & independence
        cf_rows = [r for r in ev if r.get("critical_factor", "").strip().upper()
                   not in ("", "-", "N/A", "INDUSTRY", "COMPANY")]   # context tags, not factors
        if cf_rows:
            mg = sum(1 for r in cf_rows if r["source_type"].strip() == "MGMT")
            R.check(mg / len(cf_rows) < 0.5, "S9",
                    f"management is {mg}/{len(cf_rows)} of critical-factor evidence (>=50%)")
            by_cf: dict[str, set] = {}
            for r in cf_rows:
                if r["source_type"].strip() in ("MGMT", "OURS"):
                    continue
                if r["direction"].strip() == "SUPPORTS":
                    by_cf.setdefault(r["critical_factor"].strip(), set()).add(
                        r.get("independence_group", "").strip() or r["id"])
            for cf in {r["critical_factor"].strip() for r in cf_rows}:
                n = len(by_cf.get(cf, set()))
                R.check(n >= 1, "S9", f"critical factor '{cf}' has no independent supporting evidence")
                if n == 1:
                    R.check(False, "S9", f"critical factor '{cf}' has only 1 independent evidence "
                                         "chain (2+ required when critical to the call)", blocking=False)
        # S10
        R.check(any(r.get("direction", "").strip() == "CONTRADICTS" for r in ev), "S10",
                "no CONTRADICTS evidence recorded — search for disconfirming evidence", blocking=False)
        # S13
        live = any(r.get("source_type", "").strip() == "LIVE" for r in ev)
        if not live:
            R.check(re.search(r"(?i)public[- ]source[- ]only", rep) is not None, "S13",
                    "no LIVE evidence: report must disclose 'public-source-only' research basis")

    # S11 style
    low = rep.lower()
    R.check(" we think" not in low and "\nwe think" not in low, "S11",
            "'we think' — use 'we forecast' / 'we expect'", blocking=False)
    for h in HYPE:
        R.check(h not in low, "S11", f"sensational phrase '{h}'")
    fp = re.findall(r"\b\d+\.\d{2,}%", rep)
    R.check(not fp, "S11", f"false precision in percentages: {fp[:5]}", blocking=False)

    # S12 quality gate file
    qg_p = os.path.join(run, "10_quality_gate.md")
    if os.path.exists(qg_p):
        qg = read(qg_p)
        answers = re.findall(r"(?im)^\|\s*(?:Q?\d{1,2})\s*\|.*\|\s*(Yes|No|Not clear)\s*\|", qg)
        R.check(len(answers) >= 13, "S12", f"ENTER checklist: {len(answers)}/13 items answered")
        m = re.search(r"(?i)communication checklist score\s*[:=]\s*(\d+)", qg)
        R.check(bool(m), "S12", "'Communication checklist score: NN' line missing")
        if m:
            R.check(int(m.group(1)) >= 32 or no_call, "S12",
                    f"communication checklist score {m.group(1)} < 32")

    # S14 differentiation
    adv = []
    for c in calc_files:
        if "advice" in os.path.basename(c).lower():
            raw = json.load(open(c))
            if isinstance(raw, dict) and "result" in raw:
                adv.append(raw["result"])
    if adv and not no_call:
        v = adv[0].get("verdict", "")
        R.check(not v.startswith("NOT DIFFERENTIATED"), "S14",
                "calc says NOT DIFFERENTIATED but report issues a rated call — relabel as no-call/provisional")
        if "valuation (N)" in v and "forecast (J)" not in v:
            R.check(re.search(r"(?i)re-?rating rationale\s*:", rep) is not None, "S14",
                    "valuation-only call (~85% of such calls fail): add a 'Re-rating rationale:' naming "
                    "the inflection (cycle turn, life-cycle shift, transformation) and its evidence, or "
                    "downgrade to provisional")
    elif not adv and not no_call:
        R.check(False, "S14", "no calc/advice*.json — run er_calc.py advice-target for the FaVeS table")

    check_industry(R, run, calc_files, {r.get("id", "").strip() for r in ev})
    is_full = check_format(R, run, rep, calc_files)
    if is_full:
        check_model(R, run, rep, calc_files)
    check_company(R, run, rep, calc_files, {r.get("id", "").strip() for r in ev}, bool(is_full))
    check_governance(R, run, rep, calc_files, ev, bool(is_full))
    if is_full:
        check_charts(R, run, rep, calc_files)
        check_export(R, run, calc_files)
        check_company_report(R, run, calc_files, no_call)
        check_tables(R, rep, calc_files)
    check_sotp(R, run, rep, calc_files, bool(is_full))
    return R


def check_sotp(R: Result, run: str, rep: str, calc_files: list[str], is_full: bool) -> None:
    """S22 — sum of the parts, when one was run."""
    d = _calc(calc_files, "Sum of the parts")
    if d is None:
        return
    flags = " ".join(d.get("flags", []))
    R.check("DON'T ADD UP" not in flags, "S22",
            "SOTP parts don't add up to the group metric — reconcile segments + corporate first")
    R.check("NO CORPORATE" not in flags, "S22", "SOTP values segments before corporate costs")
    where = h2_text(rep, 9) if is_full else rep
    R.check(contains_number(where, d["per_share"]), "S22",
            f"SOTP value per share {d['per_share']:,.2f} from calc/sotp.json not shown "
            + ("in section 9" if is_full else "in the report"))
    if d.get("discount"):
        R.check(re.search(r"(?i)discount", where) is not None, "S22",
                "a SOTP discount was applied but the report doesn't explain it")
    man = _calc(calc_files, "Charts")
    if man and any(c["id"] == "sotp" for c in man.get("charts", [])):
        R.check("charts/sotp.png" in rep, "S22", "the SOTP chart was drawn but is not embedded")


def check_export(R: Result, run: str, calc_files: list[str]) -> None:
    """S21 — the PDF and Word deliverables match the current report."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= FULL_REPORT_FROM
    ex = _calc(calc_files, "Report export")
    if ex is None:
        R.check(False, "S21", "calc/export.json missing — run tools/export_report.py --run <run>", blocking)
        return
    R.check(ex.get("report_sha256") == _sha256(os.path.join(run, "REPORT.md")), "S21",
            "the PDF/Word export is stale: REPORT.md changed after export — re-run tools/export_report.py",
            blocking)
    for im in ex.get("images", []):
        ip = os.path.join(run, im["path"])
        R.check(os.path.exists(ip) and _sha256(ip) == im["sha256"], "S21",
                f"the export is stale: {im['path']} changed after export", blocking)
    fmts = {o["format"]: o for o in ex.get("outputs", [])}
    for f in ("pdf", "docx"):
        o = fmts.get(f)
        if o is None:
            R.check(False, "S21", f"no {f.upper()} in the export", blocking)
            continue
        op = os.path.join(run, o["file"])
        R.check(os.path.exists(op) and _sha256(op) == o["sha256"], "S21",
                f"{o['file']} is missing or was modified after export", blocking)
    if "pdf" in fmts:
        R.check(fmts["pdf"].get("pages", 0) > 0, "S21", "the PDF has no pages", blocking)
    if "docx" in fmts:
        R.check(bool(fmts["docx"].get("roundtrip")), "S21", "Word round-trip check not recorded", blocking)


def check_company_report(R: Result, run: str, calc_files: list[str], no_call: bool) -> None:
    """S23 — the broker-format company report matches the current research."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= COMPANY_REPORT_FROM
    cr = _calc(calc_files, "Company report")
    if cr is None:
        R.check(False, "S23", "calc/company_report.json missing — fill company_report.json and run "
                "tools/company_report.py --run <run>", blocking)
        return
    pdf = os.path.join(run, cr.get("pdf", ""))
    R.check(os.path.exists(pdf) and _sha256(pdf) == cr.get("pdf_sha256"), "S23",
            f"{cr.get('pdf')} is missing or was modified after it was built", blocking)
    R.check(cr.get("pages", 0) > 0, "S23", "the company report PDF has no pages", blocking)
    for rel, sha in (cr.get("inputs") or {}).items():
        p = os.path.join(run, rel)
        R.check(os.path.exists(p) and _sha256(p) == sha, "S23",
                f"the company report is stale: {rel} changed after it was built — re-run tools/company_report.py",
                blocking)
    for need in ("REPORT.md", "company_report.json"):
        R.check(need in (cr.get("inputs") or {}), "S23", f"the company report build did not record {need}", blocking)
    pub = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "config", "publisher.json")
    if os.path.exists(pub):
        R.check(_sha256(pub) == cr.get("publisher_sha256"), "S23",
                "the company report is stale: config/publisher.json changed after it was built", blocking)
    rating = cr.get("rating")
    if no_call:
        R.check(rating == "NR" and cr.get("price_target") is None, "S23",
                "the report is a no-call/provisional view, so the company report must be Not Rated with no target",
                blocking)
    else:
        adv = _calc(calc_files, "ADViCE price-target table") or {}
        R.check(rating in ("Buy", "Hold", "Sell"), "S23", "a rated report needs a Buy/Hold/Sell company report",
                blocking)
        if "O_price_target" in adv:
            R.check(abs((cr.get("price_target") or 0) - adv["O_price_target"]) < 0.005, "S23",
                    "company report price target differs from calc/advice_target.json", blocking)
    sp = os.path.join(run, "company_report.json")
    if os.path.exists(sp):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import company_report as CR
        spec = json.load(open(sp))
        corpus = CR.corpus_for(run)
        bad = sorted({u for t in CR.spec_texts(spec) for u in CR.untraced_numbers(t, corpus)})
        R.check(not bad, "S23", f"numbers in company_report.json not in REPORT.md or thesis_log.md: {bad}", blocking)


REQUIRED_CHARTS = ["price_vs_benchmark", "revenue_margin", "estimates", "scenarios", "segment_mix"]


def _sha256(path: str) -> str:
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def check_charts(R: Result, run: str, rep: str, calc_files: list[str]) -> None:
    """S20 — standard exhibits exist, are embedded, and are not stale."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= FULL_REPORT_FROM
    embedded = re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", rep)
    for alt, path in embedded:
        R.check(os.path.exists(os.path.join(run, path)), "S20", f"embedded image {path} does not exist", blocking)
        R.check(alt.strip().lower().startswith("exhibit"), "S20",
                f"image {path} needs alt text starting 'Exhibit N: …'", blocking)
    man = _calc(calc_files, "Charts")
    if man is None:
        R.check(False, "S20", "calc/charts.json missing — run tools/charts.py --run <run>", blocking)
        return
    byid = {c["id"]: c for c in man.get("charts", [])}
    paths = {p for _, p in embedded}
    for cid in REQUIRED_CHARTS:
        c = byid.get(cid)
        if c is None:
            why = next((s["reason"] for s in man.get("skipped", []) if s["id"] == cid), "not drawn")
            R.check(False, "S20", f"required chart '{cid}' missing ({why})", blocking)
            continue
        R.check(c["file"] in paths, "S20", f"required chart {c['file']} is not embedded in REPORT.md", blocking)
    for c in man.get("charts", []):
        f = os.path.join(run, c["file"])
        if not os.path.exists(f):
            R.check(False, "S20", f"chart file {c['file']} missing", blocking)
            continue
        for src in c.get("sources", []):
            sp = os.path.join(run, src["path"])
            R.check(os.path.exists(sp) and _sha256(sp) == src["sha256"], "S20",
                    f"chart {c['id']} is stale: {src['path']} changed after it was drawn — re-run tools/charts.py",
                    blocking)


def _ratings(text: str) -> dict:
    out = {}
    for area in GOV_AREAS:
        m = re.search(rf"(?im)^\|\s*[^|\n]*{re.escape(area)}[^|\n]*\|\s*(red flag|watch|ok)\b", text)
        out[area] = m.group(1).lower() if m else None
    return out


def check_tables(R: Result, rep: str, calc_files: list[str]) -> None:
    """S24 — the analytical tables of a full report tie to calc/report_tables.json."""
    t = _calc(calc_files, "Report tables")
    if t is None:
        R.check(False, "S24", "calc/report_tables.json missing — run tools/report_tables.py and copy "
                              "calc/report_tables.md into sections 8 and 9", blocking=False)
        return
    s8, s9 = h2_text(rep, 8), h2_text(rep, 9) + h2_text(rep, 10)
    ys = [str(y) for y in t["years"]]
    fy = next((y for y in ys if t["labels"][ys.index(y)].endswith("E")), ys[-1])
    for seg in t["segment_forecasts"]["segments"]:
        v = seg["revenue"].get(fy)
        if v is not None:
            R.check(contains_number(s8, v), "S24",
                    f"section 8: {seg['name']} revenue {fy} ({v:,.0f}) from calc/report_tables.json not shown")
    fcf = t["financial_summary"]["years"][fy]["fcf"]
    if fcf is not None:
        R.check(contains_number(s8, fcf), "S24", f"section 8: financial summary (FCF {fy} {fcf:,.0f}) not shown")
    g = t.get("dcf_sensitivity") or {}
    if g.get("value_per_share"):
        for val in (g["value_per_share"][0][0], g["value_per_share"][-1][-1]):
            R.check(contains_number(s9, val), "S24",
                    f"section 9: DCF sensitivity grid value {val:,.2f} not shown")
    vg = t.get("value_grid")
    if vg and len(vg["values"]) > 1:
        val = vg["values"][1][0]
        R.check(contains_number(s9, val), "S24", f"sections 9-10: EPS x multiple grid value {val:,.2f} not shown")
    R.check(re.search(r"(?im)^#{2,4}\s*[^\n]*key debates", rep) is not None, "S24",
            "no 'Key debates' heading: frame the 2-3 questions the market is arguing about, with our answer")


def check_governance(R: Result, run: str, rep: str, calc_files: list[str], ev: list[dict],
                     is_full: bool) -> None:
    """S19 — Phase 1c management and governance."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= GOV_PHASE_FROM
    p = os.path.join(run, "01_governance.md")
    if not os.path.exists(p):
        R.check(False, "S19", "missing 01_governance.md (Phase 1c, skill er-governance)", blocking)
        return
    md = read(p)
    for sec in GOV_SECTIONS:
        R.check(re.search(rf"(?im)^#+\s*[^\n]*{re.escape(sec)}", md) is not None, "S19",
                f"01_governance.md: section heading containing '{sec}' missing", blocking)
    R.check(re.search(r"\{[^}\n]{0,60}\}", md) is None, "S19",
            "01_governance.md still contains template placeholders like {…}", blocking)
    rt = _ratings(section_text(md, "Ratings"))
    for area, r in rt.items():
        R.check(r is not None, "S19", f"governance rating for '{area}' missing (OK / Watch / Red flag)", blocking)
    ids = {r.get("id", "").strip(): r for r in ev}
    cited = set(re.findall(r"\[(E\d+)\]", md))
    R.check(len(cited) >= 5, "S19", f"01_governance.md cites only {len(cited)} evidence ids", blocking)
    for c in sorted(cited):
        R.check(c in ids, "S19", f"01_governance.md citation [{c}] not in evidence log", blocking)
    proxy = [c for c in cited if c in ids and re.search(r"(?i)def ?14a|proxy",
                                                        ids[c].get("source", "") + " " + ids[c].get("location", ""))]
    R.check(bool(proxy), "S19", "the DEF 14A proxy statement is not cited (incentives, board)", blocking)
    for title, f in (("Capital allocation", "capital-allocation"), ("Insider activity", "insider-summary"),
                     ("Accounting quality", "accounting-quality")):
        R.check(_calc(calc_files, title) is not None, "S19", f"calc for {title.lower()} missing — run er_calc.py {f}",
                blocking)
    g = _calc(calc_files, "Guidance track record")
    if g is None:
        R.check(re.search(r"(?i)no guidance given", md) is not None, "S19",
                "calc/guidance_track.json missing and 'no guidance given' not stated", blocking)
    elif g.get("hit_rate") is not None:
        R.check(contains_number(section_text(md, "Guidance track record"), g["hit_rate"] * 100), "S19",
                f"guidance hit rate {g['hit_rate']:.0%} from calc not shown in section 2", blocking)
    if is_full:
        r13 = _ratings(h2_text(rep, 13))
        for area, r in rt.items():
            R.check(r13.get(area) == r, "S19",
                    f"report section 13 rating for '{area}' ({r13.get(area)}) differs from 01_governance.md ({r})",
                    blocking)


def check_company(R: Result, run: str, rep: str, calc_files: list[str], ev_ids: set[str],
                  is_full: bool) -> None:
    """S18 — Phase 1a company overview."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= COMPANY_PHASE_FROM
    p = os.path.join(run, "01_company.md")
    if not os.path.exists(p):
        R.check(False, "S18", "missing 01_company.md (Phase 1a, skill er-company-overview)", blocking)
        return
    md = read(p)
    for sec in COMPANY_SECTIONS:
        R.check(re.search(rf"(?im)^#+\s*[^\n]*{re.escape(sec)}", md) is not None, "S18",
                f"01_company.md: section heading containing '{sec}' missing", blocking)
    R.check(re.search(r"\{[^}\n]{0,60}\}", md) is None, "S18",
            "01_company.md still contains template placeholders like {…}", blocking)
    cited = set(re.findall(r"\[(E\d+)\]", md))
    R.check(len(cited) >= 5, "S18", f"01_company.md cites only {len(cited)} evidence ids", blocking)
    for c in sorted(cited):
        R.check(c in ev_ids, "S18", f"01_company.md citation [{c}] not in evidence log", blocking)
    mix = _calc(calc_files, "Mix check")
    R.check(mix is not None and mix.get("verdict") == "PASS", "S18",
            "calc/mix_check.json missing or FAIL — segment and mix tables must add up", blocking)
    seg_total = None
    for t in (mix or {}).get("tables", []):
        if t["unit"] == "value":
            seg_total = seg_total or t["total"]
            R.check(contains_number(md, t["total"]), "S18",
                    f"mix table '{t['name']}' total {t['total']:,.1f} not shown in 01_company.md", blocking)
    nc = _calc(calc_files, "News coverage")
    R.check(nc is not None and nc.get("verdict") == "PASS", "S18",
            "calc/news_coverage.json missing or FAIL — run er_calc.py news-coverage", blocking)
    if nc:
        m = re.search(r"(?i)independent groups\s*:\s*(\d+)", md)
        R.check(bool(m) and int(m.group(1)) == nc["independent_groups"], "S18",
                f"01_company.md must state 'Independent groups: {nc['independent_groups']}' (calc)", blocking)
    nl = os.path.join(run, "01_data", "news_log.csv")
    if os.path.exists(nl):
        with open(nl, newline="", encoding="utf-8") as f:
            ids = [r.get("id", "").strip() for r in csv.DictReader(f)]
        missing = [i for i in ids if i not in ev_ids]
        R.check(not missing, "S18", f"news_log ids not in the evidence log: {missing[:5]}", blocking)
    else:
        R.check(False, "S18", "missing 01_data/news_log.csv", blocking)
    if is_full:
        s5 = h2_text(rep, 5)
        R.check(bool(re.search(r"\[E\d+\]", s5)), "S18", "report section 5 cites no evidence", blocking)
        if seg_total is not None:
            R.check(contains_number(s5, seg_total), "S18",
                    f"report section 5 does not show the segment total {seg_total:,.1f}", blocking)


MODEL_GATES = ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10")


def check_model(R: Result, run: str, rep: str, calc_files: list[str]) -> None:
    """S17 — one forecast: the Excel model of record ties into the full report."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= FULL_REPORT_FROM
    ex = _calc(calc_files, "Model export")
    mc = _calc(calc_files, "Model check")
    if ex is None:
        m6 = os.path.join(run, "06_model.md")
        waiver = os.path.exists(m6) and re.search(r"(?i)model of record\s*:\s*research[- ]only\s*[—-]\s*\S",
                                                  read(m6))
        R.check(False, "S17", "no calc/model_export.json — export the Excel model of record with "
                              "tools/model_bridge.py (or record 'Model of record: research-only — <reason>' "
                              "in 06_model.md)", blocking=blocking and not waiver)
        return
    R.check(mc is not None and mc.get("verdict") == "PASS", "S17",
            "calc/model_check.json missing or not PASS — run model_bridge.py check and fix the failed gates",
            blocking)
    if mc and mc.get("model", {}).get("sha256") != ex["source"]["sha256"]:
        R.check(False, "S17", "model_check.json was run on a different model version than model_export.json",
                blocking)
    if mc:
        codes = {g.get("gate", "").split()[0] for g in mc.get("gates", [])}
        missing = [g for g in MODEL_GATES if g not in codes]
        R.check(not missing, "S17", f"model_check.json lacks gates {', '.join(missing)} — re-run "
                                    "model_bridge.py check with the current bridge", blocking)
        sp = os.path.join(run, "calc", "scenarios.json")
        if os.path.exists(sp):
            R.check(mc.get("scenarios_sha256") == _sha256(sp), "S17",
                    "calc/scenarios.json changed after the model check (G8) — re-run model_bridge.py check",
                    blocking)
    xl = (ex.get("archive") or {}).get("xlsx")
    xp = os.path.join(run, xl["path"]) if xl else None
    R.check(bool(xp) and os.path.exists(xp) and _sha256(xp) == ex["source"]["sha256"], "S17",
            "the model of record is not archived in 06_model/ (or the copy differs) — re-run "
            "model_bridge.py export", blocking)
    e = _calc(calc_files, "Estimates table")
    key = "is_aeps" if (e or {}).get("eps_basis", (mc or {}).get("eps_basis", "adjusted")) == "adjusted" \
        else "is_eps"
    eps_line = ex["statements"]["income_statement"].get(key, {}).get("values", {})
    if e:
        for y in e.get("years", []):
            yr = re.search(r"(\d{4})", y["label"])
            mv = eps_line.get(yr.group(1)) if yr else None
            if mv is None or y.get("eps_ours") is None:
                continue
            R.check(abs(y["eps_ours"] / mv - 1) < 0.001, "S17",
                    f"estimates {y['label']} EPS {y['eps_ours']} differs from the model of record ({mv:.3f}) — "
                    "a second forecast exists", blocking)
    dcf = ex.get("valuation", {}).get("t_px", {}).get("value")
    if dcf is not None:
        R.check(contains_number(h2_text(rep, 9), dcf), "S17",
                f"model DCF value per share {dcf:,.2f} not shown in section 9 (cross-check)", blocking)
    revl = ex["statements"]["income_statement"].get("rev_tot", {}).get("values", {})
    fs = h2_text(rep, 14)
    for y in (ex["historical_years"][-1:] + ex["forecast_years"][:1]):
        v = revl.get(str(y))
        if v is not None:
            R.check(contains_number(fs, v), "S17",
                    f"section 14: revenue {y} ({v:,.1f}) from the model of record not found", blocking)


def h2_text(md: str, n: int) -> str:
    """Text of the numbered section '## n. ...' up to the next level-1/2 heading."""
    m = re.search(rf"(?ims)^##\s*{n}\.\s[^\n]*\n(.*?)(?=^#{{1,2}}\s|\Z)", md)
    return m.group(1) if m else ""


def _calc(calc_files: list[str], title: str):
    for cf in calc_files:
        try:
            raw = json.load(open(cf))
        except Exception:  # noqa: BLE001
            continue
        if isinstance(raw, dict) and raw.get("calc") == title:
            return raw["result"]
    return None


def check_format(R: Result, run: str, rep: str, calc_files: list[str]) -> None:
    """S16 — report format: full 16-section report or ADViCE update note."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= FULL_REPORT_FROM
    head = "\n".join(rep.splitlines()[:40])
    m = re.search(r"(?im)^\W*Format\s*:\s*(.+)$", head)
    if not m:
        R.check(False, "S16", "header must declare 'Format: full research report (16 sections)' or "
                              "'Format: update note'", blocking)
        return False
    fmt = m.group(1).lower()
    if "update note" in fmt:
        R.ok.append("S16 ok")
        return False
    R.check("full" in fmt, "S16", f"unknown report format '{m.group(1).strip()}'", blocking)
    # sections, numbered and in order
    last = -1
    for i, kw in enumerate(FULL_SECTIONS, start=1):
        alts = kw if isinstance(kw, tuple) else (kw,)
        hm = re.search(rf"(?im)^##\s*{i}\.\s[^\n]*(?:" + "|".join(re.escape(a) for a in alts) + ")", rep)
        kw = " or ".join(alts)
        R.check(hm is not None, "S16", f"section '## {i}. …{kw}…' missing", blocking)
        if hm:
            R.check(hm.start() > last, "S16", f"section {i} ({kw}) out of order", blocking)
            last = hm.start()
    R.check(re.search(r"\{[^}\n]{0,60}\}", rep) is None, "S16",
            "REPORT.md still contains template placeholders like {…}", blocking)
    # 2. key data box
    kd = h2_text(rep, 2)
    for row in KEY_DATA_ROWS:
        rm = re.search(rf"(?im)^\|[^|\n]*{re.escape(row)}[^|\n]*\|\s*([^|\n]*)\|", kd)
        R.check(bool(rm) and rm.group(1).strip() not in ("", "-"), "S16",
                f"key data: '{row}' row missing or empty (write 'gap: …' if unavailable)", blocking)
    k = _calc(calc_files, "Key data box")
    R.check(k is not None, "S16", "calc/key_data.json missing — run er_calc.py key-data", blocking)
    if k:
        for key, label in (("market_cap", "market cap"), ("enterprise_value", "enterprise value")):
            R.check(contains_number(kd, k[key]), "S16",
                    f"key data {label} {k[key]:,.1f} from calc not found in section 2", blocking)
    # 3. estimates table
    es = h2_text(rep, 3)
    for row in ESTIMATE_ROWS:
        R.check(re.search(rf"(?im)^\|[^|\n]*{row}", es) is not None, "S16",
                f"estimates: row matching '{row}' missing", blocking)
    hdr = next((ln for ln in es.splitlines() if ln.startswith("|")), "")
    R.check("consensus" in hdr.lower(), "S16", "estimates: no consensus column", blocking)
    R.check(len(set(re.findall(r"(?i)\b(?:FY)?(\d{2,4})\s*E\b", hdr))) >= 2, "S16",
            "estimates: fewer than 2 forecast years (columns like FY2027E)", blocking)
    e = _calc(calc_files, "Estimates table")
    R.check(e is not None, "S16", "calc/estimates.json missing — run er_calc.py estimates", blocking)
    if e:
        for y in e.get("years", []):
            for side in ("ours", "consensus"):
                v = y.get(f"pe_{side}")
                if v is not None:
                    R.check(contains_number(es, v), "S16",
                            f"estimates: {y['label']} P/E ({side}) {v:.2f} from calc not in section 3", blocking)
    # 13. management and governance
    mg = h2_text(rep, 13).lower()
    for t in GOVERNANCE_TOPICS:
        R.check(t in mg, "S16", f"management and governance: '{t}' not addressed (or stated as a gap)",
                blocking)
    # 14. financial statements
    fs = h2_text(rep, 14)
    for st in ("Income statement", "Balance sheet", "Cash flow"):
        sm = re.search(rf"(?ims)^###\s*[^\n]*{st}[^\n]*\n(.*?)(?=^#{{1,3}}\s|\Z)", fs)
        R.check(bool(sm) and re.search(r"(?m)^\|.*\d", sm.group(1)) is not None, "S16",
                f"financial statements: '{st}' table missing", blocking)
    # 16. disclosures — honest, not imitation boilerplate
    di = h2_text(rep, 16).lower()
    for t, msg in (("not personalised", "say it is not personalised investment advice"),
                   ("certif", "state the analyst-certification position"),
                   ("conflict", "state conflicts"), ("rating", "address ratings distribution / history")):
        R.check(t in di or (t == "not personalised" and "not investment advice" in di), "S16",
                f"disclosures: {msg}", blocking)
    R.check("hereby certif" not in di, "S16",
            "disclosures: no analyst certified this report — remove the certification language", blocking)
    return True


def check_industry(R: Result, run: str, calc_files: list[str], ev_ids: set[str]) -> None:
    """S15 — Phase 1b industry & competitive analysis (CFA L1 Equities LM9)."""
    date = os.path.basename(os.path.abspath(run))
    blocking = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", date)) and date >= INDUSTRY_PHASE_FROM
    p = os.path.join(run, "01_industry.md")
    if not os.path.exists(p):
        R.check(False, "S15", "missing 01_industry.md (Phase 1b, skill er-industry-analysis)", blocking)
        return
    md = read(p)
    for sec in INDUSTRY_SECTIONS:
        R.check(re.search(rf"(?im)^#+\s*[^\n]*{re.escape(sec)}", md) is not None, "S15",
                f"01_industry.md: section heading containing '{sec}' missing", blocking)
    R.check(re.search(r"\{[^}\n]{0,40}\}", md) is None, "S15",
            "01_industry.md still contains template placeholders like {…}", blocking)
    for f in FORCES:
        row = re.search(rf"(?im)^\|\s*{re.escape(f)}\s*\|\s*([^|]*)\|", md)
        ok = bool(row) and re.search(r"(?i)\b(low|moderate|high)\b", row.group(1)) is not None
        R.check(ok, "S15", f"Five Forces: '{f}' not rated Low / Moderate / High", blocking)
    for f in PESTLE:
        row = re.search(rf"(?im)^\|\s*{re.escape(f)}\s*\|\s*([^|]*)\|", md)
        R.check(bool(row) and len(row.group(1).strip()) > 3, "S15",
                f"PESTLE: '{f}' row missing or has no specific item", blocking)
    ho = section_text(md, "Hand-offs")
    items = [n for n, body in re.findall(r"(?m)^\s*([1-6])\.\s+(\S.{10,})$", ho)
             if "{" not in body and not re.search(r":\s*(…|\.\.\.)?\s*$", body)]
    R.check(len(set(items)) >= 6, "S15", f"hand-offs: {len(set(items))}/6 written", blocking)
    cited = set(re.findall(r"\[(E\d+)\]", md))
    R.check(bool(cited), "S15", "01_industry.md cites no evidence ids", blocking)
    for c in sorted(cited):
        R.check(c in ev_ids, "S15", f"01_industry.md citation [{c}] not in evidence log", blocking)
    found = {}
    for cf in calc_files:
        try:
            raw = json.load(open(cf))
        except Exception:  # noqa: BLE001
            continue
        if isinstance(raw, dict) and raw.get("calc") in INDUSTRY_CALCS:
            found[raw["calc"]] = raw["result"]
    R.check(bool(found), "S15", "no industry calc outputs (market-share / hhi / industry-growth / "
                                "roic-spread) in calc/", blocking)
    if found and len(found) < 3:
        R.check(False, "S15", f"only {len(found)} of 4 industry calcs saved — record the others as data "
                              "gaps in section 7", blocking=False)
    h = found.get("Herfindahl-Hirschman Index")
    if h:
        R.check(contains_number(md, h["hhi"]), "S15",
                f"HHI {h['hhi']:,.2f} from calc not found in 01_industry.md", blocking)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    R = validate(sys.argv[1])
    for w in R.warn:
        print(w)
    for f in R.fail:
        print(f)
    print(f"\n{len(R.ok)} checks ok, {len(R.warn)} warnings, {len(R.fail)} blocking failures")
    print("RESULT:", "PASS" if not R.fail else "FAIL")
    sys.exit(0 if not R.fail else 1)


if __name__ == "__main__":
    main()
