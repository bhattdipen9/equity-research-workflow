# Critical factors — NVT

## 1. Magic Number (materiality) — `er_calc.py materiality` (calc/materiality.json)
| Base EPS (basis & period) | Threshold | ΔNI | Magic Number (pre-tax) | Volume test (rev $, margin used) | Price test (% rev) | Expense test |
|---|---|---|---|---|---|---|
| $7.03 FY2027 consensus adjusted EPS (Yahoo, 2026-11-26; FY2027 ≈ NTM); 164.0m diluted shares; tax 22% (company guide; no NCI) | 10% | $115.3m | **$147.8m** | $591m of revenue at a 25% incremental margin (management: "core incrementals mid-20s") = 7.8% of FY2027 consensus revenue ≈ 10.6 pts of legacy growth | 1.9% of revenue | $147.8m |

Item classification (calc/materiality_items.json; inputs computed in calc/expectations_inputs.py):
| Item | Pre-tax $m | Verdict |
|---|---|---|
| F1 legacy organic growth −5 pts (25% incremental) | −69.9 | not material alone |
| F1 legacy organic growth −10 pts (25% incremental) | −139.7 | just below |
| F1 legacy organic growth −10 pts at 35% decremental (new capacity under-absorbed) | −195.6 | **material** |
| F3 adjusted operating margin −1 pt on FY2027 revenue | −76.2 | not material alone |
| F3 adjusted operating margin −2 pts | −152.4 | **material** |
| F1 + F3 combined: −8 pts growth and −1 pt margin | −188.0 | **material** |
| F2 Maverick revenue −$150m at 15% | −22.5 | not material |
| F2 Maverick margin −3 pts on $875m | −26.2 | not material |
| Net interest +$20m | −20.0 | not material |
| Tax +1 pt | −14.8 | not material |
| Largest customer (11% of 2025 sales) volume −50% at 30% decremental | −64.2 | not material alone |
| Largest customer at 11% of FY2027 consensus revenue, −50% at 30% decremental (red-team correction) | −125.7 | not material alone (0.85x) |
| Unrecovered tariffs +$50m | −50.0 | not material |

Read: no single small driver moves EPS by 10%. Only a large shift in **order conversion (volume)**, alone or together with **margin**, does. That is where research effort goes.

## 2. HELP discovery
### H — Historical episodes (`market_data.py relperf --years 8`, 01_data/relperf_NVT.json) [E27]
| Window | Rel. return vs SPY | Stock-specific or sector-wide? | Consensus / EPS moved? | Cause (doc) | Can it recur in horizon? |
|---|---|---|---|---|---|
| 2025-04 → 2025-10 | +69% | Stock/theme (XLI was flat-to-down vs SPY) | Yes: FY2025 adjusted EPS ended +35%, 11% above the initial guide [E24] | Data-center orders +20–65% y/y [E41]; Thermal divestiture closed; EPG acquisition; beats | Only if orders re-accelerate (F1) |
| 2025-12 → 2026-06 | +52% | Stock/theme | Yes: FY2026 guide raised from $4.00–4.15 to $5.36–5.39 through the year [E24][E13] | Q1'26 orders +40%; sales +34–47%; beats of 16% and 25% vs consensus (snapshot earnings_history) [E42] | This is the base the stock is now de-rating from |
| 2022-08 → 2023-02 | +39% | Mixed (XLI +11% vs SPY Jun–Dec 2022) | FY2023 adjusted EPS +28% | Price realisation, infrastructure growth (FY release) | Background only |
| 2026-05 → 2026-11 (current) | **−34%** | Stock/theme. XLI −12% vs SPY Mar–Sep 2026; peers fell on the same days [E28] | **No**: FY2027 consensus rose 8.8% over 90 days [E3] | Orders slowed to low double digits in Q2 and Q3 2026 [E43][E44]; AI-capex de-risking across the power/electrical complex [E28] | Yes. **It is the question** |
| 2020-02 → 2020-08 | −32% | Market-wide (COVID) | FY2020 adjusted EPS −16% [E24] | Macro | Macro (not forecastable) |
| 2019-02 → 2019-08 | −30% | Stock + industrial slowdown | FY2019 adjusted EPS +2% | Industrial demand slowdown | Industrial/commercial verticals are 42% of sales; watch |
| 2024-10 → 2025-04 | −24% | Theme (data-center scare, tariffs) | No: FY2025 adjusted EPS then beat the initial guide by 11% [E24] | Sentiment de-rating that reversed (snakebite lesson) | Yes. A precedent for the bull case |

Lesson: NVT's largest relative moves since 2024 came from data-center sentiment and **order momentum**, not from EPS misses. In the one comparable sell-off (2024-10 → 2025-04), EPS kept beating and the stock recovered. The difference now is that NVT's **own** order growth has slowed [E43][E44] while peers' accelerated [E62][E63][E65].

### E — Emerging
| Item | Source [E#] | Why it might matter |
|---|---|---|
| Organic orders +low double digits in Q2 and Q3 2026 vs sales +44–47%; RPO flat at $2.5–2.6bn since March | [E43][E44][E10] | 2027 sales follow orders. Implied quarterly book-to-bill fell from ~1.19 (Q1) to ~0.94 (Q2) and ~1.07 (Q3) (calc/data_foundation.json implied_quarterly_book_to_bill; Q2/Q3 RPO rounded) |
| Peers' data-center orders +100% (Vertiv, Eaton, Schneider, ABB) | [E62][E63][E64][E65] | Either nVent-specific share or mix loss, or lumpiness. Consensus cannot be right on both |
| New risk factor: largest customer 11% of 2025 sales (also 11% of receivables) | [E18][E50] | Concentration rose with data centers; delay or cancellation risk |
| Maverick ($1.75bn + up to $550m earnout) at a mid-teens margin; financing raises Q4 interest to ~$39m | [E14][E15][E16] | Dilutes margin mix; EPS accretion only a few cents in Q4 |
| Gross margin −1.6 pts; Electrical Connections margin −1.8 pts; copper +45% y/y (Sep), steel HRC ~+55% | [E20][E21][E84][E86] | Price-cost in 2027 (F3) |
| UBS question: can 30–40% sales growth persist with low-double-digit orders? Not answered directly | [E30][E45] | Sell side is aware, but consensus revenue still implies ~21% legacy growth |
| FY2027 EPS spread 18% of mean (n=18) | calc/consensus_FY27_eps.json | Debated year |
| Investor Day (2026-03-18) 3-year targets: organic CAGR 10–13%, adjusted margin ~22%, EPS CAGR 17–20% | [E51] | Management's own medium-term framework sits well below the 2027 consensus growth rate |

### L — Live (for the user; see 05_insight_plan.md)
The I and C scores for F1 depend partly on live validation: data-center electrical contractors and former peer product managers on 2027 order timing and nVent's share in liquid cooling and enclosures.

## 3. "List Everything" table (forward-restated; 1–5, 5 = strongly agree)
| # | Factor (future event) | E | Zone | Pre-tax impact vs Magic # | P | K/U-R/U-I | Source to forecast it | I | C | T |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 2027 legacy organic growth departs from the ~21% consensus implies, as orders (+LDD) lag sales | 4 | V | ±8–15 pts of growth = $110–200m (0.75–1.3x) incl. drop-through | 4 | U-R | Quarterly orders/RPO, peers' orders, Census DC construction, hyperscaler capex calls, live contractor checks | 4 | 4 | 16 |
| F3 | 2027 legacy margin moves ≥1 pt on price-cost, liquid-cooling pricing and new-capacity absorption | 3 | P/OC | 1 pt = $76m (0.5x); 2 pts = 1.03x | 3 | U-R | PPI, copper/steel, peer price-cost, segment margins | 3 | 3 | 12 |
| F2 | Maverick 2027 revenue/margin differ from plan | 2 | V | ±$150m revenue or ±3 pts margin = $22–26m (0.15–0.18x) | 4 | U-R | 10-K PPA, earnout fair value, Q1'27 acquired sales | 3 | 3 | 12 |
| F4 | Aggregate hyperscaler capex 2027 | 5 | V | Large | 3 | U-I (macro) | Hyperscaler guides (Feb 2027) | 2 | 2 | 12 |
| F5 | Largest customer cancels or delays | 4 | V | −50% = $126m on FY2027 revenue (0.85x) | 2 | U-I (identity unknown) | — | 2 | 3 | 11 |
| F6 | Leverage, earnout, further M&A | 2 | O | Interest ±$20m (0.14x) | 3 | K | Filings | 3 | 2 | 10 |
| F7 | Tax rate / Pillar II | 1 | O | 1 pt = $15m (0.1x) | 2 | K | Filings | 3 | 2 | 8 |
| F8 | Tariff regime (IEEPA refunds excluded from adjusted EPS; Section 232/301) | 2 | OC | ±$50m (0.34x) | 3 | U-I (policy) | Federal Register | 2 | 2 | 9 |
| F9 | Industrial and commercial/residential verticals (42% of sales) | 2 | V | ±5 pts on ~$2.4bn at 25% = $30m (0.2x) | 3 | U-R | Distributor data | 3 | 2 | 10 |

Score justifications:
- **F1.** E=4: a plausible 8–15 pt gap is 0.75–1.3x the magic number (not 5, because base-case gaps are smaller). P=4: 2027 growth will certainly decelerate from +38–39%; the question is how far. I=4: orders and RPO are disclosed quarterly and peer and government data are granular. C=4: consensus revenue implies orders re-accelerating to +14–17% (calc/model.json order_bridge) after two quarters at low double digits, with no sell-side note found that reconciles the two.
- **F3.** Each score is 3. The evidence is genuinely mixed (PPI +13.5% vs metals) [E87][E84][E86]. Consensus margin assumptions are not observable (our inference: flat).
- **F2.** E=2: even wide Maverick outcomes move EPS by under 2% (calc/materiality_items.json).

## 4. EPIC gate (`er_calc.py epic --gate-min 3`, calc/epic.json)
| Rank | Factor | E | P | I | C | T | Status |
|---|---|---|---|---|---|---|---|
| 1 | F1 2027 legacy organic revenue (order intake vs sales) | 4 | 4 | 4 | 4 | 16 | **CRITICAL** |
| 2 | F3 2027 legacy margin (price-cost, LC pricing, capacity absorption) | 3 | 3 | 3 | 3 | 12 | **CRITICAL** (secondary; just at the gate) |
| 3 | F4 Hyperscaler capex 2027 (macro) | 5 | 3 | 2 | 2 | 12 | Deprioritise (fails I, C) → scenario input |
| 4 | F2 Maverick 2027 | 2 | 4 | 3 | 3 | 12 | Deprioritise (fails E) |
| 5 | F5 Largest customer | 4 | 2 | 2 | 3 | 11 | Watch list (fails P, I) |
| 6 | F6 Leverage / M&A | 2 | 3 | 3 | 2 | 10 | Deprioritise (fails E, C) |
| 7 | F9 Industrial and commercial/residential | 2 | 3 | 3 | 2 | 10 | Deprioritise (fails E, C) |
| 8 | F8 Tariffs | 2 | 3 | 2 | 2 | 9 | Deprioritise (fails E, I, C) |
| 9 | F7 Tax | 1 | 2 | 3 | 2 | 8 | Deprioritise |

## 5. Critical factors → assumptions (neutral wording; each answerable by a source)
| Critical factor | Mechanism → P&L line | Assumption #1 | Assumption #2 | Consensus assumption (source/date) | Falsifier |
|---|---|---|---|---|---|
| **F1** | Orders → backlog → legacy sales; each 1 pt of legacy growth ≈ $0.066 of EPS at a 25% incremental margin (calc/model.json, unrounded) | A1.1 Assess nVent's organic order growth and book-to-bill through 2025–26 relative to organic sales growth, as an indicator of 2027 sales | A1.2 Assess the direction and size of change in 2027 data-center electrical and thermal spending by nVent's customers, and what peer order books imply | Unknown directly. **Proxy:** FY2027 consensus revenue $7,620m less $800–950m of Maverick → legacy +19–22% (Yahoo 2026-11-26; calc/expectations_inputs.json) | Q4'26 organic orders ≥ +20% y/y, a Q4 legacy book-to-bill ≥1.15, or 2027 organic sales guidance ≥ +18% (Feb 2027) |
| **F3** | Price vs material, labour and tariff cost, plus mix and new-plant start-up → adjusted operating margin; 1 pt ≈ $0.31 of EPS | A3.1 Assess the 2027 change in nVent's price-cost balance and data-center product pricing (copper, steel, tariffs, liquid-cooling competition) | A3.2 Assess the absorption cost of new capacity (Blaine 2, Arizona, Maverick fit-out) during 2027 | Unknown. **Proxy:** consensus EPS reproduces at a flat legacy margin with a 25% incremental (calc/model.json consensus_replication) | Electrical Connections margin back above 29%, and gross margin stable y/y in Q4'26–Q1'27 with an explicit positive price-cost statement |

Catalyst candidates: Q4 2026 results and the first 2027 guidance (estimated 2027-02-05, provider calendar), Q1 2027 results (~early May 2027), and monthly Census construction data.

## 6. Explicitly ignored (non-factors) and why
| Item | Fails which EPIC test | Quantified reason |
|---|---|---|
| Maverick earnout accounting | E | Earnout fair-value changes are GAAP-only; adjusted EPS excludes acquisition-related items [E36] |
| Tax rate | E | 1 pt = $15m = 0.1x the magic number |
| Net interest / refinancing | E | ±$20m = 0.14x; 96% fixed-rate before Maverick (deck slide 7) |
| IEEPA tariff refunds | E | Excluded from adjusted EPS (Q2 −$25.8m adjustment) [E36] |
| Hyperscaler aggregate capex | I, C | Macro, U-I; used as a scenario input (Downside/Upside) |
| Industrial / commercial verticals | E, C | High-single-digit growth; a ±5 pt swing on ~$2.4bn = 0.2x |

## 7. Watch list (low P / high E — re-score after each earnings release)
- Largest-customer disclosure in the FY2026 10-K (expected ~Feb 2027): any rise above 11%, or a second >10% customer.
- Maverick purchase-price allocation and earnout fair value (FY2026 10-K).
- Copper tariff decision (Section 232 refined-copper phase-in).
- Liquid-cooling price per kW disclosures by any hyperscaler or OEM.
