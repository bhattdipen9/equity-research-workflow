# Market expectations — NVT
Provider / retrieval time (UTC): Yahoo Finance via yfinance (unofficial), retrieved 2026-11-26 20:13 UTC (01_data/snapshot_NVT.json). Price USD 103.71 = close 2026-11-25.

## Consensus quality (TIER 3.9) — `er_calc.py consensus` (calc/consensus_*.json)
| Period | Metric & definition | Mean | Low | High | n | Spread % of mean | 90-day revision | Flags |
|---|---|---|---|---|---|---|---|---|
| Q4 2026 (0q) | Adjusted EPS | $1.34 | $1.32 | $1.39 | 17 | 4.9% | +9.9% | none; mean sits above the company guide ($1.30–1.33) |
| Q1 2027 (+1q) | Adjusted EPS | $1.47 | $1.36 | $1.59 | 12 | 15.7% | +5.4% | thinner coverage (n=12) |
| FY2026 (0y) | Adjusted EPS | $5.38 | $5.18 | $5.44 | 19 | 4.9% | +4.9% | equals guide midpoint ($5.375) — consensus = guidance this late in the year |
| FY2027 (+1y) ≈ NTM | Adjusted EPS | $7.03 | $6.44 | $7.71 | 18 | 18.1% | +8.8% | wide spread: the year is debated |
| FY2026 | Revenue | $5,805m | $5,742m | $5,894m | 19 | 2.6% | n/a | — |
| FY2027 | Revenue | $7,620m | $7,306m | $7,905m | 19 | 7.9% | n/a | — |
- **Definition.** Provider consensus is company-defined adjusted EPS from continuing operations. nVent excludes intangible amortisation (~$41m a quarter before Maverick), restructuring, acquisition and integration costs, IEEPA tariff reimbursements, pension mark-to-market and bridge-fee amortisation (deck slides 15–16, [E36]). FY2026 bridge: GAAP $4.54–4.57 → adjusted $5.36–5.39 (+$0.82).
- **Revision trend.** FY2027 +8.8% over 90 days, with 8 up / 2 down revisions in 30 days. The FY2027 estimate was flat 60 days ago ($6.45) and rose after the Q3 beat (2026-10-30). The 90-day window starts ~2026-08-28, after the Maverick announcement (2026-08-24), so Maverick may already have been in the starting figure for some analysts. Unknown per analyst [E3][E4].
- **Staleness.** Nothing stale by date. The price-target data are stale in substance: mean $193 (range $125–233) is 86% above the price. Recent changes (JPM $167→$155 on 2026-11-11; Citi $228→$200 on 2026-11-02) are cuts that remain far above the price [E5].
- **Whisper proxy (public).** On results day (2026-10-30) the stock fell ~9% despite a beat and raise [E28]. That is a "beat-and-fall" reaction: investors' bar sat above the published numbers on the variable they watch (orders), not on EPS.
- **High vs low FY2027 EPS ($7.71 vs $6.44, 18% spread).** We cannot see individual models. The likely difference is how much Maverick (~$0.2–0.5 of EPS on the evidence agent's grid, 01_data/evidence_A2_1_calcs.json; [E72]) and 2027 legacy organic growth each analyst includes. This is our inference, not a reported fact.

## Guidance ≠ consensus ≠ investor expectation (kept separate)
| Layer | FY2026 | FY2027 |
|---|---|---|
| Management guidance (2026-10-30) | Adjusted EPS $5.36–5.39; sales +48–49% (organic +38–39%) [E13] | None given. "Another record year" expected (CEO, Q3 call) [E30] |
| Published consensus (Yahoo, 2026-11-26) | $5.38 | $7.03 adjusted EPS (+31%); revenue $7,620m (+32% vs the $5,791m guide midpoint) |
| Investor expectations (inferred from price) | — | Price $103.71 = 14.75x FY2027 consensus, the 72nd percentile of NVT's realized forward P/E history (07_valuation.md). The reverse DCF prices ~10% FCFF growth for a decade (below). Investors pay a pre-data-center-era multiple, i.e. they doubt that the 2026 growth persists (inference) |

## What is priced in
- **Reverse DCF** (calc/reverse_dcf_w107.json, _w90, _w110). Caveat (red team): FCFF0 includes only one quarter of Maverick while net debt includes its full price, which biases implied growth upward. FCFF0 $884.5m (FY2026E FCF at 92.5% of $882m adjusted net income, guide 90–95%, plus after-tax adjusted interest). Net debt $3,123m pro forma for Maverick incl. leases and pension (calc/data_foundation.json). g 3%.
  - Implied 10-year FCFF CAGR: **9.6% at a 10.7% WACC** (our WACC: rf 4.85% 10-year UST on 2026-11-25, provider beta 1.38, ERP 5.0% assumption, kd 6.15%). 6.1% at 9%; 10.2% at 11%.
  - Comparison:
    - Consensus FY2027 EPS growth is +31%.
    - Adjusted EPS CAGR was 12% in 2018–23 (same basis, incl. Thermal) and 47% in 2024–26E (continuing ops) (calc/data_foundation.json) [E24].
    - The price discounts growth below the company's pre-data-center rate, right after a year of +60%.
- **Relative multiple** (calc/data_foundation.json: adj_pe_history; calc/valuation_inputs.json).
  - **Like-for-like (forward) basis** (07_valuation.md): realized forward P/E 2019–2025 excl. 2023–24 has a median of 12.6x and a range of 8.6–21.3x. **14.75x FY2027 consensus is at the 72nd percentile.**
  - Expected-basis forward P/E (price ÷ initial guidance) was 12.3–14.6x in 2018–2022 and 19.7x in 2025.
  - Current-year basis (not comparable with forward multiples): 2019–23 annual means 13.4–16.1x, 2024–25 24–29x; today 19.3x the FY2026 guide (73rd percentile).
  - Peers-only median provider forward P/E is **16.0x** (ETN 19.3, HUBB 18.6, VRT 17.6, POWL 16.0, ATKR 14.9, AYI 13.6, MOD 13.2; FY-based; 01_data/comps.json). NVT is at 14.7x, a 7.7% discount to the median (calc/valuation_inputs.json).
  - Provider forward multiples are FY-based. With five weeks of FY2026 left, FY2027 ≈ NTM.
- **Expectations translated into the critical factors** (calc/expectations_inputs.json).
  - Consensus FY2027 revenue of $7,620m, less a Maverick contribution of $800–950m, implies **legacy organic growth of 19.4–22.0%** (20.7% at our $875m Maverick base) on a $5,588m legacy FY2026 base.
  - At management's "mid-20s" core incremental margin, that reproduces consensus EPS almost exactly (calc/model.json: consensus_replication).
  - So consensus is internally coherent. Its implicit assumption is ~21% legacy growth with flat-to-slightly-better margins.

## Sentiment & positioning (FaVeS "S")
| Signal | Value (source/date) | Read |
|---|---|---|
| Rating distribution / target dispersion | 3 Strong Buy, 16 Buy, 1 Hold, 0 Sell (2026-11); mean PT $193, low $125 [E5] | Herd-bullish sell side; targets not reset to the price. Nobody publicly on the other side → investors, not analysts, are the sellers |
| Short interest | 6.60m shares = 4.65% of float, 1.96 days to cover (2026-11-13); prior month 4.90m (+35%) [E6] | Rising but modest; not a crowded short |
| Insider activity (12m) | CEO sold 46,261 shares at ~$163–165 (2026-08-05); CTO and two officers sold in May–Aug 2026 at $164–174; director bought 3,000 at $113.14 (2026-11-09) [E7] | Selling near the highs (option-related, routine pattern); one small open-market buy after the fall |
| Holder base | 98% institutional, 0.8% insiders (provider) | Momentum/AI-theme holders likely dominant (inference; 13F turnover not analysed — gap) |
| Price reaction | −9% on a beat and raise (2026-10-30); −11.9% on 2026-11-04 and −8.4% on 2026-11-24 with peers, no company news [E28] | Good news ignored, sector news punished → the stock trades as an AI-capex proxy |
| Relative performance | −34% vs SPY over May→Nov 2026; XLI −12% vs SPY over Mar→Sep 2026 [E27] | Mostly stock/theme-specific, not industrials-wide |
| Market risk appetite | AI-chip-led selloff in November 2026 dragged the power/electrical complex (MEDIA reports, [E28]) | Theme-level de-risking. VIX and credit spreads were not pulled (gap; not decisive for a 12-month view) |

## Market's narrative
| Camp | Strongest argument | Evidence |
|---|---|---|
| **Bull** (sell side; 19 of 20 Buy) | Record sales and orders; backlog $2.6bn; capacity (Blaine 2, Arizona) online mid-2027; Maverick adds power distribution (~$2m/MW opportunity) and 800 VDC; management beat initial annual guidance by 11–20% in 2021–23 and 2025 and is on track for +32% in 2026E (but missed in 2019 and 2020) [E95]; hyperscalers guide 2027 capex up. On 14.75x FY2027 the stock trades near its 2025 realized forward multiple (14.9x), the year before EPS rose 60% | [E9] [E13] [E15] [E23] [E24] [E56] [E57] [E62] |
| **Bear** (implied by price; trade press) | Orders grew only low double digits for two quarters against +44% sales, so the backlog has stopped growing (+$0.1bn in Q3) while peers' data-center orders doubled. That points to nVent-specific share or mix issues, and a 2027 organic slowdown after a +38–39% year. Liquid cooling is crowding (~40 CDU vendors). Copper and steel inflation. Leverage up for a $1.75bn deal (+$550m earnout) bought near the cycle peak. 2027 hyperscaler capex may be a "peak year" | [E9] [E10] [E12] [E43] [E44] [E68] [E62] [E63] [E65] [E92] [E84] [E86] [E14] [E17] [E61] |
