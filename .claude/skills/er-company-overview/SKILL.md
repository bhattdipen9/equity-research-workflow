---
name: er-company-overview
description: "Phase 1a of equity research: the company overview. Builds a sourced, arithmetic-checked picture of what the company sells, how it makes money, its segments, revenue mix by product, end market, geography and customer, concentration, backlog, footprint, portfolio history, management KPIs and what changed since the prior 10-K, from the latest 10-K, 10-Q, earnings release, call transcript and investor presentation, plus a 12-month news sweep from credible sources counted by independent groups. Use in every full research run after the data foundation, or when asked for a company overview, business description, segment or revenue-mix analysis, or recent news on a stock."
argument-hint: "TICKER (run folder must exist)"
---

# Company overview (Phase 1a)

Output: `01_company.md` (from `templates/01_company.md`) and `01_data/news_log.csv` (from `templates/news_log.csv`). It feeds report section 5, gives Phase 1b its segment map, and gives section 13 (management and governance) its leadership and legal news.

The course this workflow comes from warns that description is not an edge, so keep this **factual, complete and short**. Its job is that a reader knows exactly what the company is, with every figure sourced and every breakdown adding up. Every section ends with "What this changes": forecast, value, risk or confidence, or "no change".

## Sources, in order of authority
| Tier | Source | Log as |
|---|---|---|
| 1 | Latest 10-K (Item 1, Item 2, segment note, revenue-disaggregation note, major-customer note, RPO/backlog), latest 10-Q, the prior 10-K for changes, 8-Ks (deals, leadership), regulators | `FILING`, `FACT` |
| 2 | Earnings release, call transcript (prepared remarks and Q&A), investor presentation, investor day | `MGMT`, `MGMT_CLAIM` (KPIs that appear only here are management's figures, and the text says so) |
| 3 | Wire services and major outlets (Reuters, AP, Bloomberg, WSJ, FT, CNBC, Barron's), free pages only | `MEDIA`, `FACT` or `THIRD_PARTY_VIEW` |
| 4 | Trade press and industry bodies | `MEDIA` |
| 5 | Other media | `MEDIA`, used only when nothing better exists |

**Filings win every conflict.** A news or presentation figure never replaces a filed one; show both if they differ, and say which is used. Nothing behind a login or paywall.

## Step 1 — Filings and company documents
Locate them with `sec_edgar.py filings` / `fetch` (into `01_data/`). Delegate long reads to `er-filings-analyst` with these questions (one agent can take them all):
1. **Business model:** what it sells; how it makes money (product vs service, recurring vs one-off, pricing model, channel: direct, distributors, contractors); cost structure (materials, labour, fixed vs variable).
2. **Segments:** each reportable segment's revenue and segment profit for the last FY and the latest YTD, with the segment-profit definition.
3. **Revenue mix:** by product line, end market or vertical, geography (destination basis stated) and customer type, from the revenue-disaggregation note or MD&A. Latest FY and YTD.
4. **Concentration:** customers above 10% of revenue or receivables (the major-customer note and risk factors), supplier dependence.
5. **Backlog / RPO:** amount, definition, the share expected within 12 months, changes in definition.
6. **Footprint:** plants, distribution sites, countries, employees, union share where disclosed.
7. **Portfolio history:** acquisitions, disposals and spin-offs over 5 years with price, date and what was bought.
8. **KPIs management uses:** in the 10-K, the release and the deck; any added or dropped since the prior year.
9. **What changed vs the prior 10-K:** segment changes, new risk factors (`riskdiff`), definition changes.

## Step 2 — Check the arithmetic
Every breakdown table must add up to its total, so missing segments, total-vs-segment confusion and period mismatches show up:
```
python3 tools/er_calc.py --save <run>/calc/mix_check.json mix-check --json <run>/calc/mix_check_input.json
```
- Value tables carry their reported total and any reconciling items (eliminations, corporate, other). Percentage tables must sum to 100.
- State the period and the source of each table.
- A FAIL is fixed at the source, never by adjusting a row to force the total.

## Step 3 — News sweep (last 12 months)
Spawn the `er-news-scanner` agent with the company name, ticker, the as-of date and the run folder. It fills `01_data/news_log.csv`: one row per article, with `independence_group` so syndicated copies of one story count once. The rows also go to `04_evidence_log.csv` (`critical_factor=COMPANY`).

Required topics, each covered or declared "searched, none found":
- `deals`: acquisitions, disposals, JVs, financing;
- `customers_contracts`: wins, losses, major contracts, pricing actions;
- `management`: executive and board changes, guidance changes;
- `legal_regulatory`: litigation, investigations, recalls, regulation aimed at the company;
- `operations`: capacity, plants, products, supply problems, cyber incidents.

Then:
```
python3 tools/er_calc.py --save <run>/calc/news_coverage.json news-coverage --csv <run>/01_data/news_log.csv --as-of <YYYY-MM-DD> [--none-found legal_regulatory] [--min-groups 8]
```
- The target is **at least 8 independent groups** across the five topics. For a thinly covered company, lower `--min-groups` to what exists and write the reason in `01_company.md`. Never pad with weak or duplicate sources.
- `--none-found` is only for topics actually searched (the agent lists its queries).
- Fix flags about stale items, low tiers or company-release dominance where possible; otherwise state them.

## Step 4 — Write `01_company.md`
Fill every template section from Steps 1–3, citing `[E#]` for every figure. The segment and mix tables reproduce `calc/mix_check.json`. Recent developments are grouped by topic, newest first, one line each, with tier and date. The hand-offs:
1. Segment map → Phase 1b (industry definition per segment).
2. Items that could move EPS → HELP-E candidates for Phase 2.
3. Management, board and legal items → report section 13.
4. Concentration and backlog facts → model drivers and risks.

## Exit criterion
- All template sections are filled or the gap is written down.
- `calc/mix_check.json` is PASS.
- `calc/news_coverage.json` is PASS, or the lowered minimum is justified in the file.
- Every `[E#]` resolves to the evidence log.
- Validator check S18 passes.
