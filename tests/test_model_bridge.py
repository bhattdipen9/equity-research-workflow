"""Tests for tools/model_bridge.py on a synthetic modelkit-shaped workbook (built at test
time with openpyxl, values written directly as if Excel had recalculated and saved).
Run: python3 tests/test_model_bridge.py"""
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import model_bridge as B  # noqa: E402

YEARS = [2023, 2024, 2025, 2026, 2027, 2028, 2029, 2030]
COLS = list(range(8, 16))
ROWS = {"yr": 7, "rev_tot": 10, "is_ebitda": 11, "is_ebit": 12, "is_ni": 13, "is_disc": 14, "is_sh": 15,
        "is_eps": 16, "is_aeps": 17, "cf_cfo": 20, "cf_capex": 21, "bs_cash": 24, "bs_ta": 25, "bs_se": 26,
        "bs_chk": 27, "t_sh": 43, "t_px": 44}
REV = [1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700]
NI = [100, 110, 120, 130, 140, 150, 160, 170]
SH = [100.0] * 8


def build(tmp, master="ALL CHECKS OK", rev_2025=1200, aeps_2026=1.40, rg_2027=0.08, snap=50.0,
          erp_date="2026-10-01", price_note=True, pdf="after", skeleton=True, select=("Yes", "No", "No"),
          best_rg_2027=0.10, model_re=0.045 + 1.2 * 0.042, comps=("AAA", "BBB", "CCC")):
    import openpyxl
    from openpyxl.comments import Comment
    import datetime as dt
    wb = openpyxl.Workbook()
    wb.active.title = "Cover"
    wb["Cover"]["B12"] = "Synthetic Co"
    for n in ("Index", "Summary", "Assumptions", "Scenarios", "Model", "Valuation", "Comps", "Beta", "Checks"):
        wb.create_sheet(n)
    m, a, v = wb["Model"], wb["Assumptions"], wb["Valuation"]
    rev = list(REV)
    rev[2] = rev_2025
    series = {"yr": YEARS, "rev_tot": rev, "is_ebitda": [x * 0.2 for x in rev], "is_ebit": [x * 0.15 for x in rev],
              "is_ni": NI, "is_disc": [10, 0, 0, 0, 0, 0, 0, 0], "is_sh": SH,
              "is_eps": [n / s for n, s in zip(NI, SH)],
              "is_aeps": [1.1, 1.2, 1.3, aeps_2026, 1.5, 1.6, 1.7, 1.8],
              "cf_cfo": [150] * 8, "cf_capex": [-40] * 8, "bs_cash": [50] * 8, "bs_ta": [2000] * 8,
              "bs_se": [900] * 8, "bs_chk": [0] * 8}
    for k, vals in series.items():
        m.cell(ROWS[k], 3, k.upper() if k != "yr" else None)
        for c, x in zip(COLS, vals):
            m.cell(ROWS[k], c, x)
    a["H8"], a["H10"], a["O8"], a["O9"] = 2025, 2026, 50.0, 100.0
    a["H11"], a["O16"], a["O17"] = dt.datetime(2026, 11, 26), 0.045, 0.042
    a["O19"], a["O20"] = 1.2, model_re
    cp = wb["Comps"]
    cp["C6"], cp["D6"] = "Company", "Ticker"
    for i, t in enumerate(comps):
        cp.cell(9 + i, 3, f"{t} Corp"); cp.cell(9 + i, 4, t)
    cp.cell(9 + len(comps) + 1, 3, "Excluded / not trading"); cp.cell(9 + len(comps) + 1, 4, "ZZZ")
    if price_note:
        a["O8"].comment = Comment("SYN close $50.00 on 2026-11-25, provider X.", "t")
    a["O16"].comment = Comment("10-year UST 4.50% on 2026-11-25.", "t")
    a["O17"].comment = Comment(f"Implied ERP 4.20% as of {erp_date}.", "t")
    for i in range(5):
        wb["Beta"].cell(30 + i, 2, dt.datetime(2026, 10, 26) + dt.timedelta(days=7 * i))
    wb["Comps"]["C47"] = "Sources: SEC XBRL; prices provider X 2026-11-25."
    sc = wb["Scenarios"]
    sc["C12"] = "Revenue growth - LIVE"
    paths = {"Base Case": [0.08, rg_2027, 0.07, 0.06, 0.05], "Best Case": [0.08, best_rg_2027, 0.09, 0.08, 0.07],
             "Worst Case": [0.08, 0.05, 0.04, 0.03, 0.03]}
    for r, (lab, vals) in zip((14, 15, 16), paths.items()):
        sc.cell(r, 3, lab)
        for c, x in zip(COLS[3:], vals):
            sc.cell(r, c, x)
    sc["C37"], sc["H37"] = "Driver", "Worst case"
    for i, (lab, sel) in enumerate(zip(("Revenue growth", "Margin", "Tax rate"), select)):
        for c, x in zip((3, 8, 9, 10, 11, 12), (lab, 40.0 + i, 60.0 - i, 20.0 - 2 * i, i + 1, sel)):
            sc.cell(38 + i, c, x)
    su = wb["Summary"]
    gaap = {"BASE": [1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7], "BEST": [1.0, 1.1, 1.2, 1.3, 1.6, 1.8, 2.0, 2.2],
            "WORST": [1.0, 1.1, 1.2, 1.3, 1.2, 1.25, 1.3, 1.35]}
    for top, (case, eps), dcf in zip((5, 29, 53), gaap.items(), (snap, 60.0, 40.0)):
        su.cell(top, 3, f"SUMMARY VALUES - {case} CASE")
        for c, y in zip(COLS, YEARS):
            su.cell(top + 2, c, y)
            su.cell(top + 19, c, eps[COLS.index(c)])
        su.cell(top + 7, 5, "Revenue"); su.cell(top + 19, 5, "Diluted EPS")
        su.cell(top + 20, 5, "DCF value per share"); su.cell(top + 20, 8, dcf)
    a.cell(41, 4, "Revenue growth"); a.cell(41, 7, "(%)"); a.cell(41, 17, "Yes"); a.cell(41, 18, "basis text")
    for c, x in zip(COLS, [None, 0.1, 0.09, 0.08, rg_2027, 0.07, 0.06, 0.05]):
        a.cell(41, c, x)
    v.cell(43, 3, "Diluted shares outstanding (MM)"); v.cell(43, 6, 100.0)
    v.cell(44, 3, "DCF value per share"); v.cell(44, 6, 50.0)
    wb["Checks"]["D4"] = master
    xlsx = os.path.join(tmp, "Synthetic Model.xlsx")
    wb.save(xlsx)
    if skeleton:
        open(os.path.join(tmp, "Synthetic Model - Skeleton.xlsx"), "wb").write(b"skeleton")
    if pdf:
        pp = os.path.join(tmp, "Synthetic Model.pdf")
        open(pp, "wb").write(b"%PDF-1.4 synthetic")
        t = os.path.getmtime(xlsx) + (60 if pdf == "after" else -3600)
        os.utime(pp, (t, t))
    mp = {"R": {**ROWS, "drv_rg": 41}, "A": {"last_fy": "H8", "fc1": "H10", "val_date": "H11", "price": "O8",
                                             "shares": "O9", "rf": "O16", "erp": "O17", "beta": "O19",
                                             "re": "O20"},
          "drivers": {"rg": 41}, "scenario_drivers": {"rg": 12}, "master": "Checks!$D$4"}
    json.dump(mp, open(os.path.join(tmp, "Synthetic Model.map.json"), "w"))
    return xlsx


def make_run(tmp, with_drivers=True, driver_2027=0.08, scenarios=True, base_metric=1.5, cd_best=0.10,
             cd_key="rg", reason=None, research_re=0.045 + 1.2 * 0.042, peers="AAA, BBB, CCC",
             peer_why=None, rdcf_wacc=None):
    run = os.path.join(tmp, "SYN", "2026-11-27")
    os.makedirs(os.path.join(run, "01_data"))
    os.makedirs(os.path.join(run, "calc"))
    with open(os.path.join(run, "01_data", "facts_SYN_annual.csv"), "w") as f:
        f.write("period_end,revenue,operating_income,net_income\n")
        for y, r, n, d in zip(YEARS[:3], REV[:3], NI[:3], [10, 0, 0]):
            f.write(f"{y}-12-31,{r * 1e6:.0f},{r * 0.15e6:.0f},{(n + d) * 1e6:.0f}\n")
    json.dump({"last_close": 50.0, "consensus_eps": {"0y": {"avg": 1.45}, "+1y": {"avg": 1.60}},
               "consensus_revenue": {"0y": {"avg": 1.31e9}, "+1y": {"avg": 1.45e9}}},
              open(os.path.join(run, "01_data", "snapshot_SYN.json"), "w"))
    json.dump({"calc": "Key data box", "result": {"inputs": {"price": 50.0, "diluted_shares": 100.0},
                                                  "enterprise_value": 5300.0}},
              open(os.path.join(run, "calc", "key_data.json"), "w"))
    if with_drivers:
        spec = {"critical_factor": "F1 demand", "values": {"2027": driver_2027}, "best": {"2027": cd_best},
                "worst": {"2027": 0.05}}
        if reason:
            spec["not_scenario_reason"] = reason
        json.dump({"drivers": {cd_key: spec},
                   "scenarios": {"metric": "eps", "basis": "adjusted", "year": 2027,
                                 "cases": {"Downside": "worst", "Base": "base", "Upside": "best"}}},
                  open(os.path.join(run, "calc", "critical_drivers.json"), "w"))
    import er_calc
    w = er_calc.wacc(rf=0.045, beta=1.2, erp=0.042, cost_of_debt=0.06, tax_rate=0.25, equity_value=5000.0,
                     debt=500.0)
    w["re"] = research_re
    json.dump({"calc": "WACC", "result": w}, open(os.path.join(run, "calc", "wacc.json"), "w"))
    rd = er_calc.reverse_dcf(50.0, 100.0, 300.0, 250.0, rdcf_wacc or w["wacc"], 0.03)
    json.dump({"calc": "Reverse DCF (priced-in growth)", "result": rd},
              open(os.path.join(run, "calc", "reverse_dcf.json"), "w"))
    open(os.path.join(run, "01_industry.md"), "w").write(
        f"# Industry\n\nPeer set (chosen on economics): {peers} · Excluded label peers and why: DDD (retail)\n")
    if peer_why and with_drivers:
        cdp = os.path.join(run, "calc", "critical_drivers.json")
        cdj = json.load(open(cdp))
        cdj["peer_differences"] = peer_why
        json.dump(cdj, open(cdp, "w"))
    if scenarios:
        # model adjusted EPS 2027 = 1.5 vs GAAP 1.4: adjustment 0.1/share; best GAAP 1.6, worst 1.2
        cases = [{"name": "Downside", "metric": 1.3}, {"name": "Base", "metric": base_metric},
                 {"name": "Upside", "metric": 1.7}]
        json.dump({"calc": "Scenarios", "result": {"price": 50.0, "cases": cases}},
                  open(os.path.join(run, "calc", "scenarios.json"), "w"))
    return run


def _flow(**kw):
    tmp = tempfile.mkdtemp()
    run_kw = {k: kw.pop(k) for k in ("with_drivers", "driver_2027", "scenarios", "base_metric", "cd_best",
                                     "cd_key", "reason", "research_re", "peers", "peer_why", "rdcf_wacc")
              if k in kw}
    tamper = kw.pop("tamper", False)
    xlsx = build(tmp, **kw)
    run = make_run(tmp, **run_kw)
    ex = B.export(xlsx, None)
    ex["archive"] = B.archive(ex, run)
    if tamper:
        open(os.path.join(run, "06_model", "Synthetic Model.xlsx"), "ab").write(b"x")
    B._save(os.path.join(run, "calc", "model_export.json"), "Model export", ex)
    r = B.check(run, "adjusted", 1.35, 1.45, None, 0.005)
    return tmp, run, r


def _status(r):
    return {g["gate"].split()[0]: g["status"] for g in r["gates"]}


def test_clean_model_passes():
    tmp, run, r = _flow()
    shutil.rmtree(tmp)
    assert r["verdict"] == "PASS", r["gates"]


def test_gates_catch_defects():
    cases = [({"master": "2 CHECKS FAILED"}, "G1"), ({"snap": 47.0}, "G2"), ({"rev_2025": 1250}, "G3"),
             ({"aeps_2026": 1.52}, "G4"), ({"driver_2027": 0.09}, "G6"), ({"with_drivers": False}, "G6"),
             ({"erp_date": "2026-06-01"}, "G7"), ({"price_note": False}, "G7"),
             ({"base_metric": 1.6}, "G8"), ({"cd_best": 0.12}, "G8"), ({"best_rg_2027": 0.12}, "G8"),
             ({"pdf": None}, "G9"), ({"pdf": "before"}, "G9"), ({"skeleton": False}, "G9"),
             ({"select": ("Yes", "Yes", "No")}, "G9"), ({"tamper": True}, "G9"),
             ({"model_re": 0.11}, "G10"), ({"research_re": 0.12}, "G10"), ({"peers": "AAA, BBB, EEE"}, "G10"),
             ({"comps": ("AAA", "BBB")}, "G10"), ({"rdcf_wacc": 0.12}, "G10")]
    for kw, gate in cases:
        tmp, run, r = _flow(**kw)
        shutil.rmtree(tmp)
        assert _status(r)[gate] == "FAIL" and r["verdict"] == "FAIL", (kw, r["gates"])


def test_g8_pending_and_not_scenario_driver():
    tmp, run, r = _flow(scenarios=False)
    shutil.rmtree(tmp)
    assert _status(r)["G8"] == "PENDING" and r["verdict"] == "PENDING", r["gates"]
    # a critical driver that is not a model scenario driver fails G8 unless the reason is recorded
    tmp, run, r = _flow(cd_key="tax", reason=None)
    shutil.rmtree(tmp)
    assert _status(r)["G8"] == "FAIL", r["gates"]
    tmp, run, r = _flow(cd_key="tax", reason="tax set by statute; scenario-invariant")
    shutil.rmtree(tmp)
    assert _status(r)["G8"] == "PASS", r["gates"]


def test_g10_peer_difference_with_reason_passes():
    tmp, run, r = _flow(peers="AAA, BBB, CCC, EEE", peer_why={"EEE": "segment peer, no LTM filing yet"})
    shutil.rmtree(tmp)
    assert _status(r)["G10"] == "PASS", r["gates"]


def test_archive_copies_model_map_pdf():
    tmp, run, r = _flow()
    files = sorted(os.listdir(os.path.join(run, "06_model")))
    shutil.rmtree(tmp)
    assert files == ["Synthetic Model.map.json", "Synthetic Model.pdf", "Synthetic Model.xlsx"], files


def test_estimates_use_model_and_unrounded_consensus():
    tmp, run, r = _flow()
    inp, res = B.estimates(run, "adjusted", 3)
    shutil.rmtree(tmp)
    y1 = res["years"][0]
    assert y1["label"] == "FY2026E" and abs(y1["eps_ours"] - 1.40) < 1e-9
    assert abs(y1["revenue_consensus"] - 1310.0) < 1e-6          # raw dollars -> $ millions
    assert abs(y1["pe_consensus"] - 50.0 / 1.45) < 1e-9
    assert res["years"][2]["eps_consensus"] is None and "FY2028E consensus eps" in res["gaps"]


def test_uncalculated_workbook_is_refused():
    tmp = tempfile.mkdtemp()
    xlsx = build(tmp)
    import openpyxl
    wb = openpyxl.load_workbook(xlsx)
    wb["Model"].cell(ROWS["rev_tot"], 12).value = None            # a forecast cell without a cached value
    wb.save(xlsx)
    try:
        B.export(xlsx, None)
        assert False, "export should refuse"
    except B.BridgeError as e:
        assert "recalculate" in str(e)
    finally:
        shutil.rmtree(tmp)


def test_statements_markdown():
    tmp, run, r = _flow()
    md = B.statements(run, 3)
    shutil.rmtree(tmp)
    assert "### Income statement" in md and "### Balance sheet" in md and "### Cash flow statement" in md
    assert "| $m | 2023A | 2024A | 2025A | 2026E | 2027E | 2028E |" in md


if __name__ == "__main__":
    bad = 0
    for n, fn in list(globals().items()):
        if n.startswith("test_"):
            try:
                fn(); print("PASS", n)
            except AssertionError as e:
                bad += 1; print("FAIL", n, e)
    sys.exit(1 if bad else 0)
