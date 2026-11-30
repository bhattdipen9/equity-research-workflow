# Model — NVT
- **Basis:** company-defined adjusted EPS, continuing operations; FY2027 ≈ NTM. Units: $m; per-share $.
- **Files:** calc/model_build.py → calc/model.json; scenario inputs calc/model_scenarios_input.json (revised after the red team; see 09_red_team.md). All figures below are copied from model.json.
- **Anchor test (mandatory): PASSED.**
  - The model rebuilds FY2026 from 9M actuals plus the Q4 guide.
  - It gives **adjusted EPS $5.37** (guide $5.36–5.39) and **adjusted net income $881.3m** (company forecast $882m; deck slide 15).
  - Implied Q4 adjusted ROS is 20.3%, consistent with the CFO's "+~60 bps y/y" [E13].
  - No NCI.

## Outside view (reference class)
- **Classification: cyclical grower.**
  - Adjusted EPS: 2020 −16%; 2021–23 and 2025 +22% to +35%; 2026E +60% [E24].
  - Management missed initial guidance in 2019 and 2020 and beat it in 2021–23, 2025 and 2026E [E24][E95].
  - Management's 3-year framework (2026-03-18): organic sales CAGR 10–13%, EPS CAGR 17–20% [E51].
- **Base rate.**
  - calc/base_rate.json: our FY2027 EPS growth **+26.8%** is at the **50th percentile** of 2019–2025 growth (ex the 2024 basis break).
  - calc/base_rate_consensus.json: consensus **+30.8%** is at the **83rd percentile**.
  - Caveat: six annual observations, one of them COVID-hit 2020. The sample is too small to be decisive.
- **Fade.** 2026 organic growth of 38–39% is not a run-rate; the Q4 guide already steps down to 26–29% [E13].

## Drivers (critical factors are explicit rows)
| Line | FY2024 | FY2025 | FY2026E (anchor) | FY2027E Base | Driver basis [E#] | Critical factor? |
|---|---|---|---|---|---|---|
| Net sales (reported) | 3,006.1 | 3,893.1 | 5,790.9 | 7,444.6 | XBRL facts; guide midpoint (+46.5% in Q4) [E8][E13] | — |
| of which legacy (ex-Maverick) | — | — | 5,588.2 | 6,569.6 | FY2026 less Q4 Maverick ($202.7m ≈ 19 pts of Q4) | — |
| **2026E legacy orders** (9M implied $4,478m + Q4 at the 9M book-to-bill 1.06) | — | — | 5,918.5 | — | calc/model.json order_bridge [E12] | **F1** |
| **2027 legacy order growth** | — | — | — | **+11%** | Last two quarters "low double digits" [E43][E44]. Hard-comp floor: the CFO agreed with an analyst that trailing-12-month growth is much higher [E43] | **F1** |
| **2027 legacy book-to-bill** | — | — | 1.06 | **1.00** | Legacy backlog "around the right level", being worked down for lead times [E94] | **F1** |
| → Legacy organic growth | — | — | (total organic +38–39%, guide) | **+17.6%** | Orders × (1 + g) ÷ book-to-bill | **F1** |
| Maverick revenue | — | — | 202.7 (Q4 only) | 875.0 | +25% on ~$700m 2026E; Q4 exit run-rate ~$811m [E15][E72] | F2 (non-factor) |
| Adjusted operating income | — | 785.8 | 1,223.8 | 1,578.8 | Deck slides 15–16 | — |
| Adjusted ROS | — | 20.2% | 21.1% | 21.2% | — | — |
| **Legacy incremental margin** | — | — | — | **25%** | "Core incrementals mid-20s" (CFO, Q3) [E74] | **F3** |
| **Legacy price-cost margin adjustment** | — | — | — | **0.0 pts** | PPI +13.5% vs copper/steel: inconclusive [E87][E84][E86] | **F3** |
| Maverick margin | — | — | 15% | 16% | Mid-teens in Q4; deal implied ~22% EBITDA [E70][E74] | F2 |
| Adjusted net interest | — | 75.0 | 88.9 | 141.0 | Q4 run-rate $39m × 4 less ~$15m from mid-2027 paydown (our estimate) [E16] | no |
| Other expense | — | — | 5.1 | 5.1 | Run-rate | no |
| Tax rate | — | — | 22% | 22% | Guide [E13] | no |
| Diluted shares (m) | — | 164.6 | 164.0 | 164.0 | Guide; buybacks offset dilution | no |
| **Adjusted EPS** | 2.49 | 3.35 | **5.37** | **6.81** | — | — |
| FCF | — | — | guide: 90–95% of $882m adj NI | 1,061.6 (95% of adj NI) | Guide 90–95%; Investor Day ~95% [E22][E51] | no |

Balance sheet / cash (directional check):
- FY2027 base FCF of $1,061.6m less dividends of $137.8m leaves $923.9m (calc/model.json cash_check_fy27_base). That supports the ~$600m mid-2027 paydown in the interest assumption.
- Interest cover: LTM adjusted EBITDA ex-Maverick ÷ FY2027E interest = 8.4x.
- Pro forma net debt ~$2,825m, 2.38x [E17].
- The earnout (≤$550m on 2027–28 metrics) is excluded: a disclosed gap.

## Ours vs consensus (FY2027)
| Line item | Consensus (Yahoo, 2026-11-26) | Ours (Base) | Diff | Explained by | Management guidance (after our view) |
|---|---|---|---|---|---|
| Revenue | $7,620m | $7,445m | −2.3% | F1: 2027 orders +11% vs the +14% consensus needs at book-to-bill 1.00 | None for 2027; "another record year", "strong growth" [E30] |
| Legacy organic growth | ~+20.7% (implied at $875m Maverick) | +17.6% | −3.1 pts (calc/model.json) | F1 | Investor Day 3-year organic CAGR 10–13% [E51] |
| Adjusted ROS | ~21.3% (implied) | 21.2% | ~0 | F3 neutral in base | ~22% 3-year target [E51] |
| **Adjusted EPS** | **$7.03** (n=18, $6.44–7.71) | **$6.81** | **−3.1%** (−$0.22; 0.31x the magic number) | F1 | — |
- The gap is below the 10% threshold.
- Its **sign** rests on inputs the red team showed are fragile:
  - A Q4'26 legacy book-to-bill of 1.15 (instead of 1.06) gives $6.98; 1.25 gives $7.16. A 2027 book-to-bill of 0.97 gives $7.06 (calc/model.json eps_grid_q4_btb_x_btb27_at_base_orders). Modest changes take our EPS to or above consensus.
  - Q2/Q3 RPO is rounded to $0.1bn (±1.7% of 2026E orders).
- We therefore treat our EPS as **not different from consensus within the error of the method**.
- Consensus replication: legacy +20.7% at a 25% incremental gives $7.02 vs the $7.03 published. Consensus is internally coherent; its implicit assumption is 2027 legacy orders up ~14% (book-to-bill 1.00) to ~17% (1.03).

## Sensitivities (unrounded, calc/model.json)
- Each 1 pt of legacy organic growth ≈ **$0.066** of EPS (0.9% of consensus EPS). 10.6 pts are needed for a 10% EPS change.
- Each 1 pt of legacy margin ≈ **$0.31** (4.4%).
- Each +5 pts of incremental margin ≈ **$0.23**.
- Each $100m of Maverick revenue at 16% ≈ **$0.076**.

## Scenario driver sets (critical factors only; Maverick, interest, tax and shares held constant)
| Driver | Downside | Base | Upside | Basis [E#] |
|---|---|---|---|---|
| 2027 legacy order growth | −10% | +11% | +25% | Down: digestion against the +40% Q1'26 comparison, capacity-at-risk view, share loss, largest-customer pause [E67][E61][E18]. Base: recent rate [E43][E44]. Up: peers' DC orders +100%, hyperscaler capex up, "very strong" October [E62][E63][E56][E57][E30] |
| 2027 legacy book-to-bill | 0.97 | 1.00 | 1.00 | Backlog drawdown (down) vs "right level" [E94] |
| → legacy organic growth | −1.7% | +17.6% | +32.4% | Order bridge |
| Incremental / decremental margin | 35% (decremental) | 25% | 25% | Under-absorbed new capacity in the downside [E23] |
| Legacy margin adjustment (F3) | −1.0 pt | 0.0 | +0.5 pt | Metals and LC pricing [E84][E86][E92] vs PPI and price leadership [E87][E91] |
| Revenue | $6,366m | $7,445m | $8,273m | — |
| Adjusted ROS | 19.6% | 21.2% | 22.0% | — |
| **Adjusted EPS** | **$5.22** (−25.7%) | **$6.81** (−3.1%) | **$7.98** (+13.4%) | vs consensus $7.03 |
| EPS growth vs FY2026E | −2.8% | +26.8% | +48.4% | — |
