---
name: er-data-foundation
description: "Phase 1 of equity research. Collects and reconciles the factual base with provenance: price, share count, net debt, reported financials (SEC XBRL), the latest filings and risk-factor changes, consensus snapshot, ownership and short interest, and accounting/liquidity/governance red flags. Use at the start of any stock research run, or when refreshing data for a ticker."
---

# Data foundation

Output: `01_data/` files plus a "Data foundation" section in `00_brief.md`. Seed `04_evidence_log.csv` with FACT rows for every decisive number.

## Steps
1. **Market and consensus snapshot**
   - Command: `python3 tools/market_data.py snapshot TICKER --out <run>/01_data`
   - Record the last close and its date, currency, market cap, diluted shares and net debt.
   - Record consensus EPS and revenue (0q / +1q / 0y / +1y) with n, low/high and the 7/30/60/90-day trend.
   - Record the target dispersion, rating distribution, short interest and its date, insider transactions, and the next earnings date.
   - Copy the tool's `quality_flags` verbatim.
2. **Reported financials (US filers)**
   - Command: `python3 tools/sec_edgar.py facts TICKER --out <run>/01_data`
   - Derive Q4 as FY minus 9M where needed.
   - Tie the latest FY revenue, operating income, net income, diluted EPS and diluted shares to the 10-K text. Record the page or section.
   - Note GAAP vs. adjusted: provider consensus is usually adjusted EPS. Find the company's non-GAAP reconciliation and record the bridge.
   - **Non-US filers:** fetch the annual report or home-regulator filings with web tools and log them as FILING rows.
3. **Documents**
   - Run `sec_edgar.py profile TICKER --out <run>/01_data` (SIC code, fiscal year end, former names; input to Phase 1b).
   - Run `sec_edgar.py filings TICKER`.
   - Run `fetch` for the latest 10-K and 10-Q into `01_data/`.
   - Run `riskdiff` to see what changed in Item 1A.
   - Locate the latest earnings-call transcript and the investor presentation with web search. The **Q&A section** matters most.
   - For parallel reading of long documents, delegate to the `er-filings-analyst` agent with specific questions.
4. **Reconciliation checks (blocking if failed)**
   - Diluted shares: provider vs. latest 10-Q cover or EPS note. If the gap is more than 2%, use the filing and note it.
   - Net debt: debt (current + long-term + leases, stated separately) minus cash and investments, from the balance sheet.
   - Market cap = price × diluted shares, within 2% of provider.
   - Fiscal-year end and calendarisation: state FY1 / FY2 / NTM periods explicitly.
   - Corporate actions in the last 24 months: splits, spin-offs, M&A, restatements. Adjust history accordingly.
5. **Health and red-flag review.** These are always done, even though they are not usually "critical factors":
   - Liquidity and maturity wall; covenant headroom; interest coverage.
   - Cash conversion (CFO / net income), working-capital trend, capex vs. D&A.
   - Accounting: auditor changes or opinion, restatements, revenue-recognition changes, capitalised costs, the gap between non-GAAP and GAAP, SBC as a % of revenue.
   - Governance: a first look only (insider ownership, dual class, obvious related-party items). The full review, with calc files and ratings, is Phase 1c (`er-governance`).
   - Litigation and regulatory matters (10-K legal proceedings, contingencies note).
   - Record each as OK, Watch or Red flag, with an evidence id.
6. **Relative performance history** (input for HELP-H)
   - Command: `python3 tools/market_data.py relperf TICKER --bench SPY --sector <sector ETF> --out <run>/01_data`

## Exit criterion
- Every decisive number has a FACT evidence row with its source and date.
- The reconciliation checks pass or their discrepancies are explained.
- The red-flag table is complete.
