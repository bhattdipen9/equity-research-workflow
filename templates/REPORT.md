# {Company} ({TICKER}): {View} — {the insight as a claim, ≤12 words}

As-of: {YYYY-MM-DD HH:MM UTC}
Price: {currency} {last close} ({close date}, {provider})
Consensus source: {provider, retrieval time, periods, n analysts}
Horizon: {12 months}  ·  Benchmark: {index}
View: {Buy/Outperform | Sell/Underperform | Hold | No-call | Provisional}  ·  Conviction: {high/modest/low}
Research basis: {public-source-only | includes live sources: roles}
Format: full research report (16 sections)
Not investment advice; research output for the user's own evaluation.

---

# Front page

## 1. Our view (Conclusion)
{Bold first sentence: the view on {Company} ({TICKER}) and the one reason. Then three short paragraphs, each opening with a bold label: **Why we differ.** · **Why we {rate / do not rate} the stock.** · **What to watch.** State each number once here; later sections refer back instead of repeating it.}

| Item | Value |
|---|---|
| Rating | {view; for a no-call, the gate that failed in plain words} |
| Price target | {$X (Y% vs price), or "None issued" + base value and range, whole dollars} |
| Current price | {$ and close date} |
| Conviction | {level} |
| Next test | {catalyst and date} |

## 2. Key data
{One sentence on definitions (net debt, EV). Table from calc/key_data.json; every row has a value or "gap: …".}

| Item | Value | Source / basis |
|---|---|---|
| Ticker / exchange | | |
| Sector / industry | | |
| Market cap | | price × diluted shares |
| Diluted shares | | |
| 52-week range | | |
| Average daily volume | | period stated |
| Dividend yield | | |
| Net debt | | date and components |
| Enterprise value | | definition |
| Short interest | | settlement date |
| Fiscal year | | FY1 / FY2 / NTM mapping |

## 3. Estimates
{One sentence: where we sit against consensus. Table from calc/estimates.json; missing consensus is a visible gap.}

| {currency}m except per share | {FY0}A | {FY1}E ours | {FY1} consensus | {FY2}E ours | {FY2} consensus | {FY3}E ours | {FY3} consensus |
|---|---|---|---|---|---|---|---|
| Revenue | | | | | | | |
| Ours vs consensus | | | | | | | |
| EBITDA | | | | | | | |
| EPS ({adjusted/GAAP}) | | | | | | | |
| Ours vs consensus | | | | | | | |
| P/E | | | | | | | |
| EV/EBITDA | | | | | | | |

## 4. Investment summary
{"Our argument runs in N steps." then a numbered list, each step a bold claim plus one or two sentences of support.}

### Key debates
{Two or three questions the market is arguing about. For each: **Debate N: {question}?** **Our answer:** {one sentence}, then the decisive evidence in one or two sentences and a pointer ("Section 6").}

### Where we differ from consensus
{One table only: the forecast lines that differ (consensus, ours, difference, EPS effect, cause), then the FaVeS verdict in one sentence: forecast / valuation / sentiment, material or not.}

---

# Body

## 5. Company overview
{Bold one-sentence conclusion. What it does and how it makes money; segment table with the total; customers and concentration; backlog; disclosure changes that matter. Acquisition history and the news list go to the appendix.}

## 6. Investment thesis: the evidence
{Bold one-sentence conclusion: the factor(s) that decide the view.}
### How much it matters
{The materiality threshold in plain words; the size of our difference against it (Quantifying the difference).}
### {Debate 1 / factor 1, as a plain-English title}
**How it works.** · **What consensus assumes.** · **What we assume.** · **Evidence for our view.** (bullets, independent sources first, each with [E#]) · **Evidence against our view.** (shown in full) · **Our verdict.** (grade and what would prove us wrong)
### Factors we set aside
| Item | Why it is not a critical factor |
|---|---|

## 7. Industry and competition
{Bold conclusion. Market, size and growth; share and concentration; returns on capital; one-sentence summary of the competitive forces (full Five Forces table in the appendix); moat; the outside influence that matters.}

## 8. Forecasts and financial analysis
{Bold conclusion. Paste the tables from calc/report_tables.md (tools/report_tables.py); never retype them.}
### Segment forecasts
### Financial summary
### Quarterly estimates
{Our next quarters against consensus, when calc/quarterly_input.json exists; otherwise a one-line gap.}
### Cash flow and balance sheet
### Our numbers vs guidance
{Our view first, then guidance.}

## 9. Valuation and price target
{Bold conclusion with the value or target. **Method.** · **Base value** (one sentence of math) · **What the price already assumes** (reverse DCF; Street ratings and targets) · **History.** · **Peers** (why a discount or premium, by peer) · **DCF cross-check** with the sensitivity grid · **EPS × multiple grid**. Technical conversions go to the methodology appendix.}

## 10. Scenarios
{Bold conclusion: the range and the skew. Numeric table; the assumptions as one bullet per case below it.}

| Scenario | EPS | Multiple | Value | vs price |
|---|---|---|---|---|
| Downside | | | | |
| Base | | | | |
| Upside | | | | |

## 11. Catalysts
{Bold conclusion. Table of events; then one list, "What would change our view" (used again by Section 12 by reference, never repeated).}

## 12. Risks: what could go wrong
{Conviction and why. Risks specific to the critical factors, grouped under bold labels. **The case against us** (two to four sentences: the strongest opposing argument and what we changed because of it; the full review stays in 09_red_team.md).}

## 13. Management and governance
{Bold conclusion. Key people table (name, role, in role since, shares held) and ownership (top holders, institutional %), then the eight-area ratings table from 01_governance.md.}

| Area | Rating | Finding | Evidence |
|---|---|---|---|
| Guidance track record | | | |
| Capital allocation | | | |
| Incentives | | | |
| Insider activity and ownership | | | |
| Audit and accounting | | | |
| Board and structure | | | |
| Management team | | | |
| ESG | | | |

## 14. Financial statements
{One sentence on basis. Paste calc/statements.md (model_bridge.py statements); drop rows that are zero in every year.}
### Income statement
### Balance sheet
### Cash flow statement

---

# Back matter

## 15. Appendices
### Appendix A — Comparable companies
### Appendix B — Segment history
### Appendix C — Competitive forces
### Appendix D — Company history and recent news
### Appendix E — Methodology and data notes
{Multiple conversions, invariance check, data providers and their basis, unit conventions.}
### Appendix F — Key terms
### Appendix G — Open gaps and questions for contacts (for the author)
{Kept in REPORT.md; tools/company_report.py leaves "(for the author)" sections out of the client report.}

## 16. Disclosures
- **Nature of this document.** Independent research prepared with an AI-assisted workflow for the user's own evaluation. It is not sell-side research, not a solicitation and not personalised investment advice. No trades or orders are implied.
- **Analyst certification.** No registered research analyst has certified this report. {State whose views these are.}
- **Ratings distribution and price-target history.** {None: this workflow does not maintain a rated coverage universe. If prior calls exist in research/<TICKER>/thesis_log.md, list their dates, ratings and targets.}
- **Conflicts.** {Relationships with the company, if any. Personal holdings are stated or the reader is told to ask.}
- **Information.** Public sources only unless LIVE sources are listed. No material non-public information was sought or used.
- **Data limitations.** {Providers, their status, retrieval dates; licensed data (e.g. S&P Capital IQ) is for the user's own use.}

## References
{Primary documents; every [E#] resolves in 04_evidence_log.csv. The PDF and Word exports turn [E#] and workings files into numbered footnotes.}
