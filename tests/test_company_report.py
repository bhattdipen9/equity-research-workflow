"""Tests for tools/company_report.py's rules (no Chrome needed): number tracing, tokens,
the body transform (sections 4-15 only, jargon removed, file paths and [E#] turned into
superscript references, exhibits numbered from 3) and the NR / rated consistency check.
The full PDF build is exercised by tests/test_validator.py (test_company_report_rules).
Run: python3 tests/test_company_report.py"""
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import company_report as CR  # noqa: E402

MD = """# Acme (ACM): No call
View: No-call
# Front page
## 1. Headline and rating (Conclusion)
Front text $9.99.
## 4. Investment summary
- What matters: margin 21.3% (calc/ours_vs_cons.json) [E1][E2].
### How we differ (FaVeS)
| Element | Ours |
|---|---|
| Forecast | $26.38 |
Source: calc/advice_target.json. Takeaway: small gap.
![Exhibit 2: Scenarios](charts/scenarios.png)
The Magic Number is $121.7m (PASS; calc/materiality.json).
## 16. Disclosures
Process notes.
"""


def test_untraced_numbers():
    corpus = "EPS $26.38, margin 21.3%, dated 2027-01-11, backlog $2.0bn"
    assert CR.untraced_numbers("margin 21.3% and $2.0bn from January 11, 2027", corpus) == []
    assert CR.untraced_numbers("upside 31.7% to {base_value}", corpus) == ["31.7"]
    assert CR.untraced_numbers("{eps_ours} vs {eps_cons}", corpus) == []


def test_fill_tokens():
    txt, miss = CR.fill("EPS {eps_ours}, {nope}", {"eps_ours": "$26.38"})
    assert txt == "EPS $26.38, {nope}" and miss == ["nope"]


def test_pct_has_no_negative_zero():
    assert CR.pct(-0.00004) == "+0.0%"
    assert CR.pct(-0.054) == "−5.4%"


def test_transform_body():
    t = CR.transform_body(MD, [], {"E1": {}, "E2": {}})
    b = t["body"]
    assert "Front text" not in b and "Process notes" not in b          # sections 1-3 and 16 dropped
    assert "FaVeS" not in b and "Magic Number" not in b and "PASS" not in b
    assert "calc/" not in b and t["refs"][0] == "calc/ours_vs_cons.json"
    assert "<sup class='e'>1,2</sup>" in b and t["evidence"] == ["E1", "E2"]
    assert "Exhibit 3: How we differ from consensus" in b and "Exhibit 4: Scenarios" in b
    assert "Takeaway: small gap." in b and t["exhibits"] == 4
    assert t["images"] == ["charts/scenarios.png"]


def test_missing_evidence_reported():
    assert CR.transform_body(MD, [], {"E1": {}})["missing_evidence"] == ["E2"]


def test_rating_must_match_view():
    tmp = tempfile.mkdtemp()
    run = os.path.join(tmp, "ACM", "2026-11-28")
    os.makedirs(run)
    open(os.path.join(run, "REPORT.md"), "w").write(MD)
    json.dump({"rating": "Buy"}, open(os.path.join(run, "company_report.json"), "w"))
    try:
        CR.build(run, check_only=True)
        raised = ""
    except CR.BuildError as e:
        raised = str(e)
    shutil.rmtree(tmp)
    assert "must be rated NR" in raised, raised


if __name__ == "__main__":
    bad = 0
    for n, fn in list(globals().items()):
        if n.startswith("test_"):
            try:
                fn(); print("PASS", n)
            except AssertionError as e:
                bad += 1; print("FAIL", n, e)
    sys.exit(1 if bad else 0)
