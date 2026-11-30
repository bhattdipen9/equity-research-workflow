"""Validator regression tests using course cases as fixtures:
GBM (workbook unit 5 'good' call) must PASS; Tonda ('bad' call) must FAIL;
a GBM report with a hand-edited target must FAIL on number tie-out (S5);
the industry phase (S15) blocks new runs, warns on old ones, and catches template
placeholders and an HHI that does not tie to calc; the full 16-section format (S16)
passes on a complete report and catches missing sections, untied numbers, missing
statements, false certification and placeholders."""
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import validate_report as V  # noqa: E402

GBM = os.path.join(HERE, "fixtures", "GBM", "2026-11-23")
TONDA = os.path.join(HERE, "fixtures", "TONDA", "2026-11-23")


def test_gbm_passes():
    r = V.validate(GBM)
    assert not r.fail, r.fail


def test_tonda_fails_for_the_right_reasons():
    r = V.validate(TONDA)
    codes = " ".join(r.fail)
    for code in ("S3", "S6", "S7", "S9", "S11", "S12", "S13", "S14"):
        assert code in codes, f"expected {code} failure; got {r.fail}"


def test_tampered_number_is_caught():
    tmp = tempfile.mkdtemp()
    dst = os.path.join(tmp, "GBM", "2026-11-23")
    shutil.copytree(GBM, dst)
    p = os.path.join(dst, "REPORT.md")
    txt = open(p).read().replace("$74.80", "$76.50")
    open(p, "w").write(txt)
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert any(f.startswith("S5") for f in r.fail), r.fail


def test_public_only_without_disclosure_fails():
    tmp = tempfile.mkdtemp()
    dst = os.path.join(tmp, "GBM", "2026-11-23")
    shutil.copytree(GBM, dst)
    p = os.path.join(dst, "04_evidence_log.csv")
    open(p, "w").write(open(p).read().replace(",LIVE,", ",THIRD_PARTY,"))
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert any(f.startswith("S13") for f in r.fail), r.fail


INDUSTRY = os.path.join(HERE, "fixtures", "INDUSTRY")


def _gbm_copy(date: str, with_industry: bool):
    tmp = tempfile.mkdtemp()
    dst = os.path.join(tmp, "GBM", date)
    shutil.copytree(GBM, dst)
    if date >= "2026-11-27":                               # GBM fixture is the 7-section format
        rp = os.path.join(dst, "REPORT.md")
        txt = open(rp).read().replace(
            "Research basis:", "Format: update note (ADViCE, 7 sections)\nResearch basis:", 1)
        open(rp, "w").write(txt)
    if with_industry:
        comp = os.path.join(HERE, "fixtures", "COMPANY")
        shutil.copy(os.path.join(comp, "01_company.md"), dst)
        os.makedirs(os.path.join(dst, "01_data"), exist_ok=True)
        shutil.copy(os.path.join(comp, "news_log.csv"), os.path.join(dst, "01_data", "news_log.csv"))
        for f in os.listdir(os.path.join(comp, "calc")):
            shutil.copy(os.path.join(comp, "calc", f), os.path.join(dst, "calc"))
        with open(os.path.join(dst, "04_evidence_log.csv"), "a") as fh:
            fh.write(open(os.path.join(comp, "evidence_extra.csv")).read())
        gov = os.path.join(HERE, "fixtures", "GOVERNANCE")
        shutil.copy(os.path.join(gov, "01_governance.md"), dst)
        for f in os.listdir(os.path.join(gov, "calc")):
            shutil.copy(os.path.join(gov, "calc", f), os.path.join(dst, "calc"))
        with open(os.path.join(dst, "04_evidence_log.csv"), "a") as fh:
            fh.write(open(os.path.join(gov, "evidence_extra.csv")).read())
        shutil.copy(os.path.join(INDUSTRY, "01_industry.md"), dst)
        for f in os.listdir(os.path.join(INDUSTRY, "calc")):
            shutil.copy(os.path.join(INDUSTRY, "calc", f), os.path.join(dst, "calc"))
    return tmp, dst


def test_industry_missing_warns_for_old_runs():
    r = V.validate(GBM)                                    # 2026-11-23 predates Phase 1b
    assert any(w.startswith("S15") for w in r.warn) and not any(f.startswith("S15") for f in r.fail)


def test_industry_missing_blocks_new_runs():
    tmp, dst = _gbm_copy("2026-11-27", with_industry=False)
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert any(f.startswith("S15") and "missing 01_industry.md" in f for f in r.fail), r.fail


def test_industry_complete_passes():
    tmp, dst = _gbm_copy("2026-11-27", with_industry=True)
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert not r.fail, r.fail


def test_industry_template_and_tampered_hhi_fail():
    tmp, dst = _gbm_copy("2026-11-27", with_industry=True)
    shutil.copy(os.path.join(HERE, "..", "templates", "01_industry.md"), dst)
    r = V.validate(dst)
    codes = " ".join(r.fail)
    assert "placeholders" in codes and "Five Forces" in codes and "hand-offs" in codes, r.fail
    shutil.copy(os.path.join(INDUSTRY, "01_industry.md"), dst)
    p = os.path.join(dst, "01_industry.md")
    open(p, "w").write(open(p).read().replace("HHI 1,800", "HHI 1,650"))
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert any("HHI" in f for f in r.fail), r.fail


FULL = os.path.join(HERE, "fixtures", "FULL")


def _can_print_pdf():
    try:
        import export_report as X
        X._browser()
        return True
    except Exception:  # noqa: BLE001
        return False


# PDF printing needs Chrome; machines without it test the Word path and fake the PDF entry.
EXPORT_FORMATS = ("pdf", "docx") if _can_print_pdf() else ("docx",)


def _full_copy(charts=True, export=True, company=True):
    tmp, dst = _gbm_copy("2026-11-27", with_industry=True)
    shutil.copy(os.path.join(FULL, "REPORT.md"), dst)
    shutil.copy(os.path.join(FULL, "company_report.json"), dst)
    for f in os.listdir(os.path.join(FULL, "calc")):
        shutil.copy(os.path.join(FULL, "calc", f), os.path.join(dst, "calc"))
    os.makedirs(os.path.join(dst, "01_data"), exist_ok=True)
    for f in os.listdir(os.path.join(FULL, "01_data")):
        shutil.copy(os.path.join(FULL, "01_data", f), os.path.join(dst, "01_data"))
    shutil.copytree(os.path.join(FULL, "06_model"), os.path.join(dst, "06_model"))
    if charts:                                  # draw the exhibits with the real tool
        import charts as C
        json.dump({"calc": "Charts", "result": C.build(dst)}, open(os.path.join(dst, "calc", "charts.json"), "w"))
    if export:                                  # and export the deliverables with the real tool
        import export_report as X
        json.dump({"calc": "Report export", "result": X.export(dst, formats=EXPORT_FORMATS)},
                  open(os.path.join(dst, "calc", "export.json"), "w"))
    if company:                                 # and the broker-format company report
        _company_report(dst)
    return tmp, dst


def _company_report(dst):
    import company_report as CR
    if EXPORT_FORMATS[0] == "pdf":
        CR.build(dst)
        return
    # no Chrome: record a stand-in build so the other rules are still exercised
    pdf = os.path.join(dst, "General Bavarian Motors AG (GBM) - Company Report 2026-11-27.pdf")
    open(pdf, "wb").write(b"%PDF-1.4 /Type /Page stand-in")
    ins = ["REPORT.md", "company_report.json"]
    json.dump({"calc": "Company report", "result": {
        "pdf": os.path.basename(pdf), "pdf_sha256": V._sha256(pdf), "pages": 1, "rating": "Buy",
        "price_target": json.load(open(os.path.join(dst, "calc", "advice_target.json")))["result"]["O_price_target"],
        "publisher_sha256": V._sha256(CR.PUBLISHER), "inputs": {i: V._sha256(os.path.join(dst, i)) for i in ins}}},
        open(os.path.join(dst, "calc", "company_report.json"), "w"))


def test_full_report_passes():
    tmp, dst = _full_copy()
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert not r.fail, r.fail


def test_full_report_defects_are_caught():
    import re
    tmp, dst = _full_copy()
    p = os.path.join(dst, "REPORT.md")
    good = open(p).read()
    cases = {
        "P/E (consensus) 9.92": good.replace("9.92x", "9.82x"),
        "'## 13. …Management…' missing": re.sub(r"(?s)## 13\. Management.*?(?=## 14\.)", "", good),
        "'Balance sheet' table missing": re.sub(r"(?s)### Balance sheet.*?(?=### Cash flow)", "", good),
        "remove the certification": good.replace("no registered research analyst has certified this report",
                                                 "I hereby certify these views"),
        "'Enterprise value' row": good.replace("| Enterprise value | $6,650m |", "| Enterprise value | |"),
        "must declare 'Format": good.replace("Format: full research report (16 sections)\n", ""),
        "placeholders": good.replace("Conflicts: none known.", "Conflicts: {relationships}"),
    }
    misses = []
    for expect, txt in cases.items():
        open(p, "w").write(txt)
        fails = " ".join(V.validate(dst).fail)
        if expect not in fails:
            misses.append((expect, fails[:300]))
    shutil.rmtree(tmp)
    assert not misses, misses


def test_model_of_record_rules():
    tmp, dst = _full_copy()
    calc = os.path.join(dst, "calc")
    ex_p = os.path.join(calc, "model_export.json")
    ex = json.load(open(ex_p))
    good_eps = ex["result"]["statements"]["income_statement"]["is_aeps"]["values"]["2027"]
    ex["result"]["statements"]["income_statement"]["is_aeps"]["values"]["2027"] = 7.10   # second forecast
    json.dump(ex, open(ex_p, "w"))
    fails = " ".join(V.validate(dst).fail)
    assert "second forecast" in fails, fails
    ex["result"]["statements"]["income_statement"]["is_aeps"]["values"]["2027"] = good_eps
    json.dump(ex, open(ex_p, "w"))
    mc_p = os.path.join(calc, "model_check.json")
    mc = json.load(open(mc_p))
    mc["result"]["gates"] = mc["result"]["gates"][:6]                   # checked with the old bridge
    json.dump(mc, open(mc_p, "w"))
    fails = " ".join(V.validate(dst).fail)
    assert "lacks gates G7, G8, G9" in fails, fails
    open(os.path.join(dst, "06_model", "GBM Model.xlsx"), "a").write("edited after export")
    fails = " ".join(V.validate(dst).fail)
    assert "not archived in 06_model/" in fails, fails
    json.dump({"calc": "Scenarios", "result": {"cases": []}}, open(os.path.join(calc, "scenarios.json"), "w"))
    fails = " ".join(V.validate(dst).fail)
    assert "changed after the model check" in fails, fails
    os.remove(ex_p)                                                     # no model at all
    fails = " ".join(V.validate(dst).fail)
    assert "no calc/model_export.json" in fails, fails
    open(os.path.join(dst, "06_model.md"), "w").write(
        "Model of record: research-only — non-US filer, no Excel model built\n")
    r = V.validate(dst)
    shutil.rmtree(tmp)
    assert not any(f.startswith("S17") for f in r.fail) and any(w.startswith("S17") for w in r.warn), r.fail


def test_old_runs_without_format_only_warn():
    r = V.validate(GBM)
    assert any(w.startswith("S16") for w in r.warn) and not any(f.startswith("S16") for f in r.fail)


def test_company_overview_rules():
    tmp, dst = _full_copy()
    p = os.path.join(dst, "01_company.md")
    good = open(p).read()
    cases = {
        "'Independent groups: 5'": good.replace("Independent groups: 5", "Independent groups: 9"),
        "'Recent developments' missing": good.replace("## 9. Recent developments", "## 9. News"),
        "placeholders": good.replace("Backlog not disclosed.", "Backlog: {amount}"),
        "total 38,000.0 not shown": good.replace("38,000", "38,500"),
    }
    misses = []
    for expect, txt in cases.items():
        open(p, "w").write(txt)
        fails = " ".join(V.validate(dst).fail)
        if expect not in fails:
            misses.append((expect, fails[:300]))
    open(p, "w").write(good)
    rp = os.path.join(dst, "REPORT.md")
    txt = open(rp).read().replace("[E20]", "")
    open(rp, "w").write(txt)
    fails = " ".join(V.validate(dst).fail)
    if "section 5 cites no evidence" not in fails:
        misses.append(("section 5 cites", fails[:300]))
    shutil.rmtree(tmp)
    assert not misses, misses


def test_governance_rules():
    tmp, dst = _full_copy()
    p = os.path.join(dst, "01_governance.md")
    good = open(p).read()
    cases = {
        "rating for 'Incentives' missing": good.replace("| Incentives | OK |", "| Incentives | Fine |"),
        "DEF 14A proxy statement is not cited": good.replace("[E30]", "[E34]"),
        "hit rate 75% from calc not shown": good.replace("Hit rate 75%", "Hit rate 80%"),
        "placeholders": good.replace("None in the fixture.", "{gap}"),
    }
    misses = []
    for expect, txt in cases.items():
        open(p, "w").write(txt)
        fails = " ".join(V.validate(dst).fail)
        if expect not in fails:
            misses.append((expect, fails[:300]))
    open(p, "w").write(good)
    rp = os.path.join(dst, "REPORT.md")
    txt = open(rp).read().replace("| Capital allocation | Watch |", "| Capital allocation | OK |")
    open(rp, "w").write(txt)
    fails = " ".join(V.validate(dst).fail)
    if "section 13 rating for 'Capital allocation'" not in fails:
        misses.append(("section 13 consistency", fails[:300]))
    os.remove(os.path.join(dst, "calc", "guidance_track.json"))
    fails = " ".join(V.validate(dst).fail)
    if "'no guidance given' not stated" not in fails:
        misses.append(("no guidance", fails[:300]))
    shutil.rmtree(tmp)
    assert not misses, misses


def test_chart_rules():
    tmp, dst = _full_copy()
    man = json.load(open(os.path.join(dst, "calc", "charts.json")))["result"]
    assert {c["id"] for c in man["charts"]} >= {"price_vs_benchmark", "revenue_margin", "estimates",
                                                "scenarios", "segment_mix"}, man["skipped"]
    rp = os.path.join(dst, "REPORT.md")
    good = open(rp).read()
    misses = []
    txt = good.replace("![Exhibit 2: GBM segment mix](charts/segment_mix.png)", "")
    open(rp, "w").write(txt)
    if "charts/segment_mix.png is not embedded" not in " ".join(V.validate(dst).fail):
        misses.append("not embedded")
    open(rp, "w").write(good.replace("![Exhibit 1:", "![EPS chart:"))
    if "alt text starting 'Exhibit" not in " ".join(V.validate(dst).fail):
        misses.append("alt text")
    open(rp, "w").write(good)
    ep = os.path.join(dst, "calc", "estimates.json")            # source changes after drawing -> stale
    d = json.load(open(ep))
    d["result"]["years"][0]["eps_ours"] = 6.9
    json.dump(d, open(ep, "w"))
    if "chart estimates is stale" not in " ".join(V.validate(dst).fail):
        misses.append("stale")
    shutil.rmtree(tmp)
    assert not misses, misses


def test_export_rules():
    tmp, dst = _full_copy()
    man = json.load(open(os.path.join(dst, "calc", "export.json")))["result"]
    if "pdf" not in {o["format"] for o in man["outputs"]}:
        print("  (no Chrome: PDF path not exercised)")
    rp = os.path.join(dst, "REPORT.md")
    txt = open(rp).read() + "\nA sentence added after export.\n"
    open(rp, "w").write(txt)
    fails = " ".join(V.validate(dst).fail)
    shutil.rmtree(tmp)
    assert "export is stale" in fails, fails


def test_missing_export_blocks():
    tmp, dst = _full_copy(export=False)
    fails = " ".join(V.validate(dst).fail)
    shutil.rmtree(tmp)
    assert "calc/export.json missing" in fails, fails


def test_sotp_rules():
    import er_calc as E
    tmp, dst = _full_copy(export=False)
    segs = [{"name": "Autos", "metric": "EBIT FY2026E", "value": 3000, "multiple": 9, "low": 8, "high": 10,
             "peers": "fixture auto OEM peers"},
            {"name": "Financial services", "metric": "EBIT FY2026E", "value": 1000, "multiple": 7, "low": 6,
             "high": 8, "peers": "fixture captive-finance peers"}]
    res = E.sotp(segs, net_debt=300, shares=100, price=63.5, corporate={"value": -200, "multiple": 8},
                 group_metric=3800)
    json.dump({"calc": "Sum of the parts", "result": res}, open(os.path.join(dst, "calc", "sotp.json"), "w"))
    rp = os.path.join(dst, "REPORT.md")
    good = open(rp).read()
    fails = " ".join(V.validate(dst).fail)
    missing_value = f"SOTP value per share {res['per_share']:,.2f}" in fails
    txt = good.replace("## 10. Scenarios", f"SOTP cross-check: ${res['per_share']:,.2f} per share.\n\n## 10. Scenarios")
    open(rp, "w").write(txt)
    shown_ok = not any(f.startswith("S22") for f in V.validate(dst).fail)
    bad = E.sotp(segs, net_debt=300, shares=100, price=63.5, corporate={"value": -200, "multiple": 8},
                 group_metric=4500)
    json.dump({"calc": "Sum of the parts", "result": bad}, open(os.path.join(dst, "calc", "sotp.json"), "w"))
    adds_up_caught = "don't add up" in " ".join(V.validate(dst).fail)
    shutil.rmtree(tmp)
    assert missing_value and shown_ok and adds_up_caught, (missing_value, shown_ok, adds_up_caught)


def test_company_report_rules():
    tmp, dst = _full_copy()
    ok = not V.validate(dst).fail
    sp = os.path.join(dst, "company_report.json")
    good = open(sp).read()
    open(sp, "w").write(good.replace("Fixture scenarios.", "Fixture scenarios, 31.7% upside."))
    fails = " ".join(V.validate(dst).fail)
    stale_and_untraced = "stale: company_report.json" in fails and "31.7" in fails
    open(sp, "w").write(good)
    cr_p = os.path.join(dst, "calc", "company_report.json")
    cr = json.load(open(cr_p))
    cr["result"]["rating"] = "NR"; cr["result"]["price_target"] = None
    json.dump(cr, open(cr_p, "w"))
    rating_caught = "Buy/Hold/Sell" in " ".join(V.validate(dst).fail)
    os.remove(cr_p)
    missing_caught = "company_report.json missing" in " ".join(V.validate(dst).fail)
    shutil.rmtree(tmp)
    assert ok and stale_and_untraced and rating_caught and missing_caught, \
        (ok, stale_and_untraced, rating_caught, missing_caught)


if __name__ == "__main__":
    bad = 0
    for n, fn in list(globals().items()):
        if n.startswith("test_"):
            try:
                fn(); print("PASS", n)
            except AssertionError as e:
                bad += 1; print("FAIL", n, e)
    sys.exit(1 if bad else 0)
