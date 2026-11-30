"""Scenario metric = FY2027 adjusted EPS per model case: case GAAP EPS + Base-case adjustment per share (bridge G8 convention)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(HERE, "model_export.json")))["result"]
cs = m["case_snapshots"]
import openpyxl
base_gaap = cs["base"]["eps"]["2027"]
BASE_ADJ = 15.2192  # model is_aeps FY2027 Base (AMD Model.xlsx Model sheet, adjusted EPS row), read below
wb = openpyxl.load_workbook(os.path.join(os.path.dirname(HERE), "06_model", "AMD Model.xlsx"), data_only=True)
R = json.load(open(os.path.join(os.path.dirname(HERE), "06_model", "AMD Model.map.json")))["R"]
BASE_ADJ = wb["Model"][f"L{R['is_aeps']}"].value
adj_ps = BASE_ADJ - base_gaap
out = {c: dict(gaap_eps_2027=round(cs[c]["eps"]["2027"], 4), adj_eps_2027=round(cs[c]["eps"]["2027"] + adj_ps, 4),
               revenue_2027=round(cs[c]["revenue"]["2027"], 1), dcf=cs[c]["dcf"]) for c in ("worst", "base", "best")}
out["base_adjustment_per_share"] = round(adj_ps, 4)
json.dump(out, open(os.path.join(HERE, "scenario_metrics.json"), "w"), indent=1); print(json.dumps(out))
