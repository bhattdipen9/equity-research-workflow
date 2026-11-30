# Industry and competitive analysis — STRL
Method: CFA L1 Equities LM9 (Define → Survey → Five Forces → PESTLE → Competitive position). As-of 2026-11-27. Every figure cites [E#] or calc/*.json. Force ratings, moat marks and PESTLE directions are OUR_ESTIMATE; the facts beneath them are cited. Agent notes: 01_data/agents/industry_einfra.md, 01_data/agents/industry_transbuild.md.

## 1. Classification
| Scheme | Label | Source / date |
|---|---|---|
| SEC SIC | 1600 — Heavy construction other than building construction contractors | 01_data/profile_STRL.json (2026-11-28) |
| Provider sector / industry (Yahoo scheme) | Industrials / Engineering & Construction | 01_data/snapshot_STRL.json (2026-11-28) |
| GICS / ICB (only if citable) | not cited — no public source seen; not guessed | — |

Segment → economic industry map:
| Segment | % revenue (9M-26) | % of consolidated op. income (9M-26) | Economic industry we use | Geography of market |
|---|---|---|---|---|
| E-Infrastructure | 78.9% | 96.3% | US mission-critical (data center, semiconductor, manufacturing) site development + electrical contracting | Regional (Southeast, Texas, Mid-Atlantic, Rocky Mountain, Pacific NW); customers national |
| Transportation | 12.8% | 11.0% | US public highway, bridge and aviation construction | Local/state (AZ, UT, CO, NV, TX, Pacific Islands) |
| Building | 8.4% | 3.1% | Residential slab foundations for production homebuilders | Metro (DFW, Houston, Phoenix) |
Shares from calc/mix_check.json; operating-income shares are segment income over consolidated operating income (corporate costs make them sum above 100%).

Classification limitations (verdict for each):
| Limitation | Verdict and evidence |
|---|---|
| Business-model variation within the group | Material. "Engineering & Construction" mixes asset-light specialty trades (FIX, EME, IESC: electrical/mechanical, net-cash, negative working capital) with heavy-civil, equipment-intensive contractors (GVA, ROAD, which owns asphalt plants). STRL sits between: equipment-intensive earthwork plus, since CEC, labour-intensive electrical [E105][E129][E277]. |
| Multi-industry company / competitors classified elsewhere | Yes. STRL is three industries; data-center competitors are segments of larger firms (FIX "Technology" 45% of revenue, EME US electrical Network & communications, IESC Communications, DY via Power Solutions) [E219][E222][E224][E226]. |
| Geography / segmented markets | Yes. Site work and highway work are local (equipment mobilisation, state DOT prequalification); the data-center customer base is national. State policy (Texas, Georgia) segments the market further [E242][E243]. |
| Reclassification or composition change over time | Yes. STRL moved from ~79% low-bid highway revenue (2016) to 9% (2025); RHB deconsolidated 2024-12-31; CEC added electrical in 2025. Restated history used [E259][E134]. |

Cycle-sensitivity group: E-Infrastructure end market GROWTH (calc/einfra_industry_growth.json: 35.2% CAGR 2014–25 vs GDP 5.2%, correlation −0.03) but capex-cycle driven, never tested by a down year; Transportation MATURE (4.8% vs 5.4%, elasticity 0.56); Building MATURE by the tool but cyclical in practice (elasticity 1.26, volatility 3.8x GDP) (calc/transport_industry_growth.json, calc/building_industry_growth.json).
Peer set (chosen on economics): EME, FIX, IESC, MYRG, PRIM, DY, PWR, GVA, ROAD · Excluded label peers and why: Ameresco, Arcosa, Astec, Chart, Columbus McKinnon, Eagle Materials (proxy pay-benchmark peers in energy services, equipment and materials, not contracting); Summit Materials (acquired); MasTec and Tutor Perini (not in the proxy peer group; MasTec LTM EBIT untagged). Candidates came from the 2026 DEF 14A compensation peer group and the 10-K performance-graph peer group [E228]; the 10-K names no competitors, only "small local contractors" to "large national and international" firms [E214].
**What this changes:** valuation — the peer set mixes asset-light electrical contractors (higher multiples) with heavy civil (lower); STRL's E-Infrastructure mix justifies weighting toward the electrical/specialty group, while Transportation and Building merit heavy-civil multiples.

## 2. Industry survey
### Size (top-down vs bottom-up; calc/einfra_market_share.json, calc/transport_market_share.json)
| Estimate | Approach | Value | Period | Scope | Source [E#] |
|---|---|---|---|---|---|
| US private data-center construction put in place | Top-down (Census C30) | $49,737m | 2025 | Whole project value, data centers only | [E201] |
| Data center + manufacturing | Top-down (Census C30) | $263,557m | 2025 | Broad mission-critical | [E201][E205] |
| Data-center SAAR | Top-down | $96,462m | Sep-2026p | Annualised | [E204] |
| Listed data-center lines (STRL, FIX, EME ×2, IESC) | Bottom-up | $10,838.5m | FY2025 | Segment lines tied to data centers | [E212][E219][E222][E224] |
| Public highway & street | Top-down (Census C30) | $145,495m | 2025 | Public highway only | [E251] |
| US transportation construction (ARTBA) | Third-party | $203.5bn | 2025 | Broader, undefined | [E254] |
Bottom-up coverage of median size: 6.9% (E-Infrastructure) and 4.1% (Transportation) → FRAGMENTED read for both. Flags: the E-Infrastructure size is whole-project value, so STRL's share of the site-work/electrical slice is understated by an unknown factor (no public series for site work; gap) [E211].

### Growth vs the economy (calc/*_industry_growth.json)
| Industry | Industry CAGR | GDP CAGR | Elasticity (β) | Correlation | Years industry ↓ while GDP ↑ | Indicative class | Life-cycle stage |
|---|---|---|---|---|---|---|---|
| Data-center construction (2014–25) | 35.2% | 5.2% | −0.19 | −0.03 | 0 | GROWTH | Growth, capex-cycle driven |
| Public highway (2015–25) | 4.8% | 5.4% | 0.56 | 0.26 | 2 | MATURE | Mature; post-IIJA plateau |
| New single-family (2015–25) | 6.7% | 5.4% | 1.26 | 0.33 | 3 | MATURE (cyclical in practice) | Cyclical; downturn in STRL's metros |
Key life-cycle question: for data centers, how long above-trend growth lasts and whether the bottleneck (power, permits) now caps volume. Dollar growth (+90% y/y SAAR Sep-2026) diverges from physical indicators: CBRE capacity under construction fell from 6.35 GW to 5.99 GW in 2025; Q3-26 starts fell 28% q/q; cost per MW is up ~21% since late 2024 [E204][E208][E209][E211]. Manufacturing construction is down 21.7% YTD-2026 [E205].

### Profitability (calc/roic_spread.json)
| Year | Industry op. margin | Industry ROIC | WACC | Spread | ROIC/WACC | Min–max ROIC across firms |
|---|---|---|---|---|---|---|
| 2023 (4 firms) | gap (not computed on a common basis) | 17.3% | 8.69% | 8.6 pp | 2.0x | 9.5%–27.1% |
| 2024 (6 firms) | gap | 36.5% | 8.69% | 27.8 pp | 4.2x | 6.1%–61.5% |
| 2025 (6 firms) | gap | 46.2% | 8.69% | 37.5 pp | 5.3x | 18.7%–69.6% |
Firms: STRL, FIX, EME, IESC, MYRG, PRIM; NOPAT = EBIT × (1 − 25%); invested capital = equity + debt − cash; one industry WACC (Damodaran US Engineering/Construction, Jan-2026, 8.69%) [E229][E230]. STRL: 25.4% / 41.8% / 41.4% (2023–25). The model of record's cost of equity is higher (10.9%); the spread stays wide at either rate.
Read: value creation is industry-wide among specialty contractors in the data-center cycle, but levels are inflated by tiny invested capital (net-cash, customer-funded working capital). Segment margins have stopped expanding at the fastest-growing lines: STRL E-Infrastructure 22.6% (Q3-26) vs 25.6%; FIX Q3-26 gross margin 24.8% after 26.3% and 25.9%; EME US electrical 12.1% in 2025 vs 13.4% (but 13.3% in Q3-26); IESC Communications rising to 17.2% [E215][E221][E222][E223][E224]. Heavy civil: GVA 6.4% and ROAD 8.0% operating margins (FY2025) vs STRL Transportation segment 16.1% (9M-26, before corporate costs) [E262][E265][E266].

### Market share and concentration (calc/einfra_market_share.json, calc/hhi.json, calc/hhi_broad.json)
| Firm | Share range (low–high) | 3–5 yr trend | Organic vs acquired | Basis (segment) |
|---|---|---|---|---|
| STRL E-Infrastructure | 0.6%–2.9% | Rising | 2025–26 step-up partly acquired (CEC $170.4m in 2025; Stone Ridge 2026) | E-Infrastructure FY2025 [E212] |
| FIX (Technology customers) | 1.6%–8.2% | Rising | Mostly same-store; small electrical tuck-ins | FY2025 [E219] |
| EME (US electrical + mechanical N&C) | 1.5%–8.3% | Rising | Described as organic | FY2025 [E222] |
| IESC Communications | 0.4%–2.3% | Rising | Organic | FY Sep-2025 [E224] |
| STRL Transportation | 0.31%–0.44% | Falling (by choice) | RHB deconsolidated 2024; Texas low-bid exit | FY2025 [E256] |
HHI: data-center-only base = 181.15; data center + manufacturing base = 43.69; assumptions: named firms only, residual spread in 0.4% units (≈196 firms). Both are far below 1,800 (not concentrated) and are lower bounds of uncertain meaning because private site contractors are unmeasured. Entrants / exits: Dycom entered data-center electrical via Power Solutions ($1.95bn); STRL via CEC; Granite (civil) won $331m of mission-critical site work [E226][E75].
**What this changes:** forecast — STRL's 2027 growth is a share-of-a-growing-market story with low measured share, so the constraint is execution capacity (labour), not market room; risk — entry by acquisition into the same work is visible.

## 3. Porter's Five Forces (intensity: Low / Moderate / High)
| Force | Rating | Direction over horizon | Key drivers and evidence [E#] |
|---|---|---|---|
| Threat of entrants | Moderate | Rising | Capital barriers low; scale barriers are bonding, schedule record and crews. Entry by acquisition (DY Power Solutions, STRL CEC/Stone Ridge, FIX tuck-ins); civil firms moving into data-center site work and eroding fixed-price bid margins [E226][E75][E81]. |
| Threat of substitutes | Low | Rising slowly | Grading and earthwork have no substitute; prefab electrical modules (E-houses, skids) shift some electrical hours off-site [E238]. |
| Supplier power | High | Rising | Skilled labour: specialty-trade wages +5.0% y/y (Oct-2026); ~29% of firms report immigration-enforcement effects; electricians are STRL's tightest constraint. Equipment: switchgear 44–84+ weeks, transformers 160+ weeks, prices up to +20% [E232][E79][E339][E234]. |
| Customer power | High | Stable | Concentrated hyperscaler and colocation buyers set schedules and terms; contracts mostly fixed-price; STRL's top four E-Infrastructure customers 27% of segment revenue; top four DOTs 58%; top four homebuilders 45% [E237][E118][E258][E288]. |
| Rivalry | Moderate | Rising | Record backlogs at all peers, but margins at the largest lines have plateaued or fallen; more civil firms bidding data-center site work; ~4.2 bidders per highway letting [E239][E221][E81][E274]. |
Consistency with ROIC − WACC: High supplier and customer power alongside a wide positive spread is explained by a cyclical shortage rent (demand outrunning skilled capacity), not a durable structural moat; we therefore expect the spread to narrow as capacity is added and the bottleneck shifts to power and permits [E242][E243].
Strategic responses observed (vertical integration, JVs, consolidation): consolidation by acquisition (CEC, Stone Ridge, DY Power Solutions); STRL using consolidated JVs for large projects (NCI expense guided ~$45m in FY2026 vs $19.6m) [E146]; prefabrication hubs (CEC Grand Prairie) to stretch scarce labour [E337].
Force most likely to dominate in the horizon, and that scenario: supplier power (labour) combined with buyer-side gating (power, permits). Scenario: Texas and Georgia policy slows new starts in 2027, labour costs keep rising, and fixed-price bids reprice lower as more contractors chase fewer starts → margin compression in E-Infrastructure.
**What this changes:** forecast — margin expansion in 2027 needs a firm-level reason; the forces point to flat-to-down margins. Risk — the dominant-force scenario is the downside case.

## 4. Economic moat
| Source | STRL | FIX | EME | Durability (finite date / indefinite) | Evidence [E#] |
|---|---|---|---|---|---|
| Intangible assets | Weak (schedule-certainty reputation with repeat customers) | Weak | Weak | Finite, relationship-dependent | [E214] |
| Switching costs | Weak (multi-phase campus work favours the incumbent site contractor) | Weak | Weak | Finite (per campus) | [E6][E125] |
| Network effect | Absent | Absent | Absent | — | — |
| Cost advantage | Weak (owned fleet, self-perform earthwork) | Weak (modular prefab) | Weak (scale) | Finite | [E129][E337] |
| Efficient scale | Absent (fragmented; HHI 181.15) | Absent | Absent | — | calc/hhi.json |
Moat is: none durable; firm-specific advantages are relationship and execution records with incumbency on next phases. A third-party moat rating was not used. **What this changes:** valuation — no justification for a premium multiple on moat grounds; the DCF terminal fade should take ROIC toward the cost of capital; any premium must rest on growth.

## 5. PESTLE (external influences on growth and share)
| Influence | Specific item | Direction (industry / company vs peers) | Moves growth, share, margin or risk | Timing | Rough pre-tax impact | K / U-R / U-I | Evidence [E#] |
|---|---|---|---|---|---|---|---|
| Political | Texas: Gov. Abbott's Aug-2026 ERCOT large-load audit and 2026-09-21 TCEQ permit pause; governor-elect Hinojosa (takes office Jan-2027) pledged a moratorium on data-center approvals; ERCOT report 2026-12-10, PUCT 2026-12-17. Georgia governor-elect pledged a temporary moratorium by executive order. ~40% of pending US capacity is in states with pause pledges | − industry / − STRL vs peers (Texas CEC, Stone Ridge, Southeast site work) | Growth (new starts, LOI conversion), risk | 2027 starts; projects under construction less exposed | Scored in Phase 2 against the Magic Number | U-R (scope knowable from orders in Jan-2027) | [E36][E37][E54][E55][E56][E60][E62][E243] |
| Economic | Hyperscaler 2026 capex ~$725bn (Alphabet guides 2027 "increase significantly"); data-center SAAR $96.5bn (+90% y/y); manufacturing construction −21.7% YTD; 30-year mortgage 7.21% | + data centers / − manufacturing and housing | Growth | In horizon | Supports FY2027 revenue; hurts Building | U-R | [E83][E204][E205][E236][E285] |
| Social | Skilled-labour shortage (~439k workers); immigration enforcement (Hyundai-LG raid; ~29% of firms affected; North Texas crews) | − margin for all; STRL relies heavily on immigrant labour | Margin, risk | In horizon | Wage inflation +5% y/y on a labour-heavy cost base | K (trend) | [E233][E246][E79][E291] |
| Technological | Prefab/modular electrical (sustaining innovation); rising rack power density raising electrical scope per MW | Mixed: shifts hours off-site; raises electrical content | Share, margin | Ongoing | Not material in horizon | K | [E238] |
| Legal | Texas SB 6 (signed 2025-06-20) and PUCT large-load rule (Project 58481, ≥75 MW); IIJA surface-transportation authorisation lapsed 2026-09-30, extended to 2026-12-11; H.R. 8870 reauthorisation in committee | − for Texas data-center timing; uncertain for highway funding | Growth, risk | 2026-12 to 2027 | Transportation revenue at risk only on a lapse | U-R | [E240][E55][E267][E268][E24] |
| Environmental | TCEQ air and stormwater permits were the instrument of the Texas pause; water-use audits requested; weather in Q4/Q1 | − timing | Growth (timing) | In horizon | Timing only | U-R | [E37] |
Innovation matrix placement: prefab electrical modules are sustaining innovation (incumbent-led); no disruptive substitute for earthwork.
**What this changes:** forecast — the political/legal item (Texas and Georgia policy) is the one external influence that can move FY2027 EPS beyond materiality; it becomes a candidate factor. Elections are done; the residual uncertainty is executive-order scope (U-R), which is researchable.

## 6. Competitive position
| Metric | STRL | FIX | EME | IESC |
|---|---|---|---|---|
| Organic share trend | Rising; ~70% organic growth Q3-26 (MGMT) | Rising | Rising (25.5% organic Q3-26) | Rising |
| Revenue growth | +127% Q3-26 y/y | +53.7% Q3-26 y/y | US electrical revenue $1,855.0m Q3-26 vs $1,285.3m | Communications revenue $1,688.5m FY26 vs $1,140.6m |
| Operating margin | E-Infrastructure 22.6% Q3-26 (falling) | Gross 24.8% Q3-26 (falling 3 quarters) | US electrical 13.3% Q3-26 (rising) | Communications 17.2% FY26 (rising) |
| ROIC − WACC (2025) | 32.8 pp | 60.9 pp | 53.1 pp | 36.7 pp |
| Exposure to dominant force | High: fixed-price, labour-heavy, Texas | High | Moderate | Moderate |
Sources [E340][E221][E223][E224]; ROIC from calc/roic_spread.json. Growth figures for peers are their reported y/y figures.
Strategy and whether evidence supports it: focus/differentiation — schedule certainty on large multi-phase mission-critical sites, now bundling electrical (CEC). Evidence supports the volume part (backlog, organic growth) but not margin expansion: bundling lower-margin electrical dilutes segment margins. The LM10 strategy module is not in Guidance/; this assessment uses the house checklist only.

## 7. Data gaps (visible, never filled with guesses)
- Site-work-only and electrical-only share of data-center construction value (C&W full cost guide; Economic Census NAICS 238910/238210).
- STRL E-Infrastructure revenue by end market and by state; core site-development margin excluding CEC.
- Industry operating margin on a common basis (no government margin survey covers NAICS 238 data-center work).
- Private competitors' revenue (ENR lists are paywalled).
- Bid counts and win rates in data-center site work (live sources only).
- ROIC inputs for Transportation and Building peers (GVA, ROAD not built; their consolidated margins used instead).

## 8. Hand-offs
1. Candidate factors for HELP-E (forward event · zone · first-pass impact): (a) FY2027 E-Infrastructure operating margin vs the ~22–23% run rate (zone P/OC; pre-tax impact per margin point computed in Phase 2, calc/materiality_items.json); (b) Texas/Georgia executive-order scope and conversion of $2.0bn unsigned awards in 2027 (zone OC; revenue timing); (c) labour cost inflation on fixed-price work (zone P, folds into a); (d) favourable estimate-change releases normalising (zone P, folds into a).
2. Industry non-factors (and why): IIJA reauthorisation (Transportation is 12.8% of revenue and state programmes in AZ/UT are funded through 2027–31; quantified against the Magic Number in Phase 2); housing starts (Building 8.4% of revenue); tariffs on electrical gear (largely owner-furnished equipment; pass-through); prefab substitution (beyond horizon).
3. Peer set and reference classes: peers EME, FIX, IESC, MYRG, PRIM, DY, PWR, GVA, ROAD (one set for research and the model's Comps sheet); reference class for growth = Census data-center construction series (calc/einfra_industry_growth.json) and STRL's own history.
4. Forecast constraints (implied share check, margin vs forces, ROIC fade): FY2027 E-Infrastructure revenue must be checked as a share of the data-center + manufacturing construction base (0.6%–2.9% in 2025); margin expansion in a Moderate-and-rising rivalry, High-supplier-power industry needs a firm-level reason; ROIC fades toward the cost of capital in the DCF terminal period.
5. Valuation inputs (spread, moat durability → premium/discount, terminal fade): wide current spread but no durable moat → no structural premium; use the peer median as the anchor and justify any premium by growth only; terminal growth ≤ nominal GDP with ROIC fade.
6. Structural bear case for the red team (facts only): E-Infrastructure margin 25.6% → 22.6% while volume tripled [E215]; peer margins plateauing [E221]; ~40% of pending US data-center capacity in states with pause pledges [E243]; Texas governor-elect moratorium pledge [E54]; capacity entering by acquisition [E226]; physical construction indicators down while dollars rise [E208][E209]; specialty wages +5.0% [E232].
