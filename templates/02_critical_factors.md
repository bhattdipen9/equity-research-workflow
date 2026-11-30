# Critical factors — {TICKER}

## 1. Magic Number (materiality) — from `er_calc.py materiality` (calc/materiality.json)
| Base EPS (basis & period) | Threshold | ΔNI | Magic Number (pre-tax) | Volume test (rev $, margin used) | Price test (% rev) | Expense test |
|---|---|---|---|---|---|---|

## 2. HELP discovery
### H — Historical episodes (`market_data.py relperf`)
| Window | Rel. return vs bench | Stock-specific or sector-wide? | Consensus NTM EPS moved? | Cause (doc + page) | Can it recur in horizon? |
|---|---|---|---|---|---|

### E — Emerging (latest 10-K/10-Q MD&A + risk-factor diff, latest transcript Q&A, consensus dispersion, valuation anomalies vs history/peers)
| Item | Source [E#] | Why it might matter |
|---|---|---|

## 3. "List Everything" table (forward-restated; 1–5, 5 = strongly agree)
Zones: V=volume, P=pricing, OC=operating cost, O=other (tax/buyback), N=none. Knowability: K / U-R (researchable) / U-I (impossible → cannot be critical).
| # | Factor (restated as future event) | E | Zone | Pretax impact est. vs Magic # | P | K/U-R/U-I | Source to forecast it | I | C (5 = consensus poor) | T |
|---|---|---|---|---|---|---|---|---|---|---|

## 4. EPIC gate (`er_calc.py epic`, calc/epic.json) — all four must pass; ranked
| Rank | Factor | E | P | I | C | T | Status (CRITICAL / secondary / WATCH / deprioritise + failing test) |
|---|---|---|---|---|---|---|---|

## 5. Critical factors → assumptions (neutral wording; each answerable by a source)
| Critical factor | Mechanism → P&L line | Assumption #1 | Assumption #2 | Consensus assumption (source/date) | Falsifier (what would prove us wrong) |
|---|---|---|---|---|---|

## 6. Explicitly ignored (non-factors & "vortex" items) and why
| Item | Fails which EPIC test | Quantified reason |
|---|---|---|

## 7. Watch list (low P / high E — re-score after each earnings release)
