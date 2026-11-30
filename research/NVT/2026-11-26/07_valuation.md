# Valuation — NVT (SHARE)

All figures are copied from calc/valuation_inputs.json, advice_target.json, waterfall.json, scenarios.json and invariance_check.json, produced by calc/valuation_inputs.py. Multiples were fixed in the script before the targets were read.

## S — Method selection (valuation flowchart)
| Flowchart question | Answer & evidence | Method implication |
|---|---|---|
| Relative or absolute mandate? | Relative (brief) | Multiples path |
| Peers with similar growth, beta, capital structure? | Partly. Electrical/data-center equipment peers ETN, VRT, HUBB, POWL, AYI, ATKR, MOD (01_data/comps.json) [E26]. NVT beta 1.38 vs peers 0.8–2.1; NVT more levered after Maverick (2.4x) | Peer multiples as cross-check and upside case, not anchor |
| Assets/debt marked to market? | No | P/B rejected |
| EBITDA positive in forecast period? | Yes | EV/EBITDA possible; not needed (no NCI or associates; leverage moderate) |
| Consistent dividend? | Yes, but 0.8% yield | Not a floor |
| After-tax earnings in forecast period? | Yes | **P/E primary** (sector convention; justified: stable tax, no NCI) |
| EPS growth forecastable over multiple periods? | No — 2027 order conversion is the critical factor | PEG rejected |
| Maintenance capex forecastable? | Roughly (capex ~$140m FY2026, mostly growth) | P/FCF not primary |
| Capex & payout for multiple periods? | Not with confidence | DCF used only as a **reverse DCF** (what is priced in), not as the target |
- **Denominator.** FY2027 adjusted EPS (company definition; consensus is on the same basis). FY2026 has five weeks left, so FY2027 ≈ NTM.
- **No roll-forward.** No FY2028 consensus is in our data, so the 12-month value applies the multiple to FY2027 EPS. The time-passage effect is therefore zero, which is conservative and disclosed.
- **Stakeholder match:** price ↔ EPS.

## H — Historical & current
| Metric | Current | History | Read |
|---|---|---|---|
| P/E on FY2027 consensus | **14.75x** | **Realized forward P/E** (monthly price ÷ next year's actual adjusted EPS), 2019–2025 excl. 2023–24 (Thermal basis break): median **12.6x**, range **8.6–21.3x**; annual means 2019 16.4x, 2020 10.2x, 2021 13.1x, 2022 11.4x, 2025 14.9x. **Expected-basis forward P/E** (price ÷ initial guidance midpoint for next year): 2018 13.9x, 2019 13.0x, 2020 12.3x, 2021 14.6x, 2022 13.6x, 2025 19.7x | **72nd percentile** of the realized range, and above 5 of 6 expected-basis annual means (calc/valuation_inputs.json) — not cheap on its own history. The percentile mixes bases (expected multiple vs realized series) |
| P/E on our FY2027 base EPS | 15.22x ($103.71 / $6.81) | Same band | Above the median |
| Current-year adjusted P/E (different period basis; not comparable to the above) | 19.3x the FY2026 guide | 2019–23 annual means 13.4–16.1x; 2024–25 24–29x [E25] | — |
| Peers-only median forward P/E (FY-based, excl. NVT) | NVT 14.7x | **16.0x** all seven (13.2–19.3x); **18.1x** data-center peers VRT, ETN, POWL, HUBB [E26] | 7.7% discount to all peers (calc/valuation_inputs.json) |
| Reverse DCF | 9.6% implied 10-year FCFF CAGR at WACC 10.7% (6.1% at 9%; 10.2% at 11%) [E29] | 2018–23 adjusted EPS CAGR 12% (same basis); 2024–26E 47% (calc/data_foundation.json) [E24] | Prices less than the pre-data-center growth rate. Caveat: FCFF0 includes one quarter of Maverick while net debt includes all of it, which overstates implied growth (red team) |

Notes:
- **History construction (revised twice; calc/valuation_inputs.py).**
  - v1 converted the current-year band with today's consensus FY27/FY26 ratio (1.306). That understated history because past next-year growth was lower.
  - v2 used realized forward P/E; the red team showed 2024 mixes Thermal-inclusive prices with ex-Thermal EPS, so 2023–24 are now excluded.
  - Realized EPS embeds later beats and misses, so the **downside** multiple uses the **expected basis** (initial guidance) instead (red-team point 3).
  - None of these depends on our forecast.
- **Why the market prices NVT here.**
  - Data-center theme de-rating: the stock fell with peers on AI-chip selloff days [E28].
  - NVT-specific order lag: orders +low double digits vs sales +44% [E43][E44] while peers' data-center orders doubled [E62][E63].
  - VRT at 17.6x with orders +100% vs NVT at 14.7x is the market pricing that gap.

## Comp table (provider data 2026-11-26; "fwd P/E" is provider FY-based)
| Ticker | Mkt cap $bn | Fwd P/E | TTM P/E | EV/EBITDA | Op margin | Rev growth | Our view / target |
|---|---|---|---|---|---|---|---|
| **NVT** | 16.8 | 14.7 | 25.2 | 15.4 | 17.7% | 43.7% | No-call; base value $100.50 (our FY2027 EPS $6.81 vs consensus $7.03) |
| ETN | 123.5 | 19.3 | 31.7 | 20.3 | 17.7% | 28.0% | not covered |
| VRT | 66.8 | 17.6 | 32.4 | 20.8 | 21.1% | 61.2% | not covered |
| HUBB | 22.7 | 18.6 | 25.1 | 17.2 | 20.1% | 24.6% | not covered |
| POWL | 5.7 | 16.0 | 25.7 | 17.5 | 21.1% | 33.1% | not covered |
| AYI | 9.4 | 13.6 | 18.6 | 11.4 | 14.7% | 2.9% | not covered |
| ATKR | 3.2 | 14.9 | n/a | 12.9 | 9.7% | 8.1% | not covered |
| MOD (provider name "Modexus Solutions") | 7.3 | 13.2 | 57.0 | 16.2 | 11.3% | 34.6% | not covered |
| **Median, peers only** | — | **16.0** (data-center peers VRT/ETN/POWL/HUBB: **18.1**) | — | — | — | — | — |
- Outliers: ATKR has a negative ROE and no TTM P/E. MOD's TTM P/E (57x) is distorted. Neither changes the forward median.
- Fiscal years differ (POWL September, AYI August, ATKR September, MOD March); provider forward P/Es were not re-based. A disclosed limitation, not decisive for the no-call.

## A — Adjust for the future
- **Base multiple = today's forward multiple held flat, 14.75x** ($103.71 / $7.03 consensus) — the ADViCE default (N = 0).
- No re-rating is assumed. There is no inflection evidence either way beyond what the forecast captures.
- The market multiple is held flat. `relpe-target` is not run: no reliable market NTM P/E series is available in free data. The own-history and peer bands serve as the outside view.
- **Invariance check: PASSED.** With analyst EPS = consensus, the target equals today's price, $103.71 (calc/invariance_check.json). The value moves one-for-one with our forecast.

## R — Range (calc/advice_target.json, waterfall.json, scenarios.json)
FaVeS / ADViCE table:
| Row | Value |
|---|---|
| A Price (2026-11-25 close) | $103.71 |
| B / F Consensus FY2027 EPS (Y1 = Y2, no roll-forward) | $7.03 |
| C / M Current = target multiple | 14.75x |
| H Our FY2027 EPS | $6.81 |
| J Ours vs consensus | **−3.1%** |
| N Target vs current multiple | 0.0% |
| O Value | **$100.50** |
| P Return | **−3.1%** |
| Verdict | **NOT DIFFERENTIATED: J and N below the 10% threshold — no stock call** |

| Case | Critical-driver assumptions | Metric & period | Multiple | Value | Return vs $103.71 |
|---|---|---|---|---|---|
| Downside | Legacy orders −10%, book-to-bill 0.97 → legacy revenue −1.7%; 35% decremental; margin −1 pt | FY2027 adj EPS $5.22 | 12.31x (industrial-era low, expected basis, 2020) | **$64.32** | −38% |
| Base | Orders +11%, book-to-bill 1.00 → legacy +17.6%; margin flat | $6.81 | 14.75x (held flat) | **$100.50** | −3.1% |
| Upside | Orders +25% → legacy +32.4%; margin +0.5 pt | $7.98 | 18.07x (data-center peers' median) | **$144.11** | +39% |
- Upside/downside ratio **1.03**.
- Probability-weighted value (explicit 25/50/25 judgement; not a complete risk measure): **$102.35** (−1.3%).
- Disclosed sensitivities (not the base):
  - Base EPS × own-history realized median 12.6x = $86.06.
  - Base EPS × all-peer median 16.0x = $108.89.
  - Base EPS × data-center-peer median = $123.13.
  - Consensus EPS × own-history median = $88.81.
- **Worst case** (anxiety control): downside EPS × 8.6x, the lowest realized forward P/E 2019–25 (excl. 2023–24), = **$44.98**. The red team's harsher variant, which also cuts Maverick, gives EPS of about $4.1–4.7 and a value of $35–48 (01_data/red_team_output.md, not our calc).
- **Review thresholds set now:**
  - Price ≥ $123.13 (base EPS at the data-center-peer multiple: the market paying for re-acceleration before evidence → re-test for a negative call).
  - Price ≤ $86.06 (base EPS at the own-history median → re-test for a positive call).

## Decomposition of base-case return (calc/waterfall.json)
| Time passage | Forecast difference | Valuation difference | Total |
|---|---|---|---|
| $0.00 (no FY2028 roll-forward) | −$3.21 | $0.00 | −$3.21 (−3.1%) |
The whole difference comes from the forecast, and it is well below materiality, so there is no call.

## E — Evaluate: triggers that would change the value
- **New forecast:** Q4 2026 orders, legacy backlog and the first 2027 guide (est. 2027-02-05).
  - Q4 organic orders ≥ +20% or a 2027 organic guide ≥ 18% → upside driver set.
  - Orders ≤ 0% or a guide ≤ 10% → downside driver set.
- **Roll-forward:** once FY2028 consensus is available, apply the multiple to NTM. This adds a time-passage effect.
- **Multiple change:** only on an inflection.
  - NVT's order growth rejoining peers → toward the data-center-peer 18x.
  - Evidence that data-center capex has peaked → toward the industrial-era 12–13x expected basis.

## Integrity checks
- Inputs (14.75x held flat, 12.31x, 18.07x, 25/50/25) are coded in calc/valuation_inputs.py.
  - They were changed once after the red team, for documented evidence reasons (expected vs realized basis; peer economics), not to reach a target.
  - The resulting move from a negative to a symmetric skew is disclosed in 09_red_team.md.
- No double counting: the upside raises EPS (orders) and uses the data-center-peer multiple (+22.5% vs current; calc/valuation_inputs.json). These are scenario inputs, not a base-case re-rating.
- Both scenario multiples (12.31x, 18.07x) lie inside the historical realized-forward range of 8.6–21.3x.
- Every number in this file is copied from calc/*.json.
- DCF: reverse DCF only. A forward DCF target is not built because 2027–28 capex and order conversion are not forecastable with confidence (flowchart Q9).
