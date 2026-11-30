"""Phase 2-3 derived inputs: materiality items, consensus-implied legacy organic growth, WACC, FCFF0, and runs
er_calc consensus / reverse-dcf / materiality --items. Inputs cited to 01_data and calc/data_foundation.json."""
import json, subprocess, yfinance as yf
R = 'research/NVT/2026-11-26'
df = json.load(open(f'{R}/calc/data_foundation.json'))['result']
snap = json.load(open(f'{R}/01_data/snapshot_NVT.json'))
def calc(save, *args):
    out = subprocess.run(['python3', 'tools/er_calc.py', '--save', f'{R}/calc/{save}.json', *map(str, args)], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return json.load(open(f'{R}/calc/{save}.json'))['result']
legacy26 = df['fy2026_guidance']['fy_sales_ex_maverick_mid']              # 5,588.2
mav_q4 = df['fy2026_guidance']['q4_maverick_sales_approx']               # 202.7
cons_rev27 = df['consensus_snapshot']['fy27_rev_m']                      # 7,619.9
# consensus-implied legacy organic growth for a range of Maverick FY27 revenue assumptions (deck: ~$700m FY26E)
mav27_grid = [800.0, 875.0, 950.0]
implied_legacy_g = {str(m): round((cons_rev27 - m) / legacy26 - 1, 4) for m in mav27_grid}
# materiality items (pre-tax $m), all from the inputs above
incr, rev27 = 0.25, cons_rev27
items = [
 {'name': 'F1 legacy organic growth -5 pts on FY26 ex-Maverick sales at 25% incremental', 'pretax': -legacy26 * 0.05 * incr},
 {'name': 'F1 legacy organic growth -10 pts at 25% incremental', 'pretax': -legacy26 * 0.10 * incr},
 {'name': 'F1 legacy organic growth -10 pts at 35% decremental (under-absorbed new capacity)', 'pretax': -legacy26 * 0.10 * 0.35},
 {'name': 'F3 adjusted operating margin -1 pt on FY27 consensus revenue', 'pretax': -rev27 * 0.01},
 {'name': 'F3 adjusted operating margin -2 pts on FY27 consensus revenue', 'pretax': -rev27 * 0.02},
 {'name': 'F1+F3 combined: legacy growth -8 pts at 25% plus margin -1 pt', 'pretax': -(legacy26 * 0.08 * incr + rev27 * 0.01)},
 {'name': 'F2 Maverick FY27 revenue -$150m at 15% margin', 'pretax': -150 * 0.15},
 {'name': 'F2 Maverick margin -3 pts on $875m', 'pretax': -875 * 0.03},
 {'name': 'Net interest +$20m', 'pretax': -20.0},
 {'name': 'Tax rate +1 pt on ~$1,480m adjusted pretax', 'pretax': -1480 * 0.01},
 {'name': 'Largest customer (11% of 2025 sales of $3,893.1m) volume -50% at 30% decremental', 'pretax': -3893.1 * 0.11 * 0.5 * 0.30},
 {'name': 'Largest customer at 11% of FY2027 consensus revenue, volume -50% at 30% decremental', 'pretax': -rev27 * 0.11 * 0.5 * 0.30},
 {'name': 'Unrecovered tariff cost +$50m', 'pretax': -50.0}]
for it in items: it['pretax'] = round(it['pretax'], 1)
mat = calc('materiality_items', 'materiality', '--eps', 7.03176, '--shares', 164.0, '--threshold', 0.10, '--tax', 0.22,
           '--revenue', rev27, '--op-margin', 0.214, '--incr-margin', incr, '--items', json.dumps(items))
# consensus quality
c = {}
for key, per, lab in [('consensus_Q4_26_eps', '0q', 'eps'), ('consensus_Q1_27_eps', '+1q', 'eps'), ('consensus_FY26_eps', '0y', 'eps'), ('consensus_FY27_eps', '+1y', 'eps')]:
    e = snap['consensus_eps'][per]
    c[key] = calc(key, 'consensus', '--mean', e['avg'], '--low', e['low'], '--high', e['high'], '--n', e['numberOfAnalysts'])
for key, per in [('consensus_FY26_rev', '0y'), ('consensus_FY27_rev', '+1y')]:
    e = snap['consensus_revenue'][per]
    c[key] = calc(key, 'consensus', '--mean', e['avg'] / 1e6, '--low', e['low'] / 1e6, '--high', e['high'] / 1e6, '--n', e['numberOfAnalysts'])
trend = {p: {k: round(v / snap['eps_trend'][p]['90daysAgo'] - 1, 4) for k, v in snap['eps_trend'][p].items() if k != '90daysAgo'} for p in snap['eps_trend']}
# WACC (our assumptions, labelled): rf = 10y UST close; ERP 5.0% (assumption); beta provider 1.381; kd 6.15% (2036 notes coupon)
tnx = yf.download('^TNX', period='10d', progress=False, auto_adjust=False)['Close'].squeeze()
rf = round(float(tnx.iloc[-1]) / 100, 4); rf_date = tnx.index[-1].date().isoformat()
beta, erp, kd, tax = snap['info']['beta'], 0.05, 0.0615, 0.22
ke = rf + beta * erp
E = df['market_cap']['price_x_diluted_m']; D = df['pro_forma_maverick_2026_10_01']['debt_principal']
wacc = (E * ke + D * kd * (1 - tax)) / (E + D)
# FCFF0: FY26 FCF guide 90-95% of adjusted net income (deck slide 9) ; adj NI FY26 forecast $882m (deck slide 15)
adj_ni26, conv = 882.0, 0.925
fcff0 = adj_ni26 * conv + 88.0 * (1 - tax)        # + after-tax adjusted net interest (~$88m guide)
nd = df['pro_forma_maverick_2026_10_01']['net_debt_incl_leases_pension']
rdcf = {}
for w in (round(wacc, 4), 0.09, 0.11):
    for g in (0.03,):
        rdcf[f'wacc{w}_g{g}'] = calc(f'reverse_dcf_w{int(round(w*1000))}', 'reverse-dcf', '--price', df['price'], '--shares', 164.0,
                                       '--net-debt', nd, '--fcff0', round(fcff0, 1), '--wacc', w, '--g', g)
out = {'implied_legacy_organic_growth_fy27_by_maverick_rev': implied_legacy_g, 'legacy_fy26_base': legacy26, 'maverick_q4_26': mav_q4,
       'materiality_items': mat['classified'], 'magic_number_pretax': mat['magic_number_pretax'],
       'consensus_quality': c, 'eps_trend_vs_90d': trend,
       'wacc': {'rf_10y': rf, 'rf_date': rf_date, 'beta_provider': beta, 'erp_assumption': erp, 'ke': round(ke, 4), 'kd_pre_tax': kd, 'tax': tax,
                'E': E, 'D': D, 'wacc': round(wacc, 4)},
       'fcff0': round(fcff0, 1), 'fcff0_basis': 'FY26E FCF = 92.5% x $882m adj NI (guide 90-95%) + $88m adj net interest x (1-22%)',
       'net_debt_used': nd, 'reverse_dcf': rdcf}
json.dump({'calc': 'expectations inputs', 'result': out}, open(f'{R}/calc/expectations_inputs.json', 'w'), indent=2)
print(json.dumps({k: v for k, v in out.items() if k not in ('consensus_quality',)}, indent=1)[:6000])
for k, v in c.items(): print(k, v)
