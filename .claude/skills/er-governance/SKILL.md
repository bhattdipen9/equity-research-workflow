---
name: er-governance
description: "Phase 1c of equity research: management and governance. Scores management's guidance track record, capital allocation (uses of cash, payouts vs free cash flow, buyback prices, acquisition entry multiples and returns), incentive pay metrics from the DEF 14A proxy and how they line up with the critical factors, insider buying and selling (Form 4), audit and accounting quality (cash conversion, accruals, SBC, non-GAAP gap, auditor, controls), board and structure, the management team and recent changes, and ESG only where material. Each area is rated OK / Watch / Red flag. Use in every full research run after the company overview, or when asked about management quality, governance, insider activity, executive pay or capital allocation."
argument-hint: "TICKER (run folder must exist)"
---

# Management and governance (Phase 1c)

Output: `01_governance.md` (from `templates/01_governance.md`), `01_data/insider_transactions.csv` (from `templates/insider_transactions.csv`), and four calc files. It feeds report section 13, the red team and the risk section.

Scope discipline (CLAUDE.md rule 10): this is a check run every time, not a research project. Time-box it. Go deep only where an area is rated Watch or Red flag, or where it touches a critical factor (for example management guiding the factor we disagree on, or incentives paid on the metric we forecast differently).

Every area gets a rating:
- **OK**: nothing that changes forecast, value, risk or confidence.
- **Watch**: a specific concern, its trigger, and where it shows up (risk section, scenario, conviction).
- **Red flag**: it changes the call or the conviction now, and the report says how.

Rating language is ours (`OUR_ESTIMATE`); the facts beneath it are cited.

## Sources
- **DEF 14A proxy** (latest): `python3 tools/sec_edgar.py fetch TICKER --form "DEF 14A" --out <run>/01_data`.
- **Form 4 insider data:** the snapshot's `insider_transactions_recent`, cross-checked against SEC Form 4 filings for any trade that matters.
- **Guidance history:** 8-K Item 2.02 earnings releases (initial annual guide each year, and each update), past 3–5 years.
- **10-K:** Item 9A (controls), the auditor's report (opinion, critical audit matters, tenure), legal proceedings, related-party note, the non-GAAP reconciliation in releases.
- **Management and board news:** `01_company.md` hand-off 3 (from the news sweep).

Delegate the document reads to `er-filings-analyst` with the questions in each step. Delegate the guidance history to a second instance: it is long but mechanical.

## Step 1 — Guidance track record
- Build `calc/guidance_input.json`: for each of the last 3–5 years, the **initial** annual guide (from the first release of that year) and each **update**, with the reported actual on the **same basis** (adjusted vs GAAP, continuing operations, the same definition). If a definition changed, note it and score on the guide's own basis.
- Run:
  ```
  python3 tools/er_calc.py --save <run>/calc/guidance_track.json guidance-track --json <run>/calc/guidance_input.json
  ```
- Read: optimistic, accurate or conservative guider; raises and cuts in-year. It tells us how to weigh the current guide against consensus, which feeds Phase 3 and the anchor test.
- A company that gives no guidance: record "no guidance given", rate the area on communication quality, and skip the calc.

## Step 2 — Capital allocation
- From the cash-flow statements (`01_data/facts_*_annual.csv` and the 10-K for acquisitions and divestitures), 5 years where available. Add buyback share counts from the equity note to get the average price paid. List deals with price and the target's EBITDA at the deal (8-K or deck), and the profit they earn now where disclosed.
- Run:
  ```
  python3 tools/er_calc.py --save <run>/calc/capital_allocation.json capital-allocation --json <run>/calc/capital_allocation_input.json
  ```
- Judge against the company's ROIC vs WACC (`calc/roic_spread.json`, model cost of equity). Buying back stock above intrinsic value, or acquiring at multiples the returns don't support, is value-destroying however well it is described.

## Step 3 — Incentives (DEF 14A)
Ask `er-filings-analyst`:
- annual bonus metrics and weights, and their targets;
- long-term award metrics (PSU: TSR, ROIC, EPS, FCF), weights and vesting;
- adjustments the compensation committee may make to those metrics;
- CEO total pay, the say-on-pay vote result, and any clawback or ownership requirements.

Then judge alignment: is management paid on the metric the critical factor moves? Is it paid on adjusted EPS that it defines itself? Does it reward growth by acquisition without returns? A metric we cannot read is a gap, never a guess.

## Step 4 — Insider activity and ownership
- Build `01_data/insider_transactions.csv` (`date,name,role,type,shares,price,plan`) from the snapshot: `python3 tools/market_data.py insiders --snapshot <run>/01_data/snapshot_<T>.json`. Type is BUY / SELL / GIFT / EXERCISE / OTHER. The provider doesn't report 10b5-1 status, so fill `plan` (Y/N) from the Form 4 footnotes for every executive sale, and add trades older than the provider's list from SEC Form 4 if needed. Then:
  ```
  python3 tools/er_calc.py --save <run>/calc/insider_summary.json insider-summary --csv <run>/01_data/insider_transactions.csv --as-of <YYYY-MM-DD>
  ```
- Open-market buys, especially clusters, carry the most signal; planned sales carry the least. Note executives' ownership against their requirements. Never infer non-public information from trades (CLAUDE.md rule 8).

## Step 5 — Audit and accounting quality
- Run:
  ```
  python3 tools/er_calc.py --save <run>/calc/accounting_quality.json accounting-quality --facts <run>/01_data/facts_<T>_annual.csv --adj-eps <year:value,...>
  ```
  This gives cash conversion, accruals, SBC and the non-GAAP gap. SEC facts net income includes discontinued operations, so explain distortions such as disposal gains.
- From the 10-K: auditor and tenure; opinion and critical audit matters; material weaknesses (Item 9A); restatements; revenue-recognition or capitalisation changes; changes of CFO or chief accounting officer.

## Step 6 — Board, structure and team
- Board: independence share, CEO/chair split, classified board, dual-class or controlling holder, related-party transactions, average tenure, relevant expertise.
- Team: CEO and CFO tenure and background; departures in the last 2 years (`01_company.md` news).

## Step 7 — ESG, only where material
Name the ESG issues that are financially material for this industry (product safety, emissions, labour, data security…). Report only those that bear on the forecast, value or risk, with evidence. Otherwise write "not material to the thesis", with the reason. Third-party ESG scores are `THIRD_PARTY_VIEW`.

## Step 8 — Write `01_governance.md`
Fill the template:
- the rating table (eight areas, each OK / Watch / Red flag, finding, evidence, what it changes);
- details by area;
- gaps;
- hand-offs:
  1. risks and triggers for section 12;
  2. conviction effect;
  3. guidance weighting for Phase 3;
  4. items for the red team.

## Exit criterion
- All eight areas rated, each with evidence or a stated gap.
- Calc files saved: `guidance_track.json` (or "no guidance given" stated), `capital_allocation.json`, `insider_summary.json`, `accounting_quality.json`.
- The DEF 14A is cited.
- Validator check S19 passes.
