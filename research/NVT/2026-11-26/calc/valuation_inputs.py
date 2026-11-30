"""Records every multiple input and runs the valuation calcs (advice-target, waterfall, scenarios, invariance check).
Basis: FY2027 adjusted EPS (= NTM: FY2026 has five weeks left). No FY2028 consensus in our data -> no roll-forward
(time-passage effect = 0, conservative and disclosed). Multiples are fixed here BEFORE reading the resulting targets."""
import json, csv, statistics, subprocess
R = 'research/NVT/2026-11-26'
df = json.load(open(f'{R}/calc/data_foundation.json'))['result']
model = json.load(open(f'{R}/calc/model.json'))['result']
comps = json.load(open(f'{R}/01_data/comps.json'))
def calc(save, *args):
    o = subprocess.run(['python3', 'tools/er_calc.py', '--save', f'{R}/calc/{save}.json', *map(str, args)], capture_output=True, text=True)
    assert o.returncode == 0, o.stderr
    return json.load(open(f'{R}/calc/{save}.json'))['result']
price = df['price']; cons27 = df['consensus_snapshot']['fy27_eps']; cons26 = df['consensus_snapshot']['fy26_eps']
current_fwd = price / cons27                                           # today's FY27 multiple, held flat in the base (ADViCE N=0)
# Own history: REALIZED forward adjusted P/E = monthly close / NEXT calendar year's adjusted EPS as finally reported
# (01_data/adj_pe_history.csv prices; calc/data_foundation.json EPS; FY2026 = guide midpoint). Independent of our forecast
# and of today's consensus growth (a first version converted the current-year band with today's 1.306 consensus ratio,
# which understated historical forward multiples because past next-year growth was far lower; replaced).
# 2023 and 2024 are excluded: prices include Thermal Management while next-year EPS (FY2024/FY2025) excludes it (basis break; red team).
eps_hist = {int(k): v for k, v in df['adjusted_eps_history'].items()}; eps_hist[2026] = df['fy2026_guidance']['adj_eps_mid']
rows = list(csv.DictReader(open(f'{R}/01_data/adj_pe_history.csv')))
fwd = {}
for r in rows:
    y = int(r['month'][:4])
    if y + 1 in eps_hist and y not in (2023, 2024) and y >= 2019:
        fwd.setdefault(y, []).append(float(r['price']) / eps_hist[y + 1])
hist_fwd = {y: round(statistics.fmean(v), 2) for y, v in fwd.items()}
allv = [x for v in fwd.values() for x in v]
industrial_era = [hist_fwd[y] for y in (2019, 2020, 2021, 2022)]
# 2024 also excluded from the data-center-era mean: 2024 prices include Thermal Management, FY2025 EPS excludes it (red team)
dc_era = [hist_fwd[y] for y in (2025,)]
# EXPECTED-basis forward P/E (red team): monthly price in year y / initial guidance midpoint for FY y+1 (issued ~Feb y+1;
# proxy for what was expected, unlike realized EPS which embeds later beats/misses). 2023-2024 excluded (Thermal basis break).
guide_mid = {int(k): v['initial_mid'] for k, v in df['actual_vs_initial_guidance'].items()}
exp_fwd = {}
for r in rows:
    y = int(r['month'][:4])
    if y + 1 in guide_mid and y not in (2023, 2024) and y >= 2018:
        exp_fwd.setdefault(y, []).append(float(r['price']) / guide_mid[y + 1])
exp_fwd = {y: round(statistics.fmean(v), 2) for y, v in exp_fwd.items()}
industrial_era_expected = [exp_fwd[y] for y in exp_fwd if y <= 2022]
DC_PEERS = ('VRT', 'ETN', 'POWL', 'HUBB')     # data-center-exposed electrical/thermal peers (economics match); AYI/ATKR/MOD excluded
median_fwd = round(statistics.median(allv), 2)
yr = hist_fwd; conv = None
hist_range = (round(min(allv), 2), round(max(allv), 2))
peer_pe = sorted(r['fwd_pe'] for r in comps['rows'] if r['ticker'] != 'NVT' and isinstance(r.get('fwd_pe'), (int, float)))
peer_median = round(statistics.median(peer_pe), 2)
dc_peer_pe = sorted(r['fwd_pe'] for r in comps['rows'] if r['ticker'] in DC_PEERS)
dc_peer_median = round(statistics.median(dc_peer_pe), 2)
mult = {'base_current_held_flat': round(current_fwd, 4), 'downside_industrial_era_low_expected_basis': min(industrial_era_expected),
        'upside_dc_peers_median': dc_peer_median, 'peers_only_median_all7': peer_median, 'realized_basis_industrial_low_superseded': min(industrial_era), 'own_history_median_realized_fwd': median_fwd,
        'dc_era_mean_fwd': round(statistics.fmean(dc_era), 2)}
sc = model['scenarios']
base_eps, down_eps, up_eps = sc['Base']['adj_eps'], sc['Downside']['adj_eps'], sc['Upside']['adj_eps']
adv = calc('advice_target', 'advice-target', '--price', price, '--cons-y1', cons27, '--cons-y2', cons27, '--analyst-y2', base_eps,
           '--mkt-mult', current_fwd, '--threshold', 0.10)
wf = calc('waterfall', 'waterfall', '--price', price, '--cons-y1', cons27, '--cons-y2', cons27, '--analyst-y2', base_eps, '--target-mult', current_fwd)
inv = calc('invariance_check', 'advice-target', '--price', price, '--cons-y1', cons27, '--cons-y2', cons27, '--analyst-y2', cons27,
           '--mkt-mult', current_fwd, '--threshold', 0.10)
json.dump({'price': price, 'cases': [
    {'name': 'Downside', 'metric': down_eps, 'multiple': mult['downside_industrial_era_low_expected_basis'], 'prob': 0.25},
    {'name': 'Base', 'metric': base_eps, 'multiple': current_fwd, 'prob': 0.50},
    {'name': 'Upside', 'metric': up_eps, 'multiple': mult['upside_dc_peers_median'], 'prob': 0.25}]},
    open(f'{R}/calc/scenarios_input.json', 'w'), indent=1)
scen = calc('scenarios', 'scenarios', '--json', f'{R}/calc/scenarios_input.json')
# Disclosed sensitivities (not the base): our base EPS on own-history median and on the peers-only median
sens = {'base_eps_x_own_history_median_realized_fwd': round(base_eps * median_fwd, 2), 'base_eps_x_peers_median': round(base_eps * peer_median, 2),
        'consensus_eps_x_own_history_median_realized_fwd': round(cons27 * median_fwd, 2),
        'base_eps_x_dc_era_mean_fwd': round(base_eps * mult['dc_era_mean_fwd'], 2),
        'implied_pe_on_base_eps_today': round(price / base_eps, 2),
        'worst_case_downside_eps_x_hist_trough': round(down_eps * hist_range[0], 2),
        'upside_eps_x_dc_era_mean': round(up_eps * mult['dc_era_mean_fwd'], 2),
        'nvt_fwd_pe_vs_peer_median': round(current_fwd / peer_median - 1, 4),
        'upside_multiple_vs_current': round(dc_peer_median / current_fwd - 1, 4),
        'base_eps_x_dc_peers_median': round(base_eps * dc_peer_median, 2)}
out = {'basis': 'FY2027 adjusted EPS (company definition) = NTM; no roll-forward', 'current_fwd_pe_on_consensus': round(current_fwd, 4),
       'history_realized_fwd_pe_annual_means': hist_fwd, 'history_realized_fwd_pe_range_2019_2025_ex2023_2024': hist_range, 'history_realized_fwd_pe_median': median_fwd, 'expected_basis_years_below_current': sum(1 for v in exp_fwd.values() if v < current_fwd), 'expected_basis_years_total': len(exp_fwd), 'current_fwd_percentile_vs_history': round(sum(1 for x in allv if x <= current_fwd) / len(allv), 3),
       'peers_only_fwd_pe': peer_pe, 'peers_only_median': peer_median, 'dc_peers': list(DC_PEERS), 'dc_peers_fwd_pe': dc_peer_pe, 'dc_peers_median': dc_peer_median, 'history_expected_basis_fwd_pe_annual_means': exp_fwd, 'peers': [r['ticker'] for r in comps['rows'] if r['ticker'] != 'NVT'],
       'multiples': mult, 'scenario_eps': {'Downside': down_eps, 'Base': base_eps, 'Upside': up_eps}, 'sensitivities': sens,
       'advice_target': adv, 'waterfall': wf, 'invariance_check': {'target_when_ours_equals_consensus': inv['O_price_target'], 'price': price,
       'passes': abs(inv['O_price_target'] - price) < 0.01}, 'scenarios': scen}
json.dump({'calc': 'valuation inputs and results', 'result': out}, open(f'{R}/calc/valuation_inputs.json', 'w'), indent=2)
print(json.dumps(out, indent=1))
