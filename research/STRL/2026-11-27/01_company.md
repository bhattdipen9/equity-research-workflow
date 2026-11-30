# Company overview — STRL
As-of 2026-11-27. Sources: 10-K FY2025 (filed 2026-02-26), 10-Q Q3 2026 (filed 2026-10-29), earnings release and deck 2026-10-28 (8-K), Q3-26 call (Investing.com transcript), prior 10-Ks FY2021–FY2024, news sweep (01_data/news_log.csv, calc/news_coverage.json). Every figure cites [E#]. Units: $ thousands in tables unless marked $m/$bn.

## 1. Business model
- **What it sells.** Three segments of US contracting: E-Infrastructure Solutions (large-scale site development — excavation, grading, foundations, underground utilities — plus, since CEC in Sep-2025, mission-critical electrical and mechanical work, for data centers, semiconductor fabs, manufacturing and distribution); Transportation Solutions (highways, bridges, airports, rail, storm drainage for state DOTs and authorities); Building Solutions (residential concrete slab foundations for national homebuilders in Dallas-Fort Worth, Houston and Phoenix, plus commercial concrete and plumbing) [E108][E115].
- **How it makes money.** Project revenue recognised over time on a cost-to-cost basis; residential slabs at a point in time (jobs of two weeks or less, never in backlog). Contracts are lump sum, fixed-unit price or cost-reimbursable; substantially all YE2025 backlog was fixed-unit price or lump sum, so Sterling carries cost-overrun risk and keeps savings [E101][E102]. Contract-type revenue 9M-2026: lump sum 2,251,376; fixed-unit price 752,467; "Residential and Other" 553,938 (total 3,557,781) [E102]. "Residential and Other" now far exceeds residential end-market revenue (Q3-26: 292,560 vs 74,364) and "Other" is undefined [E103].
- **Cost structure.** Not disclosed by category (materials, labour, subcontract, equipment); no self-perform share [E104]. Labour-heavy and project-based; ~7,000 employees at Q3-26 (MGMT) vs ~4,400 at YE2025 [E127][E128].
- **What this changes:** risk — fixed-price contracts plus a fast-growing, newly acquired electrical business make margin the key sensitivity; confidence — the cost mix is opaque, so margin forecasting relies on segment history.

## 2. Segments
| Segment | What it sells | Main customers | Revenue FY2025 | % of total | Segment op. income / margin FY2025 | 9M 2026 revenue (9M 2025) |
|---|---|---|---|---|---|---|
| E-Infrastructure | Site development; electrical (CEC) | Hyperscalers, colocation, semis, manufacturers | 1,466,777 | 58.9% | 346,041 / 23.6% | 2,805,472 (945,775) |
| Transportation | Heavy highway, aviation, rail | State DOTs, authorities | 640,674 | 25.7% | 77,810 / 12.1% | 454,779 (487,948) |
| Building | Residential slabs; commercial concrete; plumbing | National homebuilders | 382,598 | 15.4% | 39,067 / 10.2% | 297,530 (300,713) |
| **Total** | | | **2,490,049** | 100% | **462,918** | **3,557,781 (1,734,436)** |
Revenue shares from calc/mix_check.json; FY2025 segment margins from the model of record (calc/model_export.json) and the 10-Q MD&A [E108][E109][E110][E111][E112].

Segment-profit definition: segment gross profit − segment G&A − intangible amortization + other operating income (incl. RHB equity income in Transportation). Corporate G&A, acquisition-related costs and earn-out sit below the segments; earn-outs were moved out of segment profit in the FY2025 10-K [E108][E142]. Reconciliation to consolidated operating income: FY2025 segments 462,918 − corporate G&A 49,406 − acquisition costs 8,327 + earn-out income 731 = 405,916; 9M-2026 segments 732,661 − 45,210 − 16,071 − 7,463 = 663,917 [E108][E109]. Adds up: calc/mix_check.json "Operating income FY2025", "Operating income 9M 2026", "Segment revenue FY2025", "Segment revenue 9M 2026" (all PASS).

Margin trend (10-Q MD&A): E-Infrastructure 22.6% Q3-26 vs 25.6% Q3-25 (9M 22.8% vs 25.1%); Transportation 18.3% vs 14.3% (9M 16.1% vs 12.6%); Building 5.9% vs 10.6% (9M 6.8% vs 11.0%) [E110][E111][E112]. Management attributes the E-Infrastructure decline to the lower-margin CEC mix [E2][E218].

**What this changes:** forecast — E-Infrastructure is 78.9% of 9M-2026 revenue and its segment income equals 96.3% of consolidated operating income (calc/mix_check.json), so FY2027 EPS is essentially an E-Infrastructure margin × revenue call; Building and Transportation are non-factors at the group level unless they swing by >$100m pre-tax.

## 3. Revenue mix
| By end market (10-K/10-Q Note 4) | FY2025 | 9M 2026 | By geography (destination) | Share |
|---|---|---|---|---|
| E-Infrastructure (not split further) | 1,466,777 | 2,805,472 | United States | 100% |
| Heavy Highway | 425,595 | 318,587 | Revenue by state | not disclosed |
| Aviation | 62,716 | 68,458 | | |
| Other Services (Transportation) | 152,363 | 67,734 | | |
| Residential | 319,547 | 242,889 | | |
| Commercial | 63,051 | 54,641 | | |
| **Total** | **2,490,049** | **3,557,781** | | |
Sources [E115][E116][E117]; adds up: calc/mix_check.json "End-market revenue FY2025", "End-market revenue 9M 2026", "Contract-type revenue 9M 2026" (PASS).

- **E-Infrastructure end-market split (data center vs manufacturing vs distribution) is not disclosed** as revenue [E113]. Management-only figure: mission-critical (data center, manufacturing, semiconductor) was 84% of E-Infrastructure backlog at YE2025, 92% at Q2-26 and "approximately 95%" of a wider base (signed backlog + unsigned awards + next phases) at Q3-26 — not like-for-like (MGMT) [E114][E9].
- **Regions** (10-K Item 1): E-Infrastructure site development in the Southeast, Northeast, Mid-Atlantic and Rocky Mountain; CEC in Texas, Rocky Mountain, Southwest and Southeast; Stone Ridge in Idaho, Oregon, North Dakota, Washington and Texas; Transportation in Utah, Arizona, Colorado, Nevada, Texas and the Pacific Islands; Building in DFW, Houston and Phoenix [E86][E136].
- **Customer type:** public vs private split not disclosed; Transportation customers are state DOTs and authorities, E-Infrastructure customers are "large, blue-chip end users" [E117].

**What this changes:** confidence — the data-center share is a management backlog figure, not a revenue figure; Texas exposure (CEC, Stone Ridge, Building) is material but unquantified. This is a gap for the policy factor (Phase 2).

## 4. Concentration and backlog
- **Customers ≥10% of revenue or receivables:** none in 2023–2025 [E117]. Top four customers: E-Infrastructure 27% of segment revenue (2025; 31% 2024, 40% 2023); Transportation top four DOTs 58% (47%, 50%); Building top four 45% (36%, 42%) [E118]. No hyperscaler or backlog-concentration figure is disclosed; risk factors say one customer may be a significant share of backlog [E119].
- **Supplier dependence:** materials from "a broad network of sources"; bonding primarily through Travelers; no named critical supplier [E279].
- **Backlog / RPO:**
| | 2026-09-30 | 2025-12-31 | 2025-09-30 |
|---|---|---|---|
| RPO (E-Infra / Transportation / Building) | 4,048,816 (3,050,076 / 963,725 / 35,015) | 3,010,942 | 2,575,370 |
| Backlog (RPO + MSA orders) | $4.14bn (incl. $94.1m MSA) | $3.01bn | $2.58bn |
| Unsigned awards | $2.00bn | $300.7m | $868.8m |
| Combined backlog | $6.14bn | $3.31bn | $3.44bn |
| RPO expected within 12 months | ~72% | ~64% | ~70% |
| Gross margin in backlog | not disclosed | 17.8% | 18.0% |
Sources [E120][E123][E124][E126]. RPO adds up: calc/mix_check.json "RPO by segment Q3 2026" (PASS).
- **Definition changes:** from Q2-26 backlog includes estimated MSA orders (non-GAAP; customers not committed to volumes) [E121][E162]; the RPO note dropped its sentence excluding MSA and certain non-fixed-price work (scope change unexplained) [E122]; unsigned awards now include CEC letters of intent, wider than the 10-K's "apparent low bidder" wording [E125][E6]. Signed backlog fell from $4.33bn (Q2) to $4.14bn (Q3); book-to-burn 0.9x signed [E3][E4][E313].
- **What this changes:** forecast — next-12-month revenue cover is high (~72% of $4.05bn RPO), so FY2027 revenue risk sits in the conversion of $2.0bn unsigned awards (much of it Texas CEC LOIs) rather than in signed work; risk — margin in backlog is no longer disclosed.

## 5. Footprint and people
~4,400 employees at YE2025 (1,200 salaried, 3,200 hourly; union share ~4% vs ~20% at YE2024, reason not given) and ~7,000 at Q3-26 (MGMT) [E127][E128]. ~440 projects underway (Q3-26 deck) [E128]. Principal properties: HQ The Woodlands TX; E-Infrastructure sites in Kennesaw/Austell GA, Irving TX, Flanders NJ; Draper UT; Phoenix AZ; Denton/Wylie TX. CEC leased a 379,009 sq ft prefabrication hub in Grand Prairie TX (Mar-2026) [E337]. No equipment unit count; gross construction and transportation equipment 581,065 at Q3-26 vs 460,223 at YE2025 [E129]. "We rely heavily on immigrant labor" (10-K risk factor) [E143].

## 6. Portfolio history (5 years)
| Year | Transaction | Value | Source |
|---|---|---|---|
| 2021-12 | Petillo (NJ site development) acquired | $204.6m total (2021E revenue ~$212m, op. income ~$29m, MGMT) | [E130][E131] |
| 2022-11 | Myers & Sons 50% stake sold (low-bid exit, California) | $18m | [E132] |
| 2022-12 | CCS (Arizona slabs) acquired | ~$21m | [E130] |
| 2023-11 | PPG (plumbing) acquired | ~$57m | [E133] |
| 2024-12 | RHB deconsolidated (equity method); Texas low-bid highway wind-down announced early 2025 | $91.3m non-cash gain | [E134] |
| 2025-Q1 | Drake Concrete (DFW slabs) acquired | $25m + earn-out | [E130] |
| 2025-09 | CEC Facilities Group (Texas electrical/mechanical) acquired | $561.6m incl. $39.2m earn-out FV (cap $80m); 2025E EBITDA $51–54m (MGMT) | [E105][E106] |
| 2026-06 | Stone Ridge Contracting (Idaho/PNW site development) acquired | $178.1m incl. $9.8m earn-out FV (cap $15m); FY2026E revenue $180–200m (MGMT) | [E135][E136] |
Plateau Excavation (Georgia site development; the base of E-Infrastructure) was acquired in 2019 for $427.5m [E130].

## 7. KPIs management uses
- Reported: backlog, unsigned awards, combined backlog, book-to-burn; segment gross profit and operating income; adjusted EPS, adjusted net income, adjusted EBITDA (also used for incentive pay); organic growth (~70% in Q3-26, MGMT); mission-critical share of E-Infrastructure backlog [E137][E20][E114].
- **Added in 2026:** MSA orders in backlog; "Next Phases in Design" (~$1.7bn); "Total Scoped Work" (~$8bn); CEC standalone revenue in releases [E6][E125].
- **Dropped:** gross margin in backlog (last 17.8% at YE2025); CEC revenue and operating-income contribution from the Q3-26 10-Q (Q1 $156.1m / $12.3m; Q2 $239.9m / $25.2m); the 10-K's numeric margin benchmarks [E126][E140][E22][E141].
- **Adjusted EPS bridge (9M-2026):** GAAP NI to Sterling 466,728 + SBC 26,796 + amortization 28,581 + acquisition costs 16,071 + earn-out 7,463 + debt extinguishment 1,265 − tax 19,472 = adjusted NI 527,432 ($16.96 per diluted share) [E137]; adds up: calc/mix_check.json "Adjusted NI bridge 9M 2026" (PASS).
- **Non-GAAP definition** widened from Q1-2025 to add back SBC, intangible amortization and earn-outs; FY2024 adjusted EPS restated from $6.10 to $7.09 [E139][E154].

## 8. What changed vs the prior 10-K
- Segments unchanged; earn-outs moved below segment profit (FY2024 Building OI recast 49,083 → 53,839) [E142].
- Item 1A (01_data/riskdiff_STRL.json): new risk factors on government permits and approvals (including customers' permits), data privacy, AI and immigration-law changes; "all" outdoor work became "a significant portion"; removed the list of unionised states and materials-delay language [E143].
- Backlog and RPO definitions widened in 2026 (section 4).

## 9. Recent developments (12 months; calc/news_coverage.json)
Independent groups: 28 (target 8). Topics declared "searched, none found": none (every topic has at least 4 groups). Tier mix: 14 filing/regulator groups, 2 company, 1 wire, 1 trade, 10 other media.
### Deals
- 2026-07-02 New $1.5bn revolver to 2031; $285m term loan repaid — 8-K, tier 1 [E304][E305]
- 2026-06-09 Stone Ridge acquisition closed (dated 2026-06-01 in the 10-Q) — 8-K, tier 1 [E301][E303]
- 2026-05-12 New S-3 shelf; no current offering plan stated — SEC, tier 1 [E306]
- 2026 9M buybacks $107.3m under the $400m programme; $267.1m left — 10-Q, tier 1 [E307][E17]
### Customers and contracts
- 2026-10-28 Signed backlog $4.14bn (down from $4.33bn); combined $6.14bn incl. $2.00bn unsigned — release, tier 1 [E313]
- 2026-08-04 CEO warned Q3 awards could be softer and backlog could dip sequentially — call transcript, tier 5 [E312]
- 2026-05-04 Q1 backlog $3.80bn, book-to-burn 2.1x — release, tier 2 [E310]
- 2026-02-19 Snowcap Research short report (VIEW) disputing data-center exposure and margin quality — tier 5 [E309]
- 2026-11-27 Unverified report of a hyperscale site-development award (no company confirmation; not used) — tier 5 [E315]
### Management and board
- 2026-10-28 FY2026 guidance raised a third time (revenue $4.63–4.73bn; adj EPS $21.70–21.96) — 8-K, tier 1 [E325]
- 2026-10-05 Katherine Hargis appointed General Counsel; Mark Wolf retired — 8-K, tier 1 [E330][E329]
- 2026-09-23 CEO adopted a 10b5-1 plan to sell 190k shares from 2026-12-23 — 10-Q, tier 1 [E331]
- 2026-05-20 CEO employment extended to 2027-12-31 with an award tied to onboarding his successor — 8-K, tier 1 [E327]
- 2026-05-07 AGM: all eight directors re-elected — 8-K, tier 1 [E328]
### Legal and regulatory
- 2026-11-04 Shares fell ~14–21% intraday after the Texas governor-elect (who pledged a data-center moratorium) won — media, tier 5 [E334][E335]
- 2026-10-29 CEO: "confusion in the system" over Texas data-center water permits; expected clarity after the election — call, tier 5 [E333]
- 2026-09-30 No pending legal proceedings expected to be material — 10-Q, tier 1 [E332]
### Operations
- 2026-10-28 Q3 revenue $1.56bn (+127%, ~70% organic); E-Infrastructure margin 22.6% — 8-K, tier 1 [E340]
- 2026-10-29 Only $16.8m of $216.9m cash generally available; $200.1m in construction JVs — 10-Q, tier 1 [E341]
- 2026-10-29 Electricians are the tightest constraint; ~80 hires a week in Texas — call, tier 5 [E339][E342]
- 2026-03-24 CEC leased a 379k sq ft prefab hub in Grand Prairie TX — tier 5 [E337]

## 10. Gaps
- E-Infrastructure revenue by end market (data center vs manufacturing vs distribution), by state, and by customer — not disclosed; closes only with company disclosure or live sources.
- CEC profit since Q3-26 and the core site-development margin excluding CEC — no longer disclosed [E140].
- Gross margin in backlog for 2026 — dropped KPI [E126].
- Definition of "Other" in the "Residential and Other" contract-type line [E103].
- Cost structure by category and self-perform share [E104].

## 11. Hand-offs
1. **Segment map for Phase 1b:** E-Infrastructure (79% of 9M-26 revenue) → US data-center / mission-critical site development and electrical contracting; Transportation (13%) → US public highway and aviation construction in the Mountain West; Building (8%) → residential slab foundations in Texas and Phoenix.
2. **Candidate factors for HELP-E:** FY2027 E-Infrastructure margin (CEC mix, estimate-change releases, labour); conversion of $2.0bn unsigned awards / Texas policy; cash conversion (receivables, contract liabilities) — balance-sheet, not EPS; FY2027 Building and Transportation volumes (likely non-factors).
3. **For report section 13:** CEO succession by end-2027 and CEO 10b5-1 plan; GC change; three CFO changes in 14 months; no material litigation.
4. **Concentration and backlog facts for the model and risks:** no 10% customer but top-four E-Infrastructure customers 27%; ~72% of $4.05bn RPO due in 12 months; unsigned awards $2.0bn; backlog definition widened twice in 2026.
