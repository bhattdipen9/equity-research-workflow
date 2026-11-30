# Decision brief — STRL

| Field | Value |
|---|---|
| Company / ticker / exchange | Sterling Infrastructure, Inc. / STRL / Nasdaq (single share class; SIC 1600 heavy construction other than building, 01_data/profile_STRL.json) |
| Research question & deliverable | Update and full re-run of the 2026-11-23 initiation with the complete workflow: after a ~73% fall from the June-2026 high, is consensus FY2027 still too high (margin, Texas/Georgia data-center policy, cash conversion), or does the price already discount it? Deliverable: REPORT.md (full 16-section report) |
| As-of date (UTC) and price (currency, close date, source) | 2026-11-27; USD 272.25, close of 2026-11-27 (Yahoo Finance via yfinance, retrieved 2026-11-28 05:54 UTC, 01_data/snapshot_STRL.json) |
| Investment horizon (default 12 months; course range 6–18) | 12 months (default) |
| Benchmark (relative-return default: broad index + sector proxy) | SPY (S&P 500); sector proxy XLI (Industrials) |
| Evaluated on relative or absolute return? | Relative (default) |
| Materiality threshold & rationale (default 10% of NTM EPS; 5% for fast money, ≥15% large long-only) | 10% of FY2027 consensus adjusted EPS (default); computed in Phase 2 (calc/materiality.json) |
| Status | provisional thesis on file (2026-11-23) → re-tested here; rating decided only in Phase 7 |
| Research basis | public-source-only (filings, company releases, public statistics, press and third-party research; no interviews, no proprietary data) |
| Time budget for this run (Parkinson's law) | One working session; depth on 1–4 critical factors |
| Prior thesis on file? (research/STRL/thesis_log.md) | Yes — 2026-11-23: PROVISIONAL, negative bias, no rated call; FY2027 adj EPS $24.77 vs consensus $27.90 (margin-led). This run is an update under er-thesis-monitor rules; the prior run folder is untouched. |

## Pre-commitment (written BEFORE research — confirmation-bias guard)
- I have NOT decided a rating. Prior lean: the 2026-11-23 run held a **negative bias** on FY2027 margins. That is a known anchoring risk for this run, so the prior view is treated as a hypothesis to be re-tested, not a conclusion; the red team receives the evidence, not the prior view.
- Since then: the price is $272.25 (prior run $281.34 intraday / $247.92 close); consensus FY2027 EPS is $27.90 (unchanged in level); no new filings. New in this run: the Excel model of record, industry, company and governance phases, and a 12-month news sweep.
- **What would make me positive:** evidence that FY2027 E-Infrastructure margins hold near the 9M-2026 level (≥22%) while unsigned awards ($2.0bn) convert on schedule; Texas/Georgia policy hitting 2028+ rather than 2027 starts; cash conversion normalising (Q4 operating cash flow restoring the receivables build).
- **What would make me negative:** continued E-Infrastructure margin compression toward CEC-like electrical margins; favourable estimate changes falling back; Texas executive-order scope covering projects already in backlog or LOI; signed backlog falling again in Q4.

## Data foundation (Phase 1)
**Market and consensus snapshot** (Yahoo Finance via yfinance, retrieved 2026-11-28 05:54 UTC; provider's definitions; consensus is ADJUSTED EPS):
| Item | Value |
|---|---|
| Last close | $272.25 (2026-11-27) |
| Market cap / EV (provider) | $8,304m / $8,300m |
| Shares outstanding (provider) / diluted weighted average Q3-26 (10-Q) | 30.50m / 31.071m [E27] — the filing figure is used |
| 52-week range | $236.00 – $1,005.68 [E324] |
| FY2026 (FY1) adj EPS consensus | $21.83 (n=9, $21.74–21.90); company guide $21.70–21.96 [E144] |
| FY2027 (FY2) adj EPS consensus | $27.90 (n=10, $26.14–30.38); 90-day trend from $25.28 (+10%); 7 up / 0 down revisions in 30 days [E33] |
| FY2027 revenue consensus | $5,768.7m (n=9, $5,168–6,282m) |
| Q4-26 EPS / revenue consensus | $4.85 (n=8) / $1,134.1m |
| Price targets / ratings | mean $679.88, median $665, range $565–834; 9 Buy/Strong Buy, 0 Hold/Sell |
| Short interest | 1.54m shares, 5.87% of float (provider date 2026-11-13), days-to-cover 1.37; prior month 1.27m |
| Ownership | institutions 86.2%, insiders 2.3% (provider) |
| Next earnings | Q4-26 release expected late Feb-2027 (FY2025 release was 2026-02-25); not yet dated by the company |

Provider quality flags (verbatim): "+1q: high-low spread 46% of mean — debated; investigate the high and low estimates' reasoning"; "0q: consensus revised +7.6% over 90 days — expectations are moving; identify what drove it"; "+1q: consensus revised +7.4% over 90 days — expectations are moving; identify what drove it"; "0y: consensus revised +8.6% over 90 days — expectations are moving; identify what drove it".

**Reported financials** (SEC XBRL, 01_data/facts_STRL_annual.csv; reconciled in the model of record, gate G3 PASS): FY2025 revenue $2,490.0m, operating income $405.9m, NI to Sterling $290.2m, diluted EPS $9.38, adjusted EPS $10.88 (bridge [E138]); 9M-2026 revenue $3,557.8m, operating income $663.9m, NI $466.7m, adjusted EPS $16.96 [E109][E137].

**Documents:** 10-K FY2025 (filed 2026-02-26); 10-Q Q3-2026 (filed 2026-10-29); Q3-26 release and deck (8-K 2026-10-28); DEF 14A (filed 2026-03-25); Q3-26 call transcript (Investing.com, free) [E312][E323][E326]; risk-factor diff 01_data/riskdiff_STRL.json [E143].

**Reconciliation checks:**
- Diluted shares: filing 31.071m (Q3-26 weighted) vs provider shares outstanding 30.50m — basic vs diluted definitions differ; filing used.
- Net debt: debt $95.3m (revolver; term loan repaid Q3) and cash $216.9m at 2026-09-30, but only $16.8m of cash is generally available ($200.1m sits in consolidated construction JVs) [E13][E16]. Non-controlling interests $47.0m. The deck's "net cash $122M" is management's figure.
- Market cap: provider $8,304m; key-data calculation in Phase 9 (calc/key_data.json).
- Fiscal year = calendar year. FY1 = FY2026 (ending 2026-12-31), FY2 = FY2027; NTM from 2026-11-27 ≈ FY2027.
- Corporate actions (24 months): RHB deconsolidated 2024-12-31 ($91.3m gain); Drake (Q1-25), CEC (2025-09-01), Stone Ridge (2026-06-01) acquisitions; non-GAAP definition widened Q1-25 [E134][E105][E135][E154].

**Health and red-flag review:**
| Area | Rating | Evidence |
|---|---|---|
| Liquidity / maturities | Watch — ~$1.4bn undrawn revolver to 2031, but generally available cash $16.8m and AR up from $501m to $1,226m in nine months | [E13][E16][E148] |
| Covenants / interest cover | OK — net leverage ≤3.50x covenant; net cash position | [E16] |
| Cash conversion | Watch — 9M CFO $427.1m vs NI incl. NCI $502.1m; contract liabilities fell from 96 to ~54 days of revenue | [E11][E12] |
| Accounting | Watch — favourable estimate changes $245.1m in 9M-26 (vs $124.3m); CEC profit no longer disclosed; backlog definition widened | [E23][E149][E140][E162] |
| Non-GAAP gap | OK — adjusted EPS adds back SBC, amortization, deal costs (~$2.5/share in FY2026 guide) | [E27][E137] |
| Governance (first look) | Watch — CEO selling plan (190k shares from 2026-12-23), CEO succession by end-2027, three CFO changes in 14 months; full review in 01_governance.md | [E26][E167][E174] |
| Litigation | OK — no pending proceedings expected to be material | [E332] |

**Relative performance** (01_data/relperf_STRL.json; price-only): the 6-month window 2026-05 → 2026-11 is STRL's second-largest underperformance vs SPY since 2011 (−67.2% relative), after 2014-08 → 2015-02 (−69.1%); the two largest outperformance windows were 2025-03 → 2025-09 (+152.0%) and 2025-12 → 2026-06 (+150.3%). The fall from the June-2026 high is explained in the news sweep: sector sell-off, Q2/Q3 margin and backlog reactions, and the 2026-11-04 Texas election [E318][E319][E334].
