# Decision brief — NVT

| Field | Value |
|---|---|
| Company / ticker / exchange | nVent Electric plc / NVT / NYSE (single ordinary-share class; Irish-incorporated, UK tax resident; US SEC filer) |
| Research question & deliverable | Initiation-style full research run. The stock is down ~44% from its 52-week high ($184.64) while FY2026/27 consensus EPS rose 5–9% over 90 days and the company raised FY2026 guidance on 2026-10-30. Is the market right that data-center-driven earnings are at risk, or is consensus a better guide than the price? Deliverable: REPORT.md |
| As-of date (UTC) and price | 2026-11-26; USD 103.71 = close of 2026-11-25 (Yahoo Finance via yfinance, retrieved 2026-11-26 20:13 UTC; 01_data/snapshot_NVT.json) |
| Investment horizon | 12 months (argument `12`) |
| Benchmark | SPY (argument); sector proxy XLI (Industrials Select Sector SPDR) — nVent is classified Industrials / Electrical Equipment |
| Evaluated on relative or absolute return? | Relative (drives the multiples path in the valuation flowchart) |
| Materiality threshold & rationale | 10% of FY2027 consensus adjusted EPS (argument `0.10`). Magic Number ≈ $148m pre-tax (calc/materiality.json). FY2027 ≈ NTM: FY2026 has five weeks left |
| Status | background → provisional thesis → (rating decided only in Phase 7) |
| Research basis | **public-source-only** unless the user supplies live-source notes. The user owns a separate nVent project folder elsewhere; it was **not** read or used |
| Time budget for this run | one session; effort concentrated on the 1–4 critical factors |
| Prior thesis on file? | None (research/NVT/thesis_log.md created from the template in this run) |

## Defaults chosen
- Sector proxy XLI (the orchestrating session suggested it; nVent's GICS classification is Industrials).
- Valuation basis: company-defined adjusted EPS (provider consensus is on that basis; bridge in 03_expectations.md).
- Relative-performance history uses 8 years (`--years 8`): the 10-year default started before NVT's May 2018 listing and returned an empty relative series (tool limitation noted in 10_quality_gate.md).

## Pre-commitment (written BEFORE research — confirmation-bias guard)
- I have NOT decided a rating. No prior lean. The gap between sell-side targets (mean $193) and the price ($103.71) is the research question, not evidence of mispricing: the market may be correctly anticipating a data-center capex slowdown that consensus has not modelled.
- To be **positive** I would need: independent evidence that nVent's 2027 data-center/infrastructure orders and capacity support legacy organic growth at or above the ~20% consensus implies, with margins holding (price ≥ cost), so that FY2027 EPS is at or above consensus while the multiple sits at the low end of its range.
- To be **negative** I would need: independent evidence of 2027 order deceleration or decline (hyperscaler capex cuts, project deferrals, customer concentration loss), or margin pressure (pricing erosion in liquid cooling/power distribution, unrecovered tariffs and copper), large enough to put FY2027 EPS ≥10% below consensus.
- If the evidence does neither, the correct output is a **no-call / provisional view**, and that remains acceptable.

## Data foundation (Phase 1) — calc/data_foundation.py → calc/data_foundation.json
| Item | Value | Source / check |
|---|---|---|
| Price | USD 103.71, close 2026-11-25; 52-week $93.22–184.64 (−43.8% from high) | Yahoo snapshot [E1]; 01_data/benchmark_closes.json |
| Benchmarks (2026-11-25 close) | SPY 716.70; XLI 162.95 | 01_data/benchmark_closes.json |
| Diluted shares | 164.0m (Q3 2026 weighted diluted; FY guide ~164M). Provider 161.6m is basic; gap 1.5% (<2%) | 10-Q 2026-10-30; deck slide 9 |
| Market cap | $17,008m (price × diluted) vs provider $16,759m: gap 1.5% → **pass** | calc |
| Net debt 2026-09-30 | Debt principal $2,197m (carrying $2,181.4m) less cash $1,121.8m = $1,075.2m; operating leases $164.5m; pension/OPEB $133.3m | Q3 release balance sheet; 10-Q notes; deck slide 7 |
| Net debt pro forma Maverick (2026-10-01) | $2,825.2m ($3,123.0m incl. leases and pension); 2.38x LTM adj. EBITDA ex-Maverick ($1,184.7m). Earnout ≤ $550m excluded | calc [E17] |
| Consensus | FY2026 $5.38 (n=19), FY2027 $7.03 (n=18, $6.44–7.71); revenue FY2027 $7,620m (n=19); Q4'26 $1.34 (n=17); revisions +4.9% to +9.9% over 90 days | Yahoo [E2][E3] |
| Fiscal periods | FY = calendar year. FY1 = FY2026 (5 weeks left), FY2 = FY2027 ≈ NTM | 10-K cover |
| Corporate actions (24 months) | Thermal Management sold 2025-01-30 ($1.6bn; discontinued ops); EPG acquired 2025-05-01 (~$1.0bn); Maverick acquired 2026-10-01 ($1.75bn + ≤$550m earnout). No splits or restatements. History is on a continuing-ops basis from FY2024 | 10-Q MD&A |
| Reported financials | XBRL annual FY2016–2025 and quarterly to Q3 2026 (01_data/facts_NVT_*.csv). FY2025 revenue $3,893.1m and Q3 2026 revenue $1,514.9m tie to the 10-K/10-Q text | sec_edgar facts |
| GAAP vs adjusted | FY2026 GAAP EPS $4.54–4.57 vs adjusted $5.36–5.39 (+$0.82: amortisation, restructuring, deal costs, IEEPA refunds excluded, bridge fees) | deck slide 15 [E36] |
| Documents located | 10-K FY2025 (2026-02-17); 10-Qs to Q3 2026 (2026-10-30); Q3 release and deck; call transcripts Q1 2025–Q3 2026; Investor Day release (2026-03-18); Maverick financing 8-K | 01_data/ |
| Risk-factor diff | Run (01_data/riskdiff_NVT.json): added the largest-customer concentration risk, Section 232 copper/steel tariffs, IEEPA litigation and AI-use risk [E40] | sec_edgar riskdiff |
| Relative performance | relperf vs SPY and XLI, 8 years | 01_data/relperf_NVT.json [E27] |

### Health and red-flag review (always checked)
| Area | Finding | Status | Evidence |
|---|---|---|---|
| Liquidity / maturities | Pro forma cash ~$222m (before adjustments) + $350m undrawn revolver after the $250m draw (calc/data_foundation.json health); next maturity $500m 4.55% notes April 2028; 3-year $600m term loan (2029) | OK | [E16] |
| Covenants / coverage | Net leverage covenant 3.75x (4.25x acquisition step-up) vs ~2.4x pro forma; EBITDA/interest ≥3.0x vs 8.4x (LTM adjusted EBITDA ex-Maverick $1,184.7m ÷ FY2027E interest $141m; calc/model.json) | OK | [E16][E17]; calc/model.json |
| Cash conversion | 9M 2026 CFO/NI 1.04x; receivables-driven WC build of $185.5m; contract liabilities −21% YTD | Watch | [E22][E19] |
| Capex vs D&A | 9M capex $94.6m vs depreciation $52.1m (capacity build) | OK (growth capex) | [E22] |
| Accounting | Deloitte since 2017, clean opinion; RPO definition changed at YE2025 (more inclusive); adjusted EPS excludes IEEPA refunds (conservative); GAAP–adjusted gap $0.82 (15% of adjusted; calc/data_foundation.json health) mainly amortisation; SBC 0.7% of sales | OK / Watch (RPO comparability) | [E34][E11][E36][E22] |
| Governance | Irish plc; single class; insiders 0.8%; executive selling in May–Aug 2026 at $163–174; CAO retirement reversed (Aug 2026). Comp KPIs: FCF is an incentive criterion (10-Q); full DEF 14A not reviewed (gap) | Watch | [E7][E38] |
| Customer concentration | Largest customer 11% of 2025 sales and ~11% of receivables (new disclosure) | Watch | [E18][E50] |
| Litigation | Routine; no material matter disclosed | OK | [E35] |
| Leverage / M&A | Third deal in 18 months; earnout ≤$550m (31% of the $1.75bn upfront; calc/data_foundation.json health) on 2027–28 metrics | Watch | [E14] |
