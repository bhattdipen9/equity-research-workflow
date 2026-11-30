"""Inputs for REPORT_full.md (16-section format). Every figure is read from
01_data/ or calc/ outputs, or from the filed statements transcribed below with
their source; nothing is typed in from memory.  Output: calc/full_report_inputs.json
"""
import json, os, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
J = lambda p: json.load(open(os.path.join(RUN, p)))

snap = J("01_data/snapshot_NVT.json")
df = J("calc/data_foundation.json")["result"]
model = J("calc/model.json")["result"]
vol = J("01_data/volume_NVT.json")
info = snap["info"]
price = df["price"]
r = lambda x, n=1: round(x, n)

# ---- Filed figures (transcribed from 01_data text files; source noted) ----
# 10-K FY2025 (filed 2026-02-17), Consolidated Statements of Operations (continuing ops)
IS = {
    2023: dict(sales=2668.9, cogs=1593.7, gp=1075.2, sga=557.3, rd=55.2, oi=462.7, interest=79.4,
               pretax=375.3, tax=-84.4, ni_cont=459.7, ni_disc=107.4, ni=567.1, eps_cont=2.73, eps=3.37, shares=168.2),
    2024: dict(sales=3006.1, cogs=1797.0, gp=1209.1, sga=615.9, rd=66.1, oi=527.1, interest=106.0,
               pretax=429.2, tax=188.4, ni_cont=240.8, ni_disc=91.0, ni=331.8, eps_cont=1.43, eps=1.97, shares=168.2),
    2025: dict(sales=3893.1, cogs=2424.0, gp=1469.1, sga=773.8, rd=78.5, oi=616.8, interest=75.0,
               pretax=550.0, tax=121.5, ni_cont=428.5, ni_disc=281.7, ni=710.2, eps_cont=2.60, eps=4.31, shares=164.6),
}
# 10-K FY2025 Consolidated Statements of Cash Flows (continuing ops)
CF = {
    2023: dict(cfo_cont=422.2, capex=65.6, dep=43.7, amort=69.5, acq=1120.1, div=116.8, buyback=60.8),
    2024: dict(cfo_cont=501.0, capex=74.0, dep=51.3, amort=94.7, acq=677.7, div=126.8, buyback=100.0),
    2025: dict(cfo_cont=649.0, capex=93.3, dep=60.7, amort=147.1, acq=975.7, div=130.4, buyback=253.1),
}
# 10-K FY2025 Consolidated Balance Sheets; 10-Q Q3 2026 (filed 2026-10-30)
BS = {
    "2024-12-31": dict(cash=131.2, st_debt=37.5, lt_debt=2117.5, total_assets=6734.9, total_liab=3497.3, equity=3237.6,
                       goodwill=2221.8, intangibles=1587.0, receivables=473.1, inventories=360.3),
    "2025-12-31": dict(cash=237.5, st_debt=13.8, lt_debt=1546.0, total_assets=6851.9, total_liab=3121.7, equity=3730.2,
                       goodwill=2678.0, intangibles=1876.5, receivables=693.0, inventories=471.9),
    "2026-09-30": dict(cash=1121.8, debt_carrying=2181.4, total_assets=8102.7, total_liab=3990.2, equity=4112.5,
                       goodwill=2676.1, inventories=573.8),
}
# 9M 2026 vs 9M 2025 (10-Q Q3 2026 income statement and cash flow)
NINE = {
    "9M2026": dict(sales=4228.2, gp=1546.5, oi=778.7, ni_cont=558.6, eps_cont=3.41, cfo_cont=581.9, capex=94.6, div=102.2, buyback=100.2),
    "9M2025": dict(sales=2826.4, gp=1080.2, oi=453.0, ni_cont=312.7, eps_cont=1.90, cfo_cont=426.6, capex=56.6, div=98.0, buyback=253.1),
}
# Segments: 10-K FY2025 Note (segment information); 10-Q Q3 2026 Note (segments)
SEG = {
    2023: dict(sp_sales=1605.9, ec_sales=1063.0, sp_inc=346.6, ec_inc=330.6),
    2024: dict(sp_sales=1823.3, ec_sales=1182.8, sp_inc=403.1, ec_inc=354.5),
    2025: dict(sp_sales=2592.9, ec_sales=1300.2, sp_inc=537.0, ec_inc=372.6),
    "9M2026": dict(sp_sales=3064.9, ec_sales=1163.3, sp_inc=704.4, ec_inc=311.2),
    "9M2025": dict(sp_sales=1855.8, ec_sales=970.6, sp_inc=387.5, ec_inc=281.6),
}
# 10-Q Q3 2026 Note 2 disaggregation, nine months ended 2026-09-30
GEO_9M26 = {"Americas": 3600.1, "EMEA": 465.2, "Asia-Pacific": 162.9}
VERT_9M26 = {"Infrastructure": 2444.1, "Industrial": 1025.7, "Commercial & Residential": 758.4}
VERT_9M25 = {"Infrastructure": 1224.3, "Industrial": 919.3, "Commercial & Residential": 682.8}
BACKLOG_SEG_2025 = {"Systems Protection": 2118.9, "Electrical Connections": 231.0, "Total": 2349.9}
DIV_QTR = 0.21  # declared 2026-09-21, payable 2026-11-06 (10-Q Q3 2026)

out = {}
# ---- Key data box ----
shares_d = df["shares"]["diluted_q3_weighted_m"]
mcap_d = df["market_cap"]["price_x_diluted_m"]
pf_nd = df["pro_forma_maverick_2026_10_01"]["net_debt"]
out["key_data"] = dict(
    price=price, price_date=df["price_date"], mcap_diluted_m=mcap_d, mcap_provider_m=r(info["marketCap"] / 1e6),
    shares_diluted_m=shares_d, shares_basic_provider_m=df["shares"]["provider_shares_outstanding_m"],
    high_52w=df["high_52w"], low_52w=df["low_52w"], drawdown_from_high=df["drawdown_from_52w_high"],
    avg_vol_63d_m=r(vol["avg_daily_volume_63d_shares"] / 1e6, 2), avg_vol_20d_m=r(vol["avg_daily_volume_20d_shares"] / 1e6, 2),
    avg_value_traded_63d_m=r(vol["avg_daily_volume_63d_shares"] * price / 1e6, 0),
    vol_window=f'{vol["window_start_63d"]} to {vol["window_end"]}',
    div_annualised=r(DIV_QTR * 4, 2), div_yield=r(DIV_QTR * 4 / price, 4),
    net_debt_q3_m=df["balance_sheet_2026_09_30"]["net_debt_principal"], net_debt_pf_m=pf_nd,
    ev_pf_m=r(mcap_d + pf_nd), ev_provider_m=r(info["enterpriseValue"] / 1e6),
    nd_to_ltm_ebitda_pf=df["pro_forma_maverick_2026_10_01"]["net_debt_to_ltm_adj_ebitda_ex_maverick"],
    beta_provider=info["beta"], short_pct_float=info["shortPercentOfFloat"], inst_held=info["heldPercentInstitutions"],
    pt_mean=r(info["targetMeanPrice"], 2), pt_low=info["targetLowPrice"], pt_high=info["targetHighPrice"],
    n_analysts=info["numberOfAnalystOpinions"],
)
# ---- Estimates ----
a, s = model["anchor_fy26"], model["scenarios"]["Base"]
cr = snap["consensus_revenue"]; ce = snap["consensus_eps"]
out["estimates"] = dict(
    fy25_sales=IS[2025]["sales"], fy25_adj_eps=df["adjusted_eps_history"]["2025"],
    fy26_sales=a["revenue"], fy26_adj_oi=a["adj_oi"], fy26_adj_ros=a["adj_ros"], fy26_adj_ni=a["adj_ni"], fy26_adj_eps=r(a["adj_eps"], 2),
    fy27_sales=s["revenue"], fy27_adj_oi=s["adj_oi"], fy27_adj_ros=s["adj_ros"], fy27_adj_ni=s["adj_ni"], fy27_adj_eps=r(s["adj_eps"], 2),
    cons_fy26_sales=r(cr["0y"]["avg"] / 1e6), cons_fy27_sales=r(cr["+1y"]["avg"] / 1e6),
    cons_fy26_eps=r(ce["0y"]["avg"], 2), cons_fy27_eps=r(ce["+1y"]["avg"], 2),
    fy26_sales_vs_cons=r(a["revenue"] / (cr["0y"]["avg"] / 1e6) - 1, 4),
    fy26_eps_vs_cons=r(a["adj_eps"] / ce["0y"]["avg"] - 1, 4),
    pe_fy26_ours=r(price / a["adj_eps"], 2), pe_fy27_ours=r(price / s["adj_eps"], 2),
    pe_fy26_cons=r(price / ce["0y"]["avg"], 2), pe_fy27_cons=r(price / ce["+1y"]["avg"], 2),
    ev_adj_oi_fy27_ours=r((mcap_d + pf_nd) / s["adj_oi"], 2),
    fy26_eps_growth=r(a["adj_eps"] / df["adjusted_eps_history"]["2025"] - 1, 4),
    fy27_eps_growth=r(s["adj_eps"] / a["adj_eps"] - 1, 4),
    fy27_fcf_base=model.get("fcf_fy27_base", None),
)
# ---- History ----
hist = {}
for y in (2023, 2024, 2025):
    i, c, sg = IS[y], CF[y], SEG[y]
    hist[y] = dict(
        sales=i["sales"], gross_margin=r(i["gp"] / i["sales"], 4), op_margin=r(i["oi"] / i["sales"], 4),
        seg_income=r(sg["sp_inc"] + sg["ec_inc"]), seg_margin=r((sg["sp_inc"] + sg["ec_inc"]) / i["sales"], 4),
        sp_share=r(sg["sp_sales"] / i["sales"], 4), sp_margin=r(sg["sp_inc"] / sg["sp_sales"], 4), ec_margin=r(sg["ec_inc"] / sg["ec_sales"], 4),
        fcf=r(c["cfo_cont"] - c["capex"]), fcf_conv_ni_cont=r((c["cfo_cont"] - c["capex"]) / i["ni_cont"], 3),
        ebitda_gaap=r(i["oi"] + c["dep"] + c["amort"]), tax_rate=r(i["tax"] / i["pretax"], 4),
        capex_pct=r(c["capex"] / i["sales"], 4),
    )
for y in (2024, 2025):
    hist[y]["sales_growth"] = r(IS[y]["sales"] / IS[y - 1]["sales"] - 1, 4)
    hist[y]["sp_growth"] = r(SEG[y]["sp_sales"] / SEG[y - 1]["sp_sales"] - 1, 4)
    hist[y]["ec_growth"] = r(SEG[y]["ec_sales"] / SEG[y - 1]["ec_sales"] - 1, 4)
out["history"] = hist
n6, n5 = NINE["9M2026"], NINE["9M2025"]
out["nine_month"] = dict(
    sales_growth=r(n6["sales"] / n5["sales"] - 1, 4), gm_26=r(n6["gp"] / n6["sales"], 4), gm_25=r(n5["gp"] / n5["sales"], 4),
    om_26=r(n6["oi"] / n6["sales"], 4), om_25=r(n5["oi"] / n5["sales"], 4),
    fcf_26=r(n6["cfo_cont"] - n6["capex"]), fcf_25=r(n5["cfo_cont"] - n5["capex"]),
    sp_growth=r(SEG["9M2026"]["sp_sales"] / SEG["9M2025"]["sp_sales"] - 1, 4),
    ec_growth=r(SEG["9M2026"]["ec_sales"] / SEG["9M2025"]["ec_sales"] - 1, 4),
    sp_margin_26=r(SEG["9M2026"]["sp_inc"] / SEG["9M2026"]["sp_sales"], 4), ec_margin_26=r(SEG["9M2026"]["ec_inc"] / SEG["9M2026"]["ec_sales"], 4),
    sp_share_26=r(SEG["9M2026"]["sp_sales"] / n6["sales"], 4),
)
tot = sum(GEO_9M26.values())
out["mix_9m26"] = dict(
    geo={k: r(v / tot, 4) for k, v in GEO_9M26.items()},
    vertical={k: r(v / tot, 4) for k, v in VERT_9M26.items()},
    vertical_growth={k: r(VERT_9M26[k] / VERT_9M25[k] - 1, 4) for k in VERT_9M26},
    backlog_sp_share_2025=r(BACKLOG_SEG_2025["Systems Protection"] / BACKLOG_SEG_2025["Total"], 4),
)
b24, b25, b26 = BS["2024-12-31"], BS["2025-12-31"], BS["2026-09-30"]
out["balance_sheet"] = dict(
    net_debt_2024=r(b24["st_debt"] + b24["lt_debt"] - b24["cash"]), net_debt_2025=r(b25["st_debt"] + b25["lt_debt"] - b25["cash"]),
    net_debt_q3_26=df["balance_sheet_2026_09_30"]["net_debt_principal"],
    goodwill_intang_pct_assets_2025=r((b25["goodwill"] + b25["intangibles"]) / b25["total_assets"], 4),
    nd_to_ebitda_gaap_2025=r((b25["st_debt"] + b25["lt_debt"] - b25["cash"]) / hist[2025]["ebitda_gaap"], 2),
    equity_ratio_q3_26=r(b26["equity"] / b26["total_assets"], 4),
    total_debt_2024=r(b24["st_debt"] + b24["lt_debt"]), total_debt_2025=r(b25["st_debt"] + b25["lt_debt"]),
    # 10-K FY2025 balance sheet: current assets held for sale 300.8 + non-current 975.3 (2024-12-31)
    assets_held_for_sale_2024=r(300.8 + 975.3),
    # carrying basis for Q3 2026 (10-Q balance sheet total debt 2,181.4 less cash)
    net_debt_q3_26_carrying=r(b26["debt_carrying"] - b26["cash"]),
    # 10-Q Q3 2026 Note 10: principal (excl. unamortized costs) 2,196.6 = 96.6 + 500 + 300 + 500 + 800
    debt_principal_q3_26_10q=r(96.6 + 500 + 300 + 500 + 800),
    net_debt_q3_26_principal_10q=r(96.6 + 500 + 300 + 500 + 800 - b26["cash"]),
)
# 9M acquisitions (10-Q Q3 2026 cash flow: 9M 2026 nil, 9M 2025 (974.9))
out["nine_month"]["acquisitions_9m25"] = 974.9
out["nine_month"]["acquisitions_9m26"] = 0.0
# ---- Shareholder returns 2023-25 ----
out["capital_allocation_2023_25"] = dict(
    acquisitions=r(sum(CF[y]["acq"] for y in CF)), dividends=r(sum(CF[y]["div"] for y in CF)),
    buybacks=r(sum(CF[y]["buyback"] for y in CF)), fcf=r(sum(hist[y]["fcf"] for y in hist)),
)
# ---- Excel model cross-check (corrected model, Financial Modeling Workflow) ----
try:
    import openpyxl
    wb = openpyxl.load_workbook(os.path.join(RUN, "excel_model", "nVent Model.xlsx"), data_only=True)
    ws = wb["Summary"]
    out["excel_model"] = dict(
        checks=ws["E3"].value, dcf_base=r(ws["H25"].value, 2), dcf_best=r(ws["H49"].value, 2), dcf_worst=r(ws["H73"].value, 2),
        dcf_low=r(ws["H83"].value, 2), dcf_high=r(ws["J83"].value, 2),
        pe_comps_low=r(ws["H84"].value, 2), pe_comps_high=r(ws["J84"].value, 2),
        ev_ebitda_comps_low=r(ws["H85"].value, 2), ev_ebitda_comps_high=r(ws["J85"].value, 2),
        rev_fy26=r(ws["K12"].value), rev_fy27=r(ws["L12"].value), rev_fy28=r(ws["M12"].value),
        ebitda_fy26=r(ws["K16"].value), ebitda_fy27=r(ws["L16"].value), ebitda_fy28=r(ws["M16"].value),
        gaap_eps_fy26=r(ws["K24"].value, 2), gaap_eps_fy27=r(ws["L24"].value, 2), gaap_eps_fy28=r(ws["M24"].value, 2),
        dcf_vs_price=r(ws["H26"].value, 4),
        ev_ebitda_fy27_model=r((mcap_d + pf_nd) / ws["L16"].value, 2),
    )
    # Total legacy (ex-Maverick) growth implied by the Excel model: Maverick Q4'26 $202.7m and FY27 $875m
    # (same Maverick inputs as the Excel config and calc/model.json)
    mav26 = df["fy2026_guidance"]["q4_maverick_sales_approx"]; mav27 = model["assumptions"]["maverick_fy27_rev"]
    out["excel_model"]["legacy_growth_fy27_total"] = r((ws["L12"].value - mav27) / (ws["K12"].value - mav26) - 1, 4)
    out["excel_model"]["sp_legacy_organic_fy27"] = 0.15   # excel_model/nvent_config.py SP_ORG_27 base
    out["excel_model"]["ec_growth_fy27"] = 0.09           # excel_model/nvent_config.py Electrical Connections base
except Exception as e:  # keep the report build honest if the copy is missing
    out["excel_model"] = {"error": str(e)}

json.dump({"calc": "full-format report inputs", "result": out}, open(os.path.join(HERE, "full_report_inputs.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
