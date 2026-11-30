#!/usr/bin/env python3
"""
model_bridge.py — one forecast, two views: connects the Financial Modeling Workflow's
Excel model (skills build-company-model / sec-historicals / valuation-inputs) to an
equity-research run folder.

The Excel model is the MODEL OF RECORD: the research run never keeps a second, competing
forecast. The critical-factor view lives in named driver cells of that model, and this
bridge reads the model's cached (Excel-recalculated) values by row key from its
`.map.json`, checks them against the run's facts, and produces the report exhibits.

Usage
  model_bridge.py export     --xlsx "<Company> Model.xlsx" [--map X.map.json] --run <run>
        -> <run>/calc/model_export.json   (statements, drivers, DCF, inputs, checks)
  model_bridge.py check      --run <run> [--eps-basis adjusted|gaap]
                             (--guide-low L --guide-high H | --no-guidance "reason") [--tol 0.005]
        -> <run>/calc/model_check.json    (gates G1-G10; verdict PASS/PENDING/FAIL)
  model_bridge.py estimates  --run <run> [--eps-basis adjusted|gaap] [--years 3]
        -> <run>/calc/estimates_input.json + calc/estimates.json (via er_calc.estimates_table)
  model_bridge.py statements --run <run> [--years 3]
        -> <run>/calc/statements.md       (report section 14 tables, history + forecast)

Gates (model_check.json)
  G1 integrity      master check reads ALL CHECKS OK; balance-sheet check row is zero
  G2 base case      the live outputs equal the Base-case snapshot (scenario switch reset)
  G3 history ties   revenue, operating income and net income (continuing + discontinued)
                    equal the SEC facts in 01_data/facts_*_annual.csv within --tol
  G4 anchor test    first forecast year EPS (basis) inside company guidance, or a recorded
                    --no-guidance reason
  G5 market inputs  model price and diluted shares equal the run's (snapshot / key data)
  G6 critical drivers  calc/critical_drivers.json values equal the model's driver cells:
                    the out-of-consensus view is visibly in the model of record
  G7 input freshness   price, valuation date, risk-free rate, ERP, beta sample end and comps
                    prices are dated (source notes on the model) and within MAX_AGE_DAYS of the run
  G8 scenario alignment  critical drivers are model scenario drivers whose Best/Worst paths equal
                    the research's; calc/scenarios.json case metrics equal the model's Base/Best/
                    Worst cases (mapping in critical_drivers.json 'scenarios'); snapshots ordered.
                    PENDING (verdict PENDING) until the valuation phase writes calc/scenarios.json
  G10 shared inputs  model Re = rf + beta x ERP; calc/wacc.json (er_calc.py wacc --model-export) uses the
                    model's Re; every DCF / reverse-DCF title has a central file at that WACC; the
                    model's Comps tickers equal 01_industry.md's peer set (differences need a reason in
                    critical_drivers.json 'peer_differences')
  G9 deliverables   PDF exported after the model was saved, Skeleton template, driver sensitivity
                    table whose selection equals the scenario drivers, and the 06_model/ archive
export also copies the model, row map and PDF into <run>/06_model/ (archive).

critical_drivers.json
  {"drivers": {"<driver key>": {"critical_factor": "F1 ...", "values": {"2027": 0.30},
                                "best": {"2027": 0.37}, "worst": {"2027": 0.16},
                                "not_scenario_reason": "(only if not a model scenario driver)"}},
   "peer_differences": {"<ticker>": "why it is in only one of the two peer sets"},
   "scenarios": {"metric": "eps|revenue|ebitda|net_income|dcf", "basis": "adjusted|gaap",
                 "year": 2027, "cases": {"Downside": "worst", "Base": "base", "Upside": "best"}}}
Excel itself is needed only to recalculate (build-company-model: excel_tools.py recalc);
this tool only reads saved values and never writes to the workbook.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import json
import os
import re
import shutil
import sys
import warnings

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

HIST_COLS = (8, 9, 10)          # H:J
FC_COLS = (11, 12, 13, 14, 15)  # K:O
ALL_COLS = HIST_COLS + FC_COLS

# Statement lines exported for the report (key, label override or None). Keys follow the
# modelkit contract; company-specific keys (e.g. is_aeps) are included when present.
IS_KEYS = ["rev_tot", "is_cor", "is_ebitda", "is_dep", "is_ebit", "is_aebit", "is_int", "is_ebt",
           "is_tax", "is_ni", "is_disc", "is_sh", "is_eps", "is_aeps", "is_dps"]
BS_KEYS = ["bs_cash", "bs_rec", "bs_inv", "bs_tca", "bs_ppe", "bs_gw", "bs_intang", "bs_ta",
           "bs_ap", "bs_tcl", "bs_notes", "rv_end", "bs_tl", "bs_se", "bs_tle"]
CF_KEYS = ["cf_ni", "cf_dep", "cf_sbc", "cf_wc", "cf_cfo", "cf_capex", "cf_acq", "cf_cfi",
           "cf_notes", "cf_div", "cf_rep", "cf_cff", "cf_chg", "cf_end", "cf_fcf"]
VAL_KEYS = ["t_fcfe", "t_base", "t_g", "t_re", "t_tv", "t_pvtv", "t_pvf", "t_eq", "t_sh", "t_px",
            "t_cur", "t_up", "t_tvpct"]

# G7: oldest acceptable input, in calendar days before the run date. Market prices and the
# risk-free rate move daily; Damodaran's implied ERP is published about monthly; a weekly beta
# sample should end within a month of the run.
MAX_AGE_DAYS = {"price": 7, "valuation_date": 7, "rf": 7, "comps_prices": 14, "beta_sample_end": 31,
                "erp": 100}
# G8: research scenario metric vs the model's case. Base and GAAP cases tie to 0.1%. Adjusted EPS
# for Best/Worst is the case's GAAP EPS plus the Base case's per-share adjustment (the model keeps
# adjusted EPS live for the active case only), so it ties to 2%.
SCEN_TOL_EXACT, SCEN_TOL_ADJ = 0.001, 0.02
CASE_NAMES = ("base", "best", "worst")


class BridgeError(RuntimeError):
    pass


def _sha(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _save(path: str, title: str, obj) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        json.dump({"calc": title, "result": obj}, fh, indent=2, default=str)
    print(f"saved -> {path}")


def _load(path: str, title: str | None = None):
    if not os.path.exists(path):
        raise BridgeError(f"missing {path}")
    raw = json.load(open(path))
    if title and raw.get("calc") != title:
        raise BridgeError(f"{path} is not a '{title}' file")
    return raw["result"] if isinstance(raw, dict) and "result" in raw else raw


def _label(ws, row: int) -> str:
    for col in (3, 4, 2):
        v = ws.cell(row, col).value
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


# --------------------------------------------------------------------------- #
# export
# --------------------------------------------------------------------------- #
def export(xlsx: str, map_path: str | None) -> dict:
    import openpyxl
    map_path = map_path or os.path.splitext(xlsx)[0] + ".map.json"
    if not os.path.exists(xlsx):
        raise BridgeError(f"model not found: {xlsx}")
    if not os.path.exists(map_path):
        raise BridgeError(f"row map not found: {map_path} (build-company-model writes it beside the model)")
    mp = json.load(open(map_path))
    R, A = mp["R"], mp["A"]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        wb = openpyxl.load_workbook(xlsx, data_only=True)
    ms, asum, vs = wb["Model"], wb["Assumptions"], wb["Valuation"]
    years = [ms.cell(R["yr"], c).value for c in ALL_COLS]
    if any(not isinstance(y, int) for y in years):
        raise BridgeError(f"year row unreadable: {years}")
    inputs = {k: asum[c].value for k, c in A.items()}
    last_fy = inputs.get("last_fy")
    if not isinstance(last_fy, int):
        raise BridgeError("Assumptions last_fy has no cached value — recalculate the model in Excel first")

    def line(key):
        r = R[key]
        vals = [ms.cell(r, c).value for c in ALL_COLS]
        return {"label": _label(ms, r), "values": dict(zip(map(str, years), vals))}

    st = {}
    for group, keys in (("income_statement", IS_KEYS), ("balance_sheet", BS_KEYS), ("cash_flow", CF_KEYS)):
        st[group] = {k: line(k) for k in keys if k in R}
    rev = st["income_statement"]["rev_tot"]["values"]
    if any(rev[str(y)] is None for y in years if y > last_fy):
        raise BridgeError("forecast cells have no cached values — open and recalculate the model in Excel "
                          "(excel_tools.py recalc) and save before exporting")
    chk = [ms.cell(R["bs_chk"], c).value for c in ALL_COLS] if "bs_chk" in R else []
    sheet, cell = mp["master"].replace("$", "").split("!")
    master = wb[sheet][cell].value
    val = {k: {"label": _label(vs, R[k]), "value": vs.cell(R[k], 6).value} for k in VAL_KEYS if k in R}
    drivers = {}
    for k, r in mp.get("drivers", {}).items():
        drivers[k] = {"label": asum.cell(r, 4).value, "unit": asum.cell(r, 7).value,
                      "values": {str(y): asum.cell(r, c).value for y, c in zip(years, ALL_COLS)},
                      "scenario_driver": asum.cell(r, 17).value, "basis": asum.cell(r, 18).value}
    # Summary snapshots: 'DCF value per share' rows in case order (Base live/snapshot, Best, Worst)
    snaps = []
    if "Summary" in wb.sheetnames:
        for row in wb["Summary"].iter_rows():
            vals = [c.value for c in row]
            if "DCF value per share" in vals:
                nums = [v for v in vals if isinstance(v, (int, float))]
                snaps.append(nums)
    return {
        "input_dates": _input_dates(wb, A),
        "scenario_cases": _scenario_cases(wb, mp, years),
        "case_snapshots": _case_snapshots(wb),
        "sensitivity": _sensitivity(wb),
        "deliverables": _deliverables(xlsx),
        "comps_tickers": _comps_tickers(wb),
        "source": {"xlsx": os.path.abspath(xlsx), "map": os.path.abspath(map_path), "sha256": _sha(xlsx),
                   "modified": dt.datetime.fromtimestamp(os.path.getmtime(xlsx)).isoformat(timespec="seconds"),
                   "company": wb["Cover"]["B12"].value if "Cover" in wb.sheetnames else None,
                   "exported": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
        "units": "$ millions except per-share; values are Excel's cached results",
        "last_fy": last_fy, "years": years,
        "historical_years": [y for y in years if y <= last_fy],
        "forecast_years": [y for y in years if y > last_fy],
        "inputs": inputs, "master_check": master, "bs_check": chk,
        "statements": st, "valuation": val, "drivers": drivers,
        "scenario_drivers": list(mp.get("scenario_drivers", {}).keys()),
        "summary_dcf_rows": snaps,
        "segments": _segments(ms, R, mp, asum, years),
        "dcf_sensitivity": _dcf_grid(vs, R),
        "ratios": {k: line(k) for k in ("m_roe", "rev_g", "m_ebitda", "m_ebit", "m_ni", "is_seg")
                   if k in R},
    }


def enrich(run: str) -> dict:
    """Add segments, the DCF grid and ratio rows to an existing export, read from the archived
    model of record in <run>/06_model/ (same SHA-256 as the export), so an older run gains the
    tables without re-exporting a model that may have changed since."""
    import openpyxl
    p = os.path.join(run, "calc", "model_export.json")
    ex = _load(p, "Model export")
    arc = (ex.get("archive") or {})
    xp = os.path.join(run, (arc.get("xlsx") or {}).get("path", ""))
    mp_p = os.path.join(run, (arc.get("map") or {}).get("path", ""))
    if not (os.path.isfile(xp) and os.path.isfile(mp_p)):
        raise BridgeError("no archived model and row map in 06_model/ — run model_bridge.py export")
    if _sha(xp) != ex["source"]["sha256"]:
        raise BridgeError("the archived model differs from the exported version — re-export instead")
    mp = json.load(open(mp_p))
    R = mp["R"]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        wb = openpyxl.load_workbook(xp, data_only=True)
    ms, asum, vs = wb["Model"], wb["Assumptions"], wb["Valuation"]
    years = ex["years"]

    def line(key):
        r = R[key]
        return {"label": _label(ms, r), "values": {str(y): ms.cell(r, c).value for y, c in zip(years, ALL_COLS)}}
    ex["segments"] = _segments(ms, R, mp, asum, years)
    ex["dcf_sensitivity"] = _dcf_grid(vs, R)
    ex["ratios"] = {k: line(k) for k in ("m_roe", "rev_g", "m_ebitda", "m_ebit", "m_ni", "is_seg") if k in R}
    return ex


def _segments(ms, R: dict, mp: dict, asum, years) -> list:
    """Segment revenue, operating income and margin from the Model sheet. A segment is a prefix
    p with rows p_rev / p_oi (the build writes them for every rg_<p> revenue driver); its name
    comes from that driver's label ('Data Center revenue growth' -> 'Data Center')."""
    out = []
    for key, r in mp.get("drivers", {}).items():
        if not key.startswith("rg_"):
            continue
        p = key[3:]
        if f"{p}_rev" not in R or f"{p}_oi" not in R:
            continue
        label = str(asum.cell(r, 4).value or p)
        name = re.sub(r"(?i)\s+revenue growth.*$", "", label).strip()
        seg = {"key": p, "name": name}
        for f in ("rev", "oi", "m", "g"):
            if f"{p}_{f}" in R:
                seg[f] = {str(y): ms.cell(R[f"{p}_{f}"], c).value for y, c in zip(years, ALL_COLS)}
        out.append(seg)
    return out


def _dcf_grid(vs, R: dict) -> dict:
    """The Valuation sheet's value-per-share grid (rows: cost of equity, columns: terminal growth)."""
    if "v_sens" not in R:
        return {}
    r0 = R["v_sens"]
    head_c = next((c for c in range(1, 12) if isinstance(vs.cell(r0, c).value, str)
                   and "\\" in vs.cell(r0, c).value), None)
    if head_c is None:
        return {}
    cols = []
    c = head_c + 1
    while isinstance(vs.cell(r0, c).value, (int, float)):
        cols.append(vs.cell(r0, c).value)
        c += 1
    rows, vals = [], []
    r = r0 + 1
    while isinstance(vs.cell(r, head_c).value, (int, float)):
        rows.append(vs.cell(r, head_c).value)
        vals.append([vs.cell(r, head_c + 1 + j).value for j in range(len(cols))])
        r += 1
    return {"rows": "cost of equity", "cols": "terminal growth", "re": rows, "g": cols, "value_per_share": vals}


# --------------------------------------------------------------------------- #
# export helpers for gates G7-G9 (read the workbook, never write it)
# --------------------------------------------------------------------------- #
DATE_RE = re.compile(r"(20\d\d-\d\d-\d\d)")


def _iso(v):
    if isinstance(v, (dt.datetime, dt.date)):
        return v.strftime("%Y-%m-%d")
    m = DATE_RE.search(v) if isinstance(v, str) else None
    return m.group(1) if m else None


def _input_dates(wb, A: dict) -> dict:
    """Dates of the market inputs, from the source notes (cell comments) build-company-model writes on
    the Assumptions inputs, the Beta sheet's price series and the Comps sheet's source line."""
    asum = wb["Assumptions"]
    out = {}
    for key in ("price", "rf", "erp"):
        cell = A.get(key)
        note = asum[cell].comment.text if cell and asum[cell].comment else None
        out[key] = {"date": _iso(note), "source": note}
    vd = asum[A["val_date"]].value if "val_date" in A else None
    out["valuation_date"] = {"date": _iso(vd), "source": "Assumptions valuation date"}
    beta_end = None
    if "Beta" in wb.sheetnames:
        ds = [c.value for c in wb["Beta"]["B"] if isinstance(c.value, (dt.datetime, dt.date))]
        beta_end = max(ds).strftime("%Y-%m-%d") if ds else None
    out["beta_sample_end"] = {"date": beta_end, "source": "last weekly return date on the Beta sheet"}
    comps, note = None, None
    if "Comps" in wb.sheetnames:
        for row in wb["Comps"].iter_rows():
            for c in row:
                if isinstance(c.value, str) and re.search(r"(?i)price", c.value) and DATE_RE.search(c.value):
                    d = max(DATE_RE.findall(c.value))
                    if comps is None or d > comps:
                        comps, note = d, c.value
    out["comps_prices"] = {"date": comps, "source": note}
    return out


def _scenario_cases(wb, mp: dict, years: list) -> dict:
    """Base / Best / Worst paths of each scenario driver from the Scenarios sheet."""
    if "Scenarios" not in wb.sheetnames:
        return {}
    ws, out = wb["Scenarios"], {}
    for key, live in mp.get("scenario_drivers", {}).items():
        d = {"label": (ws.cell(live, 3).value or "").replace(" - LIVE", "").strip()}
        for r in range(live + 1, live + 7):
            lab = ws.cell(r, 3).value
            for case in ("Base", "Best", "Worst"):
                if isinstance(lab, str) and lab.strip().lower() == f"{case.lower()} case":
                    d[case.lower()] = {str(y): ws.cell(r, c).value for y, c in zip(years, ALL_COLS)
                                       if ws.cell(r, c).value is not None}
                    d[case.lower() + "_rationale"] = ws.cell(r, 17).value
        out[key] = d
    return out


SNAP_LINES = {"Revenue": "revenue", "EBITDA": "ebitda", "Net Income": "net_income", "Diluted EPS": "eps",
              "DCF value per share": "dcf"}


def _case_snapshots(wb) -> dict:
    """The Summary sheet's frozen Base / Best / Worst blocks (columns C:O, not the LIVE block)."""
    if "Summary" not in wb.sheetnames:
        return {}
    ws, out, case, yrs = wb["Summary"], {}, None, {}
    for r in range(1, ws.max_row + 1):
        t = ws.cell(r, 3).value
        if isinstance(t, str) and t.startswith("SUMMARY VALUES - "):
            m = re.match(r"SUMMARY VALUES - (BASE|BEST|WORST) CASE$", t.strip())
            case = m.group(1).lower() if m else None
            if case:
                out[case], yrs = {}, {}
            continue
        if case is None:
            continue
        hdr = {c: ws.cell(r, c).value for c in ALL_COLS}
        if not yrs and all(isinstance(v, int) for v in hdr.values()):
            yrs = hdr
            continue
        lab = ws.cell(r, 5).value
        key = SNAP_LINES.get(lab.strip()) if isinstance(lab, str) else None
        if key == "dcf":
            out[case]["dcf"] = ws.cell(r, 8).value
        elif key and yrs:
            out[case][key] = {str(yrs[c]): ws.cell(r, c).value for c in ALL_COLS if ws.cell(r, c).value is not None}
    return out


def _sensitivity(wb) -> list:
    """The driver sensitivity (tornado) table on the Scenarios sheet."""
    if "Scenarios" not in wb.sheetnames:
        return []
    ws, rows, start = wb["Scenarios"], [], None
    for r in range(1, ws.max_row + 1):
        if ws.cell(r, 3).value == "Driver" and ws.cell(r, 8).value == "Worst case":
            start = r + 1
            break
    if start is None:
        return []
    for r in range(start, ws.max_row + 1):
        name = ws.cell(r, 3).value
        if not isinstance(name, str) or not name.strip():
            break
        rows.append({"driver": name.strip(), "worst": ws.cell(r, 8).value, "best": ws.cell(r, 9).value,
                     "swing": ws.cell(r, 10).value, "rank": ws.cell(r, 11).value,
                     "selected": ws.cell(r, 12).value})
    return rows


def _comps_tickers(wb) -> list:
    """Tickers of the comparable companies on the Comps sheet (rows under the 'Ticker' header,
    stopping at the 'Excluded' block)."""
    if "Comps" not in wb.sheetnames:
        return []
    ws, out, start = wb["Comps"], [], None
    for r in range(1, ws.max_row + 1):
        if ws.cell(r, 4).value == "Ticker":
            start = r + 1
            break
    for r in range(start or ws.max_row + 1, ws.max_row + 1):
        lab = ws.cell(r, 3).value
        if isinstance(lab, str) and lab.strip().lower().startswith("excluded"):
            break
        t = ws.cell(r, 4).value
        if isinstance(t, str) and re.fullmatch(r"[A-Z][A-Z0-9.\-]{0,7}", t.strip()):
            out.append(t.strip())
    return out


def _deliverables(xlsx: str) -> dict:
    """Step 8-9 outputs that sit beside the model: the PDF and the blank Skeleton template."""
    stem = os.path.splitext(xlsx)[0]
    out = {}
    for key, path in (("pdf", stem + ".pdf"), ("skeleton", stem + " - Skeleton.xlsx")):
        out[key] = ({"path": os.path.abspath(path), "sha256": _sha(path),
                     "modified": dt.datetime.fromtimestamp(os.path.getmtime(path)).isoformat(timespec="seconds")}
                    if os.path.exists(path) else None)
    return out


def archive(ex: dict, run: str) -> dict:
    """Copy the model, its row map and its PDF into <run>/06_model/ so the run is self-contained."""
    dest = os.path.join(run, "06_model")
    os.makedirs(dest, exist_ok=True)
    out = {}
    for key, src in (("xlsx", ex["source"]["xlsx"]), ("map", ex["source"]["map"]),
                     ("pdf", (ex.get("deliverables", {}).get("pdf") or {}).get("path"))):
        if src and os.path.exists(src):
            dst = os.path.join(dest, os.path.basename(src))
            shutil.copy2(src, dst)
            out[key] = {"path": os.path.relpath(dst, run), "sha256": _sha(dst)}
    return out


# --------------------------------------------------------------------------- #
# helpers on an export
# --------------------------------------------------------------------------- #
def _v(ex: dict, key: str, year: int):
    for grp in ex["statements"].values():
        if key in grp:
            return grp[key]["values"].get(str(year))
    return None


def _eps_key(ex: dict, basis: str) -> str:
    if basis == "adjusted":
        if "is_aeps" not in ex["statements"]["income_statement"]:
            raise BridgeError("model has no adjusted EPS row (is_aeps); use --eps-basis gaap or add the row")
        return "is_aeps"
    return "is_eps"


def _rel(a, b):
    return abs(a / b - 1) if b not in (0, None) and a is not None else float("inf")


def _run_files(run: str):
    facts = sorted(glob.glob(os.path.join(run, "01_data", "facts_*_annual.csv")))
    snap = sorted(glob.glob(os.path.join(run, "01_data", "snapshot_*.json")))
    return (facts[0] if facts else None), (snap[0] if snap else None)


# --------------------------------------------------------------------------- #
# check
# --------------------------------------------------------------------------- #
def check(run: str, basis: str, guide_low, guide_high, no_guidance: str | None, tol: float) -> dict:
    ex = _load(os.path.join(run, "calc", "model_export.json"), "Model export")
    gates = []

    def gate(code, ok, detail, pending=False):
        # PENDING: passes so far, but an input from a later phase is not there yet (verdict not PASS)
        gates.append({"gate": code, "status": "PENDING" if pending else ("PASS" if ok else "FAIL"),
                      "detail": detail})

    # G1 integrity
    chk = [c for c in ex.get("bs_check", []) if c is not None]
    gate("G1 integrity", isinstance(ex["master_check"], str) and "ALL CHECKS OK" in ex["master_check"]
         and all(abs(c) < 0.01 for c in chk),
         f"master check '{ex['master_check']}'; balance-sheet check max {max(map(abs, chk)) if chk else 'n/a'}")
    # G2 base case active
    rows = ex.get("summary_dcf_rows", [])
    live = ex["valuation"].get("t_px", {}).get("value")
    base_snap = rows[0][0] if rows and rows[0] else None
    gate("G2 base case", live is not None and base_snap is not None and _rel(live, base_snap) < 1e-6,
         f"live DCF/share {live}; Base snapshot {base_snap} (they differ if the scenario switch is not Base "
         "or snapshots are stale)")
    # G3 history ties to SEC facts
    facts_path, snap_path = _run_files(run)
    if not facts_path:
        gate("G3 history ties", False, "no 01_data/facts_*_annual.csv — run sec_edgar.py facts first")
    else:
        import csv
        rows_f = {r["period_end"][:4]: r for r in csv.DictReader(open(facts_path))}
        diffs, n = [], 0
        for y in ex["historical_years"]:
            f = rows_f.get(str(y))
            if not f:
                continue
            pairs = [("revenue", _v(ex, "rev_tot", y)), ("operating_income", _v(ex, "is_ebit", y))]
            ni = _v(ex, "is_ni", y)
            disc = _v(ex, "is_disc", y) or 0.0
            pairs.append(("net_income", None if ni is None else ni + disc))
            for col, mv in pairs:
                if not f.get(col) or mv is None:
                    continue
                n += 1
                sec = float(f[col]) / 1e6
                if _rel(mv, sec) > tol:
                    diffs.append(f"{y} {col}: model {mv:,.1f} vs SEC {sec:,.1f}")
        gate("G3 history ties", n > 0 and not diffs,
             f"{n} values compared ({os.path.basename(facts_path)}; net income = continuing + discontinued)"
             + ("; " + "; ".join(diffs) if diffs else ""))
    # G4 anchor test
    fy1 = ex["forecast_years"][0]
    eps1 = _v(ex, _eps_key(ex, basis), fy1)
    if guide_low is not None and guide_high is not None:
        ok = guide_low * (1 - tol) <= eps1 <= guide_high * (1 + tol)
        gate("G4 anchor test", ok, f"FY{fy1} {basis} EPS {eps1:.3f} vs guidance {guide_low}–{guide_high}")
    elif no_guidance:
        gates.append({"gate": "G4 anchor test", "status": "WAIVED",
                      "detail": f"FY{fy1} {basis} EPS {eps1:.3f}; no guidance: {no_guidance}"})
    else:
        gate("G4 anchor test", False, "give --guide-low/--guide-high, or --no-guidance with the reason")
    # G5 market inputs
    det, ok = [], True
    px, sh = ex["inputs"].get("price"), ex["valuation"].get("t_sh", {}).get("value") or ex["inputs"].get("shares")
    if snap_path:
        s = json.load(open(snap_path))
        if _rel(px, s.get("last_close")) > tol:
            ok = False
        det.append(f"price model {px} vs snapshot {s.get('last_close')}")
    kd_p = os.path.join(run, "calc", "key_data.json")
    if os.path.exists(kd_p):
        kd = _load(kd_p, "Key data box")["inputs"]
        if _rel(sh, kd["diluted_shares"]) > tol or _rel(px, kd["price"]) > tol:
            ok = False
        det.append(f"diluted shares model {sh} vs key data {kd['diluted_shares']}")
    else:
        ok = False
        det.append("calc/key_data.json missing (run er_calc.py key-data first)")
    gate("G5 market inputs", ok, "; ".join(det))
    # G6 critical drivers
    cd_p = os.path.join(run, "calc", "critical_drivers.json")
    if not os.path.exists(cd_p):
        gate("G6 critical drivers", False, "calc/critical_drivers.json missing — record which model driver "
                                           "cells carry each critical factor and their values")
    else:
        cd = json.load(open(cd_p))
        cd = cd.get("result", cd)
        bad, n = [], 0
        for key, spec in cd.get("drivers", {}).items():
            d = ex["drivers"].get(key)
            if d is None:
                bad.append(f"{key}: not a driver in the model")
                continue
            for y, want in spec.get("values", {}).items():
                n += 1
                got = d["values"].get(str(y))
                if got is None or abs(got - want) > max(1e-6, abs(want) * 1e-4):
                    bad.append(f"{key} {y}: model {got} vs research {want}")
        gate("G6 critical drivers", n > 0 and not bad,
             f"{n} driver values compared" + ("; " + "; ".join(bad) if bad else ""))
    cd_spec = None
    if os.path.exists(cd_p):
        cd_spec = json.load(open(cd_p))
        cd_spec = cd_spec.get("result", cd_spec)
    g7_freshness(ex, run, gate)
    scen_sha = g8_scenarios(ex, run, cd_spec, gate)
    g9_deliverables(ex, run, gate)
    g10_shared_inputs(ex, run, cd_spec, gate)
    st = [g["status"] for g in gates]
    verdict = "FAIL" if "FAIL" in st else ("PENDING" if "PENDING" in st else "PASS")
    return {"model": ex["source"], "eps_basis": basis, "tolerance": tol, "gates": gates, "verdict": verdict,
            "scenarios_sha256": scen_sha}


def _run_date(run: str):
    try:
        return dt.date.fromisoformat(os.path.basename(os.path.abspath(run)))
    except ValueError:
        return None


def g7_freshness(ex: dict, run: str, gate) -> None:
    """G7 — every market input of the model is dated and recent relative to the run date."""
    as_of = _run_date(run)
    dates = ex.get("input_dates")
    if as_of is None or not dates:
        gate("G7 input freshness", False, "run folder is not named YYYY-MM-DD" if as_of is None else
             "model export has no input dates — re-export with the current model_bridge.py")
        return
    bad, det = [], []
    for key, limit in MAX_AGE_DAYS.items():
        d = (dates.get(key) or {}).get("date")
        if not d:
            bad.append(f"{key}: no date in its source note")
            continue
        age = (as_of - dt.date.fromisoformat(d)).days
        det.append(f"{key} {d} ({age}d)")
        if age < 0:
            bad.append(f"{key} dated {d}, after the run date {as_of}")
        elif age > limit:
            bad.append(f"{key} {d} is {age} days old (limit {limit}) — refresh it (valuation-inputs)")
    gate("G7 input freshness", not bad, f"as of {as_of}: " + "; ".join(det) + ("; STALE: " + "; ".join(bad)
                                                                                 if bad else ""))


def _case_metric(ex: dict, case: str, metric: str, basis: str, year: str):
    """(value, tolerance, note) of a model case for the research scenario metric."""
    snaps = ex.get("case_snapshots", {})
    snap = (snaps.get(case) or {}).get(metric, {})
    if metric == "dcf":
        return (snaps.get(case) or {}).get("dcf"), SCEN_TOL_EXACT, "DCF/share snapshot"
    if metric == "eps" and basis == "adjusted":
        aeps, geps = _v(ex, "is_aeps", int(year)), _v(ex, "is_eps", int(year))
        if case == "base":
            return aeps, SCEN_TOL_EXACT, "model adjusted EPS"
        g = (snaps.get(case) or {}).get("eps", {}).get(year)
        base_g = (snaps.get("base") or {}).get("eps", {}).get(year, geps)
        if g is None or aeps is None or base_g is None:
            return None, SCEN_TOL_ADJ, "no snapshot"
        return g + (aeps - base_g), SCEN_TOL_ADJ, "case GAAP EPS + base adjustment/share"
    return (snap or {}).get(year), SCEN_TOL_EXACT, f"{metric} snapshot"


def g8_scenarios(ex: dict, run: str, cd: dict | None, gate):
    """G8 — the research scenarios and critical drivers use the model's Base / Best / Worst cases.
    Returns the sha256 of calc/scenarios.json that was checked (None when it does not exist yet)."""
    bad, det = [], []
    cases = ex.get("scenario_cases", {})
    snaps = ex.get("case_snapshots", {})
    if not cases or not all(c in snaps for c in CASE_NAMES):
        gate("G8 scenario alignment", False, "model export has no scenario cases or Base/Best/Worst snapshots "
                                             "— run excel_tools.py snapshots, then re-export")
        return None
    dcf = [snaps[c].get("dcf") for c in CASE_NAMES]
    if None in dcf or not dcf[2] < dcf[0] < dcf[1]:
        bad.append(f"snapshots not ordered Worst < Base < Best: {dcf}")
    for key, spec in ((cd or {}).get("drivers") or {}).items():
        if key not in cases:
            if not spec.get("not_scenario_reason"):
                bad.append(f"{key}: critical driver is not a model scenario driver — make it one (re-run the "
                           "driver sensitivity) or record not_scenario_reason")
            continue
        for case in ("best", "worst"):
            for y, want in (spec.get(case) or {}).items():
                got = (cases[key].get(case) or {}).get(str(y))
                if got is None or abs(got - want) > max(1e-6, abs(want) * 1e-4):
                    bad.append(f"{key} {case} {y}: model {got} vs research {want}")
        if not spec.get("best") or not spec.get("worst"):
            bad.append(f"{key}: record the research best/worst values in critical_drivers.json")
    sp = os.path.join(run, "calc", "scenarios.json")
    scen_sha = None
    if not os.path.exists(sp):
        det.append("calc/scenarios.json not written yet — re-run this check after the valuation phase")
        pending = True
    else:
        pending = False
        scen_sha = _sha(sp)
        res = _load(sp, "Scenarios")
        mapping = (cd or {}).get("scenarios")
        if not mapping:
            bad.append("critical_drivers.json has no 'scenarios' block mapping research cases to model cases")
        else:
            metric, basis, year = mapping.get("metric", "eps"), mapping.get("basis", "adjusted"), \
                str(mapping.get("year"))
            for name, case in mapping.get("cases", {}).items():
                rc = next((c for c in res.get("cases", []) if c.get("name") == name), None)
                if rc is None or case not in CASE_NAMES:
                    bad.append(f"scenario '{name}' -> '{case}': not in scenarios.json or not a model case")
                    continue
                want, tol_c, how = _case_metric(ex, case, metric, basis, year)
                got = rc.get("metric")
                ok = want is not None and got is not None and _rel(got, want) <= tol_c
                det.append(f"{name}={case} FY{year} {metric}: research {got} vs model {want} ({how})")
                if not ok:
                    bad.append(f"{name}: research {metric} {got} vs model {case} {want} — "
                               "two forecasts; put the research view in the model's case drivers")
    detail = "; ".join(det + (["MISMATCH: " + "; ".join(bad)] if bad else []))
    gate("G8 scenario alignment", not bad, detail or "aligned", pending=pending and not bad)
    return scen_sha


PEER_LINE = re.compile(r"(?im)^\s*Peer set \(chosen on economics\):\s*(.+?)(?:\s+·\s+Excluded.*)?$")


def research_peers(run: str):
    """Tickers on the 'Peer set (chosen on economics):' line of 01_industry.md (None if absent)."""
    p = os.path.join(run, "01_industry.md")
    m = PEER_LINE.search(open(p).read()) if os.path.exists(p) else None
    if not m or "{" in m.group(1):
        return None
    return sorted(set(re.findall(r"\b[A-Z][A-Z0-9]{0,5}(?:[.\-][A-Z])?\b", m.group(1))))


def g10_shared_inputs(ex: dict, run: str, cd: dict | None, gate) -> None:
    """G10 — the model and the research share one cost of equity, one WACC and one peer set."""
    bad, det = [], []
    mi = ex.get("inputs", {})
    rf, beta, erp, re_m = mi.get("rf"), mi.get("beta"), mi.get("erp"), mi.get("re")
    if None in (rf, beta, erp, re_m):
        bad.append("model inputs lack rf / beta / erp / re")
    else:
        capm = rf + beta * erp
        det.append(f"model Re {re_m:.4%} = {rf:.2%} + {beta:.3f} x {erp:.2%}")
        if abs(re_m - capm) > 1e-6:
            bad.append(f"model Re {re_m:.6f} is not rf + beta x ERP ({capm:.6f})")
    wp = os.path.join(run, "calc", "wacc.json")
    w = None
    if not os.path.exists(wp):
        bad.append("calc/wacc.json missing — run er_calc.py wacc --model-export calc/model_export.json ...")
    else:
        wr = _load(wp, "WACC")
        w = wr["wacc"]
        det.append(f"research WACC {w:.4%} on Re {wr['re']:.4%}")
        if re_m is None or abs(wr["re"] - re_m) > 1e-6:
            bad.append(f"research Re {wr['re']:.6f} differs from the model's {re_m}")
    if w is not None:
        for title in ("DCF", "Reverse DCF (priced-in growth)"):
            used = []
            for f in sorted(glob.glob(os.path.join(run, "calc", "*.json"))):
                try:
                    raw = json.load(open(f))
                except Exception:  # noqa: BLE001
                    continue
                if isinstance(raw, dict) and raw.get("calc") == title:
                    used.append((raw["result"].get("assumptions") or {}).get("wacc"))
            if used and not any(u is not None and abs(u - w) < 1e-6 for u in used):
                bad.append(f"no {title} file discounts at the research WACC {w:.6f} (found {used}); "
                           "the central case must, other rates are sensitivities")
            elif used:
                det.append(f"{title}: {len(used)} file(s), central at WACC")
    model_peers = sorted(set(ex.get("comps_tickers") or []))
    ours = research_peers(run)
    if ours is None:
        bad.append("01_industry.md has no filled 'Peer set (chosen on economics):' line")
    else:
        ticker = os.path.basename(os.path.dirname(os.path.abspath(run))).upper()
        ours = [t for t in ours if t != ticker]
        why = (cd or {}).get("peer_differences") or {}
        diff = sorted(set(model_peers) ^ set(ours))
        unexplained = [t for t in diff if not str(why.get(t, "")).strip()]
        det.append(f"peers model {model_peers} vs research {ours}")
        if unexplained:
            bad.append(f"peer sets differ on {unexplained} — use one set, or give the reason per ticker in "
                       "critical_drivers.json 'peer_differences'")
    gate("G10 shared inputs", not bad, "; ".join(det + (["MISMATCH: " + "; ".join(bad)] if bad else [])))


def g9_deliverables(ex: dict, run: str, gate) -> None:
    """G9 — evidence that build-company-model steps 7-10 ran on this version, and the archive matches."""
    bad, det = [], []
    dl = ex.get("deliverables") or {}
    src_mod = ex["source"]["modified"]
    pdf = dl.get("pdf")
    if not pdf:
        bad.append("no PDF beside the model (step 9: export and inspect every page)")
    elif pdf["modified"] < src_mod:
        bad.append(f"PDF {pdf['modified']} is older than the model {src_mod} — re-export the PDF")
    else:
        det.append("PDF newer than model")
    if not dl.get("skeleton"):
        bad.append("no '<Company> Model - Skeleton.xlsx' (step 8)")
    sens = ex.get("sensitivity") or []
    sel = {r["driver"] for r in sens if str(r.get("selected")).strip().lower() == "yes"}
    want = {c["label"] for c in (ex.get("scenario_cases") or {}).values()}
    if len(sens) < 3:
        bad.append(f"driver sensitivity table has {len(sens)} rows (step 7 needs at least 3)")
    elif sel != want:
        bad.append(f"sensitivity selection {sorted(sel)} differs from the scenario drivers {sorted(want)}")
    else:
        det.append(f"sensitivity {len(sens)} drivers, {len(sel)} selected = scenario drivers")
    arc = ex.get("archive") or {}
    xl = arc.get("xlsx")
    if not xl or not os.path.exists(os.path.join(run, xl["path"])):
        bad.append("model not archived in 06_model/ (model_bridge.py export does it)")
    elif _sha(os.path.join(run, xl["path"])) != ex["source"]["sha256"]:
        bad.append("06_model/ copy differs from the exported model")
    else:
        det.append("archived in 06_model/")
    gate("G9 deliverables", not bad, "; ".join(det + (["MISSING: " + "; ".join(bad)] if bad else [])))


# --------------------------------------------------------------------------- #
# estimates (report section 3)
# --------------------------------------------------------------------------- #
def estimates(run: str, basis: str, nyears: int) -> tuple[dict, dict]:
    import er_calc
    ex = _load(os.path.join(run, "calc", "model_export.json"), "Model export")
    kd = _load(os.path.join(run, "calc", "key_data.json"), "Key data box")
    _, snap_path = _run_files(run)
    cons_eps, cons_rev = {}, {}
    mapping = {}
    if snap_path:
        s = json.load(open(snap_path))
        fy1 = ex["forecast_years"][0]
        for k, off in (("0y", 0), ("+1y", 1)):
            y = fy1 + off
            mapping[k] = y
            e = (s.get("consensus_eps") or {}).get(k) or {}
            r = (s.get("consensus_revenue") or {}).get(k) or {}
            if e.get("avg") is not None:
                cons_eps[y] = e["avg"]
            if r.get("avg") is not None:
                cons_rev[y] = r["avg"] / 1e6          # provider reports raw currency units
    key = _eps_key(ex, basis)
    yrs = []
    for y in ex["forecast_years"][:nyears]:
        yrs.append({"label": f"FY{y}E",
                    "ours": {"revenue": _v(ex, "rev_tot", y), "ebitda": _v(ex, "is_ebitda", y),
                             "eps": _v(ex, key, y)},
                    "consensus": {"revenue": cons_rev.get(y), "ebitda": None, "eps": cons_eps.get(y)}})
    inp = {"price": kd["inputs"]["price"], "ev": kd["enterprise_value"], "years": yrs,
           "eps_basis": basis, "consensus_period_mapping": mapping,
           "note": "ours = model of record (calc/model_export.json); consensus from the snapshot, unrounded; "
                   "provider gives no consensus EBITDA and only two fiscal years"}
    res = er_calc.estimates_table(inp["price"], inp["ev"], yrs)
    res["eps_basis"] = basis
    return inp, res


# --------------------------------------------------------------------------- #
# statements (report section 14)
# --------------------------------------------------------------------------- #
def statements(run: str, nyears: int) -> str:
    ex = _load(os.path.join(run, "calc", "model_export.json"), "Model export")
    yrs = ex["historical_years"] + ex["forecast_years"][:nyears]
    head = "| $m | " + " | ".join(f"{y}A" if y in ex["historical_years"] else f"{y}E" for y in yrs) + " |"
    sep = "|---|" + "---|" * len(yrs)
    out = [f"<!-- generated by tools/model_bridge.py statements from {os.path.basename(ex['source']['xlsx'])} "
           f"(sha256 {ex['source']['sha256'][:12]}, exported {ex['source']['exported']}) -->"]
    titles = {"income_statement": "Income statement", "balance_sheet": "Balance sheet",
              "cash_flow": "Cash flow statement"}
    for grp, title in titles.items():
        out += ["", f"### {title}", "", head, sep]
        for k, ln in ex["statements"][grp].items():
            vals = [ln["values"].get(str(y)) for y in yrs]
            if all(v is None for v in vals):
                continue
            per_share = k in ("is_eps", "is_aeps", "is_dps")
            fmt = (lambda v: "—" if v is None else f"{v:,.2f}") if per_share else \
                  (lambda v: "—" if v is None else f"{v:,.1f}")
            label = ln["label"] + (" ($)" if per_share else "")
            out.append(f"| {label} | " + " | ".join(fmt(v) for v in vals) + " |")
    out += ["", f"Source: {ex['source']['company']} model of record ({os.path.basename(ex['source']['xlsx'])}); "
                "history ties to SEC filings (calc/model_check.json G3); forecast is our base case."]
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("export"); a.add_argument("--xlsx", required=True); a.add_argument("--map")
    a.add_argument("--run", required=True)
    a = sp.add_parser("enrich"); a.add_argument("--run", required=True)
    a = sp.add_parser("check"); a.add_argument("--run", required=True)
    a.add_argument("--eps-basis", choices=["adjusted", "gaap"], default="adjusted")
    a.add_argument("--guide-low", type=float); a.add_argument("--guide-high", type=float)
    a.add_argument("--no-guidance"); a.add_argument("--tol", type=float, default=0.005)
    a = sp.add_parser("estimates"); a.add_argument("--run", required=True)
    a.add_argument("--eps-basis", choices=["adjusted", "gaap"], default="adjusted")
    a.add_argument("--years", type=int, default=3)
    a = sp.add_parser("statements"); a.add_argument("--run", required=True)
    a.add_argument("--years", type=int, default=3)
    x = p.parse_args(argv)
    try:
        if x.cmd == "export":
            r = export(x.xlsx, x.map)
            r["archive"] = archive(r, x.run)
            _save(os.path.join(x.run, "calc", "model_export.json"), "Model export", r)
            print(f"{r['source']['company']}: years {r['years'][0]}–{r['years'][-1]}, "
                  f"last FY {r['last_fy']}, master '{r['master_check']}', "
                  f"DCF/share {r['valuation'].get('t_px', {}).get('value')}")
        elif x.cmd == "enrich":
            r = enrich(x.run)
            _save(os.path.join(x.run, "calc", "model_export.json"), "Model export", r)
            print(f"segments: {[s['name'] for s in r['segments']]}; "
                  f"DCF grid {len(r['dcf_sensitivity'].get('re', []))}x{len(r['dcf_sensitivity'].get('g', []))}")
        elif x.cmd == "check":
            r = check(x.run, x.eps_basis, x.guide_low, x.guide_high, x.no_guidance, x.tol)
            _save(os.path.join(x.run, "calc", "model_check.json"), "Model check", r)
            for g in r["gates"]:
                print(f"{g['status']:6} {g['gate']}: {g['detail']}")
            print("VERDICT:", r["verdict"] + (" (re-run after the valuation phase writes calc/scenarios.json)"
                                              if r["verdict"] == "PENDING" else ""))
            return 0 if r["verdict"] in ("PASS", "PENDING") else 1
        elif x.cmd == "estimates":
            inp, res = estimates(x.run, x.eps_basis, x.years)
            with open(os.path.join(x.run, "calc", "estimates_input.json"), "w") as fh:
                json.dump(inp, fh, indent=2)
            _save(os.path.join(x.run, "calc", "estimates.json"), "Estimates table", res)
            for y in res["years"]:
                print(y["label"], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in y.items()
                                   if k.startswith(("eps", "pe_", "ev_ebitda"))})
            if res["gaps"]:
                print("gaps:", ", ".join(res["gaps"]))
        elif x.cmd == "statements":
            md = statements(x.run, x.years)
            out = os.path.join(x.run, "calc", "statements.md")
            open(out, "w").write(md)
            print(f"saved -> {out}")
    except BridgeError as e:
        print(f"BRIDGE ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
