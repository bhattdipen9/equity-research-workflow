"""Differentiation check (house rule: differentiation is tested, never manufactured).
A forecast gap counts as differentiated only if (1) it exceeds the materiality threshold at NEUTRAL judgement inputs and
(2) it keeps its sign and stays material at the GENEROUS (pro-consensus) end of the evidenced range.
EPS at cautious/generous = model EPS (neutral) + Data Center revenue difference x model DC margin x (1 - tax) / shares.
Writes calc/differentiation_check.json."""
import json
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent
J = lambda p: json.load(open(RUN / p))
b = J("calc/fy28_30_dc_build.json")
ex = J("calc/model_export.json")["result"]
seg = {s["key"]: s for s in ex["segments"]}
aeps = ex["statements"]["income_statement"]["is_aeps"]["values"]
cons = J("calc/capiq_consensus.json")["result"]["EPS Normalized"]
mat = J("calc/materiality.json")["result"]
adv = J("calc/advice_target.json")["result"]
SHARES, TAX = 1682.2, 0.13  # model FY2028 diluted shares; non-GAAP tax rate (model)
thr = mat["inputs"]["threshold"]
lt = b["lean_test"]
rows = {}
for lvl in ("cautious", "neutral", "generous"):
    rows[lvl] = {}
    for y in ("2028", "2029", "2030"):
        d = lt[lvl]["dc_m"][y] - lt["neutral"]["dc_m"][y]
        eps = aeps[y] + d * seg["dc"]["m"][y] * (1 - TAX) / SHARES
        rows[lvl][y] = {"eps": round(eps, 2), "consensus": round(cons[y]["mean"], 2), "n": cons[y]["n"],
                        "vs_consensus": round(eps / cons[y]["mean"] - 1, 4)}
verdict = {}
for y in ("2028", "2029", "2030"):
    n_gap, g_gap = rows["neutral"][y]["vs_consensus"], rows["generous"][y]["vs_consensus"]
    material_neutral = abs(n_gap) >= thr
    robust = material_neutral and (n_gap * g_gap > 0) and abs(g_gap) >= thr
    verdict[y] = {"material_at_neutral": material_neutral, "robust_across_range": robust}
out = {"calc": "Differentiation check", "threshold": thr, "eps_by_lean": rows, "verdict_by_year": verdict,
       "fy2027": {"ours": round(aeps["2027"], 2), "consensus": round(cons["2027"]["mean"], 2),
                  "vs_consensus": round(aeps["2027"] / cons["2027"]["mean"] - 1, 4),
                  "breakeven_gross_per_gw_m": J("calc/fy27_breakeven.json")["breakeven_gross_per_gw_m"],
                  "note": "FY2027 gap rests on revenue/GW $14.21bn (our mid) vs $15-20bn sell-side framing; at the break-even revenue per GW (calc/fy27_breakeven.json, E1301) our FY2027 DC equals consensus-implied"},
       "advice_J": adv["J_analyst_vs_cons_Y2"], "advice_verdict_mechanical": adv["verdict"],
       "differentiated": any(v["robust_across_range"] for v in verdict.values())}
json.dump(out, open(RUN / "calc/differentiation_check.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("verdict_by_year", "fy2027", "advice_J", "differentiated")}, indent=1))
