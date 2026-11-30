#!/usr/bin/env python3
"""
company_report.py — the final deliverable: a broker-format ("sell-side style") company report.

Usage
  python3 tools/company_report.py --run research/<TICKER>/<date> [--preview DIR]
  python3 tools/company_report.py --run research/<TICKER>/<date> --check     # trace the spec only, no PDF

Inputs (nothing is retyped: every number is read from a file or traced to the audited REPORT.md)
  config/publisher.json        masthead: house name, analyst, country (never a real broker's name)
  <run>/company_report.json    front-page prose written by the report writer (from
                               templates/company_report.json): rating (NR/Buy/Hold/Sell), headline, lede,
                               3-5 bullets, key risks, scenario note, rating history, disclosure texts,
                               optional chart source labels and cosmetic text replacements
  <run>/REPORT.md              the validated 16-section report: sections 4-15 become the body
  <run>/calc/*.json            key_data, estimates, scenarios, advice_target, model_export, peer_multiples
  <run>/01_data/snapshot_<T>.json, 01_data/price_1y.csv (market_data.py prices <T> --out <run>/01_data)
  <run>/04_evidence_log.csv    cited rows go to the sources appendix

Prose may use {tokens} filled from calc files (see TOKENS below). Any other number in the prose must
already appear in REPORT.md or research/<T>/thesis_log.md; untraced numbers stop the build.

Outputs
  <run>/<Company> (<T>) - Company Report <as-of date>.pdf
  <run>/company_report/report.html, company_report/charts/*.png, company_report/price_1y.png
  <run>/calc/company_report.json  (calc "Company report"): SHA-256 of every input and the PDF; the
                                  validator (S23) fails a stale or untraced build.
Layout: page 1 masthead, title, rating box, lede, key points, Exhibit 1 estimates, Exhibit 2 scenario
values, key risks, sidebar with stock data, 12-month price chart and performance, analyst and research
basis; then the body with numbered exhibits and superscript references; a sources appendix; and an
Important Disclosures page that never claims a certification or registration that did not happen.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PUBLISHER = os.path.join(ROOT, "config", "publisher.json")
RATINGS = ("NR", "Buy", "Hold", "Sell")
EXCHANGES = {"NMS": "Nasdaq", "NGM": "Nasdaq", "NCM": "Nasdaq", "NYQ": "NYSE", "ASE": "NYSE American",
             "PCX": "NYSE Arca", "BTS": "Cboe BZX"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]
# Workflow vocabulary a client reader should not see (generic; run-specific ones go in the spec)
JARGON = [(r"### How we differ \(FaVeS\)", "### How we differ from consensus"), (r"\| FaVeS element \|", "| Element |"),
          (r" \(EPIC \d+, critical\)", ""), (r"\bMagic Number\b", "materiality threshold"),
          (r"the model of record's", "our model's"), (r"\bmodel of record\b", "our model"), (r" \(PASS\)", ""),
          (r"\*\*Grade:\*\*", "**Our view:**"), (r"Red-team review and responses", "Independent review of this report"),
          (r"The independent red team", "An independent adversarial review"), (r"\s*\((?:bridge )?gate G\d+(?: PASS)?\)", ""),
          (r" \(ties: G\d+\)", ""), (r"Red-team points still open", "Open review points"),
          (r"The red team's stress case", "A severe stress case"), (r"Red-team stress case", "Severe stress case"),
          (r"\*\*Upside risk to a no-call:\*\*", "**Upside risk:**"), (r"the our model", "our model")]
FILE_REF = r"(?:calc|01_data|06_model)/[\w*/.-]+\.\w+|(?:0\d|1\d)_[a-z_]+\.md(?: §\d+)?|REPORT\.md"
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")


class BuildError(RuntimeError):
    pass


# --------------------------------------------------------------------------- pure helpers (tested)
def numbers(text: str) -> list[str]:
    return [m.group(0) for m in NUM.finditer(text)]


def _val(tok: str) -> float | None:
    try:
        return float(tok.replace(",", ""))
    except ValueError:
        return None


def untraced_numbers(text: str, corpus: str) -> list[str]:
    """Numbers in `text` ({tokens} removed) that do not appear anywhere in `corpus`."""
    have = {_val(t) for t in numbers(corpus)}
    text = re.sub(r"\{[a-z_0-9]+\}", " ", text)
    return sorted({t for t in numbers(text) if _val(t) not in have}, key=lambda s: (len(s), s))


def fill(text: str, tokens: dict) -> tuple[str, list[str]]:
    missing = []

    def rep(m):
        k = m.group(1)
        if k not in tokens:
            missing.append(k)
            return m.group(0)
        return str(tokens[k])
    return re.sub(r"\{([a-z_0-9]+)\}", rep, text), missing


def spec_texts(spec: dict) -> list[str]:
    """Every prose string in the spec that reaches the page (for tracing)."""
    out = [spec.get(k, "") or "" for k in ("headline", "lede", "key_risks", "scenario_note", "research_basis",
                                             "valuation_methodology", "risks_to_value", "information_basis",
                                             "sector_line", "conflicts_extra")]
    out += [b.get("title", "") + " " + b.get("text", "") for b in spec.get("bullets", [])]
    out += [" ".join(str(v) for v in r.values()) for r in spec.get("rating_history", [])]
    out += [str(v) for v in (spec.get("chart_sources") or {}).values()]
    out += [b for _, b in spec.get("replacements", [])]
    return [t for t in out if t]


def fmt(x, d=2, pre="", suf=""):
    s = f"{pre}{abs(x):,.{d}f}{suf}"
    return ("−" + s) if x < 0 else s


def pct(x, d=1, sign=True):
    x = round(x * 100, d) / 100 or 0.0          # no "−0.0%"
    s = f"{x * 100:+.{d}f}%" if sign else f"{x * 100:.{d}f}%"
    return s.replace("-", "−")


def long_date(iso: str) -> str:
    d = dt.date.fromisoformat(iso[:10])
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def transform_body(md: str, replacements: list, evidence: dict) -> dict:
    """REPORT.md sections 4-15 -> client-facing markdown with exhibit numbers and superscript references."""
    s4 = re.search(r"(?m)^## 4\. ", md)
    s16 = re.search(r"(?m)^## 16\. ", md)
    if not s4 or not s16:
        raise BuildError("REPORT.md must be the 16-section format (sections '## 4.' and '## 16.' not found)")
    body = md[s4.start():s16.start()]
    # sub-sections marked "(for the author)" are working notes for the user, not for a client reader
    body = re.sub(r"(?ms)^###[^\n]*\(for the author\)[^\n]*\n.*?(?=^#{2,3} |\Z)", "", body)
    body = re.sub(r"(?m)^# (Front page|Body|Back matter)\s*$", "", body)
    body = re.sub(r"(?m)^---\s*$", "", body)
    body = re.sub(r"(?m)^(#{2,3}) \d+\. ", r"\1 ", body)
    body = body.replace("## Investment thesis in detail: research on the critical factors",
                        "## Investment thesis: the critical factors")
    body = body.replace("## Valuation and price target", "## Valuation")
    for a, b in JARGON:
        body = re.sub(a, b, body)
    for a, b in replacements:
        body = body.replace(a, b)
    refs, ref_ids = [], {}

    def refmark(key):
        if key not in ref_ids:
            ref_ids[key] = len(ref_ids) + 1
            refs.append(key)
        return f"<sup class='r'>{ref_ids[key]}</sup>"

    def paren(m):
        inner = m.group(1)
        toks = re.findall(FILE_REF, inner)
        rest = re.sub(FILE_REF, "", inner)
        rest = re.sub(r"(?:^|[;,])\s*(?=[;,]|$)", "", rest).strip(" ;,")
        return (f" ({rest})" if rest else "") + "".join(refmark(t) for t in toks)
    body = re.sub(r"\s*\(([^()]*(?:" + FILE_REF + r")[^()]*)\)", paren, body)
    body = re.sub(FILE_REF, lambda m: refmark(m.group(0)), body)
    body = re.sub(r"\s*\((?:PASS|FAIL|OK)\)(?=<sup)", "", body)   # left over once file paths become references
    used_e = []

    def emark(m):
        ids = re.findall(r"E\d+", m.group(0))
        for i in ids:
            if i not in used_e:
                used_e.append(i)
        return "<sup class='e'>" + ",".join(i[1:] for i in ids) + "</sup>"
    body = re.sub(r"(?:\[E\d+\])+", emark, body)
    body = re.sub(r"</sup>\s*(?=<sup class='[re]'>)", "</sup><sup class='r'>,</sup>", body)
    n, out, lines, heading, images = 2, [], body.split("\n"), "", []
    for i, ln in enumerate(lines):
        if ln.startswith("#"):
            heading = re.sub(r"<sup[^>]*>.*?</sup>", "", re.sub(r"^#+\s*", "", ln)).strip()
        m = re.match(r"!\[Exhibit \d+: ([^\]]*)\]\(([^)]*)\)", ln)
        if m:
            n += 1
            images.append(m.group(2))
            out.append(f"<div class='xcap'>Exhibit {n}: {html.escape(m.group(1))}</div>")
            out.append(f"![](charts/{os.path.basename(m.group(2))}){{.fig}}")
            continue
        if ln.startswith("|") and (i == 0 or not lines[i - 1].startswith("|")):
            n += 1
            out.append(f"<div class='xcap'>Exhibit {n}: {html.escape(heading)}</div>\n")
        if ln.startswith("Source:"):
            tk = ln.split("Takeaway:", 1)
            txt = ("Takeaway: " + tk[1].strip()) if len(tk) == 2 else re.sub(r"<sup[^>]*>[^<]*</sup>", "", ln)
            out.append(f"<div class='src'>{txt}</div>")
            continue
        if ln.startswith("- ") and i > 0 and lines[i - 1].strip() and not lines[i - 1].startswith("- "):
            out.append("")
        out.append(ln)
    missing_e = [e for e in used_e if e not in evidence]
    return {"body": "\n".join(out), "refs": refs, "evidence": used_e, "exhibits": n, "images": images,
            "missing_evidence": missing_e}


# --------------------------------------------------------------------------- file helpers
def _sha(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _load(run: str, rel: str, required=True):
    p = os.path.join(run, rel)
    if not os.path.exists(p):
        if required:
            raise BuildError(f"missing {rel}")
        return None
    raw = json.load(open(p))
    return raw["result"] if isinstance(raw, dict) and "result" in raw and "calc" in raw else raw


def _asof(md: str, run: str) -> str:
    m = re.search(r"(?m)^As-of:\s*(\d{4}-\d{2}-\d{2})", md)
    return m.group(1) if m else os.path.basename(os.path.abspath(run))


def corpus_for(run: str) -> str:
    md = open(os.path.join(run, "REPORT.md"), encoding="utf-8").read()
    tl = os.path.join(os.path.dirname(os.path.abspath(run)), "thesis_log.md")
    return md + "\n" + (open(tl, encoding="utf-8").read() if os.path.exists(tl) else "")


# --------------------------------------------------------------------------- build
def tokens_for(run: str, ticker: str) -> tuple[dict, dict]:
    kd = _load(run, "calc/key_data.json")
    est = _load(run, "calc/estimates.json")
    scn = _load(run, "calc/scenarios.json")
    adv = _load(run, "calc/advice_target.json")
    mx = _load(run, "calc/model_export.json", required=False)
    peers = _load(run, "calc/peer_multiples.json", required=False)
    snap = _load(run, f"01_data/snapshot_{ticker}.json")
    cases = {c["name"]: c for c in scn["cases"]}
    B, H = adv["B_cons_NTM_EPS_Y1"], adv["H_analyst_NTM_EPS_Y2"]
    yrs = est["years"]
    ty = next((y for y in yrs if y.get("eps_consensus") is not None and abs(y["eps_consensus"] - B) < 1e-6), None)
    cons_n = next((v.get("numberOfAnalysts") for v in (snap.get("consensus_eps") or {}).values()
                   if isinstance(v, dict) and v.get("avg") is not None and abs(v["avg"] - B) < 1e-6), None)
    price = kd["inputs"]["price"]
    t = {"price": fmt(price, 2, "$"), "price_date": long_date(snap.get("last_close_date") or snap["retrieved_utc"]),
         "eps_ours": fmt(H, 2, "$"), "eps_cons": fmt(B, 2, "$"), "n_cons": cons_n if cons_n is not None else "n/a",
         "eps_diff": pct(adv["J_analyst_vs_cons_Y2"]), "target_year": (ty["label"].rstrip("E") if ty else "NTM"),
         "target_multiple": fmt(adv["M_target_multiple"], 2, suf="x"), "current_multiple": fmt(adv["C_current_multiple"], 1, suf="x"),
         "price_target": fmt(adv["O_price_target"], 2, "$"), "threshold": pct(adv.get("threshold", 0.10), 0, False),
         "pct_below_high": pct(kd["pct_below_52w_high"], 0, False), "high_52w": fmt(kd["inputs"]["high_52w"], 2, "$"),
         "low_52w": fmt(kd["inputs"]["low_52w"], 2, "$"), "updown_ratio": fmt(scn.get("upside_to_downside_ratio") or 0, 2)}
    for key, name in (("down", "Downside"), ("base", "Base"), ("up", "Upside")):
        if name in cases:
            t[f"{key}_value"] = fmt(cases[name]["target"], 2, "$")
            t[f"{key}_return"] = pct(cases[name]["price_return"])
            t[f"{key}_return0"] = pct(cases[name]["price_return"], 0)
    if peers and isinstance(peers.get("fwd_pe"), dict) and "median" in peers["fwd_pe"]:
        t["peer_median_pe"] = fmt(peers["fwd_pe"]["median"], 1, suf="x")
    if mx and "valuation" in mx:
        t["dcf_value"] = fmt(mx["valuation"]["t_px"]["value"], 2, "$")
    if mx and "inputs" in mx:
        t["cost_of_equity"] = pct(mx["inputs"]["re"], 1, False)
        t["terminal_growth"] = pct(mx["inputs"]["g"], 1, False)
    data = {"kd": kd, "est": est, "scn": scn, "adv": adv, "mx": mx, "snap": snap, "cases": cases}
    return t, data


def price_chart(run: str, ticker: str, outdir: str) -> tuple[str, dict, dict]:
    p = os.path.join(run, "01_data", "price_1y.csv")
    if not os.path.exists(p):
        raise BuildError(f"missing 01_data/price_1y.csv — run: python3 tools/market_data.py prices {ticker} --out {run}/01_data")
    rows = list(csv.DictReader(open(p)))
    bench = [c for c in rows[0].keys() if c not in ("date", ticker)][0]
    dates = [dt.date.fromisoformat(r["date"]) for r in rows]
    st = [float(r[ticker]) for r in rows]
    bm = [float(r[bench]) for r in rows]
    perf = {}
    for lab, n in (("1M", 21), ("3M", 63), ("12M", len(rows) - 1)):
        i = max(0, len(rows) - 1 - n)
        a, b = st[-1] / st[i] - 1, bm[-1] / bm[i] - 1
        perf[lab] = (a, a - b)
    hi = max(range(len(st)), key=lambda k: st[k])
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import matplotlib.ticker as mticker
    S1, S2, INK, INK2, MUTED, GRID, AXIS = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial"],
                         "font.size": 7, "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "xtick.color": MUTED,
                         "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True})
    fig, ax = plt.subplots(figsize=(3.0, 2.1), dpi=220)
    blab = "S&P 500 (SPY)" if bench == "SPY" else bench
    ax.plot(dates, st, color=S1, lw=1.3, label=ticker)
    ax.plot(dates, [v * st[0] / bm[0] for v in bm], color=S2, lw=1.1, label=f"{blab}, rebased")
    ax.annotate(f"${st[-1]:,.2f}", (dates[-1], st[-1]), xytext=(3, -2), textcoords="offset points", fontsize=6.5, color=INK)
    ax.annotate(f"High ${st[hi]:,.0f} (close)", (dates[hi], st[hi]), xytext=(6, -4), textcoords="offset points",
                fontsize=6, color=INK2)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b-%y"))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=6, frameon=False, handlelength=1.2)
    ax.set_xlim(dates[0], dates[-1] + dt.timedelta(days=40))
    fig.tight_layout(pad=0.3)
    out = os.path.join(outdir, "price_1y.png")
    fig.savefig(out, facecolor="#ffffff")
    plt.close(fig)
    return out, perf, {"bench": blab, "last": rows[-1]["date"]}


def render_charts(run: str, ticker: str, ids: list[str], outdir: str, labels: dict) -> None:
    """Re-draw the report's charts with client-facing source lines (same data and code as tools/charts.py)."""
    sys.path.insert(0, HERE)
    import charts as ch
    cur = {"id": None}
    orig_title = ch._title
    ch._source = lambda fig, text: fig.text(0.012, 0.06 / fig.get_size_inches()[1],
                                            "Source: " + labels.get(cur["id"], text), ha="left", va="bottom",
                                            fontsize=7, color=ch.MUTED)
    ch._title = lambda fig, title, sub: orig_title(
        fig, title, re.sub(r"\s*[;(]?\s*(?:the table adds up )?\(?(?:calc|01_data)/[\w./]+\)?", "", sub).rstrip(" ;,"))
    os.makedirs(outdir, exist_ok=True)
    specs, spec_path = ch._factor_specs(run)
    specs = {sp["id"]: sp for sp in specs}
    for cid in ids:
        cur["id"] = cid
        if cid in specs:                                   # critical-factor chart (calc/factor_charts.json)
            ch.factor_chart(run, ticker, os.path.join(outdir, cid + ".png"), specs[cid], spec_path)
            continue
        if cid not in ch.CHARTS:
            raise BuildError(f"REPORT.md embeds charts/{cid}.png but tools/charts.py has no chart '{cid}'")
        ch.CHARTS[cid](run, ticker, os.path.join(outdir, cid + ".png"))


def default_chart_sources(house: str, price_date: str) -> dict:
    return {"price_vs_benchmark": f"Yahoo Finance (monthly closes, price only), {price_date}",
            "revenue_margin": f"Company filings (SEC); {house} estimates",
            "estimates": f"Company filings; Yahoo Finance consensus; {house} estimates",
            "scenarios": f"{house} estimates",
            "segment_mix": "Company filings (10-K, segment note)",
            "valuation_history": "SEC filings (diluted EPS); Yahoo Finance (month-end prices)",
            "market_share": f"Government statistics; company filings; {house} analysis",
            "guidance_track": f"Company releases and filings; {house} analysis",
            "sotp": f"{house} estimates"}


def build(run: str, preview: str | None = None, check_only: bool = False) -> dict:
    run = os.path.abspath(run)
    ticker = os.path.basename(os.path.dirname(run)).upper()
    pub = json.load(open(PUBLISHER))
    house, analyst = pub["house"], pub["analyst"]
    sp = os.path.join(run, "company_report.json")
    if not os.path.exists(sp):
        raise BuildError("missing company_report.json — copy templates/company_report.json into the run and fill it")
    spec = json.load(open(sp))
    rating = spec.get("rating")
    if rating not in RATINGS:
        raise BuildError(f"rating must be one of {RATINGS}")
    md = open(os.path.join(run, "REPORT.md"), encoding="utf-8").read()
    head = "\n".join(md.splitlines()[:40])
    no_call = re.search(r"(?i)\bView\s*:[^\n·]*(no[- ]call|provisional|not rated|watch)", head) is not None
    if no_call and rating != "NR":
        raise BuildError("REPORT.md's View is a no-call/provisional view: the company report must be rated NR")
    if not no_call and rating == "NR":
        raise BuildError("REPORT.md issues a rated call but company_report.json says NR")
    untraced = sorted({u for t in spec_texts(spec) for u in untraced_numbers(t, corpus_for(run))})
    tok, d = tokens_for(run, ticker)
    filled = {}
    unresolved = []
    for k in ("headline", "lede", "key_risks", "scenario_note", "research_basis", "valuation_methodology",
              "risks_to_value", "information_basis", "sector_line", "conflicts_extra"):
        filled[k], miss = fill(spec.get(k, "") or "", tok)
        unresolved += miss
    bullets = []
    for b in spec.get("bullets", []):
        txt, miss = fill(b.get("text", ""), tok)
        unresolved += miss
        bullets.append((b.get("title", ""), txt))
    for r in spec.get("rating_history", []):
        unresolved += fill(" ".join(str(v) for v in r.values()), tok)[1]
    problems = []
    if untraced:
        problems.append(f"numbers in company_report.json not found in REPORT.md or thesis_log.md: {untraced}")
    if unresolved:
        problems.append(f"unknown tokens: {sorted(set(unresolved))}; available: {sorted(tok)}")
    if not 3 <= len(bullets) <= 5:
        problems.append("the front page needs 3-5 bullets")
    for k in ("headline", "lede", "key_risks", "valuation_methodology", "risks_to_value", "information_basis"):
        if not filled[k].strip() or "TODO" in filled[k]:
            problems.append(f"company_report.json field '{k}' is empty")
    if any("TODO" in t + b for t, b in bullets):
        problems.append("a bullet still contains TODO")
    if not spec.get("rating_history"):
        problems.append("rating_history needs at least this report's row")
    if problems:
        raise BuildError("; ".join(problems))
    if check_only:
        return {"ok": True, "tokens": tok}

    kd, est, scn, adv, mx, snap, cases = (d[k] for k in ("kd", "est", "scn", "adv", "mx", "snap", "cases"))
    info = snap.get("info", {})
    capiq_note = (" and S&P Capital IQ consensus" if os.path.exists(os.path.join(run, "calc", "capiq_consensus.json")) else "")
    asof = _asof(md, run)
    report_date = long_date(asof)
    company = info.get("longName") or ticker
    short = re.sub(r",? (Inc|Corp|Corporation|Ltd|plc|Co|AG|SA|SE|NV|AB|ASA|Holdings)\.?$", "", company)
    exch = EXCHANGES.get(info.get("exchange", ""), info.get("exchange", ""))
    sector_line = filled["sector_line"] or " · ".join(x for x in (pub.get("country"), info.get("sector"),
                                                                    info.get("industry")) if x)
    out = os.path.join(run, "company_report")
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)

    # charts: the price chart and every chart the report body embeds
    tr = transform_body(md, spec.get("replacements", []),
                        {r["id"]: r for r in csv.DictReader(open(os.path.join(run, "04_evidence_log.csv")))})
    if tr["missing_evidence"]:
        raise BuildError(f"cited evidence ids not in the log: {tr['missing_evidence']}")
    _, perf, pinfo = price_chart(run, ticker, out)
    ids = [os.path.splitext(os.path.basename(p))[0] for p in tr["images"]]
    labels = default_chart_sources(house, tok["price_date"])
    labels.update(spec.get("chart_sources") or {})
    render_charts(run, ticker, ids, os.path.join(out, "charts"), labels)

    # front page tables
    yrs = est["years"]
    ist = (mx or {}).get("statements", {}).get("income_statement", {})

    def model(k, yr):
        v = ist.get(k)
        if v is None:
            return None
        v = v["values"] if isinstance(v, dict) and "values" in v else v
        return v.get(str(yr)) if isinstance(v, dict) else None
    fy0 = (mx or {}).get("last_fy")
    yn = [int(re.sub(r"\D", "", y["label"])) for y in yrs]
    cols = ([f"FY{fy0}A"] if fy0 else []) + [y["label"] for y in yrs]

    def row(label, a, vals, d=1, suf="", sub=False):
        cells = ([("—" if a is None else fmt(a, d, suf=suf))] if fy0 else []) + \
                [("n/a" if v is None else fmt(v, d, suf=suf)) for v in vals]
        return f"<tr class='{'sub' if sub else ''}'><td>{html.escape(label)}</td>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
    est_html = "".join([
        row("Revenue ($m)", model("rev_tot", fy0), [y["revenue_ours"] for y in yrs]),
        row("Consensus", None, [y.get("revenue_consensus") for y in yrs], sub=True),
        row("EBITDA ($m)", model("is_ebitda", fy0), [y["ebitda_ours"] for y in yrs]),
        row(f"{'Adj. ' if est.get('eps_basis', 'adjusted') == 'adjusted' else ''}EPS ($)", model("is_aeps", fy0),
            [y["eps_ours"] for y in yrs], 2),
        row("Consensus", None, [y.get("eps_consensus") for y in yrs], 2, sub=True),
        row("GAAP EPS ($)", model("is_eps", fy0), [model("is_eps", n) for n in yn], 2) if ist else "",
        row("P/E", None, [y.get("pe_ours") for y in yrs], 1, "x"),
        row("EV/EBITDA", None, [y.get("ev_ebitda_ours") for y in yrs], 1, "x")])
    base = cases.get("Base")
    side = [("Rating", f"<b>{'Not Rated (NR)' if rating == 'NR' else rating}</b>"),
            ("Price target", "None" if rating == "NR" else tok["price_target"]),
            (f"Price ({tok['price_date'][:3]} {int(tok['price_date'].split()[1].rstrip(','))} close)", tok["price"])]
    if base:
        side.append(("Base value (reference)" if rating == "NR" else "Base-case value",
                     f"{tok['base_value']} ({tok['base_return']})"))
    if "Downside" in cases and "Upside" in cases:
        side.append(("Scenario range", f"{fmt(cases['Downside']['target'], 0, '$')} – {fmt(cases['Upside']['target'], 0, '$')}"))
    side += [("52-week range", f"{tok['low_52w']} – {tok['high_52w']}"),
             ("Market cap (diluted)", fmt(kd["market_cap"], 0, "$", "m")),
             ("Enterprise value", fmt(kd["enterprise_value"], 0, "$", "m")),
             ("Net debt", fmt(kd["net_debt"], 1, "$", "m")),
             ("Diluted shares", fmt(kd["inputs"]["diluted_shares"], 1, suf="m"))]
    if kd["inputs"].get("adv_shares"):
        side.append(("Avg. daily volume (3M)", fmt(kd["inputs"]["adv_shares"], 2, suf="m sh")))
    if info.get("shortPercentOfFloat") is not None:
        side.append(("Short interest (% float)", pct(info["shortPercentOfFloat"], 1, False)))
    side.append(("Dividend yield", pct(kd.get("dividend_yield") or 0, 1, False)))
    fye = (mx or {}).get("inputs", {}).get("fye_m")
    if fye:
        side.append(("Fiscal year end", MONTHS[int(fye) - 1]))
    side_html = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in side)
    perf_html = "".join(f"<tr><td>{k}</td><td>{pct(a)}</td><td>{pct(r)}</td></tr>" for k, (a, r) in perf.items())
    scen_html = "".join(f"<tr><td>{c['name']}</td><td>{fmt(c['metric'], 2)}</td><td>{fmt(c['multiple'], 2, suf='x')}</td>"
                        f"<td>{fmt(c['target'], 2, '$')}</td><td>{pct(c['price_return'])}</td></tr>" for c in scn["cases"])
    bul_html = "".join(f"<p class='b'><b>{html.escape(t)}</b> {html.escape(b)}</p>" for t, b in bullets)
    ty = tok["target_year"] + ("" if tok["target_year"] == "NTM" else "E")
    x2 = (f"Exhibit 2: Reference values (not a price target), {ty} EPS × P/E" if rating == "NR"
          else f"Exhibit 2: Price target and scenarios, {ty} EPS × P/E")
    dcf = f" Model DCF cross-check {tok['dcf_value']}." if "dcf_value" in tok else ""
    rbox = ("<div class='rval'>NOT RATED</div><div class='rsub'>Price target: none</div>" if rating == "NR" else
            f"<div class='rval'>{rating.upper()}</div><div class='rsub'>Price target: {tok['price_target']}</div>")
    front = f"""
<div class="mast"><div class="house">{html.escape(house)}</div><div class="mright">{html.escape(sector_line)}<br>Company Report · {report_date}</div></div>
<div class="titlebar"><div><div class="co">{html.escape(company)} <span>({ticker}{' · ' + exch if exch else ''})</span></div>
<h1 class="hl">{html.escape(filled['headline'])}</h1></div>
<div class="rbox"><div class="rlab">RATING</div>{rbox}</div></div>
<div class="cols"><div class="main">
<div class="lede">{html.escape(filled['lede'])}</div>
{bul_html}
<div class="xcap">Exhibit 1: Estimates summary{f' (fiscal year ends {MONTHS[int(fye) - 1]})' if fye else ''}</div>
<table class="est"><thead><tr><th></th>{''.join(f'<th>{c}</th>' for c in cols)}</tr></thead><tbody>{est_html}</tbody></table>
<div class="src">Source: Company filings (SEC), Yahoo Finance consensus (retrieved {long_date(snap['retrieved_utc'])}){capiq_note}, {html.escape(house)} estimates. EPS basis: {html.escape(str(est.get('eps_basis', 'adjusted')))}; multiples at the current price.</div>
<div class="xcap">{x2}</div>
<table class="est"><thead><tr><th>Case</th><th>EPS</th><th>P/E</th><th>Value</th><th>vs price</th></tr></thead><tbody>{scen_html}</tbody></table>
<div class="src">Source: {html.escape(house)} estimates. {html.escape(filled['scenario_note'])}{dcf}</div>
<div class="xcap">Key risks</div><p class="b small2">{html.escape(filled['key_risks'])}</p>
</div>
<div class="side">
<div class="sh">Stock data</div><table class="kd">{side_html}</table>
<div class="sh">12-month price performance</div><img src="price_1y.png" class="pchart">
<table class="kd perf"><tr><td></td><td><b>Absolute</b></td><td><b>Rel. {html.escape(pinfo['bench'])}</b></td></tr>{perf_html}</table>
<div class="src">Source: Yahoo Finance, {long_date(pinfo['last'])} close.</div>
<div class="sh">Analyst</div><div class="an"><b>{html.escape(analyst)}</b><br>{html.escape(house)}</div>
<div class="sh">Research basis</div><div class="an">{html.escape(filled['research_basis'] or 'Public sources only.')}</div>
</div></div>
<div class="foot1">See Important Disclosures and analyst statement at the end of this report. This report is not investment advice and is not issued by a broker-dealer.</div>
"""
    ev = {r["id"]: r for r in csv.DictReader(open(os.path.join(run, "04_evidence_log.csv")))}
    cut = lambda s, n: html.escape(s[:n] + ("…" if len(s) > n else ""))
    src_rows = "".join(f"<tr><td>{i + 1}</td><td>{html.escape(r)}</td></tr>" for i, r in enumerate(tr["refs"]))
    ev_rows = "".join(f"<tr><td>{i[1:]}</td><td>{cut(ev[i]['source'], 120)}</td><td>{cut(ev[i]['location'], 90)}</td>"
                      f"<td style='white-space:nowrap'>{ev[i]['date_accessed']}</td><td>{ev[i]['claim_type']}</td></tr>"
                      for i in sorted(tr["evidence"], key=lambda s: int(s[1:])))
    rel_run = os.path.relpath(run, ROOT)
    appendix = f"""
<h2 class="pb">Sources and evidence references</h2>
<p class="small">Superscript numbers in grey refer to the model and calculation files below; superscript numbers in blue refer to rows of the
evidence log (04_evidence_log.csv), which records the source, location, access date, source type and claim type
(FACT, MGMT_CLAIM, THIRD_PARTY_VIEW, OUR_ESTIMATE) of each item.</p>
<div class="xcap">Model and calculation files</div><table class="refs"><tr><th>#</th><th>File (run folder {html.escape(rel_run)})</th></tr>{src_rows}</table>
<div class="xcap">Evidence log entries cited</div><table class="refs"><tr><th>E#</th><th>Source</th><th>Location</th><th>Accessed</th><th>Claim type</th></tr>{ev_rows}</table>
"""
    hcell = lambda r, k: html.escape(fill(str(r.get(k, "")), tok)[0])
    hist_rows = "".join("<tr>" + "".join(f"<td>{hcell(r, k)}</td>" for k in ("date", "rating", "price_target", "price", "note"))
                        + "</tr>" for r in spec["rating_history"])
    if pub.get("registered_analyst"):
        stmt = (f"This report was prepared by {analyst} of {house}. The views expressed accurately reflect the author's "
                "personal views about the subject company and its securities.")
    else:
        stmt = (f"This report was prepared by {analyst} of {house}{', using an AI-assisted research workflow' if pub.get('ai_assisted') else ''}. "
                "The views expressed reflect the author's analysis of public information. The author is not a FINRA-registered "
                "research analyst, and this report has not been reviewed or approved by a broker-dealer's supervisory analyst. "
                "No part of the author's compensation is tied to the views expressed. No formal analyst certification under "
                "Regulation AC has been made.")
    disclosures = f"""
<h2 class="pb">Important Disclosures</h2>
<p><b>Analyst statement.</b> {html.escape(stmt)}</p>
<p><b>Nature of this report.</b> {html.escape(house)} is not a broker-dealer or investment adviser. This report is independent research for
information only. It is not an offer or solicitation to buy or sell any security, and it is not personalised investment advice; it does
not consider the objectives, financial situation or needs of any reader. No trades or orders are implied.</p>
<p><b>Rating system.</b> <i>Buy</i>: our 12-month view is materially above consensus on forecast and/or justified valuation (difference
at least {tok['threshold']}), with an identified catalyst, and we expect the stock to outperform the S&amp;P 500. <i>Sell</i>: the same, below
consensus, with expected underperformance. <i>Hold</i>: a differentiated view whose expected relative return does not justify a Buy or
Sell. <i>Not Rated (NR)</i>: our research does not identify a differentiated forecast or a justified valuation change versus
consensus, so no rating or price target is issued; reference values are shown for information.</p>
<p><b>Ratings distribution.</b> {html.escape(house)} does not maintain a rated coverage universe; no distribution is available.</p>
<div class="xcap">Rating and price target history ({ticker})</div>
<table class="refs"><tr><th>Date</th><th>Rating</th><th>Price target</th><th>Price</th><th>Note</th></tr>{hist_rows}</table>
<p><b>Valuation methodology.</b> {html.escape(filled['valuation_methodology'])}</p>
<p><b>Risks to {'reference values' if rating == 'NR' else 'the rating and price target'}.</b> {html.escape(filled['risks_to_value'])}</p>
<p><b>Conflicts of interest.</b> {html.escape(house)} has no investment-banking, market-making or other business relationship with {html.escape(company)},
and received no compensation from it. The author should state any personal position in {ticker} before distributing this report.
No company personnel reviewed this report before publication. {html.escape(filled['conflicts_extra'])}</p>
<p><b>Information and data.</b> {html.escape(filled['information_basis'])} No material non-public information was sought or used, and no
employees of the company were contacted. Market and consensus data are from Yahoo Finance via yfinance (unofficial; retrieved
{snap['retrieved_utc'][:10]}); decisive figures were cross-checked to filings. Figures may be rounded.</p>
<p class="small">© {asof[:4]} {html.escape(house)}. Prepared for the recipient's own use.</p>
"""
    css = open(os.path.join(HERE, "assets", "company_report.css")).read()
    css = css.replace("@@FOOTER@@", f"{short} ({ticker}) · {house} · {report_date}".replace('"', "'"))
    tmp = tempfile.mkdtemp()
    open(os.path.join(tmp, "b.md"), "w").write(tr["body"])
    bh = subprocess.run(["pandoc", "-f", "markdown+pipe_tables+hard_line_breaks-implicit_figures-tex_math_dollars"
                         "-subscript-superscript", "-t", "html5", os.path.join(tmp, "b.md")],
                        capture_output=True, text=True, check=True).stdout
    page = (f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(short)} ({ticker}) - Company Report</title>"
            f"<style>{css}</style></head><body>{front}<div class='body' style='page-break-before: always'>{bh}</div>"
            f"{appendix}{disclosures}</body></html>")
    hp = os.path.join(out, "report.html")
    open(hp, "w", encoding="utf-8").write(page)
    sys.path.insert(0, HERE)
    import export_report as ex
    pdf = os.path.join(run, f"{short} ({ticker}) - Company Report {asof}.pdf")
    for old in [f for f in os.listdir(run) if f.endswith(".pdf") and " - Company Report " in f]:
        os.remove(os.path.join(run, old))
    subprocess.run([ex._browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-first-run",
                    "--no-default-browser-check", f"--user-data-dir={os.path.join(tmp, 'p')}", f"--print-to-pdf={pdf}",
                    "--allow-file-access-from-files", "file://" + hp], capture_output=True, text=True, timeout=180)
    shutil.rmtree(tmp, ignore_errors=True)
    if not os.path.exists(pdf):
        raise BuildError("PDF not written (headless Chrome failed)")
    inputs = ["REPORT.md", "company_report.json", "04_evidence_log.csv", "01_data/price_1y.csv",
              f"01_data/snapshot_{ticker}.json", "calc/key_data.json", "calc/estimates.json", "calc/scenarios.json",
              "calc/advice_target.json", "calc/model_export.json", "calc/peer_multiples.json"]
    inputs = [p for p in inputs if os.path.exists(os.path.join(run, p))] + [p for p in tr["images"]]
    res = {"pdf": os.path.basename(pdf), "pdf_sha256": _sha(pdf), "pages": ex._pdf_pages(pdf), "rating": rating,
           "price_target": None if rating == "NR" else adv["O_price_target"], "exhibits": tr["exhibits"],
           "file_refs": len(tr["refs"]), "evidence_cited": len(tr["evidence"]), "publisher": {"house": house, "analyst": analyst},
           "publisher_sha256": _sha(PUBLISHER), "inputs": {p: _sha(os.path.join(run, p)) for p in inputs},
           "untraced_numbers": untraced, "built_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    json.dump({"calc": "Company report", "result": res}, open(os.path.join(run, "calc", "company_report.json"), "w"), indent=2)
    if preview:
        os.makedirs(preview, exist_ok=True)
        subprocess.run(["swift", os.path.join(HERE, "assets", "pdf2png.swift"), pdf, preview, "1.3"], check=True)
    return res


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True)
    p.add_argument("--preview", help="render the PDF pages to PNG in this folder")
    p.add_argument("--check", action="store_true", help="trace the spec and tokens only; no PDF")
    x = p.parse_args(argv)
    try:
        r = build(x.run, x.preview, x.check)
    except BuildError as e:
        print("ERROR:", e)
        return 1
    if x.check:
        print("spec OK; tokens:", json.dumps(r["tokens"], indent=1, default=str))
    else:
        print(f"wrote {r['pdf']}: {r['pages']} pages, {r['exhibits']} exhibits, {r['file_refs']} file refs, "
              f"{r['evidence_cited']} evidence rows; calc/company_report.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
