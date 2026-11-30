# Equity Research Workflow for Claude Code

Give it a ticker. It runs a gated, professional equity-research process built on the CFA Institute / AnalystSolutions *Equity Analyst Skills* course. The output is a differentiated, fully traceable view:
- what consensus is missing,
- why it is missing it,
- when the market will see it,
- what it is worth,
- and what could go wrong.

If there is no edge, it says so instead of forcing a rating.

> **What's in this repository.** The workflow (skills, agents, tools, templates, tests) and three complete runs: [nVent Electric (NVT)](research/NVT/2026-11-26/), [Sterling Infrastructure (STRL)](research/STRL/2026-11-27/) and [Advanced Micro Devices (AMD)](research/AMD/2026-11-28/). The licensed course materials (`Guidance/`), raw downloaded inputs (`01_data/`) and S&P Capital IQ exports are not included. Research output only; not investment advice.

## Use

Open this folder in Claude Code, then run:

```
/equity-research SBUX
/equity-research NVDA 12 0.05 QQQ        # ticker, horizon months, materiality, benchmark
/er-thesis-monitor SBUX "Q1 earnings released"
```

Optional one-time setup, so SEC requests carry your own contact as SEC asks:

```bash
export SEC_USER_AGENT="Your Name you@example.com"
```

## The pipeline (each phase has a pass/fail gate)

| # | Phase (skill) | Framework | Key output |
|---|---|---|---|
| 0 | Set up (`equity-research`) | Decision brief | horizon, benchmark, materiality, pre-commitment |
| 1 | `er-data-foundation` | Facts with provenance | reconciled financials, consensus snapshot, risk-factor diff, red flags |
| 1a | `er-company-overview` | 10-K/10-Q/release/deck + 12-month news sweep | business model, segments and mix tables that must add up, concentration, backlog, history, KPIs, news counted by independent groups across 5 topics |
| 1b | `er-industry-analysis` | CFA L1 LM9: classification, industry survey, Five Forces, moat, PESTLE | industry definition and peers, size and share ranges, HHI, growth vs GDP, ROIC vs WACC, hand-offs to later phases |
| 1c | `er-governance` | DEF 14A, Form 4, releases, 10-K Item 9A | eight areas rated OK / Watch / Red flag: guidance record, capital allocation, incentives, insiders, accounting quality, board, team, material ESG |
| 1d | modelling workflow (`build-company-model`, `sec-historicals`, `valuation-inputs`) | Excel model of record, first build or refresh | dated rf/ERP/beta/comps, model exported and archived in `06_model/` |
| 2 | `er-critical-factors` | HELP + Magic Number + EPIC | 1–4 critical factors, neutral assumptions, falsifiers, ignored list |
| 3 | `er-expectations` | Consensus quality, reverse DCF, sentiment | WACC on the model's cost of equity, what is priced in, bull and bear map |
| 4 | **`er-information-edge`** | ASPIRE + asymmetry catalogue | tested insight hypotheses, evidence log, interview guides |
| 5 | `er-forecast-model` + modelling workflow | Outside view → inside view; Excel model of record | critical drivers set in the Excel 3-statement model (`build-company-model`), checked by `tools/model_bridge.py` (gates G1–G10), ours vs. consensus by line |
| 6 | `er-valuation` | SHARE, flowchart, FaVeS table, sum of the parts | target range, upside decomposition, scenarios; SOTP for multi-segment companies (primary only with a catalyst) |
| 7 | `er-catalysts-entry` | TIER I and E | scored, dated catalysts; entry gate; **rating decided here** |
| 8 | `er-red-team` | Bias card + independent agent | opposing case, bias audit, changes |
| 9 | `er-report-writer` | ADViCE + full analyst report layout | `REPORT.md`: 16 sections (rating, key data, estimates, summary; overview, thesis, industry, financials, valuation, scenarios, catalysts, risks, governance; statements, appendices, disclosures) |
| 10 | `er-quality-gate` | Validator + ENTER + 32-point checklist + numbers audit | PASS, thesis log appended |
| — | `er-thesis-monitor` | TIER R | relative performance, thesis and catalyst check, maintain or reverse |

Agents in `.claude/agents/`:

| Agent | Role |
|---|---|
| `er-filings-analyst` | forensic document reading |
| `er-evidence-hunter` | independent public-evidence search, including disconfirming evidence |
| `er-news-scanner` | 12-month news sweep by topic, graded by source tier, syndicated copies grouped |
| `er-industry-analyst` | industry size, growth, share and profitability data from public statistics and competitors' filings |
| `er-red-team` | opposing case, built without seeing our conclusion |
| `er-numbers-auditor` | re-derives every number |

## Why it's hard to get wrong

- **Numbers come from code, never mental arithmetic.**
  - `tools/er_calc.py` does all the calculations.
  - `tools/market_data.py` (Yahoo Finance) and `tools/sec_edgar.py` (SEC EDGAR) supply the data, with timestamps.
- **One forecast.** The Excel model from the Financial Modeling Workflow is the model of record. `tools/model_bridge.py` exports it and checks it before it is used: integrity checks, Base case active, history tied to SEC data, the anchor test against guidance, price and diluted shares, the critical-factor drivers, input freshness (price, risk-free rate, ERP, beta, comps), scenarios that match the model's Best/Worst cases, evidence that the modelling steps ran (PDF, template, driver sensitivity), and one shared cost of equity, WACC and peer set. It archives the model in the run folder. The validator blocks a report whose estimates or scenarios differ from that model.
- **The engine is regression-tested against the course's own answer keys.** Run `python3 tests/test_er_calc.py`, `python3 tests/test_validator.py` and `python3 tests/test_model_bridge.py`.
- **`tools/validate_report.py` blocks publication if:**
  - a report number doesn't match the calculator output;
  - a citation doesn't resolve;
  - critical factors lean on management or have no independent evidence;
  - scenarios are missing;
  - hype language is used;
  - the call isn't differentiated;
  - public-source-only work isn't disclosed;
  - the ENTER checklist is incomplete;
  - the industry analysis is missing or incomplete (all five forces rated, six PESTLE items, six hand-offs, HHI tied to its calc);
  - a required chart is missing, unembedded or stale (its source changed after it was drawn);
  - the PDF or Word version is missing, modified, or older than the report;
  - a full report is missing any of its 16 sections, its key data or estimates don't tie to the calculator, a financial statement is missing, or the disclosures claim a certification that didn't happen.
- **Bias controls are built in.** The rating is decided only after the research, contradicting evidence is logged, an independent red team reviews the call, base rates are checked, and the thesis log is append-only.

## Honest limits

- Free data sources (Yahoo Finance, SEC) are delayed or unofficial in places. Decisive figures are cross-checked against filings.
- There is no historical NTM-consensus series. Relative-P/E history uses labelled proxies unless you supply terminal data.
- The deepest information asymmetry comes from live sources such as experts, customers and competitors. The workflow writes the interview guides; you hold the conversations and report back, and the findings are logged as `LIVE` evidence. Without that, reports are labelled *public-source-only*, and their edge is a differentiated synthesis.
- This is research, not personalised investment advice. It never trades and never sends anything externally.

## Layout

```
CLAUDE.md                 non-negotiable rules for every run
.claude/skills/           orchestrator + 14 phase skills
.claude/agents/           6 subagents
tools/                    er_calc.py, market_data.py, sec_edgar.py, model_bridge.py, charts.py, export_report.py, validate_report.py
tools/assets/             report.css (PDF style), reference.docx (Word template), pdf2png.swift (page previews)
templates/                run-folder templates (copied per run)
tests/                    engine + validator tests, GBM/Tonda/industry/full-report fixtures
research/<TICKER>/<date>/ run outputs;  research/<TICKER>/thesis_log.md (append-only)
```
