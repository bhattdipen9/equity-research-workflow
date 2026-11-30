# Critical factors — STRL (as of 2026-11-27)

## 1. Magic Number (calc/materiality.json)
| Base EPS (basis & period) | Threshold | ΔNI | Magic Number (pre-tax) | Volume test | Price/margin test | Expense test |
|---|---|---|---|---|---|---|
| $27.90 FY2027 consensus adjusted EPS (Yahoo Finance, n=10, retrieved 2026-11-28) | 10% | $86.4m | **$121.7m** | $610.2m of revenue at the model's 20.0% incremental E-Infrastructure margin | 2.1% of revenue ≈ 2.1 pts of group margin | $121.7m |
Basis: diluted shares 30.977m (model of record FY2027); equivalent tax-and-NCI rate 29.0% = 1 − NI/EBT in the model's FY2027 base (24.0% effective tax on pre-tax income incl. NCI + NCI at 5.0% of pre-tax income), the same basis as the model (calc/model_sizing.json). Adjusted-EPS add-backs (SBC, amortization, deal costs) are fixed dollar amounts, so a pre-tax change moves adjusted EPS by (1 − 29.0%) ÷ shares.

Model-of-record sensitivities (FY2027, Excel recalculation, calc/model_sizing.json): each 1 pt of E-Infrastructure operating margin = $46.8m pre-tax = $1.07 of adjusted EPS; each 10 pts of E-Infrastructure revenue growth = $370.5m of revenue = $73.9m pre-tax = $1.77 of adjusted EPS.

**What consensus implies (model of record, all other drivers at our base):** consensus FY2027 adjusted EPS $27.90 at consensus revenue $5,768.7m requires E-Infrastructure growth of 29.7% and an E-Infrastructure operating margin of **22.1%** — roughly flat on our FY2026 estimate (21.9%, calibrated to the guide) and below the 9M-2026 22.8% (calc/model_sizing.json "consensus_implied"). The group operating margin it implies is 19.1%. The group margin rises versus FY2026 mainly through mix (more E-Infrastructure), lower deal costs and a small Transportation/Building recovery — **not** through E-Infrastructure margin expansion. This corrects the 2026-11-23 run, which read consensus as embedding +1.2 pts of margin expansion.

## 2. HELP discovery
### H — Historical episodes (01_data/relperf_STRL.json; 6-month windows vs SPY, price-only)
| Window | Rel. return | Stock-specific or sector? | Consensus moved? | Cause (source) | Recur in horizon? |
|---|---|---|---|---|---|
| 2025-03 → 2025-09 | +152.0% | Mostly stock-specific within the data-center theme | Yes — FY2025/26 estimates raised repeatedly | E-Infrastructure data-center site work; CEC deal (Jun-2025) [E105][E106] | Needs new mega-awards |
| 2025-12 → 2026-06 | +150.3% | Theme-wide (data-center builders peaked May–Jun 2026) | Yes — Q1 beat and raise (+52% on 2026-05-05) | Q1-26 results, guide raised to $18.40–19.05 adj EPS [E31][E321] | — |
| 2026-05 → 2026-11 | −67.2% | Theme first (peers −44% to −71% from highs), stock-specific later | **No — FY2027 EPS consensus rose ~10% over 90 days** | Sector sell-off (Jun–Jul, no company news); margin mix and signed-backlog dip at Q2/Q3; Texas election 2026-11-04 [E318][E319][E313][E334][E32] | Yes — this is the live debate |
| 2014-08 → 2015-02 | −69.1% | Stock-specific | — | Low-bid highway losses before the strategy change | No (business mix changed) [E259] |
Valuation history (trailing GAAP P/E proxy, calc/pe_history_stats.json): 2019–2023 mean 12.9x (median 13.0x); 2024–2026 mean 33.4x; latest month 19.6x — the 97th percentile of 2019–23 but the 9th percentile of 2024–26.

### E — Emerging
| Item | Source | Why it might matter |
|---|---|---|
| E-Infrastructure margin 25.6% → 22.6% (Q3 y/y) while revenue tripled; site-development margin now "in line" with 1H-26 rather than expanding; CEO: 2027 blended margin "I cannot predict it"; CEC profit no longer disclosed | [E110][E140] | Mix dilution may continue as CEC grows faster than site work |
| Favourable estimate changes $245.1m in 9M-26 vs $124.3m (41% of FY2025 operating income) | [E149][E173] | Profit leans on close-out releases; a fall to the FY2023 share of revenue is material (item F1b: $225.3m), a fall to the FY2025 share is not ($7.3m) |
| Signed backlog $4.33bn → $4.14bn; unsigned awards $2.0bn, much of it Texas CEC LOIs | [E313][E124][E125] | 2027 revenue depends on conversion |
| Texas governor-elect pledged a moratorium on data-center approvals; Georgia governor-elect a temporary one by executive order; TCEQ resumed permits 2026-11-16/17 | [E54][E60][E56] | Scope decides whether 2027 starts and LOIs slip |
| Peer margins at scale have plateaued (FIX gross margin down three quarters; EME 2025 electrical down; DY Communications down) | [E221][E222][E66] | Industry read-across for F1 |
| Receivables $501m → $1,226m; generally available cash $16.8m | [E12][E13] | Cash quality; balance-sheet risk, not EPS |
| Consensus dispersion: Q1-27 EPS range $3.98–6.16 (46% of mean); FY2027 revenue $5.17–6.28bn | calc/consensus_Q1_27_eps.json, calc/consensus_FY27_rev.json | Debate concentrated in 2027 |
Industry hand-offs (01_industry.md §8): candidate factors (a)–(d) enter as F1 and F2; industry non-factors (IIJA, housing, tariffs, prefab) go to section 6.

### L — Live validation needed (05_insight_plan.md)
Bid margins on 2026–27 data-center electrical and site packages; CEC margin vs site work; Texas executive-order scope and developers' responses; LOI-to-contract conversion speed.

## 3. "List Everything" (1–5, 5 = strongly agree) — scores and ranking in calc/epic.json
| # | Factor (future event) | E | Zone | Pre-tax impact vs Magic Number ($121.7m) | P | K/U-R/U-I | Source to forecast | I | C | T |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | FY2027 E-Infrastructure margin deviates materially from consensus-implied 22.1% | 4 | P/OC | −3 pts = $140.4m (material); −2 pts = $93.6m (not); estimate changes falling to the FY2023 share of revenue = $225.3m (material), to the FY2025 share = $7.3m (not) | 3 | U-R | 10-Q estimate-change notes, peer segment margins, CEC hiring/wages, call Q&A; live: bid margins | 3 | 4 | 14 |
| F2 | FY2027 E-Infrastructure revenue deviates materially (conversion of $2.0bn unsigned awards; Texas/Georgia executive-order scope) | 4 | V | −$750m = $149.6m (material); −$500m = $99.8m (not) | 3 | U-R | Q4-26 signed backlog (Feb-2027), executive orders (Jan-2027), utility large-load agreements, county permits | 3 | 3 | 13 |
| F3 | Cash conversion / receivables | 1 | O | Interest on +$300m revolver ≈ $18.0m | 4 | K | 10-K FY2026 CFO | 4 | 3 | 12 |
| F4 | Transportation (IIJA, state programmes) | 1 | V | −20% op income ≈ $15.6m | 3 | U-R | lettings, Congress | 3 | 2 | 9 |
| F5 | Building (housing downturn) | 1 | V | −50% op income ≈ $19.5m | 4 | U-R | metro permits | 3 | 2 | 10 |
| F6 | NCI / JV share | 1 | O | +$25m | 3 | K | 10-Q | 3 | 2 | 9 |
| F7 | Further M&A | 3 | O | variable | 3 | U-I (timing) | — | 2 | 3 | 11 |
| F8 | Aggregate hyperscaler capex 2027–28 | 5 | V | large | 2 | U-I (macro) | — | 2 | 2 | 11 |
| F9 | Corporate G&A step-up | 1 | OC | +0.3 pt of revenue ≈ $17.3m | 3 | K | 10-Q | 4 | 2 | 10 |
Score notes: F1 C=4 because the company stopped disclosing CEC profit and backlog margin and the sell side has raised FY2027 EPS since the margin decline (no Q&A quantification of 2027 margins found); F1 P=3 because a ≥3-pt deviation needs both mix and close-out normalisation; F2 C=3 because consensus rose after the election with no visible test of executive-order scope, but RPO cover (~72% of $4.05bn) limits the downside; F2 I=3 because scope becomes knowable in January 2027.

## 4. EPIC gate result (calc/epic.json, gate-min 3)
| Rank | Factor | T | Status |
|---|---|---|---|
| 1 | F1 FY2027 E-Infrastructure margin | 14 | **CRITICAL** |
| 2 | F2 FY2027 E-Infrastructure revenue (unsigned awards, Texas/Georgia scope) | 13 | **CRITICAL** |
| — | F3 Cash conversion | 12 | DEPRIORITISE (fails E); kept as risk and catalyst |
| — | F8 Hyperscaler capex | 11 | WATCH (low P, high E); scenario input only |
| — | F7 M&A | 11 | DEPRIORITISE (fails I) |

## 5. Critical factors → assumptions
| Critical factor | Mechanism → P&L | Assumption #1 | Assumption #2 | Consensus assumption | Falsifier |
|---|---|---|---|---|---|
| F1 | CEC electrical (lower margin) growing faster than site work; close-out estimate changes; labour cost vs bid pricing → E-Infrastructure segment operating margin (P/OC) → EBIT | F1-A1: Assess the margin gap between electrical/mechanical (CEC) and site development work, and CEC's share of FY2027 E-Infrastructure revenue | F1-A2: Assess the level of favourable estimate changes in FY2027 vs 2026. F1-A3: Assess the direction of bid pricing vs labour and input costs for data-center site and electrical work into 2027 | Implied ~22.1% FY2027 E-Infrastructure margin (our derivation on the model of record from consensus EPS $27.90 and revenue $5,768.7m, Yahoo 2026-11-28); management: E-Infrastructure adjusted margin "mid-20%" for 2026 (Q1/Q2 calls only, not repeated in Q3) [E323] | FY2027 guide (Feb-2027) implying E-Infrastructure margin ≥22%, or Q4-26/Q1-27 E-Infrastructure margin ≥23% with estimate changes below 4% of revenue |
| F2 | New starts and conversion of $2.0bn unsigned awards and ~$1.7bn next phases → E-Infrastructure volume (V) → revenue × 20.7% incremental margin | F2-A1: Assess the scope and timing of Texas and Georgia executive/regulatory actions on data-center approvals and which project stages they reach | F2-A2: Assess the timing of conversion of unsigned awards and next phases into signed backlog and revenue in 2027, and new data-center site starts in STRL's regions | FY2027 revenue $5,768.7m (+23% on the guide midpoint), n=9, range $5,168–6,282m; implies E-Infrastructure growth ~29.7% | Q4-26 signed backlog > $4.6bn with Texas LOIs converted, and executive orders limited to new grid approvals (not permits for projects in progress) |

## 6. Explicitly ignored (non-factors)
| Item | Fails | Quantified reason |
|---|---|---|
| Transportation / IIJA reauthorisation | E, C | −20% of segment op income ≈ $15.6m vs $121.7m |
| Building / housing | E, C | −50% of segment op income ≈ $19.5m |
| Cash conversion (as an EPS factor) | E | Interest on an extra $300m ≈ $18.0m; kept as a balance-sheet risk |
| NCI / JV share | E, C | +$25m |
| Corporate G&A | E, C | +0.3 pt of revenue ≈ $17.3m |
| Tariffs on electrical gear; prefab substitution | E, I | Owner-furnished equipment; beyond horizon (01_industry.md §8) |

## 7. Watch list (re-score after each earnings release)
F8 hyperscaler capex guides (Q4 calls, late Jan-2027); F3 Q4-26 operating cash flow; CEO 10b5-1 sales from 2026-12-23; CEO succession announcement; goodwill ($628.1m) and intangibles ($659.3m) at Sep-2026 vs market value; any reversal of estimate changes.
