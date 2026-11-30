---
name: equity-research
description: "Full professional equity research run on one stock. It produces a differentiated, evidence-traced view: critical factors, the expectations gap, the information-asymmetry plan, a model, valuation, catalysts, a red team, a quality gate and an ADViCE report. Use when the user gives a ticker or company and asks for research, a stock call, a pitch, an initiation, or \"what is the market missing\". The method is the CFA Institute / AnalystSolutions Equity Analyst Skills method (HELP, EPIC, FaVeS, ASPIRE, SHARE, TIER, ENTER, ADViCE), plus CFA Level I industry and competitive analysis (Five Forces, PESTLE, HHI, ROIC vs WACC)."
argument-hint: "TICKER [horizon_months=12] [materiality=0.10] [benchmark=SPY]"
---

# Equity research orchestrator

You run a gated pipeline. Each phase has an exit criterion. **Do not start a phase until the previous one passes.** If a gate cannot pass, record the gap and downgrade the output (for example from rated call to provisional view or no-call) instead of forcing it. Follow `CLAUDE.md` non-negotiables throughout. Framework expansions and answer keys: `references/frameworks.md`.

Arguments: `$ARGUMENTS`. Parse TICKER, horizon (default 12 months), materiality threshold (default 10% of NTM EPS), and benchmark (default SPY plus a sector ETF proxy). If anything is ambiguous, state the default you chose in `00_brief.md` and proceed. Ask only when the ticker itself is ambiguous: dual listings, share classes, or a recent spin-off.

## Phase 0 — Set up (≈5 min)
1. Create the run folder `research/<TICKER>/<today>/` with `calc/` and `01_data/`. Copy `templates/*` into it, except `NOTE.md` (the update-note format, used by the thesis monitor) and `thesis_log.md`. `news_log.csv` and `insider_transactions.csv` go into `01_data/`.
   - If `research/<TICKER>/thesis_log.md` does not exist, copy the template there.
   - If it exists, read it first. This run is then an update; see `er-thesis-monitor`.
2. Fill `00_brief.md`, including the **pre-commitment** section. This states that no rating has been decided, and what evidence would move us either way.
3. Run `python3 tests/test_er_calc.py`. If anything fails, stop and report: the engine is untrusted.

## Phase 1 — Data foundation → skill `er-data-foundation`
Gate:
- Price and date, share count (diluted), net debt and consensus (with n, low/high and revisions) are captured with provenance.
- 5–10 years of reported financials are reconciled.
- The latest 10-K, 10-Q and transcript are located.
- The risk-factor diff has been run.
- Accounting, liquidity, governance and red flags are reviewed.

## Phase 1a — Company overview → skill `er-company-overview`
Gate:
- `01_company.md` covers the business model, segments, revenue mix, concentration and backlog, footprint, portfolio history, KPIs and changes vs the prior 10-K, every figure cited.
- `calc/mix_check.json` is PASS: every segment and mix table adds up to its total.
- The 12-month news sweep is in `01_data/news_log.csv`, and `calc/news_coverage.json` is PASS: at least 8 independent groups across deals, customers and contracts, management, legal and regulatory, and operations, or a justified lower minimum, with "searched, none found" declared per topic.
- The hand-offs to Phase 1b, Phase 2 and report section 13 are written.

Delegate the filing reads to `er-filings-analyst` and the news sweep to `er-news-scanner`, in parallel.

## Phase 1b — Industry & competitive analysis → skill `er-industry-analysis`
Gate:
- The industry is defined per segment, classification limitations are addressed, and the peer set is justified on economics.
- Industry size (top-down vs bottom-up), share ranges, HHI and growth vs the economy are saved in `calc/` (`market-share`, `hhi`, `industry-growth`), and ROIC vs WACC (`roic-spread`) is saved or recorded as a gap.
- All five of Porter's forces are rated with evidence and direction, and checked against ROIC − WACC.
- The moat table and all six PESTLE influences are filled, with knowability.
- The six hand-offs are written in `01_industry.md`: candidate factors, non-factors, peers and reference classes, forecast constraints, valuation inputs and the structural bear case.

Delegate data gathering to the `er-industry-analyst` agent (one per segment industry, in parallel) and competitor segment reads to `er-filings-analyst`.

## Phase 1c — Management & governance → skill `er-governance`
Gate:
- Eight areas are rated OK / Watch / Red flag in `01_governance.md`: guidance track record, capital allocation, incentives, insider activity and ownership, audit and accounting quality, board and structure, management team and changes, and ESG (material items only).
- `guidance_track`, `capital_allocation`, `insider_summary` and `accounting_quality` are saved in `calc/` (or "no guidance given" is stated).
- The DEF 14A proxy is cited.
- The hand-offs (risks, conviction, guidance weighting, red team) are written.

## Phase 1d — Model of record, first build → modelling skills `build-company-model`, `sec-historicals`, `valuation-inputs`
The Excel model lives in the Financial Modeling Workflow folder (`$FMW_DIR`, default `~/Documents/Financial Modeling Workflow`); its `WORKFLOW.md` describes the 10 steps.
- **No model for the company yet:** run `build-company-model` in full (steps 1–10), with drivers at management guidance and fading from there. This needs Microsoft Excel. Ask the user before downloading a logo.
- **A model exists:** refresh it. Run `valuation-inputs` step 4 (risk-free rate, ERP, beta, comps, with dated source notes on the input cells), roll it forward if a new 10-K is out, then rebuild, snapshot, PDF and install.
- **Comps:** use the peer set from Phase 1b (one peer set; see `er-industry-analysis`). If 1b is not finished, build with the `valuation-inputs` candidates and re-sync before Phase 5.
- **Export it into the run:** `python3 tools/model_bridge.py export --xlsx "$FMW_DIR/<Company> Model.xlsx" --run <run>`. This archives the model in `06_model/`.

Gate:
- `calc/model_export.json` exists and the model reads ALL CHECKS OK.
- G7 (input freshness) and G9 (deliverables) pass in `model_bridge.py check`. The other gates are completed in Phases 5–6.
- Or `06_model.md` records `Model of record: research-only — <reason>` (a non-US filer without XBRL, or no Excel available).

Phases 1a, 1b, 1c and 1d can run in parallel once Phase 1 has passed; 1b uses 1a's segment map, 1c uses 1a's news sweep, and 1d's comps use 1b's peer set.

## Phase 2 — Critical factors → skill `er-critical-factors`
Gate:
- The magic number is computed.
- The HELP history table is filled.
- The List Everything table is scored.
- `er_calc.py epic` has run.
- **1–4 CRITICAL factors** have passed all four EPIC tests. Each has a mechanism, a P&L line, neutral assumptions and a falsifier.
- Non-factors are listed with quantified reasons.

If no factor passes, go to Phase 9 with a **no-call** output explaining why there is no edge.

## Phase 3 — Market expectations → skill `er-expectations`
Gate:
- Consensus quality is analysed (`er_calc.py consensus`).
- `calc/wacc.json` is built with `er_calc.py wacc --model-export calc/model_export.json` (the model's rf, beta and ERP), so research and model share one cost of equity.
- What is priced in is quantified (reverse DCF at that WACC and/or relative multiple vs. history).
- Sentiment and positioning are recorded.
- The bull and bear camps' arguments are written down with evidence.

## Phase 4 — Information edge → skill `er-information-edge`
**This is the differentiating phase. Spend the most effort here.**

Gate, for each critical-factor assumption:
- At least one asymmetry hypothesis has been **tested** with underused public sources.
- Results are logged in `04_evidence_log.csv`.
- Contradicting evidence is logged.
- An interview guide for the user's live sources is written.
- Each finding is graded: "differentiated synthesis", "confirmation of consensus" or "inconclusive".

Delegate breadth to the `er-evidence-hunter` agent and to the `er-filings-analyst` agent. Send one agent per assumption, in parallel. Give each one assumption, the consensus view on it, and the evidence-log schema. Never give an agent your preferred answer.

## Phase 5 — Forecast → skill `er-forecast-model`
Gate:
- A driver model covers the critical factors explicitly: history tied to filings, 2–3 forecast years, and segment detail where the thesis lives.
- An outside-view base-rate check has been run (`er_calc.py base-rate`).
- The forecast respects the industry constraints from `01_industry.md`: the implied market share is shown and any share gain beyond trend is evidenced; margin direction is consistent with the Five Forces.
- The Excel model of record carries the critical drivers in its Base case and their Best/Worst paths in its scenario cases, rebuilt in `$FMW_DIR` and re-exported (archived in `06_model/`).
- `calc/critical_drivers.json` maps factors to driver keys, with base/best/worst values, the scenario mapping and any `peer_differences`.
- `tools/model_bridge.py check` reads PASS, or PENDING only on G8 until Phase 6. Otherwise `06_model.md` records the research-only waiver and its reason.
- Our vs. consensus figures are shown by line item.

## Phase 6 — Valuation → skill `er-valuation`
Gate:
- The flowchart decision is recorded.
- Relative and historical context is shown, using the peer set from `01_industry.md`.
- Any premium or discount to peers is justified by ROIC − WACC and moat durability, not asserted.
- `advice-target`, `waterfall` and `scenarios` are saved in `calc/`; each scenario's metric comes from its model case.
- SOTP (`er_calc.py sotp`) is run when the segment test in `er-valuation` item 6 says so, or the reason for not running it is recorded.
- `model_bridge.py check` is re-run after the scenarios and any DCF are saved, and reads PASS on all gates G1–G10 (G8 scenario alignment and G10 shared cost of equity, WACC and peers included).
- The base-case upside is decomposed into time passage, forecast and valuation.
- There is no reverse-engineering and no double counting.

## Phase 7 — Catalysts & entry → skill `er-catalysts-entry`
Gate:
- Each critical factor has a catalyst scored with `er_calc.py catalyst`.
- The calendar is built.
- The entry-point checklist is complete.
- Risk-adjusted attractiveness has been judged.
- The **rating is decided here and only here.**
- The thesis-log entry has been drafted.

## Phase 8 — Red team → skill `er-red-team`
Gate:
- The independent `er-red-team` agent has written the opposing case from the run folder.
- The bias audit is complete.
- Every material red-team point is either rebutted with evidence or incorporated: scenario, conviction or rating changed.

## Phase 9 — Write → skill `er-report-writer`
Gate:
- `REPORT.md` is the **full research report, 16 sections** (front page, body, back matter), from `templates/REPORT.md`, with `Format: full research report (16 sections)` in the header. ADViCE governs the front page.
- `calc/key_data.json` exists (`er_calc.py key-data`). `calc/estimates.json` comes from `model_bridge.py estimates`, and section 14 from `model_bridge.py statements` (or from `er_calc.py estimates` under the research-only waiver). The key data box and estimates table copy them.
- All three financial statements, the management and governance review and the honest disclosures are present; unavailable items are written as gaps.
- The standard exhibits are drawn last with `tools/charts.py` and embedded ("Exhibit N"); none are stale.
- The PDF and Word versions are exported with `tools/export_report.py`, and every PDF page has been looked at.
- **The final deliverable**, the broker-format company report, is built last with `tools/company_report.py` from `company_report.json` (front-page prose, rating, disclosures; from `templates/company_report.json`) and `01_data/price_1y.csv` (`market_data.py prices`). Its rating matches the call (no-call → Not Rated); every page of its preview has been looked at.
- Every number ties to `calc/` or `01_data/`.

## Phase 10 — Quality gate → skill `er-quality-gate`
Gate:
- `validate_report.py` returns PASS.
- The `er-numbers-auditor` agent finds no unresolved discrepancies.
- The ENTER 13 items are all answered.
- The communication checklist scores ≥ 32, or the output is labelled no-call or provisional.
- The thesis-log entry has been appended.

## Finish
Tell the user, in this order:
- The view, the target range and the conviction.
- The one-sentence differentiated insight: what consensus is missing, why, and the catalyst with its timing.
- The research basis (public-source-only or not).
- The top open gaps, and the 3–5 highest-value live-source questions for the user to ask, from `05_insight_plan.md`.
- The path to the final deliverable, `<Company> (<TICKER>) - Company Report <date>.pdf`, then `REPORT.md` (the full 16-section working report), its PDF and Word versions, and the run folder.

Offer to publish the report as a page only if the user wants to share it.

## Time and effort discipline
- Get through filings in minutes per section by reading deltas and critical-factor keywords.
- Reading should not exceed modelling and evidence testing in time.
- Every task answers: "Does this change the forecast, value, risk or confidence on a critical factor?" If not, skip it and say so.

## Command sequence (reference)
Run in this order; `<run>` is `research/<TICKER>/<YYYY-MM-DD>`, `$FMW_DIR` the modelling folder. Every command saves to the run folder; never retype a number from its output.

| Phase | Commands |
|---|---|
| 0 | `python3 tests/test_er_calc.py` · copy templates |
| 1 | `market_data.py snapshot TICKER` · `market_data.py relperf TICKER --bench SPY --sector <ETF>` · `sec_edgar.py profile|filings|facts|riskdiff TICKER` · `market_data.py insiders --snapshot` |
| 1a | `er_calc.py mix-check` · `er_calc.py news-coverage` (agents: `er-filings-analyst`, `er-news-scanner`) |
| 1b | `er_calc.py market-share` · `hhi` · `industry-growth` · `roic-spread` (agent: `er-industry-analyst` per segment) |
| 1c | `er_calc.py guidance-track` · `capital-allocation` · `insider-summary` · `accounting-quality` |
| 1d | modelling skills in `$FMW_DIR` → `model_bridge.py export --xlsx "$FMW_DIR/<Co> Model.xlsx" --run <run>` |
| 2 | `er_calc.py materiality` · `epic` |
| 3 | `er_calc.py consensus` · `wacc --model-export <run>/calc/model_export.json ...` · `reverse-dcf --wacc <research WACC>` · `relative-pe` |
| 4 | agents `er-evidence-hunter`, `er-filings-analyst` per assumption → `04_evidence_log.csv` |
| 5 | `er_calc.py base-rate` · set drivers in the model config → rebuild → `model_bridge.py export` · write `calc/critical_drivers.json` · `model_bridge.py check --guide-low L --guide-high H` (G8 PENDING) |
| 6 | `er_calc.py advice-target` · `waterfall` · `scenarios` (metrics from the model cases) · `ev-bridge` · `sotp` if warranted · `dcf` at the research WACC · `model_bridge.py check` again → PASS |
| 7 | `er_calc.py catalyst` per factor |
| 8 | agent `er-red-team` |
| 9 | `er_calc.py key-data` · `model_bridge.py estimates` · `model_bridge.py statements` · run `calc/quarterly_input.py` and `calc/factor_charts.py` · `report_tables.py --run <run>` · draft from `templates/REPORT.md` → `assemble_report.py --run <run> --draft <draft>` · `charts.py --run <run>` · `export_report.py --run <run> --preview <dir>` (look at every page) · `market_data.py prices TICKER --out <run>/01_data` · fill `company_report.json` · `company_report.py --run <run> --preview <dir>` (look at every page) |
| 10 | `validate_report.py <run>` · agent `er-numbers-auditor` · append `thesis_log.md` |

If the bridge reports a mismatch between the research and the model (G6, G8 or G10), the research view goes **into the model's drivers**; never adjust the export or keep a second forecast.
