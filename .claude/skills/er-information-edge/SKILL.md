---
name: er-information-edge
description: "Phase 4 of equity research, the differentiating step. Generates and tests information-asymmetry hypotheses on each critical-factor assumption, using the ASPIRE framework, underused public sources (filing footnotes and deltas, supply-chain read-across, government and regulatory data, digital exhaust, transcript forensics, proxy statements), and interview guides for live sources the user can contact. Use when the goal is an insight consensus does not have, or when asked to \"find the edge\" or \"what is the market missing\"."
---

# Information edge (ASPIRE + asymmetry engine)

Alpha requires information or interpretation the market does not have. Widely read sources (calls, headline filings, management meetings) create **no** asymmetry by themselves. The edge comes from:
1. **underused data** that bears on a critical-factor assumption,
2. **better analysis** of public data (quantified telegraphs, read-across, base rates), and
3. **live sources** the user can reach.

Fill `05_insight_plan.md` and `04_evidence_log.csv`.

## A — Assumptions (gate)
Do not search until every critical factor has 2 or more neutral assumptions (from `02_critical_factors.md` §5). Each search must serve a named assumption. Drop anything that does not.

## S — Sources: the asymmetry source catalogue
For each assumption, pick the sources most likely to yield a **quantified** data point. Prefer the less-used ones (lower rows).

| # | Source family | Examples / how to access | Creates asymmetry when… | Doesn't when… |
|---|---|---|---|---|
| 1 | Filing **deltas** | `sec_edgar.py riskdiff`; MD&A wording vs. prior period; KPIs added or dropped; segment re-casts | new or removed language ties to a critical factor; a KPI quietly disappears | the edit is boilerplate |
| 2 | Filing **footnotes** | purchase obligations and commitments (Apple's commitments tracked next-quarter revenue at a 98% correlation); RPO/backlog; deferred revenue and contract liabilities; customer concentration; inventory/receivable days; warranty reserves; capitalised costs; pension assumptions; lease commitments; non-GAAP bridge drift; auditor notes | the footnote leads the P&L line consensus models; you quantify it against the magic number | it is already widely tracked by the sell side |
| 3 | **Transcript forensics** | Q&A over the last 4–8 calls: topics analysts keep asking about (this is the consensus mindset); questions dodged; changes in hedging language; guidance phrasing | management avoids a factor consensus assumes is fine | it is one-off tone noise |
| 4 | **Supply-chain read-across** | customers', suppliers' and competitors' filings, calls and press releases (10-K "major customer" disclosures, supplier capex, competitor pricing commentary); private competitors via trade press | another firm's data quantifies our company's volume or price before it reports | the read-across is already standard sell-side practice |
| 5 | **Government / regulatory data** | Census trade and import data; BLS wages and employment by industry; EIA/USDA; FDA approvals, warnings and adverse events; FAA/DOT stats; NHTSA recalls and complaints; CFPB complaints; state insurance rate filings; utility rate cases; procurement (USAspending, SAM.gov); court dockets (CourtListener); patents (Google Patents/USPTO); FCC; permits | it is granular, timely and mapped to the company's segment | it is aggregate macro (cannot be a critical factor) |
| 6 | **Digital exhaust (free)** | Google Trends; app-store ranks; job postings (careers pages, counts by function or location); Wayback Machine snapshots of price lists and store locators (price changes, unit counts over time); product review counts and ratings; web-traffic estimates; GitHub activity; forums | a validated correlation with the critical-factor line exists (test it on history) | there is no proven link (search interest ≠ revenue); paid panels already sell it widely |
| 7 | **Ownership / incentives** | Form 4 insiders; 13F/13D changes; DEF 14A comp-plan metrics and targets | incentives contradict the stated strategy, or insiders sell into a "buy" narrative | it is routine 10b5-1 selling |
| 8 | **Credit signals** | bond yields and spreads, ratings actions, covenant amendments in 8-Ks | credit diverges from the equity narrative | spreads are illiquid or stale |
| 9 | **Industry bodies and experts' public output** | trade associations' statistics, trade journals, conference agendas and slides, consultants' public reports, academic papers (SSRN) | a specialist publishes data or forecasts the Street doesn't cite | they are sector cheerleaders without data |
| 10 | **Analytical edge** | quantify a disclosed headwind or tailwind consensus has only part-haircut; reverse-DCF gap vs. reference class; magic-number-sized gaps | the arithmetic shows a gap at least the materiality threshold | it is the same arithmetic everyone does |

Delegation:
- **Filing work** (rows 1–3, 7): send to the `er-filings-analyst` agent.
- **Web evidence** (rows 4–6, 8–9): send to the `er-evidence-hunter` agent.
- Run one agent per assumption, in parallel.
- Brief each agent with: the assumption, the consensus view on it, the source rows to try, and the evidence-log schema.
- **Never** tell an agent which answer you hope for.

## Testing hypotheses (no untested "insights")
For each hypothesis, record:
- data → mechanism → P&L line → size vs. magic number (`er_calc.py materiality --items`) → our estimate vs. consensus;
- the **test performed** (e.g. the correlation of the proxy with the reported line over N periods, or a triangulation across 2 or more independent groups);
- the **result**: supports, contradicts, or inconclusive;
- the **decay condition** (when the market learns it, e.g. the next 10-Q or an industry data release);
- a **grade**:
  - *Differentiated synthesis*: quantified, independent, not in consensus.
  - *Consensus-confirming*.
  - *Inconclusive*.

Be explicit that public-data insight is rarely proprietary.

Independence rule: syndicated or repeated stories from one origin form **one** independence group. Management statements never count as independent validation.

## P — Prepare live-source interview guides (for the user to run)
Roles, from the course's source table:
- private competitors;
- customers and suppliers (private preferred);
- former employees (not current ones);
- industry consultants and experts outside expert networks;
- association executives;
- specialised journalists and bloggers;
- government staff;
- buy-side and sell-side peers (for expectations).

Find names from public bylines, conference speaker lists, association boards and paper authors. Record **roles and where to find names**. Do not compile personal contact dossiers.

Build each guide as follows:
- **WIIFT**: why the person would help.
- **Opening**: name and firm, role, referral if any; "Can you help me, or do you know someone who can?"; not selling, not quoting.
- **ICE questions**: specific parameters, calming framing, enticing; neutral and never leading ("Do you agree pricing rises?" is banned).
  - About 10 questions per 30 minutes.
  - Easiest first.
  - Every question serves an assumption and states which answer would change the forecast.
  - Never ask anything answerable from public documents.
- **Compliance**: never ask for non-public company-specific financials or guidance changes, and never target current employees.
- **Close**: ask for a referral and get agreement to a follow-up.

Rank the 3–5 highest-value questions overall. These go in the final summary to the user.

## R / E — Responses
When the user reports conversations, log each as `source_type=LIVE`, with role (not name if they prefer), date and finding. Re-score EPIC I and C and the evidence count. Drop sources that cannot speak to the critical factors.

## Exit criterion
For every critical-factor assumption:
- at least one tested hypothesis with logged evidence, including at least one search for **contradicting** evidence;
- a grade;
- an interview guide drafted.

A critical factor with no evidence beyond management or consensus-confirming material downgrades the eventual conviction.
