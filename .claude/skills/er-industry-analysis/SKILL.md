---
name: er-industry-analysis
description: "Phase 1b of equity research: industry and competitive analysis. Defines the company's economic industry segment by segment, surveys it (size top-down vs bottom-up, growth vs the economy and cycle class, operating margin and ROIC vs WACC, market-share ranges and HHI concentration), rates Porter's Five Forces with evidence, identifies moat sources, runs PESTLE on external influences including the innovation matrix, and hands candidate factors, peers and forecast constraints to the later phases. Use in every full research run after the data foundation, or when asked for an industry analysis, competitive landscape, market share, moat, Five Forces or PESTLE on a stock or sector."
argument-hint: "TICKER (run folder must exist) | or an industry name for a standalone industry study"
---

# Industry and competitive analysis (Phase 1b)

Source: CFA Program 2027 Level I, Equities Learning Module 9, *Industry and Competitive Analysis* (house synthesis: `Guidance/Industry and Competitive Analysis.md`). This phase gives the model and valuation a consistent narrative. It is **context for the critical factors, not a substitute for them** (CLAUDE.md rule 10): every section ends by saying what it changes for forecast, value, risk or confidence, or that it changes nothing.

Fill `01_industry.md` from `templates/01_industry.md`. Log every figure in `04_evidence_log.csv` (`critical_factor` = `INDUSTRY` until a factor is assigned). Every number comes from `er_calc.py` or a cited source; nothing is computed by hand.

The five-step process (LM9 Exhibit 1): **Define → Survey → Structure (Five Forces) → External influences (PESTLE) → Competitive position.** Then hand off.

Time-box: about 15% of the run on an initiation, less on an update. Depth goes to the segments that carry the critical factors.

## Step 1 — Define the industry (classification)
1. Record the third-party labels, each with its source and date:
   - `python3 tools/sec_edgar.py profile TICKER --out <run>/01_data` gives the SEC SIC code (US filers).
   - `01_data/snapshot_*.json` gives the provider's `sector` / `industry` (Yahoo's own scheme; label it as such, not as GICS).
   - GICS, ICB or TRBC codes only if seen in a citable public source (index factsheet, company filing). Never guess a GICS code.
2. Map the company's **revenue by segment** to economic industries. Start from the segment and mix tables in `01_company.md` (Phase 1a, already checked by `mix-check`); don't re-derive them. This is the "multi-industry" view the strict taxonomies cannot give (LM9: Amazon/BICS). Each segment over 10% of revenue or 20% of operating profit gets its own industry line.
3. Test the classification against the four LM9 limitations and write a verdict for each:
   - business-model variation inside the group (LM9: McDonald's owns its restaurants' real estate, Yum! does not; compare asset intensity, revenue mix and margin structure);
   - multi-industry companies, and competitors that are divisions of companies classified elsewhere;
   - geography: global vs. segmented national or local markets (regulation, transport cost, customer behaviour);
   - reclassification and index composition changes over time (use restated history).
4. Alternative groupings, stated explicitly:
   - **Geography**: domicile vs. where revenue and assets actually are.
   - **Cycle sensitivity**: cyclical, defensive or growth (confirmed in Step 2 with `industry-growth`).
5. Output: the **industry definition we use** (per segment), the **peer set** chosen on economics (business model, end market, growth, risk), and the excluded "label peers" with reasons. This peer set is the default for `market_data.py comps`, base rates and the comp table.
   - **One peer set for research and model.** Build the candidate list the way the model's `valuation-inputs` skill does: the 10-K's competitor categories plus the DEF 14A compensation peer group. Then screen it on economics. The survivors are the single peer set. Write them as plain tickers on the line `Peer set (chosen on economics): AAA, BBB, CCC · Excluded label peers and why: ...` in `01_industry.md`. The Excel model's Comps sheet must carry the same tickers; bridge gate G10 compares them.

## Step 2 — Survey the industry (size, growth, profitability, share)
**Size, two ways, then reconcile.**
- Top-down: government statistics first (US Census, BEA, BLS, EIA, USDA, Eurostat, national statistics offices, regulators), then trade associations, then consultancies' free summaries. A company's investor-day TAM is `MGMT_CLAIM`, never `FACT`.
- Bottom-up: sum the **segment** revenue of identified participants that matches the definition, never total revenue of multi-industry firms (LM9 Woolworths/Coles). Private participants: use public disclosures, press-reported figures with dates, or leave a gap.
- Run:
  ```
  python3 tools/er_calc.py --save <run>/calc/market_share.json market-share --json <run>/calc/market_share_input.json
  ```
  It reports share **ranges** across size estimates, bottom-up coverage (fragmentation) and scope-mismatch flags. Fix any scope mismatch before using a share.
- Paywalled sizes (IBISWorld, Euromonitor, Gartner and similar) are used only if the figure is quoted in a public source you cite. Otherwise write the gap; never estimate a "consensus market size".

**Growth vs. the economy over a cycle.**
```
python3 tools/er_calc.py --save <run>/calc/industry_growth.json industry-growth --industry <levels> --gdp <aligned GDP levels>
```
- Use at least 8 years where the data exist (one full cycle); nominal with nominal, real with real.
- Record the life-cycle stage and the key question it raises (LM9):
  - **growth**: how long above-trend growth lasts, and peak penetration;
  - **mature**: disruption threats, changes in rivalry, onset and speed of decline;
  - **cyclical**: where we are in the cycle, and the operating leverage from fixed costs.
- Note structural shocks in the window (pandemic, policy changes) and whether they are one-offs.
- The industry growth series is also the reference class for `base-rate` in Phase 5.

**Profitability and value creation.**
- Operating margin and ROIC vs WACC for listed constituents over time:
  ```
  python3 tools/er_calc.py --save <run>/calc/roic_spread.json roic-spread --json <run>/calc/roic_input.json
  ```
  NOPAT from EBIT × (1 − tax rate). Invested capital as defined in the input file (state it). WACC per firm from a stated method, or one stated industry WACC; never mix.
- Report dispersion across firms (LM9: Delta and United vs. European carriers in 2014). Value creation that is industry-wide points to structure; value creation in one or two firms points to firm-level moats.
- Private firms: either assume their profitability matches the listed peers (say so) or use a government or survey source (for example the Annual Retail Trade Survey).

**Market share and concentration.**
- Share trend for the company and top competitors over 3–5 years. Split **organic** share change from **acquired** share.
- Entrants and exits in the period.
- Concentration:
  ```
  python3 tools/er_calc.py --save <run>/calc/hhi.json hhi --shares <whole percents> [--residual-unit 0.4] [--residual-firms N] [--merge i,j]
  ```
  Show HHI on at least two size bases when they differ (LM9 beer: 760 vs. 114). The result is sensitive to the assumptions, so state them. HHI over 1,800 means highly concentrated in some jurisdictions, and a deal adding over 100 points draws scrutiny: a pending deal gets a merger-delta run.
- Lower concentration means more rivalry unless the market is segmented or highly differentiated. Rising concentration generally means less rivalry and higher profitability.

## Step 3 — Industry structure: Porter's Five Forces
Rate each force **Low / Moderate / High** (intensity, so High = bad for industry profitability). Give the drivers you checked, evidence ids, and the **direction over the horizon** (rising / stable / falling). Rate by segment when segments differ (LM9 airlines: entry is low for global carriers, moderate for low-cost carriers).

| Force | Drivers to check (LM9) |
|---|---|
| Threat of entrants | Capital requirements and scale economies; regulation and licensing; patents (finite: list expiry dates); subsidies; incumbents buying or partnering with entrants (acquisitions, JVs); the moat sources below |
| Threat of substitutes | Products meeting the same need at a lower price or better performance, including from other industries; price-performance trend; switching cost to the substitute |
| Supplier power | Supplier concentration; uniqueness or customisation of inputs; switching costs; licensed IP or content; organised, licensed or scarce labour; the industry's size as a buyer |
| Customer power | Customer concentration (10-K major-customer disclosure); commoditisation and price transparency; switching costs; loyalty programmes and bundling as counter-measures; cycle sensitivity of demand |
| Rivalry | Price competition; product differentiation; relative size and share changes; industry growth and profitability; exit barriers and capacity |

Then:
- **Consistency check.** Compare the ratings with the observed ROIC − WACC from Step 2. Intense forces with a sustained positive spread, or benign forces with a negative spread, must be explained (firm-level moat, cycle position, accounting distortion), or a rating is wrong.
- **Strategic responses** seen in the industry: vertical integration upstream (backward: securing inputs; LM9 EV batteries) or downstream (removing intermediaries; LM9 Amazon logistics), JVs, consolidation. Note what each costs: upfront investment and lost flexibility.
- **Which force could dominate** in the horizon, and the scenario where it does. This feeds the downside and upside drivers.

## Step 4 — Economic moat (industry-wide vs. firm-specific)
For the company and its two closest rivals, mark each source **Present / Weak / Absent**, with evidence and **durability** (finite, such as a patent expiry or licence term, vs. indefinite):
- **Intangible assets**: patents, brands with pricing power, licences.
- **Switching costs**: implementation time, integration, retraining, risk.
- **Network effect**: value rising with users, and the ability to monetise it.
- **Cost advantage**: scale, process, location, economies of scope.
- **Efficient scale**: a market that supports only a few players at an adequate return.

A Morningstar or other third-party moat rating is `THIRD_PARTY_VIEW`, cited with date, never our conclusion. State whether the moat is industry-wide (an oligopoly) or held by one or two firms in a competitive industry.

## Step 5 — External influences: PESTLE
Five Forces explains **profitability**. PESTLE explains **growth rate and market-share dynamics**. For each of the six influences, record:
- the specific item, not a category: a named tariff, rule or programme with its effective date and source, not "trade policy";
- direction (+ / − / mixed) for the industry and for the company relative to peers;
- whether it moves growth, share, margin or risk;
- timing (in horizon, beyond, unknown);
- rough pre-tax impact vs. the Magic Number once it exists (Phase 2 re-scores it);
- knowability: K / U-R / U-I. **Elections, rate decisions, court outcomes and commodity prices are U-I and become scenario inputs, never critical factors.**

Prompts:
- **Political**: trade, tariffs, fiscal and monetary policy, subsidies and tax incentives, government ownership, procurement, reimbursement, geopolitics.
- **Economic**: cycle position, inflation, rates, FX (input cost vs. export competitiveness; pass-through power), development stage, outsourcing and offshoring.
- **Social**: demographics, lifestyle and preference shifts, rising incomes and trading up, sourcing transparency, local tastes.
- **Technological**: place each relevant innovation on the **innovation matrix**:
  - basic research (no near-term revenue);
  - breakthrough (a new product or business model across industries);
  - sustaining (incumbent-led improvement);
  - disruptive (a new value proposition, often entrant-led; the incumbent's dilemma between cannibalising and losing share).
- **Legal**: laws, court rulings, licensing, product regulation, approval regimes, jurisdictions with no framework yet.
- **Environmental**: energy transition, emissions rules, carbon costs, physical climate exposure; often intertwined with P, S and L.

## Step 6 — Competitive position (firm-specific)
- The company vs. top rivals on: share trend (organic), growth, margin, ROIC − WACC, moat sources, cost position, exposure to the dominant force.
- Strategy in one line: cost leadership, differentiation or focus, and whether the evidence supports it. The curriculum's next module (LM10, company analysis and competitive strategy) is not yet in `Guidance/`, so keep this step factual and flag that the strategy assessment uses the house checklist only.
- A deeper competitor read across is a natural `er-filings-analyst` job: one agent per competitor, given specific questions (segment growth, share commentary, pricing, capacity, backlog).

## Step 7 — Hand-offs (mandatory; this is what makes the phase useful)
Write these into section 8 of `01_industry.md`:
1. **Candidate factors for HELP-E (Phase 2):** each force or PESTLE item that could move EPS, restated as a forward event, with zone (V/P/OC/O) and a first-pass impact estimate.
2. **Industry non-factors:** items that are real but immaterial or U-I in the horizon, with the reason. They will not get research time.
3. **Peer set and reference classes:** the peers for comps (Phase 6) and the industry growth series for `base-rate` (Phase 5).
4. **Forecast constraints (Phase 5):**
   - the **implied market share** of our revenue forecast against the industry growth forecast (our revenue ÷ projected industry size). A share gain beyond the recent trend needs evidence;
   - margin direction vs. the Five Forces (margin expansion in a High-rivalry industry needs a firm-level reason);
   - ROIC fade toward WACC unless a durable moat source is documented.
5. **Valuation inputs (Phase 6):** ROIC − WACC spread and moat durability as the justification for a premium or discount to peers, and for the DCF terminal fade.
6. **Structural bear case (Phase 8):** the force or PESTLE item that most threatens the thesis, handed to the red team's brief as a fact list (no conclusion).

## Agents
- `er-industry-analyst`: gathers industry size, growth, share and profitability data from public statistics, trade bodies and competitors' filings, with ranges and gaps. Give it the industry definition and the questions, not our hypothesis. Run one per segment industry in parallel when there are several.
- `er-filings-analyst`: competitor 10-K / 10-Q segment and customer-concentration reads.
- `er-evidence-hunter`: disconfirming evidence on any force rating that a critical factor depends on.

## Exit criterion
- Industry defined per segment, with classification limitations addressed and a peer set justified.
- Size from two approaches (or a recorded gap), share ranges, an HHI and a growth-vs-economy run saved in `calc/`; profitability as ROIC − WACC or a recorded gap.
- All five forces rated with evidence ids and direction; the consistency check with ROIC − WACC written.
- Moat table complete; PESTLE covers all six influences with knowability.
- All six hand-offs written. Every section states what it changes, or "no change".
- `validate_report.py` check S15 passes for the run.
