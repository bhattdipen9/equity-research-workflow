#!/usr/bin/env python3
"""
report_tables.py — the standard analytical tables of the full research report, built only from
files already in the run folder (the model export, scenarios, key data and, when present, the
Capital IQ consensus file). Nothing is typed by hand: the report copies the Markdown this tool
writes, and validate_report.py (S24) checks that the numbers match.

Usage
  python3 tools/report_tables.py --run research/<TICKER>/<date>
    -> <run>/calc/report_tables.json  (calc "Report tables")
       <run>/calc/report_tables.md    (ready-to-paste Markdown tables)

Tables
  segment_forecasts   revenue, growth, operating income and margin by segment: last two actual
                      years and the forecast years shown in the estimates table (model export)
  financial_summary   growth, margins, return on equity, free cash flow, FCF yield, net cash
  dcf_sensitivity     the model's DCF value per share across cost of equity x terminal growth
  value_grid          scenario EPS x scenario multiples (the diagonal is the three scenario values)
  quarterly           our quarterly estimates vs consensus, when calc/quarterly_input.json exists
"""
from __future__ import annotations

import argparse
import json
import os
import sys


class TableError(RuntimeError):
    pass


def _load(run, name, title=None, required=True):
    p = os.path.join(run, "calc", name)
    if not os.path.exists(p):
        if required:
            raise TableError(f"missing calc/{name}")
        return None
    raw = json.load(open(p))
    if title and raw.get("calc") != title:
        raise TableError(f"calc/{name} is not a '{title}' file")
    return raw.get("result", raw)


def _pct(x, d=1, sign=False):
    if x is None:
        return "—"
    s = f"{x * 100:+.{d}f}%" if sign else f"{x * 100:.{d}f}%"
    return s.replace("-", "−")


def _num(x, d=0):
    if x is None:
        return "—"
    s = f"{abs(x):,.{d}f}"
    return ("(" + s + ")") if x < 0 else s


def _money(x, d=2):
    if x is None:
        return "—"
    return ("−" if x < 0 else "") + f"${abs(x):,.{d}f}"


def build(run: str) -> dict:
    ex = _load(run, "model_export.json", "Model export")
    est = _load(run, "estimates.json", "Estimates table", required=False)
    kd = _load(run, "key_data.json", "Key data box", required=False)
    sc = _load(run, "scenarios.json", "Scenarios", required=False)
    if not ex.get("segments"):
        raise TableError("model export has no segments — run model_bridge.py export (or enrich)")
    hist, fc = ex["historical_years"], ex["forecast_years"]
    nf = len(est["years"]) if est else 3
    years = hist[-2:] + fc[:nf]
    ys = [str(y) for y in years]
    labels = [f"FY{y}{'A' if y in hist else 'E'}" for y in years]
    IS = ex["statements"]["income_statement"]
    BS = ex["statements"]["balance_sheet"]
    CF = ex["statements"]["cash_flow"]
    v = lambda grp, k, y: (grp.get(k) or {}).get("values", {}).get(y)  # noqa: E731

    # ---- segment forecasts
    segs = []
    for s in ex["segments"]:
        rev, oi = s.get("rev", {}), s.get("oi", {})
        row = {"name": s["name"], "revenue": {}, "growth": {}, "op_income": {}, "margin": {}}
        for y in ys:
            r, o = rev.get(y), oi.get(y)
            prev = rev.get(str(int(y) - 1))
            row["revenue"][y] = r
            row["op_income"][y] = o
            row["margin"][y] = (o / r) if (r and o is not None) else None
            row["growth"][y] = (r / prev - 1) if (r and prev) else None
        segs.append(row)
    tot_rev = {y: v(IS, "rev_tot", y) for y in ys}
    seg_rev_sum = {y: sum((s["revenue"][y] or 0) for s in segs) for y in ys}
    other_rev = {y: (tot_rev[y] - seg_rev_sum[y]) if tot_rev[y] is not None else None for y in ys}
    seg_oi_sum = {y: sum((s["op_income"][y] or 0) for s in segs) for y in ys}
    ebit = {y: v(IS, "is_ebit", y) for y in ys}
    unalloc = {y: (ebit[y] - seg_oi_sum[y]) if ebit[y] is not None else None for y in ys}

    # ---- financial summary
    price = (kd or {}).get("price") or ex["inputs"].get("price")
    mcap = (kd or {}).get("market_cap") or ex["inputs"].get("mcap")
    eps_key = "is_aeps" if "is_aeps" in IS else "is_eps"
    fin = {}
    for y in ys:
        prev = str(int(y) - 1)
        r, rp = tot_rev[y], v(IS, "rev_tot", prev)
        e, ep = v(IS, eps_key, y), v(IS, eps_key, prev)
        fcf, sh = v(CF, "cf_fcf", y), v(IS, "is_sh", y)
        cash, debt = v(BS, "bs_cash", y), v(BS, "bs_notes", y)
        roe = (ex.get("ratios", {}).get("m_roe") or {}).get("values", {}).get(y)
        fin[y] = {
            "revenue_growth": (r / rp - 1) if (r and rp) else None,
            "ebitda_margin": (v(IS, "is_ebitda", y) / r) if r else None,
            "ebit_margin": (ebit[y] / r) if (r and ebit[y] is not None) else None,
            "net_margin": (v(IS, "is_ni", y) / r) if r else None,
            "eps": e, "eps_growth": (e / ep - 1) if (e and ep and ep > 0) else None,
            "roe": roe, "fcf": fcf, "fcf_per_share": (fcf / sh) if (fcf is not None and sh) else None,
            "fcf_yield": (fcf / mcap) if (fcf is not None and mcap) else None,
            "net_cash": (cash - (debt or 0)) if cash is not None else None,
        }

    # ---- DCF grid
    g = ex.get("dcf_sensitivity") or {}
    base_px = (ex.get("valuation", {}).get("t_px") or {}).get("value")

    # ---- value grid (scenario EPS x scenario multiples)
    vg = None
    if sc and sc.get("cases"):
        cases = sc["cases"]
        vg = {"price": sc["price"], "eps": [{"case": c["name"], "eps": c["metric"]} for c in cases],
              "multiples": [{"case": c["name"], "multiple": c["multiple"]} for c in cases],
              "values": [[c["metric"] * m["multiple"] for m in cases] for c in cases]}

    # ---- quarterly (optional input written by the analyst's calc script or from Capital IQ)
    q = _load(run, "quarterly_input.json", required=False)

    return {"years": years, "labels": labels, "segment_forecasts": {
                "segments": segs, "total_revenue": tot_rev, "other_revenue": other_rev,
                "segment_op_income": seg_oi_sum, "unallocated": unalloc, "ebit": ebit},
            "financial_summary": {"price": price, "market_cap": mcap, "eps_basis": eps_key, "years": fin},
            "dcf_sensitivity": {**g, "base_value": base_px,
                                "base_re": (ex.get("valuation", {}).get("t_re") or {}).get("value"),
                                "base_g": (ex.get("valuation", {}).get("t_g") or {}).get("value")},
            "value_grid": vg, "quarterly": q,
            "sources": ["calc/model_export.json", "calc/estimates.json", "calc/key_data.json",
                        "calc/scenarios.json"] + (["calc/quarterly_input.json"] if q else [])}


def markdown(t: dict) -> str:
    L, ys = t["labels"], [str(y) for y in t["years"]]
    out = ["<!-- generated by tools/report_tables.py; copy, do not retype -->", ""]
    sf = t["segment_forecasts"]
    out += ["### Segment forecasts", "", "| $m | " + " | ".join(L) + " |", "|---|" + "---|" * len(L)]
    for s in sf["segments"]:
        out.append(f"| **{s['name']}** revenue | " + " | ".join(_num(s["revenue"][y]) for y in ys) + " |")
        out.append("| Growth | " + " | ".join(_pct(s["growth"][y], sign=True) for y in ys) + " |")
        out.append("| Operating income | " + " | ".join(_num(s["op_income"][y]) for y in ys) + " |")
        out.append("| Operating margin | " + " | ".join(_pct(s["margin"][y]) for y in ys) + " |")
    if any(abs(sf["other_revenue"][y] or 0) > 0.5 for y in ys):
        out.append("| Other revenue | " + " | ".join(_num(sf["other_revenue"][y]) for y in ys) + " |")
    out.append("| **Total revenue** | " + " | ".join(_num(sf["total_revenue"][y]) for y in ys) + " |")
    out.append("| Segment operating income | " + " | ".join(_num(sf["segment_op_income"][y]) for y in ys) + " |")
    out.append("| Unallocated costs | " + " | ".join(_num(sf["unallocated"][y]) for y in ys) + " |")
    out.append("| **Operating income (GAAP)** | " + " | ".join(_num(sf["ebit"][y]) for y in ys) + " |")
    out += ["", "### Financial summary", "", "| | " + " | ".join(L) + " |", "|---|" + "---|" * len(L)]
    fs = t["financial_summary"]["years"]
    rows = [("Revenue growth", "revenue_growth", lambda x: _pct(x, sign=True)),
            ("EBITDA margin", "ebitda_margin", _pct), ("Operating margin (GAAP)", "ebit_margin", _pct),
            ("Net margin", "net_margin", _pct), ("EPS (adjusted)", "eps", _money),
            ("EPS growth", "eps_growth", lambda x: _pct(x, sign=True)), ("Return on equity", "roe", _pct),
            ("Free cash flow ($m)", "fcf", _num), ("Free cash flow per share", "fcf_per_share", _money),
            ("FCF yield at today's market cap", "fcf_yield", _pct),
            ("Cash less debt, excl. leases and short-term investments ($m)", "net_cash", _num)]
    for lab, k, f in rows:
        out.append(f"| {lab} | " + " | ".join(f(fs[y][k]) for y in ys) + " |")
    g = t["dcf_sensitivity"]
    if g.get("value_per_share"):
        out += ["", "### DCF value per share: cost of equity (rows) × long-term growth (columns)", "",
                "| Cost of equity | " + " | ".join(_pct(x) for x in g["g"]) + " |",
                "|---|" + "---|" * len(g["g"])]
        for re_, row in zip(g["re"], g["value_per_share"]):
            cells = []
            for gg, val in zip(g["g"], row):
                s = _money(val, 0)
                if g.get("base_re") and abs(re_ - g["base_re"]) < 1e-9 and abs(gg - g["base_g"]) < 1e-9:
                    s = f"**{s}**"
                cells.append(s)
            out.append(f"| {_pct(re_)} | " + " | ".join(cells) + " |")
    vg = t.get("value_grid")
    if vg:
        out += ["", "### Value per share: EPS (rows) × P/E multiple (columns)", "",
                "| EPS | " + " | ".join(f"{m['multiple']:.1f}x ({m['case'].lower()})" for m in vg["multiples"]) + " |",
                "|---|" + "---|" * len(vg["multiples"])]
        for i, e in enumerate(vg["eps"]):
            cells = []
            for j, val in enumerate(vg["values"][i]):
                s = _money(val, 0)
                cells.append(f"**{s}**" if i == j else s)
            out.append(f"| {_money(e['eps'])} ({e['case'].lower()}) | " + " | ".join(cells) + " |")
    q = t.get("quarterly")
    if q:
        out += ["", "### Quarterly estimates", "",
                "| | " + " | ".join(p["label"] for p in q["periods"]) + " |", "|---|" + "---|" * len(q["periods"])]
        for line in q["lines"]:
            if "text" in line:
                cells = line["text"]
            else:
                cells = [((_money(x) if line.get("unit") == "$" else _num(x)) if x is not None else "gap")
                         for x in line["values"]]
            out.append(f"| {line['label']} | " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True)
    x = p.parse_args(argv)
    try:
        t = build(x.run)
    except TableError as e:
        print(f"TABLE ERROR: {e}", file=sys.stderr)
        return 2
    path = os.path.join(x.run, "calc", "report_tables.json")
    json.dump({"calc": "Report tables", "result": t}, open(path, "w"), indent=2, default=str)
    md = os.path.join(x.run, "calc", "report_tables.md")
    open(md, "w").write(markdown(t))
    print(f"saved -> {path}\nsaved -> {md}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
