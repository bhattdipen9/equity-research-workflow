"""Phase 5 lean build of the two critical drivers for FY2027 (and their Best/Worst paths), from filed and management
figures in the evidence log. Output: calc/critical_factor_build.json, which feeds the model config
(~/Documents/Financial Modeling Workflow/data/sterling/research_drivers.json) and calc/critical_drivers.json.
All inputs are stated with evidence ids; assumptions are labelled OUR_ESTIMATE."""
import json
src = json.load(open("calc/model_sizing.json"))
cons = src["consensus_implied"]                      # consensus-implied E-Infra growth / margin on the model of record

# ---------------- F1: E-Infrastructure margin = mix of CEC (electrical) and site development ----------------
q3_ei_rev, q3_cec_rev = 1302.739, 425.6              # Q3-26 E-Infra revenue (10-Q) and CEC revenue (release) [E215][E107]
cec_share_q3 = q3_cec_rev / q3_ei_rev
fy26_ei = 2805.472 + (4680.0 - 3557.781) - 0.95 * (640.674 - 487.948) - 0.95 * (382.598 - 300.713)   # model FY2026E E-Infra revenue
cec_q = {"Q1-26": (156.1, 12.3), "Q2-26": (239.9, 25.2), "Q3-26": (425.6, None)}   # CEC revenue / GAAP contribution ($m) [E432][E433][E107]
q4_ei = fy26_ei - 2805.472                                  # model Q4-26 E-Infra revenue (guide residual)
fy26_cec = sum(v[0] for v in cec_q.values()) + cec_q["Q3-26"][0] * q4_ei / q3_ei_rev   # Q4 CEC scaled with segment seasonality (red-team fix: was the $1,000m floor)
fy26_margin = 0.2192                                 # model FY2026 E-Infra margin, calibrated to the NI guide midpoint
cec_m_26 = (12.3 + 25.2) / (156.1 + 239.9)          # CEC 6M-26 GAAP contribution margin incl. amortization, same basis as segment margin (red-team fix: was 12% adjusted)
fy26_cec_share = fy26_cec / fy26_ei
site_m_26 = (fy26_margin - fy26_cec_share * cec_m_26) / (1 - fy26_cec_share)   # implied site-development margin (segment basis)

def ei_margin(cec_share, cec_m, site_m):
    return cec_share * cec_m + (1 - cec_share) * site_m

cases = {
    # base: CEC share rises to the Q3-26 run-rate plus a further step (hiring ~80 electricians/week in Texas [E342]);
    # CEC margin improves partly toward the +300-500bp target (now "18 to 24 months") [F1 filings]; site margin -0.5pt for
    # new regions and first phases ("first phase is always our lowest margin phase"; phase shift ~Q2-27)
    "base":  dict(cec_share=0.35, cec_m=cec_m_26 + 0.015, site_m=site_m_26 - 0.005),
    # best: CEC share stable at the FY2026 level, full +300bp CEC uplift, site +0.5pt (phase shift to later, higher-margin phases ~Q2-27)
    "best":  dict(cec_share=fy26_cec_share, cec_m=cec_m_26 + 0.03, site_m=site_m_26 + 0.005),
    # worst: CEC share 42%, no CEC uplift, site margin -2.5pt (rivalry: civil entrants, wage premiums 60-90% in Texas,
    # estimate-change releases normalise from ~7% of revenue) [E401-E415 block]
    "worst": dict(cec_share=0.42, cec_m=cec_m_26, site_m=site_m_26 - 0.025),
}
f1 = {k: dict(v, ei_margin=ei_margin(**v)) for k, v in cases.items()}

# estimate-change releases as % of revenue (10-Q Note 4 quarterly, F1 filings agent): steady ~7%
est = {"Q1-26": (55.8, 825.675), "Q2-26": (83.1, 1168.179), "Q3-26": (106.2, 1563.927)}
est_pct = {k: a / b for k, (a, b) in est.items()}

# ---------------- F2: E-Infrastructure FY2027 revenue growth ----------------
cons_rev = cons["cons_rev"]
slip_base = (0.014 + 0.029) / 2 * cons_rev          # one-third of $2.0bn unsigned slips one quarter: 1.4-2.9% of FY27 consensus revenue (OUR_ESTIMATE, F2 conversion agent)
slip_severe = 0.087 * cons_rev                       # half slips two quarters: ~8.7% (severe)
ei27_cons = cons["ei_rev"]
f2 = {
    "consensus_implied_growth": cons["rg_ei"],
    "base":  {"ei_rev_2027": ei27_cons - slip_base},
    # best: unsigned converts on time and next phases add; growth +4pt above consensus-implied (TDLR registrations 4.68x y/y,
    # Atlanta MW under construction +52% [E511-E534 block])
    "best":  {"ei_rev_2027": fy26_ei * (1 + cons["rg_ei"] + 0.04)},
    # worst: severe slip plus Texas re-imposed pause / Georgia action delaying next phases >2 quarters: severe slip x2
    "worst": {"ei_rev_2027": ei27_cons - 2 * slip_severe},
}
for k in ("base", "best", "worst"):
    f2[k]["rg_ei_2027"] = f2[k]["ei_rev_2027"] / fy26_ei - 1

out = {"fy26_ei_rev_model": fy26_ei, "fy26_cec_share": fy26_cec_share, "cec_share_q3_26": cec_share_q3, "site_margin_implied_2026": site_m_26,
       "estimate_change_pct_of_revenue": est_pct, "F1": f1, "F2": f2, "consensus_implied": {"rg_ei": cons["rg_ei"], "m_ei": cons["m_ei"]},
       "slip_base": slip_base, "slip_severe": slip_severe}
json.dump(out, open("calc/critical_factor_build.json", "w"), indent=1)
print(json.dumps(out, indent=1))

# implied FY2027 growth split (red-team check): CEC vs site revenue growth in each case
for k in ("base", "best", "worst"):
    ei27 = f2[k]["ei_rev_2027"]; sh = f1[k]["cec_share"]
    f1[k]["cec_growth_2027"] = sh * ei27 / fy26_cec - 1
    f1[k]["site_growth_2027"] = (1 - sh) * ei27 / (fy26_ei - fy26_cec) - 1
out["F1"] = f1; out["fy26_cec_rev"] = fy26_cec; out["cec_margin_2026_gaap"] = cec_m_26
json.dump(out, open("calc/critical_factor_build.json", "w"), indent=1)
