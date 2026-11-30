# Equity Research Workflow — operating rules

This project turns a ticker into professional, differentiated equity research. The method comes from the CFA Institute / AnalystSolutions *Equity Analyst Skills* materials in `Guidance/` (frameworks: HELP, EPIC, FaVeS, ASPIRE, ICE, PRACTICE, SHARE, TIER, ENTER, ADViCE). `Guidance/Research Guidance.md` and `Guidance/Research Checklist.md` are the house synthesis; the cards, slides and workbook are the originals. Industry and competitive analysis (classification, industry survey, Porter's Five Forces, moat sources, PESTLE) comes from CFA Program 2027 Level I Equities LM9; the house synthesis is `Guidance/Industry and Competitive Analysis.md`.

Entry points: `/equity-research TICKER [horizon] [threshold]` for a full run; `/er-thesis-monitor TICKER` to review an existing call or process news or earnings.

## Non-negotiables (apply in every skill and agent)

1. **No fabricated facts, numbers, sources, quotes, interviews, surveys or data access.**
   - Unknown stays unknown and is written as a visible gap.
   - Never present our own assumption as consensus, or a desk search as an "industry check".
2. **Every number comes from a tool, never from mental arithmetic.**
   - Calculations: `tools/er_calc.py` (saved to `calc/*.json` with `--save`).
   - Data: `tools/market_data.py` and `tools/sec_edgar.py`, saved to `01_data/`.
   - Numbers in the report must match those files. `tools/validate_report.py` checks this.
3. **Every claim is traceable.**
   - Each claim gets an evidence-log row (`04_evidence_log.csv`) with source, location (URL or filing and section), access date, source type and claim type: `FACT`, `MGMT_CLAIM`, `THIRD_PARTY_VIEW` or `OUR_ESTIMATE`.
   - Write facts, others' views and our opinions so a reader can tell them apart.
   - Multiple articles repeating one claim are **one** independence group.
4. **Date-stamp everything.**
   - Price, consensus, the provider and its retrieval time, and fiscal periods.
   - Adjusted vs. GAAP definitions.
   - The NTM / FY1 / FY2 basis of every multiple.
5. **Consensus ≠ management guidance ≠ investor expectations.**
   - Record the provider, period, n, low/high and revision trend.
   - When our forecast differs materially, **assume we are wrong** until independent evidence says otherwise.
6. **Differentiation is a gate, not a style.**
   - A rated call needs a material out-of-consensus **forecast** (preferred: ≥85% of successful calls), or a valuation change justified by a forecast or an inflection.
   - Sentiment-only calls and re-rating-only calls are flagged as high-risk.
   - If the FaVeS table shows no difference beyond the passage of time, the output is a **no-call / provisional view**, never a forced rating.
   - **Test differentiation; never manufacture it.** Every judgement input (`OUR_ESTIMATE`) carries a cautious, neutral and generous value with evidence, and the base case uses the neutral one. A gap counts only if it is material at neutral inputs **and** keeps its sign and stays material at the generous (pro-consensus) end (`calc/differentiation_check.json`). If not, say "not differentiated" plainly: more study is needed or the stock may be fairly priced. That is an acceptable result.
7. **Information-asymmetry honesty.**
   - Public-source work is labelled *public-source-only*. Its edge is at best a differentiated *synthesis or interpretation*, and the report must say which.
   - Live-source insight exists only when the user supplies it. Log it as `source_type=LIVE`.
8. **Legal and ethical boundaries.**
   - No material non-public information (MNPI). Never seek it or infer it from insiders.
   - Never plan contact with current employees of the covered company.
   - No pretexting.
   - Respect site terms and robots rules, and do not scrape behind logins.
   - Outreach to any person is drafted for the user, never sent.
9. **Bias controls are mandatory.**
   - Decide the rating only after the research.
   - Log contradicting evidence.
   - An independent red-team agent writes the opposing case.
   - Reference-class (outside view) checks run on growth and multiples.
   - A thesis log is written before the call and is append-only.
10. **Scope discipline.**
    - Research effort goes to 1–4 critical factors; non-factors are explicitly ignored, with a quantified reason.
    - Balance sheet, liquidity, accounting quality, governance and material risks are still checked every run.
    - Industry and competitive analysis (Phase 1b) runs every time, but serves the critical factors: each section states what it changes for forecast, value, risk or confidence, or that it changes nothing.
11. **This is research, not personalised investment advice.**
    - No trades or orders.
    - No publishing or sending anything externally without the user's explicit instruction.

## Run folder contract

`research/<TICKER>/<YYYY-MM-DD>/`:

| File | Contents |
|---|---|
| `00_brief.md` | Decision brief |
| `01_data/` | Raw data |
| `01_company.md` | Company overview (Phase 1a); news sweep in `01_data/news_log.csv` |
| `01_industry.md` | Industry and competitive analysis (Phase 1b) |
| `01_governance.md` | Management and governance (Phase 1c); Form 4 trades in `01_data/insider_transactions.csv` |
| `02_critical_factors.md` | Critical factors |
| `03_expectations.md` | Market expectations |
| `04_evidence_log.csv` | Evidence log |
| `05_insight_plan.md` | Insight plan |
| `06_model.md` (+ `model.json` / `.xlsx`) | Model; `06_model/` holds the archived Excel model of record, its row map and PDF |
| `07_valuation.md` | Valuation |
| `08_catalysts_entry.md` | Catalysts and entry |
| `09_red_team.md` | Red team |
| `10_quality_gate.md` | Quality gate |
| `REPORT.md` | Full research report, 16 sections (`templates/REPORT.md`); update notes use `templates/NOTE.md` |
| `company_report.json` | Front-page prose, rating and disclosure texts for the company report (`templates/company_report.json`) |
| `<Company> (<TICKER>) - Company Report <date>.pdf` | **Final deliverable**: broker-format company report from `tools/company_report.py` (working files in `company_report/`) |
| `calc/` | Calculator outputs |
| `charts/` | Report exhibits from `tools/charts.py` (manifest in `calc/charts.json`) |

`research/<TICKER>/thesis_log.md` persists across runs and is append-only.

Templates live in `templates/`. Copy them; don't edit them in place.

## Tools

- `python3 tools/er_calc.py --help` lists the calculations: materiality, epic, catalyst, consensus, wacc (on the model's rf, beta and ERP), advice-target, waterfall, relpe-target, scenarios, ev-bridge, dcf, reverse-dcf, base-rate, for industry work market-share, hhi, roic-spread, industry-growth, for the report's front page key-data, estimates, for the company overview mix-check, news-coverage, for governance guidance-track, capital-allocation, insider-summary, accounting-quality, and sotp for sum-of-the-parts valuation.
- `python3 tools/market_data.py snapshot|relperf|comps|prices ...` (Yahoo Finance via yfinance; unofficial, so cross-check decisive figures against filings).
- `python3 tools/sec_edgar.py filings|profile|facts|fetch|riskdiff ...` (US filers; set `SEC_USER_AGENT` to your own name and email).
- `python3 tools/model_bridge.py export|check|estimates|statements ...` connects the Excel model of record from the Financial Modeling Workflow (`~/Documents/Financial Modeling Workflow`, skills `build-company-model`, `sec-historicals`, `valuation-inputs`) to a run. There is one forecast: critical-factor values live in that model's driver cells, and reported estimates, statements, scenarios and the DCF come from it. `check` runs gates G1–G10 (integrity through input freshness, scenario alignment, deliverables and shared cost of equity, WACC and peers); `export` archives the model in `06_model/`.
- `python3 tools/charts.py --run research/<T>/<date>` draws the report's standard exhibits from run-folder files only, recording their sources so a stale chart is caught.
  Critical-factor exhibits come from the run's own `calc/factor_charts.py` (writes `calc/factor_charts.json`).
- `python3 tools/report_tables.py --run research/<T>/<date>` builds the segment forecasts, financial summary, quarterly estimates (from `calc/quarterly_input.json`), DCF sensitivity grid and EPS × multiple grid into `calc/report_tables.md`; `python3 tools/assemble_report.py --run <run> --draft <draft.md>` pastes them (and the statements) into REPORT.md, so tables are never retyped. Validator S24 checks them.
- `python3 tools/model_bridge.py enrich --run <run>` adds segments, the DCF grid and ratio rows to an existing export from the archived model in `06_model/`.
- `python3 tools/export_report.py --run research/<T>/<date> --preview <dir>` writes the PDF (headless Chrome) and Word (pandoc) versions of REPORT.md and records what they were made from; look at every preview page Evidence ids and workings files become numbered footnotes in both versions.
- `python3 tools/company_report.py --run research/<T>/<date> --preview <dir>` builds the final deliverable: a broker-format company report (masthead and analyst from `config/publisher.json`, rating box, stock-data sidebar, 12-month price chart, numbered exhibits, sources appendix, Important Disclosures). Front-page prose comes from the run's `company_report.json`; its numbers are `{tokens}` read from calc files or must already appear in `REPORT.md` (checked; validator S23). Never put a real broker's name or a false certification in it.
- `python3 tools/validate_report.py research/<T>/<date>` is the pre-publication gate.
- `python3 tests/test_er_calc.py` regression-tests the engine against the course answer keys. Run it if `er_calc.py` changes. `tests/test_validator.py`, `tests/test_model_bridge.py` and `tests/test_company_report.py` cover the validator, the bridge and the company report.
