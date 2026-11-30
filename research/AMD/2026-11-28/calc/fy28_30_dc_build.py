"""FY2028-2030 Data Center forecast for AMD, built by the layered process:
1. FY2028 bottom-up from customer contracts (GW x revenue per GW) plus server CPUs.
2. FY2029-30 top-down: hold AMD's FY2028 share of the accelerator market (contracts give no later dates).
3. Cross-checks: implied GW vs contracted pace, server share x market, base rates, consensus.

Every input carries its evidence id. Writes calc/fy28_30_dc_build.json.
Run: python3 calc/fy28_30_dc_build.py
"""
import json
import math
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent
cfb = json.load(open(RUN / "calc/critical_factor_build.json"))
cons = json.load(open(RUN / "calc/capiq_consensus.json"))["result"]["Revenue"]
segs = {s["key"]: s for s in json.load(open(RUN / "calc/model_export.json"))["result"]["segments"]}

base27 = cfb["cases"]["base"]
FY27 = {
    "gw": base27["gw"],                       # E809/E923 (our FY2027 base)
    "rev_per_gw_m": base27["rev_per_gw_m"],    # E671
    "server_m": base27["server_m"],            # E601 'double'
    "ai_net_m": base27["ai_net_m"],
    "dc_m": base27["dc_rev_m"],
}
CONTRA_PER_GW = cfb["inputs"]["contra_per_gw_m"]  # E656/E707

# Accelerator market, $bn (SemiAnalysis revised 13-Nov-2026, E1101; prior series for the upside)
MKT_REVISED = {2027: 627, 2028: 758, 2029: 796, 2030: 923}
MKT_PRIOR = {2027: 770, 2028: 1054, 2029: 1352, 2030: 1531}  # SemiAnalysis prior series as stated in E1101

# Server CPU market 2030, $bn (E1124): Bernstein bear 137, UBS 170, Bernstein base 223. AMD revenue share 46.2% (E1122).
SERVER_SHARE = 0.462

# First tranches (GW): OpenAI 1 (E121), Meta 1 (E122), Anthropic 1 (E509/E610), HUMAIN 0.25 (E613)
FIRST_TRANCHES = 1.0 + 1.0 + 1.0 + 0.25

# Later-tranche pace (GW/yr): OpenAI 6 GW over 4-5 yrs (E1013) -> 6/4.5; Meta 6 GW over 4 yrs (E1005);
# Anthropic 2nd GW 'up to', undated (E1023/E1028); HUMAIN 1 GW by 2030 (E613) -> 0.75 over 2028-30.
PACE = {"openai": 6 / 4.5, "meta": 6 / 4.0, "anthropic_2nd_gw": 1.0, "humain": 0.75 / 3}

# JUDGEMENT CALLS (OUR_ESTIMATE). Each has a cautious, neutral and generous value backed by evidence.
# The base case uses NEUTRAL values; the lean test below runs all-cautious and all-generous to see whether
# any gap to consensus survives the evidenced range (house rule: differentiation is tested, never manufactured).
JUDGEMENT = {
    "p_openai": {"cautious": 0.60, "neutral": 0.675, "generous": 0.75,
                 "evidence": "against: budget cut to ~$600bn (E615), site resets/pauses (E1018-E1020), missed targets (E1030), competing 10 GW Broadcom + NVIDIA (E1021); for: leasing via neoclouds can still carry AMD (E1020), AMD sees expanded plans (E1003)"},
    "p_meta": {"cautious": 0.75, "neutral": 0.80, "generous": 0.85,
               "evidence": "against: TPU rental/purchase talks, MTIA (E622, E1017); for: funding intact (E621), Oct-2026 partnership advance (E1015)"},
    "p_anthropic_2nd_gw": {"cautious": 0.50, "neutral": 0.50, "generous": 0.50,
                           "evidence": "'up to' 2 GW, second GW undated (E1023/E1028); no evidence either way, so 50%"},
    "p_humain": {"cautious": 0.75, "neutral": 0.75, "generous": 0.75, "evidence": "announced 1 GW by 2030 (E613)"},
    "rev_per_gw_growth": {"cautious": 0.10, "neutral": 0.16, "generous": 0.22,
                          "evidence": "cautious: below all evidence because AMD prices at a discount (E768); generous: independent model +22%/yr (E670); NVIDIA all-in +40% per generation (E659) not used (includes non-AMD content); HBM cost pass-through raises ASP (E762, E758); neutral = midpoint"},
    "share_step_2029_30": {"cautious": 0.0, "neutral": 0.005, "generous": 0.01,
                           "evidence": "for gains: MI500 multi-GW plans (E1003), SemiAnalysis cites AMD among reasons for NVIDIA's cut (E1102); against: custom chips ~half of shipments by 2029 (E1105), NVIDIA 70-75% through 2030 (E1109); neutral = +0.5pt/yr"},
    "server_mkt_2030_bn": {"cautious": 137.0, "neutral": 170.0, "generous": 223.0,
                           "evidence": "E1124: Bernstein bear 137 / UBS 170 / Bernstein base 223; Street range 120-170; company claims >200 (E1125) excluded; neutral = median of third-party base cases"},
}
# Non-judgement source choice: accelerator market = SemiAnalysis revised series (E1101), the newest full series; it sits
# at or above other current forecasts for 2029 (Gartner $548.7bn E1106, Dell'Oro $446bn E1105). Its prior series is
# superseded by the same firm, so it is used only in the Best case, not as an independent alternative.
LEAN = {"base": "neutral", "worst": None, "best": None}
PROB = {
    "base": {"openai": JUDGEMENT["p_openai"]["neutral"], "meta": JUDGEMENT["p_meta"]["neutral"],
             "anthropic_2nd_gw": JUDGEMENT["p_anthropic_2nd_gw"]["neutral"], "humain": JUDGEMENT["p_humain"]["neutral"]},
    "worst": {"openai": 0.30, "meta": 0.50, "anthropic_2nd_gw": 0.0, "humain": 0.50},
    "best": {"openai": 1.0, "meta": 1.0, "anthropic_2nd_gw": 1.0, "humain": 1.0},
}
RPG_GROWTH = {"worst": 0.0, "base": JUDGEMENT["rev_per_gw_growth"]["neutral"], "best": 0.20}
# Share step per year in 2029-30 on top of the FY2028 share
SHARE_STEP = {"worst": 0.0, "base": JUDGEMENT["share_step_2029_30"]["neutral"], "best": 0.01}
SERVER_MKT_2030 = {"worst": 137.0, "base": JUDGEMENT["server_mkt_2030_bn"]["neutral"], "best": 223.0}
MARKET = {"worst": MKT_REVISED, "base": MKT_REVISED, "best": MKT_PRIOR}


def case(name):
    c27 = cfb["cases"][name]  # each scenario starts from its own FY2027 case (model scenario paths)
    FY27 = {"gw": c27["gw"], "rev_per_gw_m": c27["rev_per_gw_m"], "server_m": c27["server_m"],
            "ai_net_m": c27["ai_net_m"], "dc_m": c27["dc_rev_m"]}
    p = PROB[name]
    carry = max(FIRST_TRANCHES - FY27["gw"], 0.0)
    later28 = sum(PACE[k] * p[k] for k in PACE)
    gw28 = carry + later28
    rpg = {2027: FY27["rev_per_gw_m"]}
    for y in (2028, 2029, 2030):
        rpg[y] = rpg[y - 1] * (1 + RPG_GROWTH[name])
    ai = {2027: FY27["ai_net_m"], 2028: gw28 * (rpg[2028] - CONTRA_PER_GW)}
    mkt = MARKET[name]
    share = {2027: ai[2027] / (mkt[2027] * 1000), 2028: ai[2028] / (mkt[2028] * 1000)}
    for i, y in enumerate((2029, 2030), start=1):
        share[y] = share[2028] + SHARE_STEP[name] * i
        ai[y] = share[y] * mkt[y] * 1000
    gw = {2027: FY27["gw"], 2028: gw28}
    contracted_pace = {}
    for y in (2029, 2030):
        gw[y] = ai[y] / (rpg[y] - CONTRA_PER_GW)
        contracted_pace[y] = sum(PACE[k] * p[k] for k in ("openai", "meta", "humain"))
    # Server CPUs: constant growth from FY2027 to share x market in 2030
    srv30 = SERVER_SHARE * SERVER_MKT_2030[name] * 1000
    g_srv = (srv30 / FY27["server_m"]) ** (1 / 3) - 1
    srv = {2027: FY27["server_m"]}
    for y in (2028, 2029, 2030):
        srv[y] = srv[y - 1] * (1 + g_srv)
    dc = {y: srv[y] + ai[y] for y in (2027, 2028, 2029, 2030)}
    growth = {y: dc[y] / dc[y - 1] - 1 for y in (2028, 2029, 2030)}
    return {
        "gw": {y: round(v, 2) for y, v in gw.items()},
        "gw_2028_parts": {"first_tranche_carryover": round(carry, 2),
                          **{k: round(PACE[k] * p[k], 3) for k in PACE}},
        "gw_contracted_pace_probability_weighted": {y: round(v, 2) for y, v in contracted_pace.items()},
        "gw_contracted_pace_unweighted": round(PACE["openai"] + PACE["meta"] + PACE["humain"], 2),
        "rev_per_gw_gross_m": {y: round(v, 0) for y, v in rpg.items()},
        "ai_net_m": {y: round(v, 0) for y, v in ai.items()},
        "ai_growth": {y: round(ai[y] / ai[y - 1] - 1, 4) for y in (2028, 2029, 2030)},
        "accelerator_market_bn": mkt,
        "ai_share_of_market": {y: round(v, 4) for y, v in share.items()},
        "server_m": {y: round(v, 0) for y, v in srv.items()},
        "server_growth": round(g_srv, 4),
        "server_2030_check": {"share": SERVER_SHARE, "market_bn": SERVER_MKT_2030[name]},
        "dc_m": {y: round(v, 0) for y, v in dc.items()},
        "dc_growth": {y: round(v, 4) for y, v in growth.items()},
        "dc_cagr_2027_30": round((dc[2030] / dc[2027]) ** (1 / 3) - 1, 4),
    }


out = {"calc": "FY2028-30 Data Center build", "inputs": {  # deep-copied below so the lean test cannot alter it
    "fy27_base": FY27, "contra_per_gw_m": CONTRA_PER_GW, "first_tranches_gw": FIRST_TRANCHES,
    "pace_gw_per_yr": PACE, "probabilities": PROB, "rev_per_gw_growth": RPG_GROWTH,
    "share_step": SHARE_STEP, "judgement": JUDGEMENT, "market_revised_bn": MKT_REVISED, "market_prior_bn": MKT_PRIOR,
    "server_share": SERVER_SHARE, "server_market_2030_bn": SERVER_MKT_2030}}
out["inputs"] = json.loads(json.dumps(out["inputs"], default=str))
out["cases"] = {n: case(n) for n in ("base", "worst", "best")}

# Consensus-implied Data Center: consensus revenue less our model's Client & Gaming and Embedded (proxy, as in FY2027)
ci = {}
for y in (2027, 2028, 2029, 2030):
    nondc = segs["cg"]["rev"][str(y)] + segs["em"]["rev"][str(y)]
    ci[y] = cons[str(y)]["mean"] - nondc
out["consensus_implied_dc_m"] = {y: round(v, 0) for y, v in ci.items()}
out["consensus_implied_dc_growth"] = {y: round(ci[y] / ci[y - 1] - 1, 4) for y in (2028, 2029, 2030)}
out["consensus_n"] = {y: cons[str(y)]["n"] for y in (2028, 2029, 2030)}
b = out["cases"]["base"]["dc_m"]
out["base_vs_consensus_implied_pct"] = {y: round(b[y] / ci[y] - 1, 4) for y in (2028, 2029, 2030)}
srv28 = out["cases"]["base"]["server_m"][2028]
rpg28 = out["cases"]["base"]["rev_per_gw_gross_m"][2028]
out["consensus_implied_ai_2028_m"] = round(ci[2028] - srv28, 0)
out["consensus_implied_ai_share"] = {y: round((ci[y] - out["cases"]["base"]["server_m"][y]) / (MKT_REVISED[y] * 1000), 4) for y in (2028, 2029, 2030)}
out["consensus_implied_gw_2028_at_base_rev_per_gw"] = round((ci[2028] - srv28) / (rpg28 - CONTRA_PER_GW), 2)
def lean_case(level):
    """Base-case structure with every judgement call set to one level."""
    global RPG_GROWTH, SHARE_STEP, SERVER_MKT_2030
    saved = (dict(PROB["base"]), dict(RPG_GROWTH), dict(SHARE_STEP), dict(SERVER_MKT_2030))
    PROB["base"].update({"openai": JUDGEMENT["p_openai"][level], "meta": JUDGEMENT["p_meta"][level],
                         "anthropic_2nd_gw": JUDGEMENT["p_anthropic_2nd_gw"][level], "humain": JUDGEMENT["p_humain"][level]})
    RPG_GROWTH["base"] = JUDGEMENT["rev_per_gw_growth"][level]
    SHARE_STEP["base"] = JUDGEMENT["share_step_2029_30"][level]
    SERVER_MKT_2030["base"] = JUDGEMENT["server_mkt_2030_bn"][level]
    c = case("base")
    PROB["base"], RPG_GROWTH, SHARE_STEP, SERVER_MKT_2030 = saved[0], saved[1], saved[2], saved[3]
    return {"dc_m": c["dc_m"], "dc_growth": c["dc_growth"], "gw_2028": c["gw"][2028],
            "vs_consensus_implied": {y: round(c["dc_m"][y] / ci[y] - 1, 4) for y in (2028, 2029, 2030)}}
out["lean_test"] = {lvl: lean_case(lvl) for lvl in ("cautious", "neutral", "generous")}
out["lean_test"]["note"] = ("All judgement calls at one level. A gap to consensus counts as robust only if it has the same sign "
                            "and exceeds the materiality threshold at the generous level too.")
out["current_model_dc_growth"] = {y: segs["dc"]["g"][str(y)] for y in (2028, 2029, 2030)}

# Base-rate checks (01_data/agents/fade_base_rates.json): year-3 growth of earlier AI hardware ramps
fb = json.load(open(RUN / "01_data/agents/fade_base_rates.json"))
out["base_rate_note"] = ("Episodes: NVIDIA DC FY2024-27 +217/+142/+68/~+107% (E1201-); Cisco, Qualcomm, early NVIDIA "
                         "show a down year when customer capex turned; Base Rate Book: >$50bn sales, 5-yr real CAGR >=20% in 0.9% of cases.")
out["base_rate_episodes_available"] = list(fb["episodes"].keys())
json.dump(out, open(RUN / "calc/fy28_30_dc_build.json", "w"), indent=1, default=str)
for n, c in out["cases"].items():
    print(n, "GW", c["gw"], "AI", c["ai_net_m"], "share", c["ai_share_of_market"])
    print("   server", c["server_m"], "g", c["server_growth"], "DC", c["dc_m"], "growth", c["dc_growth"], "cagr", c["dc_cagr_2027_30"])
    print("   contracted pace pw", c["gw_contracted_pace_probability_weighted"], "unweighted", c["gw_contracted_pace_unweighted"])
print("consensus implied DC", out["consensus_implied_dc_m"], out["consensus_implied_dc_growth"], out["consensus_n"])
print("cons implied GW 2028", out["consensus_implied_gw_2028_at_base_rev_per_gw"], out["consensus_implied_ai_2028_m"])
print("lean test", {k: v["vs_consensus_implied"] for k, v in out["lean_test"].items() if k != "note"})
print("base vs consensus", out["base_vs_consensus_implied_pct"], "current model g", out["current_model_dc_growth"])
