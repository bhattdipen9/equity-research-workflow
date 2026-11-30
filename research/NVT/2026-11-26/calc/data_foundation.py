"""Phase 1 reconciliations and derived facts for NVT. Every input is copied from a file in 01_data/ (cited inline).
Writes calc/data_foundation.json and 01_data/adj_pe_history.csv."""
import json, statistics, pandas as pd, yfinance as yf
R = 'research/NVT/2026-11-26'
snap = json.load(open(f'{R}/01_data/snapshot_NVT.json'))
price = round(snap['last_close'], 2)                                   # 103.71, close 2026-11-25 (Yahoo)
# --- shares (10-Q 2026-10-30 income statement: Q3 diluted weighted 164.0m; basic 161.7m; deck: FY26 ~164M)
sh_dil, sh_basic_prov = 164.0, snap['info']['sharesOutstanding'] / 1e6
mcap_dil = price * sh_dil
mcap_prov = snap['info']['marketCap'] / 1e6
# --- balance sheet 2026-09-30 (Q3 release / 10-Q): $m
cash, st_debt, lt_debt = 1121.8, 13.8, 2167.6
debt_principal = 2197.0                                                # deck slide 7 (excl. $15m unamortised costs)
op_leases = 35.7 + 128.8                                               # 10-Q other liabilities note
pension = 133.3
# --- Maverick funding on 2026-10-01 (10-Q MD&A): $1.75bn cash; $600m term loan + $250m revolver drawn; $800m notes already in cash
mav_price, tl, rev = 1750.0, 600.0, 250.0
pf_debt = debt_principal + tl + rev
pf_cash = cash + tl + rev - mav_price                                  # before purchase-price adjustments and fees (not disclosed)
pf_net_debt = pf_debt - pf_cash
# --- adjusted EBITDA (deck slides 15-16): Q4'25, Q1-Q3'26
ltm_adj_ebitda = 226.0 + 265.3 + 340.1 + 353.3
# --- interest: notes coupons (10-Q MD&A) on principal
coupons = {'2028 4.550%': 500 * 0.0455, '2031 2.750%': 300 * 0.0275, '2033 5.650%': 500 * 0.0565, '2036 6.150%': 800 * 0.0615}
# --- backlog / RPO ($m): 10-K FY24 business section; 10-K FY25 note 2; 10-Q notes (Q2/Q3'26 rounded to $0.1bn)
backlog = {'2024-12-31': 749.3, '2025-12-31': 2349.9, '2026-03-31': 2591.0, '2026-06-30': 2500.0, '2026-09-30': 2600.0}
sales_q = {'2025-Q4': 1066.7, '2026-Q1': 1242.0, '2026-Q2': 1471.3, '2026-Q3': 1514.9}   # deck slides 15-16
implied_orders = {'2026-Q1': sales_q['2026-Q1'] + backlog['2026-03-31'] - backlog['2025-12-31'],
                  '2026-Q2': sales_q['2026-Q2'] + backlog['2026-06-30'] - backlog['2026-03-31'],
                  '2026-Q3': sales_q['2026-Q3'] + backlog['2026-09-30'] - backlog['2026-06-30']}
rounding_band = {'2026-Q2': 50.0, '2026-Q3': 100.0}   # Q2/Q3 RPO disclosed to $0.1bn: +-$50m each end
o9 = sum(implied_orders.values()); s9 = sales_q['2026-Q1'] + sales_q['2026-Q2'] + sales_q['2026-Q3']
# --- FY2026 guidance (Q3 release 2026-10-30): Q4 sales growth 45-48% on Q4'25 $1,066.7m; FY adj EPS $5.36-5.39
q4_sales_mid = 1066.7 * (1 + 0.465)
fy26_sales_mid = s9 + q4_sales_mid
fy26_adj_eps_mid = (5.36 + 5.39) / 2
fy26_gaap_eps_mid = (4.54 + 4.57) / 2
q4_mav_sales = 1066.7 * 0.19                                            # ~19 pts of Q4 growth (deck slide 10)
# --- consensus (Yahoo snapshot)
ce = snap['consensus_eps']; cr = snap['consensus_revenue']
fy27_eps, fy26_eps_cons = ce['+1y']['avg'], ce['0y']['avg']
fy27_rev = cr['+1y']['avg'] / 1e6
# --- adjusted EPS history (FY releases, 01_data/NVT_8-K_EX99_<date>_FYrelease.txt) and initial guidance
adj = {2018: 1.74, 2019: 1.78, 2020: 1.50, 2021: 1.96, 2022: 2.40, 2023: 3.06, 2024: 2.49, 2025: 3.35}
adj_basis = {y: ('incl. Thermal Management' if y <= 2023 else 'continuing ops (ex Thermal)') for y in adj}
init_guide = {2019: (1.80, 1.90), 2020: (1.85, 1.95), 2021: (1.58, 1.68), 2022: (2.10, 2.20), 2023: (2.51, 2.61), 2025: (2.98, 3.08), 2026: (4.00, 4.15)}
actual_vs_guide = {}
for y, (lo, hi) in init_guide.items():
    a = adj.get(y, fy26_adj_eps_mid if y == 2026 else None)
    actual_vs_guide[y] = {'initial_mid': (lo + hi) / 2, 'actual': a, 'beat_pct': a / ((lo + hi) / 2) - 1}
# --- adjusted "current-year" P/E history: monthly close / that calendar year's adjusted EPS (perfect foresight)
px = yf.download('NVT', start='2018-06-01', interval='1mo', auto_adjust=False, progress=False)['Close'].squeeze()
eps_y = dict(adj); eps_y[2026] = fy26_adj_eps_mid
rows = [(d.date().isoformat(), round(float(p), 2), eps_y[d.year], round(float(p) / eps_y[d.year], 2)) for d, p in px.items() if d.year in eps_y]
df = pd.DataFrame(rows, columns=['month', 'price', 'cy_adj_eps', 'cy_adj_pe']); df.to_csv(f'{R}/01_data/adj_pe_history.csv', index=False)
hist = df[(df.month >= '2019-01-01') & (df.month < '2026-01-01')]
yr_means = {y: round(float(hist[hist.month.str.startswith(str(y))].cy_adj_pe.mean()), 2) for y in range(2019, 2026)}
cur_cy_pe = price / fy26_adj_eps_mid
hi52 = snap['info']['fiftyTwoWeekHigh']; lo52 = snap['info']['fiftyTwoWeekLow']
out = {
  'drawdown_from_52w_high': round(price / hi52 - 1, 4), 'high_52w': hi52, 'low_52w': lo52,
  'price_target_mean_vs_price': round(snap['analyst_price_targets']['mean'] / price - 1, 4),
  'price': price, 'price_date': snap['last_close_date'], 'provider': snap['provider'], 'retrieved_utc': snap['retrieved_utc'],
  'shares': {'diluted_q3_weighted_m': sh_dil, 'provider_shares_outstanding_m': round(sh_basic_prov, 2),
             'gap_pct': round(sh_dil / sh_basic_prov - 1, 4), 'note': 'provider figure is basic outstanding; diluted 164.0m used (10-Q, deck guide ~164M)'},
  'market_cap': {'price_x_diluted_m': round(mcap_dil, 1), 'provider_m': round(mcap_prov, 1), 'gap_pct': round(mcap_dil / mcap_prov - 1, 4)},
  'balance_sheet_2026_09_30': {'cash': cash, 'debt_carrying': st_debt + lt_debt, 'debt_principal': debt_principal, 'net_debt_principal': round(debt_principal - cash, 1),
                               'operating_leases': round(op_leases, 1), 'pension_opeb': pension},
  'pro_forma_maverick_2026_10_01': {'debt_principal': pf_debt, 'cash_before_adjustments': round(pf_cash, 1), 'net_debt': round(pf_net_debt, 1),
       'net_debt_incl_leases_pension': round(pf_net_debt + op_leases + pension, 1), 'earnout_max_undiscounted': 550.0,
       'ltm_adj_ebitda_ex_maverick': round(ltm_adj_ebitda, 1), 'net_debt_to_ltm_adj_ebitda_ex_maverick': round(pf_net_debt / ltm_adj_ebitda, 2),
       'note': 'Maverick EBITDA not disclosed; leverage including Maverick is lower. Earnout fair value not yet disclosed (expected in FY26 10-K).'},
  'health': {'revolver_undrawn_after_maverick_draw': 600.0 - rev, 'earnout_max_pct_of_upfront': round(550.0 / mav_price, 4),
             'gaap_to_adjusted_gap_fy26_mid': round(fy26_adj_eps_mid - fy26_gaap_eps_mid, 3),
             'gaap_to_adjusted_gap_pct_of_adjusted': round((fy26_adj_eps_mid - fy26_gaap_eps_mid) / fy26_adj_eps_mid, 4)},
  'gross_note_interest_run_rate': {'by_note': coupons, 'notes_total': round(sum(coupons.values()), 2)},
  'backlog_m': backlog, 'backlog_note': 'Definition changed 2025-12-31 (all orders, any duration). 2024-12-31 $749.3m is the 10-K business-section backlog figure; Q2/Q3 2026 rounded to $0.1bn.',
  'implied_orders_m': {k: round(v, 1) for k, v in implied_orders.items()}, 'implied_orders_rounding_band_m': rounding_band, 'implied_quarterly_book_to_bill': {k: round(v / sales_q[k], 3) for k, v in implied_orders.items()},
  'nine_month_2026': {'sales': round(s9, 1), 'implied_orders': round(o9, 1), 'book_to_bill': round(o9 / s9, 3),
                      'implied_orders_annualised': round(o9 / 3 * 4, 1)},
  'backlog_growth_ytd_pct': round(backlog['2026-09-30'] / backlog['2025-12-31'] - 1, 4),
  'fy2026_guidance': {'q4_sales_mid': round(q4_sales_mid, 1), 'fy_sales_mid': round(fy26_sales_mid, 1), 'adj_eps_mid': fy26_adj_eps_mid,
                      'gaap_eps_mid': fy26_gaap_eps_mid, 'q4_maverick_sales_approx': round(q4_mav_sales, 1),
                      'fy_sales_ex_maverick_mid': round(fy26_sales_mid - q4_mav_sales, 1)},
  'consensus_snapshot': {'fy26_eps': fy26_eps_cons, 'fy27_eps': fy27_eps, 'fy27_rev_m': round(fy27_rev, 1),
                         'fy27_rev_growth_vs_guide_mid': round(fy27_rev / fy26_sales_mid - 1, 4),
                         'fy27_eps_growth_vs_guide_mid': round(fy27_eps / fy26_adj_eps_mid - 1, 4),
                         'fwd_pe_fy27': round(price / fy27_eps, 2), 'pe_fy26_guide_mid': round(cur_cy_pe, 2),
                         'fy27_over_fy26_ratio': round(fy27_eps / fy26_eps_cons, 4),
                         'mean_target': snap['analyst_price_targets']['mean'], 'median_target': snap['analyst_price_targets']['median']},
  'adjusted_eps_history': adj, 'adjusted_eps_basis': adj_basis,
  'adj_eps_cagr_same_basis': {'2018_2023_incl_thermal': round((adj[2023] / adj[2018]) ** (1 / 5) - 1, 4),
                              '2024_2026E_continuing': round((fy26_adj_eps_mid / adj[2024]) ** (1 / 2) - 1, 4)},
  'adj_eps_growth': {y: round(adj[y] / adj[y - 1] - 1, 4) for y in adj if y - 1 in adj},
  'actual_vs_initial_guidance': actual_vs_guide,
  'adj_pe_history': {'definition': 'monthly close / adjusted EPS of that calendar year as finally reported (perfect-foresight current-year P/E)',
                     'yearly_means_2019_2025': yr_means, 'min_2019_2025': float(hist.cy_adj_pe.min()), 'max_2019_2025': float(hist.cy_adj_pe.max()),
                     'mean_2019_2025': round(float(hist.cy_adj_pe.mean()), 2), 'median_2019_2025': round(float(hist.cy_adj_pe.median()), 2),
                     'current_on_fy26_guide_mid': round(cur_cy_pe, 2),
                     'current_percentile_vs_2019_2025': round(float((hist.cy_adj_pe <= cur_cy_pe).mean()), 3),
                     'caveat': 'FY2024+ adjusted EPS excludes Thermal Management (continuing ops); 2018-2023 includes it. Prices are price-only monthly closes.'},
  'cash_conversion_9m26': {'cfo_cont': 581.9, 'net_income_cont': 558.6, 'cfo_over_ni': round(581.9 / 558.6, 3), 'fcf': 489.0,
                           'capex': 94.6, 'depreciation': 52.1, 'sbc': 30.9, 'sbc_pct_sales': round(30.9 / s9, 4)},
}
json.dump({'calc': 'data foundation reconciliations', 'result': out}, open(f'{R}/calc/data_foundation.json', 'w'), indent=2)
print(json.dumps(out, indent=1))
