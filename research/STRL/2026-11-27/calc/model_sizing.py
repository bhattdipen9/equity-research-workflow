"""Factor sizing on the Excel model of record (Sterling Model.xlsx). Builds a no-scenario work copy, flexes FY2027
drivers one at a time in Excel, records FY2027 adjusted EPS, pre-tax income and revenue, and solves for the
E-Infrastructure margin that reproduces consensus FY2027 adjusted EPS at consensus revenue.
Usage: python3 calc/model_sizing.py <out.json> [cons_eps cons_rev]   (run from the run folder)"""
import json, os, subprocess, sys
FMW = os.path.expanduser("~/Documents/Financial Modeling Workflow")
K = os.path.expanduser("~/.claude/skills/build-company-model/scripts")
sys.path.insert(0, K)
from excel_tools import Session
out_path = os.path.abspath(sys.argv[1])
cons_eps = float(sys.argv[2]) if len(sys.argv) > 2 else 27.90257
cons_rev = float(sys.argv[3]) if len(sys.argv) > 3 else 5768.73773
work = os.path.join(FMW, "_build_sterling.xlsx")
env = dict(os.environ, MODELKIT_NO_SCENARIOS="1")
subprocess.run([sys.executable, os.path.join(K, "build_model.py"), os.path.join(FMW, "configs", "sterling_config.py"), work],
               check=True, env=env, cwd=FMW, capture_output=True)
mp = json.load(open(os.path.splitext(work)[0] + ".map.json"))
R, DRV = mp["R"], mp["drivers"]
COL = "L"  # FY2027
s = Session(work)
res = {"source": "Excel recalculation of a no-scenario build (_build_sterling.xlsx) of configs/sterling_config.py", "year": 2027, "flex": []}
def read():
    s.calc()
    g = lambda k: float(s.get("Model", f"{COL}{R[k]}"))
    return dict(rev=g("rev_tot"), ei_rev=g("ei_rev"), ebit=g("is_ebit"), ebt=g("is_ebt"), ni=g("is_ni"), aeps=g("is_aeps"),
                eps=g("is_eps"), sh=g("is_sh"), m_ebit=g("m_ebit"))
def getd(key):
    return float(s.get("Assumptions", f"{COL}{DRV[key]}"))
def setd(key, v):
    s.set("Assumptions", f"{COL}{DRV[key]}", [[v]])
try:
    base = read(); res["base"] = base
    m0, g0 = getd("m_ei"), getd("rg_ei")
    res["base_drivers"] = {"m_ei": m0, "rg_ei": g0}
    for name, key, v in [("E-Infra margin -1pt", "m_ei", m0 - 0.01), ("E-Infra margin +1pt", "m_ei", m0 + 0.01),
                         ("E-Infra growth -10pt", "rg_ei", g0 - 0.10), ("E-Infra growth +10pt", "rg_ei", g0 + 0.10)]:
        setd(key, v); r = read(); setd(key, m0 if key == "m_ei" else g0)
        res["flex"].append(dict(name=name, key=key, value=v, aeps=r["aeps"], d_aeps=r["aeps"] - base["aeps"],
                                d_ebt=r["ebt"] - base["ebt"], d_rev=r["rev"] - base["rev"]))
    # consensus replication: E-Infra growth so total revenue = consensus, then bisect E-Infra margin to consensus EPS
    lo, hi = -0.5, 2.0
    for _ in range(40):
        mid = (lo + hi) / 2; setd("rg_ei", mid); r = read()
        if r["rev"] < cons_rev: lo = mid
        else: hi = mid
    g_c = (lo + hi) / 2; setd("rg_ei", g_c)
    lo, hi = 0.10, 0.35
    for _ in range(40):
        mid = (lo + hi) / 2; setd("m_ei", mid); r = read()
        if r["aeps"] < cons_eps: lo = mid
        else: hi = mid
    m_c = (lo + hi) / 2; setd("m_ei", m_c); rc = read()
    res["consensus_implied"] = dict(cons_eps=cons_eps, cons_rev=cons_rev, rg_ei=g_c, m_ei=m_c, **rc)
finally:
    s.close()
f = {x["name"]: x for x in res["flex"]}
res["derived"] = {"incremental_margin_ei_growth": f["E-Infra growth -10pt"]["d_ebt"] / f["E-Infra growth -10pt"]["d_rev"],
                  "aeps_per_1pt_ei_margin": f["E-Infra margin +1pt"]["d_aeps"], "pretax_per_1pt_ei_margin": f["E-Infra margin +1pt"]["d_ebt"],
                  "aeps_per_10pt_ei_growth": f["E-Infra growth +10pt"]["d_aeps"], "equivalent_tax_nci_rate_fy2027": 1 - res["base"]["ni"] / res["base"]["ebt"]}
json.dump(res, open(out_path, "w"), indent=1)
print(json.dumps(res, indent=1))
