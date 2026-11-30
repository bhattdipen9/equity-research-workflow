# Valuation — STRL (SHARE)
All figures from calc/*.json: valuation_inputs.json, advice_target.json, advice_target_invariance.json, waterfall.json, scenarios.json, model_export.json (model FCFE DCF), reverse_dcf.json, peer_multiples.json, pe_history_stats.json. Price $272.25 (close 2026-11-27).

## S — Method (valuation flowchart)
1. Relative or absolute mandate? **Relative** (brief) → multiples.
2. Peers with similar growth, beta and capital structure? Partly: the peer set (EME, FIX, IESC, MYRG, PRIM, DY, PWR, GVA, ROAD; 01_industry.md) shares contracting economics and a ~1.4 beta (peer median 1.43 vs STRL model beta 1.425), but STRL's growth is higher and it carries more Texas policy risk. Multiples are used with history as a cross-check.
3. Marked-to-market balance sheet? No.
4. EBITDA positive? Yes → EV/EBITDA usable; net cash makes EV ≈ market cap, so P/E and EV/EBITDA tell the same story.
5. Consistent dividend? No dividend.
6. After-tax earnings → **P/E on FY2027 adjusted EPS (primary)** — the sector convention for contractors; justified, because earnings, not assets, drive value, and consensus is quoted on adjusted EPS.
7–9. PEG / P/FCF / DCF: cash conversion is volatile (receivables build), so the model's FCFE DCF is a **cross-check**, not the primary method.
Denominator convention: FY2027 adjusted EPS (≈ NTM from 2026-11-27; one month of FY2026 remains). Provider "forward P/E" is on the next fiscal year (FY2027 for December filers).
**SOTP:** not run. Segment test fails: Building is 3.1% and Transportation 11.0% of consolidated operating income (9M-26, calc/mix_check.json), below the ~15% rule of thumb, and there is no catalyst (spin-off, sale) to release segment value. One group multiple is used.

## H — Historical and current context
- Today: 9.76x FY2027 consensus EPS; 15.3x trailing (provider); EV/EBITDA 9.2x (provider) (calc/valuation_inputs.json, calc/peer_multiples.json).
- Own history (trailing GAAP P/E proxy, 01_data/pe_history.csv): 2019–23 mean 12.9x, i.e. **6.41x** on a forward-adjusted basis using the consensus-to-trailing ratio of 2.01 on the same lagged EPS basis as the P/E series ($13.88; independent of our forecast); with the provider's TTM EPS ($17.83) the ratio is 1.565 and the mean converts to 8.24x — a sensitivity (red team #3); 2024–26 mean 33.4x. Latest 19.6x trailing is the 97th percentile of 2019–23 but the 9th of 2024–26 (calc/pe_history_stats.json).
- Peers (peers only, STRL excluded; provider, 2026-11-28): forward P/E median 16.1x, lower quartile 11.9x, upper quartile 19.3x (n=8); EV/EBITDA median 12.7x (n=9).
- Why the market prices STRL here: a de-rating of the whole data-center builder group (peers −44% to −71% from highs) plus stock-specific doubts (signed backlog dip, CEC margin mix, Texas policy, cash conversion, CEO selling) [E32][E313][E54][E13][E181]. The reverse DCF says the price discounts 6.4% a year FCFF growth for ten years at a 10.8% WACC (calc/reverse_dcf.json; 10.3% at the provider beta, calc/reverse_dcf_beta_provider.json) — far below consensus.

## A — Adjust for the future
- Premium or discount to peers (01_industry.md): ROIC − WACC is wide (STRL 41.4% vs the industry's 8.69% WACC, 2025) but driven by small invested capital, and no durable moat is documented; Texas/Georgia policy exposure is above peers'. **A discount to the peer median is justified; a premium is not.** The upside case therefore uses the peers' lower quartile (11.9x), not the median.
- Market multiple held flat; no re-rating in the base case (no inflection is evidenced yet — the policy-scope and FY2027-guide catalysts are January–February 2027).

## R — Range of targets
### 1. FaVeS / ADViCE table (calc/advice_target.json)
| Row | Value |
|---|---|
| A Price | $272.25 |
| B Consensus FY2027 adj EPS (NTM proxy) | $27.90 |
| C Current multiple | 9.76x |
| F Consensus EPS one year out | $27.90 (no FY2028 consensus in our data; time passage set to zero) |
| H Our FY2027 adj EPS | $26.38 |
| J Ours vs consensus | −5.4% |
| M Target multiple (held flat) | 9.76x |
| N Target vs current multiple | 0.0% |
| O Base value | **$257.41** |
| P Return | **−5.4%** |
| Verdict (tool) | **NOT DIFFERENTIATED: J and N below threshold — no stock call** |

### 2. Waterfall (calc/waterfall.json)
Time passage $0.00 · forecast effect −$14.84 · valuation effect $0.00 → $257.41 (−5.4%). All of the (small) gap is forecast; none is valuation. Time-passage sensitivity (no FY2028 consensus exists): our FY2028 EPS of $29.70 at the held multiple gives $289.77 (calc/valuation_inputs.json).

### 3. Scenarios (calc/scenarios.json; EPS from the model of record's cases, G8 PASS)
| Scenario | Critical-factor drivers (FY2027) | Adj EPS | Multiple (source) | Value | vs price |
|---|---|---|---|---|---|
| Downside | E-Infra growth 2.6%, margin 18.35% (Texas pause re-imposed + Georgia delays >2 quarters; CEC 42% of segment; site −2.5 pt) | $19.83 | 6.41x (2019–23 own mean, lag-consistent conversion) | **$127.22** | −53.3% |
| Base | Growth 26.3%, margin 21.25% | $26.38 | 9.76x (today, held flat) | **$257.41** | −5.4% |
| Upside | Growth 33.7%, margin 23.2% | $29.81 | 11.88x (peers' lower quartile) | **$354.18** | +30.1% |
Upside/downside ratio 0.56 (calc/scenarios.json). No probabilities assigned. Downside multiple sensitivity (calc/valuation_inputs.json): $163.43 at 8.24x (provider-TTM conversion), $173.15 at the peer minimum (8.73x), $193.53 at today's 9.76x. Upside at the peer median (16.1x): $480.41. The red team notes that holding the post-election multiple while also cutting EPS for Texas risk may double count; the base holds the multiple by rule and the risk is disclosed. Worst case beyond the downside: an FY2027 revenue decline with E-Infrastructure margin at FY2023's 15.0% — not modelled; it would need a hyperscaler capex cut (a macro, U-I input).
**Exit / review thresholds (set now):** review the view at ≤ $200 or ≥ $340; FY2027 guide (Feb-2027) implying E-Infrastructure margin ≥ 22% (falsifies F1) or ≤ 20%; Q4-26 signed backlog < $4.0bn or > $4.6bn; Texas executive order reaching stormwater/permits for projects in progress.

### 4. EV bridge
Not needed: net debt incl. leases is −$51.1m and NCI $47.0m (calc/key_data.json); EV $8,454.9m ≈ market cap $8,459.1m.

### 5. DCF cross-check (model of record FCFE DCF, calc/model_export.json)
| Case | DCF value / share | vs price |
|---|---|---|
| Base | $391.23 | +43.7% |
| Best | $487.89 | — |
| Worst | $230.09 | — |
Cost of equity 10.92% (rf 4.94% + 1.425 × 4.20%; at the provider beta of 1.975 the cost of equity would be materially higher — calc/wacc_beta_provider.json), terminal growth 3.0%, terminal value 76.7% of equity value; Re/g sensitivity on the model's Valuation sheet. Why the DCF is far above the multiple-based value: it credits FY2028–30 growth (12%, 8%, 5% E-Infrastructure) and collects the receivables build as cash (FY2026 CFO $717.0m), while the market prices a plateau (6.4% implied FCFF growth). The gap is a statement about the durability of the data-center cycle and cash conversion, not a forecast difference for FY2027. The two are not averaged.

## E — Evaluate as circumstances change
Triggers to change the value: (1) the FY2027 guide and Q4-26 results (late Feb-2027) — a new forecast; (2) Texas and Georgia executive-order texts (Jan-2027) — may move F2 driver paths; (3) a justified multiple change only with evidence of an inflection (policy scope confirmed narrow and signed backlog re-accelerating), which would move the base multiple toward the peers' lower quartile.

## Integrity checks
- Inputs (multiples, WACC, g) were fixed in calc/valuation_inputs.py and the model config before the targets were computed; no reverse-engineering.
- No double counting: the base case changes the forecast only (N = 0); the upside's higher multiple is a scenario, not the base.
- Invariance check (calc/advice_target_invariance.json): with our EPS set to consensus and the multiple held flat, the value equals today's price ($272.25), and the base value moves with the forecast — PASS.
- Like-for-like: the history band was converted to forward-adjusted with the consensus-to-trailing ratio on the series' own lagged EPS (2.01), not with our forecast; the provider-TTM ratio (1.565) is a sensitivity.
- Peer statistics exclude STRL.
- Values outside the historical range: the upside multiple (11.9x) is above the converted 2019–23 mean (6.4x) and below the 2024–26 range — inside the stock's own range; the downside multiple (6.4x) is below every current peer (minimum 8.7x), disclosed with sensitivities.
- All numbers above are copied from calc/*.json.
