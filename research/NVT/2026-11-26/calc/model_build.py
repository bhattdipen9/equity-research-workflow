"""NVT lean driver model FY2026E (anchor) -> FY2027E scenarios. Adjusted (non-GAAP, company definition) basis,
continuing operations. Only critical-factor drivers vary across scenarios:
  F1 legacy (ex-Maverick) organic revenue growth and its drop-through (incremental margin);
  F3 price-cost / mix margin adjustment on the legacy business.
Maverick (F2 was tested and FAILS materiality on its own) is held at one judged set in all scenarios.
Anchor test: the model must reproduce FY2026 adjusted EPS guidance midpoint ($5.375) within $0.02 or abort."""
import json, sys
R = 'research/NVT/2026-11-26'
df = json.load(open(f'{R}/calc/data_foundation.json'))['result']
TAX, SHARES, OTHER_EXP = 0.22, 164.0, 5.1            # deck slide 9 (~22%, ~164M); other expense 9M 3.8 (10-Q) + Q4 ~1.3 (Q4'25 run-rate)
# ---- FY2026 anchor ------------------------------------------------------------------------------------
ADJ_OI_9M = 248.5 + 322.7 + 335.4                    # deck slide 15
ADJ_INT_9M = 17.5 + 17.4 + 15.0                      # GAAP net interest less $6.0m bridge-fee amortisation in Q3 (slide 5: adj $15M)
Q4_INT = 39.0                                        # Q4 guide (deck slide 10)
FY26_REV = df['fy2026_guidance']['fy_sales_mid']     # 5,790.9
MAV_Q4_REV = df['fy2026_guidance']['q4_maverick_sales_approx']   # 202.7
MAV_Q4_MARGIN = 0.15                                 # 'mid-teens' (CFO, Q3 call)
GUIDE_ADJ_NI_Q4 = 216.0                              # deck slide 15 forecast column
q4_adj_pretax = GUIDE_ADJ_NI_Q4 / (1 - TAX)
q4_adj_oi = q4_adj_pretax + Q4_INT + 1.3
fy26_adj_oi = ADJ_OI_9M + q4_adj_oi
fy26_int = ADJ_INT_9M + Q4_INT
def eps(oi, interest, other=OTHER_EXP, shares=SHARES, tax=TAX):
    ni = (oi - interest - other) * (1 - tax)
    return ni, ni / shares
ni26, eps26 = eps(fy26_adj_oi, fy26_int)
if abs(eps26 - 5.375) > 0.02:
    sys.exit(f'ANCHOR FAIL: FY26 adj EPS {eps26:.3f} vs guide midpoint 5.375')
legacy26_rev = FY26_REV - MAV_Q4_REV
legacy26_oi = fy26_adj_oi - MAV_Q4_REV * MAV_Q4_MARGIN
legacy26_margin = legacy26_oi / legacy26_rev
# ---- FY2027 common assumptions (labelled OUR_ESTIMATE) ------------------------------------------------
MAV27_REV, MAV27_MARGIN = 875.0, 0.16               # F2 base: +25% on ~$700m 2026E (exit run-rate ~$811m, E-rows A2.1); margin mid-teens->16%
INT27 = Q4_INT * 4 - 15.0                            # Q4 run-rate less ~$600m paydown by mid-2027 at ~5% (our estimate)
cons = df['consensus_snapshot']
def fy27(g_legacy, incr, margin_adj, label, why):
    rev_leg = legacy26_rev * (1 + g_legacy)
    oi_leg = legacy26_oi + (rev_leg - legacy26_rev) * incr + rev_leg * margin_adj
    oi = oi_leg + MAV27_REV * MAV27_MARGIN
    rev = rev_leg + MAV27_REV
    ni, e = eps(oi, INT27)
    return {'label': label, 'why': why, 'legacy_organic_growth': g_legacy, 'incremental_margin': incr, 'legacy_margin_adj': margin_adj,
            'legacy_revenue': round(rev_leg, 1), 'maverick_revenue': MAV27_REV, 'revenue': round(rev, 1),
            'adj_oi': round(oi, 1), 'adj_ros': round(oi / rev, 4), 'net_interest': INT27, 'adj_ni': round(ni, 1),
            'adj_eps': round(e, 4), 'adj_eps_vs_cons': round(e / cons['fy27_eps'] - 1, 4),
            'adj_eps_growth_vs_fy26': round(e / eps26 - 1, 4), 'revenue_vs_cons': round(rev / cons['fy27_rev_m'] - 1, 4)}
SCEN = json.load(open(f'{R}/calc/model_scenarios_input.json'))
# ---- F1 order bridge: 2027 legacy revenue = 2026 legacy orders x (1 + order growth) / 2027 book-to-bill -------
ORD_9M = df['nine_month_2026']['implied_orders']                     # 4,478.3 (sales + change in RPO; Q2/Q3 RPO rounded)
Q4_LEG_SALES = (FY26_REV - 4228.2) - MAV_Q4_REV                      # 1,360.0 legacy Q4 sales (guide midpoint less Maverick)
Q4_BTB = df['nine_month_2026']['book_to_bill']                       # assume Q4 book-to-bill = 9M rate (1.059); 'October very strong'
ORD26 = ORD_9M + Q4_LEG_SALES * Q4_BTB
for v in SCEN.values():
    v['g'] = ORD26 * (1 + v['g_orders']) / v['btb27'] / legacy26_rev - 1
G_CONS_ORDERS = None
out = {'anchor_fy26': {'adj_oi': round(fy26_adj_oi, 1), 'adj_ros': round(fy26_adj_oi / FY26_REV, 4), 'q4_adj_oi': round(q4_adj_oi, 1),
                       'q4_adj_ros': round(q4_adj_oi / (FY26_REV - 4228.2), 4), 'net_interest': fy26_int, 'adj_ni': round(ni26, 1),
                       'adj_eps': round(eps26, 4), 'guide_adj_eps': '5.36-5.39', 'guide_adj_ni': 882.0, 'revenue': FY26_REV},
       'legacy_fy26': {'revenue': round(legacy26_rev, 1), 'adj_oi': round(legacy26_oi, 1), 'adj_ros': round(legacy26_margin, 4)},
       'assumptions': {'tax': TAX, 'shares': SHARES, 'other_expense': OTHER_EXP, 'maverick_fy27_rev': MAV27_REV,
                       'maverick_fy27_margin': MAV27_MARGIN, 'net_interest_fy27': INT27, 'maverick_q4_26_margin': MAV_Q4_MARGIN},
       'consensus_fy27': {'adj_eps': cons['fy27_eps'], 'revenue': cons['fy27_rev_m']}}
# consensus-replication: legacy growth implied by consensus revenue at our Maverick assumption, mgmt 'mid-20s' incremental
g_cons = (cons['fy27_rev_m'] - MAV27_REV) / legacy26_rev - 1
out['consensus_replication'] = fy27(g_cons, 0.25, 0.0, 'consensus-implied', 'consensus revenue less our Maverick; 25% incremental (mgmt core mid-20s)')
out['order_bridge'] = {'orders_9m26': ORD_9M, 'q4_legacy_sales': round(Q4_LEG_SALES, 1), 'q4_btb_assumed': Q4_BTB,
                       'orders_2026e_legacy': round(ORD26, 1), 'btb_2026e': round(ORD26 / legacy26_rev, 3),
                       'consensus_implied_order_growth_at_btb_1.03': round((1 + g_cons) * legacy26_rev * 1.03 / ORD26 - 1, 4),
                       'consensus_implied_order_growth_at_btb_1.00': round((1 + g_cons) * legacy26_rev / ORD26 - 1, 4),
                       'caveat': 'Implied orders use RPO rounded to $0.1bn at Q2/Q3 (+-$100m on Q3); organic orders definition may include EPG after its May-2026 anniversary'}
out['scenarios'] = {}
for k, v in SCEN.items():
    r = fy27(v['g'], v['incr'], v['madj'], k, v['why']); r['order_growth_2027'] = v['g_orders']; r['btb_2027'] = v['btb27']
    r['multiple'] = v.get('multiple_label'); out['scenarios'][k] = r
# unrounded sensitivities on the Base scenario
b = SCEN['Base']
e0 = fy27(b['g'], b['incr'], b['madj'], 's', '')['adj_eps']
out['sensitivities_unrounded'] = {
  'eps_per_1pt_legacy_growth': fy27(b['g'] + 0.01, b['incr'], b['madj'], 's', '')['adj_eps'] - e0,
  'eps_per_1pt_legacy_margin': fy27(b['g'], b['incr'], b['madj'] + 0.01, 's', '')['adj_eps'] - e0,
  'eps_per_5pt_incremental_margin': fy27(b['g'], b['incr'] + 0.05, b['madj'], 's', '')['adj_eps'] - e0,
  'eps_per_100m_maverick_rev_at_16pct': 100 * MAV27_MARGIN * (1 - TAX) / SHARES}
mat = json.load(open(f'{R}/calc/materiality.json'))['result']
gaps = {}
for k, v in out['scenarios'].items():
    d_eps = v['adj_eps'] - cons['fy27_eps']
    gaps[k] = {'eps_gap_vs_cons': round(d_eps, 4), 'gap_over_magic_eps': round(d_eps / mat['delta_eps'], 3),
               'pretax_gap': round(d_eps * SHARES / (1 - TAX), 1)}
out['gaps_vs_consensus'] = gaps
grid = {}
b = SCEN['Base']
for qb in (1.059, 1.15, 1.25, 1.35):
    o26 = ORD_9M + Q4_LEG_SALES * qb
    for bt in (0.97, 1.00, 1.03):
        g = o26 * (1 + b['g_orders']) / bt / legacy26_rev - 1
        grid[f'q4btb{qb}_btb27_{bt}'] = round(fy27(g, b['incr'], b['madj'], 'g', '')['adj_eps'], 3)
out['eps_grid_q4_btb_x_btb27_at_base_orders'] = grid
out['legacy_growth_gap_base_vs_consensus_pts'] = round((out['scenarios']['Base']['legacy_organic_growth'] - g_cons) * 100, 2)
out['interest_coverage_ltm_adj_ebitda_over_fy27_interest'] = round(df['pro_forma_maverick_2026_10_01']['ltm_adj_ebitda_ex_maverick'] / INT27, 2)
bni = out['scenarios']['Base']['adj_ni']
fcf27 = bni * 0.95                                   # Investor Day FCF conversion ~95% [E51]
divs = 0.21 * 4 * SHARES                             # $0.21 quarterly dividend (10-Q) x 164m shares
out['cash_check_fy27_base'] = {'adj_ni': bni, 'fcf_at_95pct': round(fcf27, 1), 'dividends': round(divs, 1),
                               'cash_after_dividends': round(fcf27 - divs, 1),
                               'note': 'supports ~$600m mid-2027 paydown assumed in net interest; earnout (<= $550m, 2027-28 metrics) excluded'}
sv = out['sensitivities_unrounded']
out['sensitivities_pct_of_consensus_eps'] = {k: round(v / cons['fy27_eps'], 4) for k, v in sv.items()}
out['sensitivities_pct_of_consensus_eps']['legacy_growth_pts_for_10pct_eps'] = round(0.10 * cons['fy27_eps'] / sv['eps_per_1pt_legacy_growth'], 2)
out['order_bridge']['q3_rpo_rounding_100m_as_pct_of_2026e_orders'] = round(100.0 / ORD26, 4)
out['order_bridge']['legacy_growth_if_orders_flat_btb_1.00'] = round(ORD26 / legacy26_rev - 1, 4)
json.dump({'calc': 'NVT driver model FY26E anchor -> FY27E', 'result': out}, open(f'{R}/calc/model.json', 'w'), indent=2)
print(json.dumps(out, indent=1))
