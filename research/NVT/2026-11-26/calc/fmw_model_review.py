"""Quantifies corrections to ~/Documents/Financial Modeling Workflow/nVent Model.xlsx (read-only; cached values) against
this run's sources. Writes calc/fmw_model_review.json."""
import json, openpyxl, os
FMW = os.path.expanduser('~/Documents/Financial Modeling Workflow')
R = 'research/NVT/2026-11-26'
mp = json.load(open(f'{FMW}/nVent Model.map.json'))['R']
wb = openpyxl.load_workbook(f'{FMW}/nVent Model.xlsx', data_only=True)
ws, wv = wb['Model'], wb['Valuation']
col = {2026: 'K', 2027: 'L'}
g = lambda k, y: ws[f'{col[y]}{mp[k]}'].value
df = json.load(open(f'{R}/calc/data_foundation.json'))['result']
mdl = json.load(open(f'{R}/calc/model.json'))['result']
cons = df['consensus_snapshot']
out = {}
# 1 FY2026 anchor vs guidance
out['fy26_anchor'] = {'model_adj_eps': round(g('is_aeps', 2026), 3), 'guide_adj': '5.36-5.39', 'model_gaap_eps': round(g('is_eps', 2026), 3),
                      'guide_gaap': '4.54-4.57', 'model_net_interest': round(g('is_int', 2026), 1), 'our_adj_net_interest': mdl['anchor_fy26']['net_interest'],
                      'ieepa_gaap_benefit_9m': round(25.8 - 3.6, 1),
                      'company_fy26_adjustments_to_oi': 164.0, 'model_amort_plus_other': round(g('amort', 2026) + g('is_oth', 2026), 1)}
# 2 Maverick sizing inside Systems Protection growth
sp26, sp27 = g('sp_rev', 2026), g('sp_rev', 2027)
mav_q4, mav27 = df['fy2026_guidance']['q4_maverick_sales_approx'], mdl['assumptions']['maverick_fy27_rev']
mav_pts = (mav27 - mav_q4) / sp26
sp_org = (sp27 - mav27) / (sp26 - mav_q4) - 1
tot26, tot27 = g('rev_tot', 2026), g('rev_tot', 2027)
legacy_g_model = (tot27 - mav27) / (tot26 - mav_q4) - 1
need_sp_g_for_15 = ((sp26 - mav_q4) * 1.15 + mav27) / sp26 - 1
out['maverick_in_sp'] = {'sp_growth_fy27_model': round(g('sp_g', 2027), 4), 'maverick_incremental_pts_of_sp': round(mav_pts, 4),
                         'implied_sp_organic_fy27': round(sp_org, 4), 'model_note_claims_organic': 0.15, 'model_note_claims_maverick_pts': 0.12,
                         'sp_growth_needed_for_15pct_organic': round(need_sp_g_for_15, 4),
                         'implied_total_legacy_growth_fy27_model': round(legacy_g_model, 4),
                         'our_base_legacy_growth': round(mdl['scenarios']['Base']['legacy_organic_growth'], 4),
                         'consensus_implied_legacy_growth': round(mdl['consensus_replication']['legacy_organic_growth'], 4),
                         'stale_input': 'basis note uses Maverick ~$527M LTM (Jun-26); Q3 deck slide 12 shows ~$700M FY2026E; Q4 run-rate ~$811M'}
# 3 SP margin with Maverick mix (legacy SP at model's FY27 margin vs mid-teens Maverick)
legacy_sp27 = sp27 - mav27
blended = (legacy_sp27 * g('sp_m', 2027) + mav27 * mdl['assumptions']['maverick_fy27_margin']) / sp27
out['sp_margin_mix'] = {'model_sp_margin_fy27': g('sp_m', 2027), 'blended_if_legacy_at_model_margin_and_maverick_16pct': round(blended, 4),
                        'legacy_sp_margin_needed_for_model_blend': round((sp27 * g('sp_m', 2027) - mav27 * 0.16) / legacy_sp27, 4)}
# 4 Debt and interest
pf_debt = df['pro_forma_maverick_2026_10_01']['debt_principal']
q4_int = 39.0
out['debt'] = {'model_fy26_ending_debt': round(g('bs_notes', 2026), 1), 'model_fy26_revolver': g('bs_rev', 2026),
               'pf_debt_principal_oct1_incl_250_revolver': pf_debt, 'revolver_draw_omitted': 250.0,
               'q4_guide_net_interest_annualised': q4_int * 4, 'q4_implied_rate_on_pf_debt': round(q4_int * 4 / pf_debt, 4),
               'notes_coupon_weighted': round(df['gross_note_interest_run_rate']['notes_total'] / 2100.0, 4),
               'model_cost_of_debt_fy27': 0.049, 'model_fy27_net_interest': round(g('is_int', 2027), 1), 'our_fy27_net_interest': mdl['assumptions']['net_interest_fy27']}
# 5 Valuation share count, earnout, comps net debt
eq = wv['F42'].value; sh_model = wv['F43'].value
earnout_pv = 550.0 / (1.0 + wv['F13'].value) ** 2.5            # undiscounted max $550M paid ~2028-29, discounted at Re (upper bound)
out['valuation'] = {'dcf_equity_value': round(eq, 1), 'shares_used': sh_model, 'diluted_shares': df['shares']['diluted_q3_weighted_m'],
                    'dcf_per_share_model': round(wv['F44'].value, 2), 'dcf_per_share_at_diluted': round(eq / df['shares']['diluted_q3_weighted_m'], 2),
                    'earnout_max_pv_at_re': round(earnout_pv, 1), 'earnout_max_per_share': round(earnout_pv / df['shares']['diluted_q3_weighted_m'], 2),
                    'dcf_per_share_diluted_less_max_earnout': round((eq - earnout_pv) / df['shares']['diluted_q3_weighted_m'], 2),
                    'comps_subject_net_debt_model': round(2181.4 - 1121.8, 1), 'pf_net_debt': df['pro_forma_maverick_2026_10_01']['net_debt'],
                    'pf_net_debt_increase_per_share': round((df['pro_forma_maverick_2026_10_01']['net_debt'] - (2181.4 - 1121.8)) / df['shares']['diluted_q3_weighted_m'], 2),
                    'maverick_2026e_ebitda_deal_implied': round(1750 / 11.5, 1)}
# 6 FY27 EPS vs consensus and ours
out['fy27_eps'] = {'model_adj': round(g('is_aeps', 2027), 3), 'consensus': cons['fy27_eps'], 'ours_base': mdl['scenarios']['Base']['adj_eps'],
                   'model_vs_consensus': round(g('is_aeps', 2027) / cons['fy27_eps'] - 1, 4), 'model_revenue': round(tot27, 1),
                   'consensus_revenue': cons['fy27_rev_m'], 'our_revenue': mdl['scenarios']['Base']['revenue']}
out['capex_fy26'] = {'model': -g('cf_capex', 2026), 'guide': 140.0}
out['corporate_fy26'] = {'model': round(g('corp', 2026), 1), 'guide': 145.0}
json.dump({'calc': 'review of Financial Modeling Workflow nVent model', 'result': out}, open(f'{R}/calc/fmw_model_review.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
