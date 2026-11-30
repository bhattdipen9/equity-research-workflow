# Model — STRL
Model of record: ~/Documents/Financial Modeling Workflow/Sterling Model.xlsx (sha256 3249d8145bc1b9a2bd9387c6e355812dec1d221d370f6b44acc1ed5c07b62c82; archived with its row map and PDF in 06_model/) — built this run with build-company-model / sec-historicals / valuation-inputs (config configs/sterling_config.py; research drivers data/sterling/research_drivers.json)
Critical drivers → model cells: calc/critical_drivers.json · Model check: calc/model_check.json (PASS, gates G1–G10)
Basis: fiscal year = calendar; FY2027 ≈ NTM from 2026-11-27 · Units: $m, per-share $ · History tied to SEC XBRL (G3 PASS; reconciliation asserts in configs/sterling_historicals.py) · Scripts: calc/model_sizing.py → calc/model_sizing.json; calc/critical_factor_build.py → calc/critical_factor_build.json; calc/scenario_metrics.py → calc/scenario_metrics.json

## Outside view (reference class)
Classification: **cyclical grower in a secular-demand upswing** — site development and electrical work tied to the data-center capex cycle (industry 35.2% CAGR 2014–25, GROWTH class, never tested by a down year; calc/einfra_industry_growth.json). Own diluted GAAP EPS growth FY2018–25 (8 years): median 50.7%, range 2.0%–116.3%. Our FY2027 adjusted EPS growth of +20.8% sits at the **25th percentile** of that history (calc/base_rate.json) — not an outlier either way; consensus (+27.8% on FY2026 consensus, calc/ours_vs_cons.json) is also inside the range. The relevant base rate is cycle position, not the trend.

## Drivers (critical factors are explicit rows)
| Line | FY2023 | FY2024 | FY2025 | FY2026E | FY2027E | FY2028E | Driver basis [E#] | Critical factor? |
|---|---|---|---|---|---|---|---|---|
| E-Infrastructure revenue growth | — | (1.5%) | 58.8% | 152.6% | **26.3%** | 12.0% | FY2026 = 9M + guide residual; FY2027 = consensus-implied 29.7% less a one-quarter slip of one-third of unsigned awards ($124.0m) [E124][E511][E516] | **F2** |
| E-Infrastructure operating margin | 15.0% | 22.0% | 23.6% | 21.9% | **21.25%** | 21.2% | Mix: CEC 35% of segment (FY2026E 30.1% from filed quarters) at ~11.0% GAAP (6M-26 9.5% + 1.5 pt uplift) + site ~26.8% (implied FY2026 27.3%, −0.5 pt new regions/first phases); corrected after red team [E432][E433][E439][E443][E446] | **F1** |
| Transportation growth / margin | — / 6.6% | 24.2% / 6.5% | (18.2%) / 12.1% | (6.4%) / 16.3% | (3.0%) / 17.0% | 2.0% / 17.0% | 9M-26 trend; project selection [E112][E260] | No |
| Building growth / margin | — / 11.3% | 1.1% / 13.2% | (6.3%) / 10.2% | (1.9%) / 6.4% | 2.0% / 7.0% | 4.0% / 7.5% | 9M-26 trend; metro permits down [E111][E283] | No |
| Corporate G&A (% revenue) | 1.1% | 1.8% | 2.0% | 1.35% | 1.3% | 1.3% | 9M-26 1.27% [E109] | No |
| Acquisition costs + earn-out ($m) | 0.2 | 5.2 | 7.6 | 26 | 12 | 5 | FY2026 guide $16m + $10m [E146] | No |
| Effective tax / NCI (% pre-tax) | 25.1% / 2.2% | 24.4% / 3.8% | 24.2% / 4.8% | 23.8% / 5.3% | 24.0% / 5.0% | 24.0% / 5.0% | FY2026 guide ETR ~23.8%, NCI ~$45m [E146] | No |
| Receivables / contract liabilities (days of revenue) | 46.7 / 82.2 | 42.7 / 88.0 | 73.5 / 95.6 | 72 / 58 | 72 / 55 | 72 / 55 | Sep-26 balances [E12] | No (scenario driver for cash, not EPS) |
| Capex ($m) / buybacks ($m) | 64.4 / 0 | 81.0 / 70.6 | 77.3 / 74.2 | 140 / 130 | 160 / 200 | 150 / 250 | FY2026 guide ~$140m capex; $267.1m authorisation left [E146][E17] | No |
**Anchor test (G4 PASS):** FY2026 NI $599.8m (guide $596–604m), GAAP EPS $19.28 ($19.16–19.42), adjusted EPS $21.84 ($21.70–21.96); company-definition EBITDA ties once NCI is deducted. History: FY2025 adjusted EPS $10.88 ties to the release; FY2024 adjusted EPS $7.05 vs $7.09 restated (gain taxed at the effective rate).

**Industry consistency (01_industry.md hand-off 4):**
- Implied share (calc/implied_share.json): E-Infrastructure revenue was 2.9% of 2025 US data-center construction put in place; the FY2027 forecast is 4.9% of the Sep-2026 SAAR held flat (1.5% of data center + manufacturing). The gain is part acquired (CEC, Stone Ridge) and part evidenced by backlog and registrations [E516][E521]; the industry size is held flat, so the share is an upper bound.
- Margin vs Five Forces: rivalry Moderate-and-rising and supplier power High → we forecast a **lower** E-Infrastructure margin (21.25%) than FY2026; no expansion is assumed without a firm-level reason.
- Returns fade: the FCFE DCF terminal growth is 3% with E-Infrastructure margin held at 21% from FY2028; no durable moat, so no further margin expansion.

## Ours vs consensus
| Line item | Consensus (Yahoo, 2026-11-28) | Ours (model of record) | Diff | Explained by critical factor | Mgmt guidance (shown after our view) |
|---|---|---|---|---|---|
| FY2026 revenue | $4,692.0m (n=8) | $4,680.0m | −0.3% | — (guide year) | $4,630–4,730m |
| FY2026 adjusted EPS | $21.83 (n=9) | $21.84 | +0.0% | — | $21.70–21.96 |
| FY2027 revenue | $5,768.7m (n=9) | $5,644.6m | −2.2% | F2: unsigned-award slip (−$124.0m) | No FY2027 guide; "meet or exceed" 20–30% organic profit framework [E19] |
| FY2027 E-Infrastructure margin | 22.1% (implied, calc/model_sizing.json) | 21.25% | −0.8 pt (calc/ours_vs_cons.json) | F1: CEC mix | "Blended margin will be the blended margin. I cannot predict it." [E445] |
| FY2027 group operating margin | 19.1% (implied) | 18.3% | −0.7 pt | F1 | — |
| FY2027 adjusted EPS | $27.90 (n=10; $26.14–30.38) | **$26.38** | **−5.4%** | F1 −$0.91 and F2 −$0.59 of the −$1.52 gap (sensitivity attribution, residual −$0.02; calc/ours_vs_cons.json) | — |
| FY2027 GAAP EPS | n/a | $23.96 | — | — | — |
calc/consensus_FY27_eps.json: our_vs_consensus −5.4%, **differentiated_forecast False** (threshold 10%). Our estimate sits between the lowest published estimate ($26.14) and the mean. The first draft was −6.7%; the red team showed the margin haircut leaned on a wrong FY2026 CEC input (09_red_team.md #1), and the evidence for the remaining haircut is management's own margin split and the dropped CEC disclosure, not independent data on 2027 margins.

## Scenario driver sets (critical factors only; model cases Worst / Base / Best)
| Driver | Downside (Worst) | Base | Upside (Best) | Basis [E#] |
|---|---|---|---|---|
| FY2027 E-Infrastructure growth | 2.6% | 26.3% | 33.7% | Worst: severe slip ×2 — Texas pause re-imposed and Georgia action delaying next phases >2 quarters [E518][E519][E472]; Best: on-time conversion plus volume pool (TDLR 4.68x, Atlanta +52%) [E516][E521] |
| FY2027 E-Infrastructure margin | 18.35% | 21.25% | 23.2% | Worst: CEC 42% at 9.5%, site −2.5 pt (civil entrants, Texas wage premiums, estimate releases normalise) [E407][E414][E449]; Best: CEC share flat at FY2026 level, +300 bp CEC uplift, site +0.5 pt (later, higher-margin phases) [E443][E446] |
| FY2028–30 E-Infrastructure growth / margin | −5%, 3%, 3% / 18.0–18.5% | 12%, 8%, 5% / 21.2% | 18%, 10%, 6% / 23.2% | Fade (OUR_ESTIMATE) |
| Contract liabilities (days of revenue) | 45 | 55 | 62 | Third scenario driver selected by the sensitivity analysis (cash, not EPS) |
FY2027 adjusted EPS by case (calc/scenario_metrics.json; Best/Worst = case GAAP EPS + base adjustment per share $2.42): Downside **$19.83**, Base **$26.38**, Upside **$29.81**. Only the upside case beats consensus.
