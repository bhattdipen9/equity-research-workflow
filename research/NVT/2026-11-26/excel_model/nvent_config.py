"""
nVent Electric plc - company configuration for modelkit (build-company-model skill).
Segment model: Systems Protection + Electrical Connections revenue growth x segment margin (segment income is nVent's
adjusted segment profit), bridged to GAAP operating income through corporate costs, intangible amortization and
restructuring / acquisition items. Maverick Power acquisition ($1.75B, closed Oct-1-2026) is in FY2026 investing cash flow,
funded by the $800M 6.150% 2036 notes and the $600M term loan. Continuing operations only (Thermal Management sold Jan-2025).
"""
import os, json
from modelkit import (brand_palette, HIST, FC, ALLC, prev, INPUT, NUM, DOL, ACC, PCT, PCTR, DAYS, INT0, MULT, PRICE, CASHF,
                      CHK, thin, hair, dbl, style, Border, note, BLUE, GREEN)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data", "nvent")

COMPANY, SHORT_NAME, TICKER, EXCHANGE = "nVent Electric plc", "nVent", "NVT", "NYSE"
LAST_FY, FYE_MONTH = 2025, 12
LOGO = os.path.join(ROOT, "assets", "nvent", "logo.png")
LOGO_HEIGHT_PX = 60
LOGO_SOURCE = "Wikipedia/Wikimedia, File:NVent_Electric_Logo.svg (1280px PNG), downloaded 2026-11-26"
# Brand: the official logo's red #D92632 (signature) and orange #F37021 (logo flame); colors read from the logo SVG file.
PALETTE = brand_palette("D92632", secondary="F37021")
PALETTE_SOURCE = "nVent logo colors: red #D92632 + orange #F37021 (read from the official logo SVG; no public hex guide)"
CASES = [("Base Case", "FY2026 guidance; growth fades from 2027 as AI capex matures"),
         ("Best Case", "Data-center demand stays strong; margins expand faster"),
         ("Worst Case", "AI capex pause in 2027-28; pricing and mix pressure")]
DEP_EXISTING_YEARS, DEP_NEW_YEARS, TERMINAL_G = 7, 10, 0.03

MARKET = {
    "price": 103.71, "price_src": "NVT close $103.71 on 2026-11-25, Yahoo Finance chart API.",
    "shares": 164.0, "shares_src": "Diluted weighted average 164.0M (Q3-2026 10-Q; FY2026 guide ~164M). Basic outstanding 161.6M.",
    "rf": 0.0485, "rf_src": "10-year US Treasury par yield 4.85% on 2026-11-25 (U.S. Treasury daily par yield curve).",
    "erp": 0.042, "erp_src": "Damodaran implied ERP for the S&P 500, 4.20% as of 2026-10-01 (latest published on his home page).",
}

SEGS = [("sp", "Systems Protection"), ("ec", "Electrical Connections")]
M = lambda key: (lambda mb, c: f"=Model!{c}{mb.R[key]}")
MG = lambda key: (lambda mb, c: None if c == "H" else f"=Model!{c}{mb.R[key]}")
sh = lambda v, d: [round(x + d, 6) for x in v]

def D(key, group, label, unit, nf, base, best, worst, hist=None, basis="", why=None, drives=None):
    return dict(key=key, group=group, label=label, unit=unit, nf=nf, base=base, best=best, worst=worst,
                hist=hist, basis=basis, why=why or ["", "", ""], drives=drives or group)

# FY2026 = guidance (reported sales +48-49%, GAAP EPS $4.54-4.57, adjusted EPS $5.36-5.39; Q3-26 release) and YTD actuals.
# REVIEW 2026-11-26 (Equity Research Workflow run research/NVT/2026-11-26, calc/fmw_model_review.json): Maverick re-sized from
# the stale ~$527M LTM (Jun-26) to ~$700M FY2026E (Q3-26 deck slide 12; Q4 ~19 pts of growth = ~$203M, run-rate ~$811M).
# FY2027 Systems Protection growth is now built from an explicit organic intent + Maverick, and the SP margin blends a
# mid-teens Maverick margin (CFO, Q3-26 call) with the legacy SP margin.
import importlib as _il, sys as _sys
_sys.path.insert(0, HERE)
_NH = _il.import_module("nvent_historicals")
SP_FY25 = _NH.H["sp_rev"][2]
SP_FY26 = SP_FY25 * (1 + 0.629)
MAV_Q4_26 = 1066.7 * 0.19          # ~19 pts of Q4-25 sales $1,066.7M (Q3-26 deck slide 10)
MAV_FY27 = 875.0                   # ~$700M FY2026E x 1.25 (Q4 run-rate ~$811M); estimate
SP_ORG_27 = {"base": 0.15, "best": 0.22, "worst": 0.00}   # legacy SP organic growth intent (unchanged from the original note)
_sp27 = lambda org: round(((SP_FY26 - MAV_Q4_26) * (1 + org) + MAV_FY27) / SP_FY26 - 1, 4)
MAV_SHARE_27 = MAV_FY27 / (SP_FY26 * (1 + _sp27(SP_ORG_27["base"])))
_blend = lambda legacy, mav: round((1 - MAV_SHARE_27) * legacy + MAV_SHARE_27 * mav, 4)
rg = {"sp": [0.629, _sp27(SP_ORG_27["base"]), 0.13, 0.10, 0.08], "ec": [0.198, 0.09, 0.07, 0.06, 0.05]}
rg_best = {"sp": [0.629, _sp27(SP_ORG_27["best"]), 0.20, 0.14, 0.10], "ec": [0.198, 0.11, 0.09, 0.07, 0.06]}
rg_worst = {"sp": [0.629, _sp27(SP_ORG_27["worst"]), 0.00, 0.05, 0.05], "ec": [0.198, 0.04, 0.02, 0.03, 0.03]}
# Legacy SP margin path kept from the original (23.0% -> 24.0%); Maverick 16% -> 18% (mid-teens in Q4-26, improving per CFO).
mg = {"sp": [0.225, _blend(0.230, 0.16), _blend(0.235, 0.17), _blend(0.240, 0.18), _blend(0.240, 0.18)],
      "ec": [0.268, 0.270, 0.275, 0.275, 0.275]}
mrng = {"sp": 0.015, "ec": 0.01}
R_FY26 = 0.065                     # calibrated below in the build check to GAAP FY2026 net interest ~$95M
DRIVERS = []
for k, n in SEGS:
    DRIVERS.append(D(f"rg_{k}", "Segment Revenue", f"{n} revenue growth", "(%)", PCT, rg[k], rg_best[k], rg_worst[k],
                     hist=MG(f"{k}_g"),
                     basis=("FY2026: YTD +65% (organic +54% in Q3) + Q4 incl. Maverick Power (~$527M LTM sales, closed Oct-1). "
                            "FY2027 = +15% legacy organic + Maverick ~$875M (vs ~$203M in Q4-26), ~16 pts; was 27% on stale $527M LTM. Fades." if k == "sp" else
                            "FY2026: YTD +20%, Q3 +23%; Q4 at ~+20%. Fades to mid-single digits (utility/commercial end markets)."),
                     why=["Guidance year 1, then fade", "AI data-center build-out stays strong", "AI capex pause / digestion in 2027-28"]))
DRIVERS += [
    D("other_rev", "Segment Revenue", "Other revenue (user-defined)", "($ MM)", NUM, [0] * 5, [0] * 5, [0] * 5, hist=M("rv_other"),
      basis="Spare line for any new revenue stream."),
]
for k, n in SEGS:
    DRIVERS.append(D(f"m_{k}", "Segment Margins", f"{n} segment income margin", "(%)", PCT, mg[k], [mg[k][0]] + sh(mg[k][1:], mrng[k]),
                     [mg[k][0]] + sh(mg[k][1:], -mrng[k]),
                     hist=M(f"{k}_m"),
                     basis=("FY2026 22.5%: calibrated to guidance-implied adj. operating income ~$1,224M (9M 23.0% + Maverick Q4 mid-teens). "
                            "FY2027+: legacy SP 23.0-24.0% blended with Maverick 16-18% by revenue share." if k == "sp" else
                            "YTD-26 EC 26.8%; Q3 adjusted ROS 28.2% (-180 bps y/y on price/cost)."),
                     why=["Mix and volume leverage, Maverick dilutive at first", "Pricing + volume leverage", "Price/cost squeeze, under-absorption"]))
DRIVERS += [
    D("p_corp", "Corporate & Other", "Corporate & unallocated costs (% of revenue)", "(%)", PCT, [0.025, 0.025, 0.025, 0.025, 0.025],
      [0.025] + [0.024] * 4, [0.025] + [0.028] * 4, hist=M("p_corp"), basis="FY2026 guide: corporate costs ~$145M (Q3-26 deck slide 9) = ~2.5%; YTD-26 2.6%."),
    D("amort", "Corporate & Other", "Amortization of acquired intangibles", "($ MM)", NUM, [165, 220, 200, 175, 175], [165, 220, 200, 175, 175],
      [165, 220, 200, 175, 175], hist=M("amort"),
      basis="10-K schedule for existing intangibles (FY2027 $154M, FY2028 $136M, FY2029-30 $111M) + ~$65M/yr Maverick (estimate)."),
    D("p_oth", "Corporate & Other", "Restructuring, acquisition & other items", "($ MM)", NUM, [-1, 20, 20, 20, 20], [-1] + [15] * 4, [-1] + [40] * 4,
      hist=M("is_oth"), basis="FY2026 = company's $164M of adjustments to operating income (deck slide 15) less $165M amortization: "
                              "restructuring + deal costs net of the ~$22M IEEPA tariff reimbursement gain. FY2023-25: $34M / $30M / $22M."),
    D("p_sbc", "Corporate & Other", "Stock-based compensation (% of revenue)", "(%)", PCT, [0.008] * 5, [0.008] * 5, [0.008] * 5, hist=M("p_sbc"),
      basis="Non-cash; inside segment / corporate costs. Subtracted in FCFE when DCF setting = 1."),
    D("othinc", "Other Income & Tax", "Other income / (expense)", "($ MM)", NUM, [-5, 0, 0, 0, 0], [-5] + [0] * 4, [-5] + [-10] * 4, hist=M("is_othinc"),
      basis="YTD-26 -$4M."),
    D("tax_rate", "Other Income & Tax", "Effective tax rate", "(%)", PCT, [0.218, 0.22, 0.22, 0.22, 0.22], [0.218] + [0.20] * 4, [0.218] + [0.24] * 4,
      hist=lambda mb, c: f"=IFERROR(Model!{c}{mb.R['is_tax']}/Model!{c}{mb.R['is_ebt']},0)",
      basis="YTD-26 22.3% (160.4 / 719.0). FY2023 had a $172M deferred tax benefit.", drives="Income taxes (Income Tax Schedule)"),
    D("tax_red", "Other Income & Tax", "Book-tax timing differences (reduction in taxable EBT)", "($ MM)", NUM, [0] * 5, [0] * 5, [0] * 5,
      hist=lambda mb, c: f"=IFERROR(IF(Model!{c}{mb.R['is_tax']}/Model!{c}{mb.R['is_ebt']}>0.05,Model!{c}{mb.R['is_dtax']}/(Model!{c}{mb.R['is_tax']}/Model!{c}{mb.R['is_ebt']}),\"n/m\"),\"n/m\")"),
    D("capex", "Cash Flow", "Capital expenditures", "($ MM)", NUM, [140, 170, 185, 200, 210], [140, 200, 220, 230, 240], [140, 150, 150, 160, 170],
      hist=lambda mb, c: f"=-Model!{c}{mb.R['cf_capex']}", basis="FY2026 guide ~$140M (Q3-26 deck slide 9); YTD-26 $95M; ~2.3-2.6% of revenue."),
    D("acqspend", "Cash Flow", "Acquisitions (net of cash acquired)", "($ MM)", NUM, [1750, 0, 275, 275, 0], [1750, 0, 275, 275, 0], [1750, 0, 0, 0, 0],
      hist=lambda mb, c: f"=-Model!{c}{mb.R['cf_acq']}",
      basis="Maverick Power $1.75B closed Oct-1-2026. Earn-out up to $550M on 2027-28 metrics: base/best assume full payout, "
            "$275M in each of FY2028-29 (estimate; fair value not yet filed); worst assumes none."),
    D("acq_int", "Cash Flow", "Share of acquisition price booked as intangibles", "(%)", PCT, [0.40] * 5, [0.40] * 5, [0.40] * 5,
      basis="Estimate (purchase price allocation not yet filed); the rest goes to goodwill."),
    D("inv_oth", "Cash Flow", "Investing activities - other", "($ MM)", NUM, [0] * 5, [0] * 5, [0] * 5, hist=M("cf_oth")),
    D("d_rec", "Working Capital", "Receivables (days of revenue)", "(days)", DAYS, [62] * 5, [62] + [60] * 4, [62] + [66] * 4, hist=M("wc_d_rec")),
    D("d_inv", "Working Capital", "Inventories (days of operating costs)", "(days)", DAYS, [52] * 5, [52] + [50] * 4, [52] + [56] * 4, hist=M("wc_d_inv")),
    D("d_oca", "Working Capital", "Other current assets (days of revenue)", "(days)", DAYS, [20] * 5, [20] + [19] * 4, [20] + [22] * 4, hist=M("wc_d_oca")),
    D("d_ap", "Working Capital", "Accounts payable (days of operating costs)", "(days)", DAYS, [44] * 5, [44] + [46] * 4, [44] + [42] * 4, hist=M("wc_d_ap")),
    D("d_dr", "Working Capital", "Accrued & other current liabilities (days of revenue)", "(days)", DAYS, [52] * 5, [52] + [54] * 4, [52] + [50] * 4,
      hist=M("wc_d_dr"), basis="FY2025 59 days (incl. customer deposits on large data-center orders); assumed to normalize."),
    D("notes", "Financing & Equity", "Net borrowings / (repayments)", "($ MM)", NUM, [1478, -400, -200, -200, -100], [1478, -400, -200, -200, -100],
      [1478, -400, -200, -200, -100], hist=M("cf_notes"),
      basis="FY2026: +$800M 6.150% notes + $600M term loan + $250M revolver draw (Oct-1, 10-Q) - $172M repaid YTD. "
            "FY2027: revolver ($250M) + $150M term loan repaid; then term-loan paydown."),
    D("dps", "Financing & Equity", "Dividends per share", "($/sh)", PRICE, [0.84, 0.88, 0.92, 0.96, 1.00], [0.84, 0.88, 0.92, 0.96, 1.00],
      [0.84, 0.88, 0.92, 0.96, 1.00], hist=lambda mb, c: f"=IFERROR(-Model!{c}{mb.R['cf_div']}/Model!{c}{mb.R['is_sh']},0)",
      basis="$0.21 per quarter in 2026 (Q3-26 release); ~5% annual increases assumed."),
    D("buyback", "Financing & Equity", "Share repurchases", "($ MM)", NUM, [100, 200, 400, 500, 500], [100, 300, 500, 600, 600],
      [100, 100, 200, 300, 300], hist=lambda mb, c: f"=-Model!{c}{mb.R['cf_rep']}",
      basis="YTD-26 $100M; paused while deleveraging after Maverick, then ~40% of FCF."),
    D("ofin", "Financing & Equity", "Other financing (share issuance / withholding)", "($ MM)", NUM, [-10] * 5, [-10] * 5, [-10] * 5, hist=M("cf_ofin")),
    D("sh_chg", "Financing & Equity", "Change in diluted share count", "(%)", PCT, [-0.004, -0.005, -0.010, -0.012, -0.012],
      [-0.004, -0.008, -0.012, -0.014, -0.014], [-0.004, -0.002, -0.005, -0.008, -0.008],
      hist=MG("sh_g"), basis="YTD-26 diluted 164.0M vs 164.6M in FY2025; buybacks net of ~0.6% award dilution."),
    D("r_cash", "Interest Rates", "Interest rate earned on cash", "(%)", PCT, [0.03] * 5, [0.03] * 5, [0.03] * 5),
    D("r_rev", "Interest Rates", "Interest rate on revolver", "(%)", PCT, [0.055] * 5, [0.055] * 5, [0.055] * 5),
    D("r_notes", "Interest Rates", "Average cost of debt (on beginning balance)", "(%)", PCT, [R_FY26, 0.0512, 0.0512, 0.0512, 0.0512],
      [R_FY26, 0.0512, 0.0512, 0.0512, 0.0512], [R_FY26, 0.0512, 0.0512, 0.0512, 0.0512],
      basis="FY2026 calibrated to GAAP net interest ~$95M (9M $55.9M + Q4 guide ~$39M). FY2027+: 5.12% = Q4 guide $39M x 4 / "
            "pro forma debt $3,047M (weighted note coupon 5.16%)."),
]

TORNADO = None
SCENARIO_DRIVERS = []
_tp = os.path.join(DATA, "tornado.json")
if os.path.exists(_tp):
    TORNADO = json.load(open(_tp)); SCENARIO_DRIVERS = TORNADO["selected"]
CHECK_POSITIVE = [(f"{k}_rev", f"{n} revenue") for k, n in SEGS]
FCFE_EXTRA = [("cf_acq", "Acquisitions (net of cash acquired)"), ("cf_ofin", "Other financing (share issuance / withholding)")]

# ----------------------------------------------------------------------------- Model schedules
def model_schedules(mb, L):
    R = mb.R; drv = mb.drv; A = mb.a
    link = lambda key: (lambda c: f"={c}{R[key]}")
    neg = lambda key: (lambda c: f"=-{c}{R[key]}")
    prior = lambda key: (lambda c: f"={prev(c)}{R[key]}")
    grow = lambda key: (lambda c: None if c == "H" else f"=IFERROR({c}{R[key]}/{prev(c)}{R[key]}-1,0)")
    ratio = lambda a, b: (lambda c: f"=IFERROR({c}{R[a]}/{c}{R[b]},0)")
    ssum = lambda *ks: (lambda c: "=" + "+".join(f"{c}{R[k]}" for k in ks))
    srange = lambda k1, k2: (lambda c: f"=SUM({c}{R[k1]}:{c}{R[k2]})")
    pctx = lambda p: (lambda c: f"={c}{R[p]}*{c}${R['rev_tot']}")
    zero = lambda c: "=0"

    # 1. Segment revenue ---------------------------------------------------------------
    L.sec("Segment Revenue Schedule", units=True, key="yr")
    for k, n in SEGS:
        L.hdr(n, col="C", b=True)
        L.line(f"{k}_g", "Revenue Growth", "D", "(%)", hist=grow(f"{k}_rev"), fc=drv(f"rg_{k}"), nf=PCT)
        L.line(f"{k}_rev", "Segment Revenue", "D", "($ MM)", hist=INPUT, fc=lambda c, k=k: f"={prev(c)}{R[k+'_rev']}*(1+{c}{R[k+'_g']})", b=True)
        L.gap()
    L.hdr("Consolidated Revenue", b=True)
    for k, n in SEGS:
        L.line(f"rv_{k}", n, "C", "($ MM)", hist=link(f"{k}_rev"), fc=link(f"{k}_rev"))
    L.line("rv_other", "Other Revenue", "C", "($ MM)", hist=INPUT, fc=drv("other_rev"), bot=True)
    L.line("rev_tot", "Total Revenue", "C", "($ MM)", hist=srange("rv_sp", "rv_other"), fc=srange("rv_sp", "rv_other"), nf=DOL, b=True)
    L.line("rev_g", "Revenue Growth", "C", "(%)", hist=grow("rev_tot"), fc=grow("rev_tot"), nf=PCT, i=True)

    # 2. Segment income ------------------------------------------------------------------------
    L.sec("Segment Income Schedule", key="yr_seg")
    for k, n in SEGS:
        L.hdr(n, col="C", b=True)
        L.line(f"{k}_m", "Segment Income Margin", "D", "(%)", hist=ratio(f"{k}_oi", f"{k}_rev"), fc=drv(f"m_{k}"), nf=PCT)
        L.line(f"{k}_oi", "Segment Income", "D", "($ MM)", hist=INPUT, fc=lambda c, k=k: f"={c}{R[k+'_m']}*{c}{R[k+'_rev']}", b=True)
        L.gap()
    L.line("seg_tot", "Total Segment Income", "C", "($ MM)", hist=ssum("sp_oi", "ec_oi"), fc=ssum("sp_oi", "ec_oi"), nf=DOL, b=True, top=thin)
    L.line("seg_g", "Growth", "C", "(%)", hist=grow("seg_tot"), fc=grow("seg_tot"), nf=PCT, i=True)
    L.gap()
    L.hdr("Bridge to Operating Income", b=True)
    L.line("p_corp", "Corporate & Unallocated", "D", "(% rev)", hist=ratio("corp", "rev_tot"), fc=drv("p_corp"), nf=PCTR)
    L.line("p_sbc", "Stock-Based Comp. (memo)", "D", "(% rev)", hist=ratio("cf_sbc", "rev_tot"), fc=drv("p_sbc"), nf=PCTR)
    L.line("c_sbc", "SBC ($, non-cash)", "D", "($ MM)", hist=link("cf_sbc"), fc=pctx("p_sbc"), i=True)

    # 3. Income statement -----------------------------------------------------------------------
    L.sec("Income Statement")
    L.line("is_rev", "Revenue", "C", None, hist=link("rev_tot"), fc=link("rev_tot"), b=True)
    L.gap()
    L.line("is_seg", "Total Segment Income", "C", None, hist=link("seg_tot"), fc=link("seg_tot"))
    L.line("corp", "Less: Corporate & Unallocated", "C", None, hist=INPUT, fc=pctx("p_corp"), bot=True)
    aebit = lambda c: f"={c}{R['is_seg']}-{c}{R['corp']}"
    L.line("is_aebit", "Adjusted Operating Income (memo)", "C", None, hist=aebit, fc=aebit, i=True)
    L.line("amort", "Less: Amortization of Acquired Intangibles", "C", None, hist=INPUT, fc=drv("amort"))
    L.line("is_oth", "Less: Restructuring, Acquisition & Other Items", "C", None, hist=INPUT, fc=drv("p_oth"), bot=True)
    ebit = lambda c: f"={c}{R['is_aebit']}-{c}{R['amort']}-{c}{R['is_oth']}"
    L.line("is_ebit", "Operating Income (EBIT)", "C", None, hist=ebit, fc=ebit, b=True)
    L.line("is_dep", "Depreciation & Amortization (memo)", "C", None, hist=link("cf_dep"), fc=lambda c: f"={c}{R['dep_tot']}+{c}{R['amort']}")
    ebd = lambda c: f"={c}{R['is_ebit']}+{c}{R['is_dep']}"
    L.line("is_ebitda", "EBITDA", "C", None, hist=ebd, fc=ebd, b=True)
    L.line("is_cor", "Operating Costs excl. D&A (memo)", "C", None, hist=lambda c: f"={c}{R['is_rev']}-{c}{R['is_ebitda']}",
           fc=lambda c: f"={c}{R['is_rev']}-{c}{R['is_ebitda']}", i=True)
    L.gap()
    L.line("is_int", "Interest Expense, Net", "C", None, hist=INPUT, fc=lambda c: f"={c}{R['d_inttot']}-{c}{R['d_cinc']}")
    L.line("is_othinc", "Other Income / (Expense)", "C", None, hist=INPUT, fc=drv("othinc"))
    L.line("is_oi", "Other Income (memo, excl. interest)", "C", None, hist=link("is_othinc"), fc=link("is_othinc"), bot=True, i=True)
    ebt = lambda c: f"={c}{R['is_ebit']}-{c}{R['is_int']}+{c}{R['is_othinc']}"
    L.line("is_ebt", "Income Before Taxes", "C", None, hist=ebt, fc=ebt, b=True)
    L.gap()
    L.line("is_ctax", "Current Income Taxes", "C", None, hist=INPUT, fc=link("tx_cur"))
    L.line("is_dtax", "Deferred Income Taxes", "C", None, hist=INPUT, fc=link("tx_def"), bot=True)
    L.line("is_tax", "Total Income Taxes", "C", None, hist=srange("is_ctax", "is_dtax"), fc=srange("is_ctax", "is_dtax"), b=True)
    L.gap()
    ni = lambda c: f"={c}{R['is_ebt']}-{c}{R['is_tax']}"
    L.line("is_ni", "Net Income from Continuing Operations", "C", None, hist=ni, fc=ni, nf=DOL, b=True, top=thin, bot=dbl, height=14)
    L.line("is_disc", "Income from Discontinued Operations (memo)", "C", None, hist=INPUT, fc=zero, i=True)
    L.gap()
    L.line("sh_g", "Change in Diluted Shares", "C", "(%)", hist=grow("is_sh"), fc=drv("sh_chg"), nf=PCT, i=True)
    L.line("is_sh", "Diluted Shares Outstanding", "C", "(MM)", hist=INPUT, fc=lambda c: f"={prev(c)}{R['is_sh']}*(1+{c}{R['sh_g']})")
    L.line("is_eps", "Diluted EPS (GAAP)", "C", "($/share)", hist=ratio("is_ni", "is_sh"), fc=ratio("is_ni", "is_sh"), nf=PRICE, b=True)
    aeps = lambda c: f"=IFERROR(({c}{R['is_ni']}+({c}{R['amort']}+{c}{R['is_oth']})*(1-{c}{R['tx_rate']}))/{c}{R['is_sh']},0)"
    L.line("is_aeps", "Adjusted EPS (non-GAAP)", "C", "($/share)", hist=aeps, fc=aeps, nf=PRICE, b=True,
           note="nVent-style adjusted EPS: GAAP EPS + intangible amortization + restructuring/acquisition items, taxed at the effective rate. "
                "FY2026 guidance $5.36-5.39 (Q3-26 release). FY2025 reported adjusted EPS $3.35.")
    L.line("is_dps", "Dividends per Share", "C", "($/share)", hist=lambda c: f"=IFERROR(-{c}{R['cf_div']}/{c}{R['is_sh']},0)", fc=drv("dps"), nf=PRICE)
    L.gap()
    L.hdr("Margins", b=True, top=True)
    for key, lbl, num in [("m_aebit", "Adjusted Operating Margin", "is_aebit"), ("m_ebitda", "EBITDA Margin", "is_ebitda"),
                          ("m_ebit", "Operating Margin (GAAP)", "is_ebit"), ("m_ni", "Net Margin", "is_ni")]:
        L.line(key, lbl, "C", None, hist=ratio(num, "is_rev"), fc=ratio(num, "is_rev"), nf=PCT, i=True)
    L.line("m_roe", "Return on Equity", "C", None, hist=ratio("is_ni", "bs_se"), fc=ratio("is_ni", "bs_se"), nf=PCT, i=True, label_bot=True)

    # 4. Cash flow ----------------------------------------------------------------------------
    L.sec("Cash Flow Statement", key="yr_cf")
    L.hdr("Operating Activities", b=True)
    L.line("cf_ni", "Net Income from Continuing Operations", hist=INPUT, fc=link("is_ni"))
    L.line("cf_dep", "Depreciation & Amortization", hist=INPUT, fc=link("is_dep"))
    L.line("cf_dtax", "Deferred Income Taxes", hist=INPUT, fc=link("is_dtax"))
    L.line("cf_sbc", "Stock-Based Compensation", hist=INPUT, fc=link("c_sbc"))
    L.line("cf_wc", "Changes in Working Capital & Other", hist=INPUT, fc=link("wc_chg"))
    L.line("cf_disc", "Operating Cash Flow - Discontinued Operations", hist=INPUT, fc=zero, bot=True)
    L.line("cf_cfo", "Operating Cash Flow", hist=srange("cf_ni", "cf_disc"), fc=srange("cf_ni", "cf_disc"), b=True)
    L.gap()
    L.hdr("Investing Activities", b=True)
    L.line("cf_capex", "Capital Expenditures", hist=INPUT, fc=lambda c: f"=-Assumptions!{c}{R['drv_capex']}")
    L.line("cf_acq", "Acquisitions, Net of Cash Acquired", hist=INPUT, fc=lambda c: f"=-Assumptions!{c}{R['drv_acqspend']}")
    L.line("cf_oth", "Other Investing (divestitures, FX on cash)", hist=INPUT, fc=drv("inv_oth"), bot=True)
    L.line("cf_cfi", "Investing Cash Flow", hist=srange("cf_capex", "cf_oth"), fc=srange("cf_capex", "cf_oth"), b=True)
    L.gap()
    L.hdr("Financing Activities", b=True)
    L.line("cf_rev", "Revolver Issuance / (Repayment)", hist=INPUT, fc=link("rv_add"))
    L.line("cf_notes", "Net Borrowings / (Repayments)", hist=INPUT, fc=link("nt_add"))
    L.line("cf_div", "Dividends", hist=INPUT, fc=neg("eq_div"))
    L.line("cf_rep", "Share Repurchases", hist=INPUT, fc=neg("eq_rep"))
    L.line("cf_ofin", "Other Financing (share issuance / withholding)", hist=INPUT, fc=drv("ofin"), bot=True)
    L.line("cf_cff", "Financing Cash Flow", hist=srange("cf_rev", "cf_ofin"), fc=srange("cf_rev", "cf_ofin"), b=True)
    L.gap()
    chg = lambda c: f"={c}{R['cf_cff']}+{c}{R['cf_cfi']}+{c}{R['cf_cfo']}"
    L.line("cf_chg", "Change in the Cash Position", "B", hist=chg, fc=chg, top=thin, label_border=True)
    L.line("cf_beg", "Beginning Cash", "B", hist=lambda c: INPUT if c == "H" else f"=+{prev(c)}{R['cf_end']}",
           fc=lambda c: f"=+J{R['bs_cash']}" if c == "K" else f"=+{prev(c)}{R['cf_end']}")
    endc = lambda c: f"={c}{R['cf_beg']}+{c}{R['cf_chg']}"
    L.line("cf_end", "Ending Cash", "B", hist=endc, fc=endc, nf=CASHF, bot=True, label_border=True)
    L.gap()
    fcf = lambda c: f"={c}{R['cf_cfo']}+{c}{R['cf_capex']}"
    L.line("cf_fcf", "Free Cash Flow (CFO less Capex)", "B", hist=fcf, fc=fcf, i=True)

    # 5. Balance sheet ---------------------------------------------------------------------------
    L.sec("Balance Sheet")
    L.hdr("ASSETS", b=True)
    L.line("bs_cash", "Cash & Cash Equivalents", hist=INPUT, fc=link("cf_end"), nf=CASHF)
    L.line("bs_rec", "Receivables, Net", hist=INPUT, fc=link("wc_b_rec"))
    L.line("bs_inv", "Inventories", hist=INPUT, fc=link("wc_b_inv"))
    L.line("bs_oca", "Other Current Assets", hist=INPUT, fc=link("wc_b_oca"))
    L.line("bs_hfs", "Assets Held for Sale (Thermal Management)", hist=INPUT, fc=zero, bot=True)
    L.line("bs_tca", "Total Current Assets", hist=srange("bs_cash", "bs_hfs"), fc=srange("bs_cash", "bs_hfs"), b=True)
    L.gap()
    L.line("bs_ppe", "Property, Plant & Equipment, Net", hist=INPUT, fc=lambda c: f"={prev(c)}{R['bs_ppe']}-{c}{R['cf_capex']}-{c}{R['dep_tot']}")
    L.line("bs_gw", "Goodwill", hist=INPUT, fc=lambda c: f"={prev(c)}{R['bs_gw']}-{c}{R['cf_acq']}*(1-Assumptions!{c}{R['drv_acq_int']})")
    L.line("bs_intang", "Intangible Assets, Net", hist=INPUT,
           fc=lambda c: f"={prev(c)}{R['bs_intang']}-{c}{R['cf_acq']}*Assumptions!{c}{R['drv_acq_int']}-{c}{R['amort']}")
    L.line("bs_onca", "Other Non-Current Assets", hist=INPUT, fc=prior("bs_onca"), bot=True)
    L.line("bs_tlta", "Total Long Term Assets", hist=srange("bs_ppe", "bs_onca"), fc=srange("bs_ppe", "bs_onca"), b=True)
    L.gap()
    ta = lambda c: f"=+{c}{R['bs_tca']}+{c}{R['bs_tlta']}"
    L.line("bs_ta", "Total Assets", hist=ta, fc=ta, nf=DOL, b=True, top=thin, bot=dbl, height=14)
    L.gap()
    L.hdr("LIABILITIES AND EQUITY", b=True)
    L.line("bs_rev", "Revolver", hist=INPUT, fc=link("rv_end"))
    L.line("bs_ap", "Accounts Payable", hist=INPUT, fc=link("wc_b_ap"))
    L.line("bs_dr", "Accrued & Other Current Liabilities", hist=INPUT, fc=link("wc_b_dr"))
    L.line("bs_hfsl", "Liabilities Held for Sale (Thermal Management)", hist=INPUT, fc=zero, bot=True)
    L.line("bs_tcl", "Total Current Liabilities (excl. debt)", hist=srange("bs_rev", "bs_hfsl"), fc=srange("bs_rev", "bs_hfsl"), b=True)
    L.gap()
    L.line("bs_notes", "Debt (current + non-current)", hist=INPUT, fc=link("nt_end"))
    L.line("bs_pens", "Pension & Post-retirement Obligations", hist=INPUT, fc=prior("bs_pens"))
    L.line("bs_dtl", "Deferred Income Taxes, Net", hist=INPUT, fc=lambda c: f"={prev(c)}{R['bs_dtl']}+{c}{R['tx_def']}")
    L.line("bs_oncl", "Other Long-Term Liabilities", hist=INPUT, fc=prior("bs_oncl"), bot=True)
    L.line("bs_tltl", "Total Long Term Liabilities", hist=srange("bs_notes", "bs_oncl"), fc=srange("bs_notes", "bs_oncl"), b=True)
    L.gap()
    tl = lambda c: f"={c}{R['bs_tltl']}+{c}{R['bs_tcl']}"
    L.line("bs_tl", "Total Liabilities", hist=tl, fc=tl, b=True)
    L.gap()
    L.line("bs_cs", "Ordinary Shares & Paid-in Capital", hist=INPUT, fc=link("eq_cs_end"))
    L.line("bs_ts", "Share Repurchases since FY2025 (cumulative)", hist=INPUT, fc=link("eq_ts_end"))
    L.line("bs_aoci", "Accumulated Other Comprehensive Income", hist=INPUT, fc=prior("bs_aoci"))
    L.line("bs_re", "Retained Earnings", hist=INPUT, fc=link("eq_re_end"), bot=True)
    L.line("bs_se", "Shareholders' Equity", hist=srange("bs_cs", "bs_re"), fc=srange("bs_cs", "bs_re"), b=True)
    L.gap()
    tle = lambda c: f"={c}{R['bs_se']}+{c}{R['bs_tl']}"
    L.line("bs_tle", "Total Liabilities and Equity", "B", hist=tle, fc=tle, nf=DOL, b=True, top=thin, bot=dbl, height=14)
    L.gap()
    chk = lambda c: f"=ROUND({c}{R['bs_ta']}-{c}{R['bs_tle']},3)"
    L.line("bs_chk", "Check", "D", hist=chk, fc=chk, nf=CHK, i=True)

    # 6. Depreciation & amortization ------------------------------------------------------------
    def dep_inputs(r):
        ws = mb.ws["Model"]
        style(ws[f"B{r}"], "Remaining Life of Existing PP&E:", top=thin)
        for col in "CDEF": ws[f"{col}{r}"].border = Border(top=thin)
        style(ws[f"F{r}"], f"={A('dep_exist')}", color=GREEN, nf=INT0, top=thin)
        style(ws[f"B{r+1}"], "Useful Life of New Capex:", bot=thin)
        for col in "CDEF": ws[f"{col}{r+1}"].border = Border(bottom=thin)
        style(ws[f"F{r+1}"], f"={A('dep_new')}", color=GREEN, nf=INT0, bot=thin)
        R["dep_yrs_exist"], R["dep_yrs_new"] = r, r + 1

    def capex_waterfall(r):
        ws = mb.ws["Model"]
        style(ws[f"D{r}"], "CAPEX", b=True, i=True)
        yr, cfy, cap = R["yr_dep"], R["yr_cf"], R["cf_capex"]
        for k in range(len(FC)):
            rr = r + 1 + k
            style(ws[f"D{rr}"], f"=K{yr}" if k == 0 else f"=D{rr-1}+1", nf=INT0)
            style(ws[f"E{rr}"], f"=-HLOOKUP(D{rr},$K${cfy}:$O${cap},ROWS($K${cfy}:$K${cap}),FALSE)", nf=DOL,
                  top=thin if k == 0 else None, bot=thin if k == len(FC) - 1 else None)
            for j, col in enumerate(FC):
                if j >= k:
                    style(ws[f"{col}{rr}"], f"=IFERROR(IF({col}${yr}=$D{rr},$E{rr}/$F${R['dep_yrs_new']}/2,$E{rr}/$F${R['dep_yrs_new']}),0)", nf=NUM)
        R["dep_w5"] = r + len(FC)

    L.sec("Depreciation & Amortization Schedule", key="yr_dep")
    L.custom("dep_inputs", 2, dep_inputs)
    L.gap()
    L.line("dep_exist", "Depreciation of Existing Assets", "D",
           fc=lambda c: f"=IFERROR(J{R['bs_ppe']}/$F${R['dep_yrs_exist']},0)" if c == "K" else f"={prev(c)}{R['dep_exist']}", nf=DOL)
    L.gap()
    L.custom("dep_wf", len(FC) + 1, capex_waterfall)
    L.gap()
    L.line("dep_tot", "Total Depreciation (PP&E)", "D", fc=lambda c: f"=SUM({c}{R['dep_exist']}:{c}{R['dep_w5']})", nf=DOL, b=True, top=thin)
    L.line("dep_int", "Amortization of Acquired Intangibles", "D", fc=link("amort"), nf=DOL)

    # 7. Income tax ----------------------------------------------------------------------------
    L.sec("Income Tax Schedule")
    L.line("tx_rate", "Effective Tax Rate", "C", "(%)",
           hist=lambda c: f"=IFERROR({c}{R['is_tax']}/{c}{R['is_ebt']},0)", fc=drv("tax_rate"), nf=PCT, b=True, top=thin, bot=thin)
    L.gap()
    L.line("tx_aebt", "Accounting EBT (as on Income Statement)", "D", fc=link("is_ebt"), nf=DOL, b=True, hmark="A")
    L.line("tx_red", "Less: Book-Tax Timing Differences (1)", "D", fc=drv("tax_red"), nf=NUM)
    L.line("tx_gebt", "Taxable (Government) EBT", "D", fc=lambda c: f"={c}{R['tx_aebt']}-{c}{R['tx_red']}", nf=DOL, b=True, hmark="B")
    L.gap()
    L.line("tx_acct", "Accounting Taxes (rate x A)", "D", fc=lambda c: f"={c}{R['tx_rate']}*{c}{R['tx_aebt']}")
    L.gap()
    L.hdr("Taxes as Appearing on Income Statement", col="D", b=True, top=True)
    L.line("tx_cur", "Current Tax (rate x B)", "D", fc=lambda c: f"={c}{R['tx_rate']}*{c}{R['tx_gebt']}")
    L.line("tx_def", "Increase (Decrease) in Deferred Income Taxes", "D", fc=lambda c: f"={c}{R['tx_acct']}-{c}{R['tx_cur']}")
    L.line("tx_tot", "Total Income Taxes (= Accounting Taxes)", "D", fc=srange("tx_cur", "tx_def"), b=True, label_bot=True, bot=True)
    L.gap()
    L.hdr("(1) Positive = taxable income below book income (deferred tax liability builds). Enter on Assumptions.", col="C", i=True)

    # 8. Working capital ------------------------------------------------------------------------
    L.sec("Working Capital Schedule", key="yr_wc")
    days = lambda c: f"=EOMONTH(DATE({c}{R['yr_wc']},{A('fye_m')},1),0)-EOMONTH(DATE({c}{R['yr_wc']}-1,{A('fye_m')},1),0)"
    L.line("wc_days", "Days per Fiscal Year", "B", "(days)", hist=days, fc=days, nf=INT0, top=hair, bot=hair, label_border=True)
    L.gap()
    L.hdr("Income Statement Items", b=True)
    L.line("wc_rev", "Revenue", "C", "($ MM)", hist=link("is_rev"), fc=link("is_rev"), nf=DAYS)
    L.line("wc_cost", "Operating Costs excl. D&A", "C", "($ MM)", hist=link("is_cor"), fc=link("is_cor"), nf=DAYS)
    L.gap()
    WC = [("rec", "Receivables", "wc_rev", "bs_rec", "d_rec"), ("inv", "Inventories", "wc_cost", "bs_inv", "d_inv"),
          ("oca", "Other Current Assets", "wc_rev", "bs_oca", "d_oca"), ("ap", "Accounts Payable", "wc_cost", "bs_ap", "d_ap"),
          ("dr", "Accrued & Other Current", "wc_rev", "bs_dr", "d_dr")]
    L.hdr("Days In", b=True)
    for k, label, base, bsk, ak in WC:
        L.line(f"wc_d_{k}", label, "C", "(days)",
               hist=lambda c, k=k, base=base: f"=IFERROR({c}{R['wc_b_'+k]}/{c}{R[base]}*{c}{R['wc_days']},0)", fc=drv(ak), nf=DAYS)
    L.gap()
    L.hdr("Account Balances", b=True)
    for idx, (k, label, base, bsk, ak) in enumerate(WC):
        L.line(f"wc_b_{k}", label, "C", "($ MM)", hist=link(bsk),
               fc=lambda c, k=k, base=base: f"={c}{R[base]}/{c}{R['wc_days']}*{c}{R['wc_d_'+k]}", nf=DAYS, bot=(idx == len(WC) - 1))
    nwc = lambda c: f"=SUM({c}{R['wc_b_rec']}:{c}{R['wc_b_oca']})-SUM({c}{R['wc_b_ap']}:{c}{R['wc_b_dr']})"
    L.line("wc_nwc", "Net Working Capital", "C", "($ MM)", hist=nwc, fc=nwc, nf=DAYS, b=True)
    L.gap()
    L.line("wc_chg", "Change in Working Capital", "B", "($ MM)", hist=lambda c: None if c == "H" else f"={prev(c)}{R['wc_nwc']}-{c}{R['wc_nwc']}",
           fc=lambda c: f"={prev(c)}{R['wc_nwc']}-{c}{R['wc_nwc']}", nf=DOL, b=True)

    # 9. Debt & interest -------------------------------------------------------------------------
    L.sec("Debt and Interest Schedule")
    L.hdr("Cash", col="C", b=True)
    L.line("d_cbeg", "Amount Outstanding - Beginning", "D", fc=prior("d_cend"))
    L.line("d_cchg", "Change in Cash", "D", fc=link("cf_chg"))
    L.line("d_cend", "Amount Outstanding - Ending", "D", hist=link("bs_cash"), fc=srange("d_cbeg", "d_cchg"), nf=DOL)
    L.line("d_crate", "Interest Rate", "D", fc=drv("r_cash"), nf=PCTR)
    L.line("d_cinc", "Annual Interest Income", "D", fc=lambda c: f"={c}{R['d_crate']}*{c}{R['d_cbeg']}", nf=DOL, b=True)
    L.gap()
    L.hdr("Revolver", col="C", b=True)
    L.line("d_cfo", "Operating Cash Flow", "D", fc=link("cf_cfo"))
    L.line("d_cfi", "Investing Cash Flow", "D", fc=link("cf_cfi"))
    L.line("d_notes", "Net Borrowings", "D", fc=link("nt_add"))
    L.line("d_div", "Dividends", "D", fc=link("cf_div"))
    L.line("d_rep", "Share Repurchases", "D", fc=link("cf_rep"))
    L.line("d_ofin", "Other Financing", "D", fc=link("cf_ofin"), bot=True)
    L.line("d_fcf", "FCF Before Revolver", "D", fc=srange("d_cfo", "d_ofin"), nf=DOL, b=True)
    L.gap()
    L.line("rv_beg", "Revolver Outstanding - Beginning", "D", fc=prior("rv_end"))
    L.line("rv_add", "Additions / (Repayments)", "D", fc=lambda c: f"=-MIN(({c}{R['d_fcf']}+{c}{R['d_cbeg']}),{c}{R['rv_beg']})")
    L.line("rv_end", "Revolver Outstanding - Ending", "D", hist=link("bs_rev"), fc=srange("rv_beg", "rv_add"), nf=DOL)
    L.line("rv_rate", "Interest Rate", "D", fc=drv("r_rev"), nf=PCTR)
    L.line("rv_int", "Annual Interest Expense", "D", fc=lambda c: f"={c}{R['rv_rate']}*{c}{R['rv_beg']}", nf=DOL, b=True)
    L.gap()
    L.hdr("Notes & Term Loans", col="C", b=True)
    L.line("nt_beg", "Amount Outstanding - Beginning", "D", fc=prior("nt_end"))
    L.line("nt_add", "Net Borrowings / (Repayments)", "D", fc=drv("notes"))
    L.line("nt_end", "Amount Outstanding - Ending", "D", hist=link("bs_notes"), fc=srange("nt_beg", "nt_add"), nf=DOL)
    L.line("nt_rate", "Average Cost of Debt", "D", fc=drv("r_notes"), nf=PCTR)
    L.line("nt_int", "Annual Interest Expense", "D", fc=lambda c: f"={c}{R['nt_rate']}*{c}{R['nt_beg']}", nf=DOL, b=True)
    L.gap()
    L.line("d_inttot", "Total Interest Expense (debt + revolver)", "D", fc=ssum("nt_int", "rv_int"), nf=DOL, b=True)
    L.line("d_lev", "Net Debt / EBITDA", "D", "(x)", hist=lambda c: f"=IFERROR(({c}{R['bs_notes']}+{c}{R['bs_rev']}-{c}{R['bs_cash']})/{c}{R['is_ebitda']},0)",
           fc=lambda c: f"=IFERROR(({c}{R['bs_notes']}+{c}{R['bs_rev']}-{c}{R['bs_cash']})/{c}{R['is_ebitda']},0)", nf=MULT, i=True)

    # 10. Equity ---------------------------------------------------------------------------------
    L.sec("Shareholders' Equity Schedule")
    L.hdr("Ordinary Shares & Paid-in Capital", col="C", b=True)
    L.line("eq_cs_beg", "Beginning", "D", fc=prior("eq_cs_end"))
    L.line("eq_sbc", "Stock-Based Compensation", "D", fc=link("c_sbc"))
    L.line("eq_ofin", "Share Issuance / (Withholding)", "D", fc=link("cf_ofin"))
    L.line("eq_cs_end", "Ending", "D", hist=link("bs_cs"), fc=srange("eq_cs_beg", "eq_ofin"), nf=DOL, b=True)
    L.gap()
    L.hdr("Share Repurchases (cancelled shares)", col="C", b=True)
    L.line("eq_ts_beg", "Beginning", "D", fc=prior("eq_ts_end"))
    L.line("eq_rep", "Share Repurchases", "D", fc=drv("buyback"))
    L.line("eq_ts_end", "Ending", "D", hist=link("bs_ts"), fc=lambda c: f"={c}{R['eq_ts_beg']}-{c}{R['eq_rep']}", nf=DOL, b=True)
    L.gap()
    L.hdr("Retained Earnings", col="C", b=True)
    L.line("eq_re_beg", "Beginning", "D", fc=prior("eq_re_end"))
    L.line("eq_ni", "Net Income", "D", fc=lambda c: f"={c}{R['is_ni']}+{c}{R['is_disc']}")
    L.line("eq_div", "Dividends (DPS x diluted shares)", "D", fc=lambda c: f"={c}{R['is_dps']}*{c}{R['is_sh']}")
    L.line("eq_re_end", "Ending", "D", hist=link("bs_re"), fc=lambda c: f"={c}{R['eq_re_beg']}+{c}{R['eq_ni']}-{c}{R['eq_div']}", nf=DOL, b=True)


# ----------------------------------------------------------------------------- comps
def _comps():
    raw = json.load(open(os.path.join(DATA, "comps_raw.json")))
    mm = lambda x: None if x is None else round(x[1] / 1e6, 1)
    meta = {
        "HUBB": ("Hubbell Incorporated", "Electrical & utility (proxy peer)", "LTM to Sep-30-2026.", 1, 1),
        "BDC": ("Belden Inc.", "Connectivity (proxy peer)", "LTM to Sep-27-2026.", 1, 1),
        "AYI": ("Acuity Inc.", "Lighting & controls (proxy peer)", "FY to Aug-31-2026.", 1, 1),
        "ENS": ("EnerSys", "Critical power (proxy peer)", "LTM to Oct-4-2026.", 1, 1),
        "ROK": ("Rockwell Automation, Inc.", "Industrial automation (proxy peer)", "FY to Sep-30-2026; EBIT derived.", 1, 1),
        "RRX": ("Regal Rexnord Corporation", "Power transmission (proxy peer)", "Excl. from P/E: NI cut by amortization.", 1, 0),
        "LFUS": ("Littelfuse, Inc.", "Circuit protection (proxy peer)", "Excl. from P/E: LTM NI $38M (charges).", 1, 0),
        "VRT": ("Vertiv Holdings Co", "Data-center power & thermal (added)", "LTM to Sep-30-2026. Added.", 1, 1),
        "ETN": ("Eaton Corporation plc", "Electrical systems (added)", "LTM to Sep-30-2026; EBIT derived. Added.", 1, 1),
    }
    peers = []
    for t, (name, cat, nt, in_ev, in_pe) in meta.items():
        r = raw[t]
        debt = (mm(r["debt_lt"]) or 0) + (mm(r["debt_cur"]) or 0); cash = (mm(r["cash"]) or 0) + (mm(r.get("sti")) or 0)
        peers.append(dict(name=name, ticker=t, category=cat, price=r["price"][0], shares=round(r["shares"][1] / 1e6, 1), debt=debt,
                          cash=cash, nci=max(0, mm(r.get("nci")) or 0), rev=mm(r["revenue"]), ebitda=round(mm(r["ebit"]) + (mm(r["da"]) or 0), 1),
                          ni=round(mm(r["ni"]), 1), in_ev=in_ev, in_pe=in_pe, notes=nt))
    subject = dict(ltm_end="2026-09-30 (LTM) + Maverick EBITDA, pro forma net debt", rev=5294.9, ebit=round(942.5 + 1750 / 11.5, 1), da=228.0, ni=674.4,
                   oneoff_adj=16.0, oneoff_tax=0.22,
                   oneoff_note="LTM restructuring & acquisition items ~$16M added back (FY2025 $21.9M + YTD-26 $9.4M - YTD-25 est.), taxed at 22%. "
                               "NI = continuing operations (FY2025 $428.5M + YTD-26 $558.6M - YTD-25 $312.7M).",
                   net_debt=round(2197.0 + 600 + 250 - (1121.8 + 600 + 250 - 1750), 1))   # pro forma Oct-1-2026 (principal)
    return dict(peers=peers, subject=subject, da_label="Depreciation + intangible amortization",
                excluded=["Atkore - no longer in the SEC ticker list (delisted/acquired)",
                          "Graco, IDEX, ITT, Timken, Woodward, ESAB, Lincoln Electric, Sensata, Flowserve, AMETEK, Kennametal, SPX - "
                          "proxy pay-benchmark peers outside electrical connection & protection",
                          "Generac - mostly residential/backup generators"],
                selection_note="nVent's 10-K names no competitors (only categories). Peers = electrical-equipment names from the 2026 proxy "
                               "'Comparator Group' (DEF 14A), plus Vertiv and Eaton for data-center electrical exposure (added).",
                sources="SEC EDGAR XBRL (10-K + 10-Q LTM, companyfacts); prices Yahoo Finance 2026-11-25; nVent 2026 proxy (peer group); "
                        "nVent Q3-2026 10-Q. Subject EBIT includes Maverick EBITDA ~$152M (deal price $1.75B / 11.5x 2026E EBITDA, "
                        "deal release) and net debt is pro forma for the Oct-1 payment, term loan and revolver draw.")

COMPS = _comps()

_bt = json.load(open(os.path.join(DATA, "beta_tests.json")))
BETA = dict(prices_csv=os.path.join(DATA, "weekly_px.csv"), tests_json=os.path.join(DATA, "beta_tests.json"),
            regime_start=_bt["regime_start"],
            regime_note="nVent began trading on May 1, 2018 (spin-off from Pentair). The kappa-2 ICSS volatility break in Jan-2025 leaves "
                        "only 96 weeks (< 104 required), so the full post-spin sample is used. Change this date to re-estimate.",
            data_source="Weekly adjusted closes, Yahoo Finance chart API (NVT, ^GSPC). S&P 500 is a price index.",
            conclusion="Conclusion: no significant break in nVent's beta (sup-F 4.2 and robust sup-Wald 7.5, below the 11.79 critical value). "
                       "Volatility rose from Jan-2025 (AI data-center re-rating; beta 1.62 on that short window). "
                       f"Beta on weekly data since {_bt['regime_start']}: {_bt['beta']:.2f} (t ~ {_bt['t']:.0f}); Blume-adjusted {_bt['blume']:.2f}.")

def fill_historicals(mb):
    import importlib, sys
    sys.path.insert(0, HERE)
    NH = importlib.import_module("nvent_historicals")
    ws = mb.ws["Model"]
    for key, vals in NH.H.items():
        for col, v in zip(HIST, vals):
            cell = ws[f"{col}{mb.R[key]}"]
            assert cell.font.color is not None and cell.font.color.rgb == BLUE, f"{key} {col} is not an input cell"
            cell.value = v
    for (key, i), txt in NH.NOTES.items():
        note(ws[f"{HIST[i]}{mb.R[key]}"], txt)
    style(ws["B1"], "Historicals: SEC 10-K XBRL (FY2023-FY2025, continuing operations). Hover cells with a red corner for notes.", i=True, sz=8)
