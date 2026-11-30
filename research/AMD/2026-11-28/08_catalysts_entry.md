# Catalysts & entry point — AMD (TIER I & E)

## Catalysts (`er_calc.py catalyst` per row; target mid–high teens of 20)
| Critical factor | Catalyst (specific line: price/volume/cost/margin/FCF) | Confirmed date or est. window | Material | In horizon | Not appreciated | Forecastable | Total/20 | Grade | Expected effect on consensus | Contrary outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 2027 Data Center AI GPU revenue | Q4-26 results and Q1-27 revenue guide: Data Center revenue (volume of MI450/MI455X shipped) and the first quarterly read on the 2027 ramp slope | 2027-02-02 (provider calendar; confirm on AMD IR) | 5 | 5 | 3 | 3 | 16 | MEDIUM (calc/catalyst_1.json) | If Q1-27 guide implies a modest step-up from Q4 (back-end-loaded 2027), FY27 revenue consensus (~$95.8bn) should fall toward our $86.5bn | A Q1-27 guide implying >$19bn quarterly revenue and Q4 DC ≥ $12.35bn → our F1 view is wrong |
| Secondary: 2027 Data Center margin | Q4-26 Data Center segment margin and Q1-27 non-GAAP gross-margin guide; SK hynix/Samsung Q4 results with 2027 HBM4 contract pricing | 2027-02-02 (AMD); late Jan-2027 window (memory makers) | 4 | 5 | 3 | 3 | 15 | MEDIUM (calc/catalyst_2.json) | GM guide ≤ 54% with HBM4 contracts at TrendForce's range → FY27 EPS consensus trims toward our $14.65 | DC margin ≥ 35% and GM guide ≥ 55% with HBM4 contracts below range → F2 view wrong |
| F1 (read-across) | Sanmina FQ1-27 results: Cloud & AI (Helios rack integration) revenue and FY27 shape | late Jan-2027 (estimated window) | 3 | 5 | 4 | 3 | 15 | LOW — timing not confirmed (calc/catalyst_3.json) | A back-end-loaded FY27 supports our timing view | A front-loaded ramp contradicts it |
Weak boxes (≤3) → research to-dos: "not appreciated" (3) on F1 and the margin view — consensus is already debating 2027 (52% EPS range); "forecastable" (3) — our evidence is inconclusive. To-dos: get a primary MI455X price or $/GW definition; track HBM4 contract settlements; run the live-source interview guides (05_insight_plan.md).

Negative catalysts in the window (against AMD): Q4-26 Data Center margin dilution as Helios scales (management already guided GM down to ~55%); warrant tranche vesting disclosures (dilution); customer financing failures (e.g., the Fermi/TensorWave lease [E612]); NVIDIA Vera Rubin volume ramp and pricing; further custom-ASIC GW announcements (OpenAI–Broadcom, Google TPUs). Positive ones (against our view): new GW agreements; a mid-2027 analyst day raising long-term targets; MI500 launch news; export licences for China at scale.
Calendar:
- Confirmed (provider): 2027-02-02 AMD Q4-26 results and Q1-27 guide.
- Estimated windows: late Jan-2027 SK hynix / Samsung / TSMC Q4 results (HBM4, CoWoS, wafer pricing); late Jan-2027 Sanmina FQ1-27; late Jan-2027 Meta Q4 results with the 2027 capex guide [E621]; ~early May-2027 AMD Q1-27 results; mid-2027 AMD "Advancing AI" event (2026 edition was in July [E528]); ~early Aug-2027 AMD Q2-27 results (2H-27 ramp visibility); 10-Q filings with warrant vesting disclosures (each quarter).
Outcome matrix (pre-registered):
| | Alpha | No alpha |
|---|---|---|
| **Catalyst occurs** (Q1-27 guide shows a back-end-loaded ramp; FY27 consensus falls toward our $86.5bn / $14.65 EPS) | great call | not a critical factor after all (market already discounted it) |
| **Catalyst doesn't occur** (guide steps up sharply; consensus holds or rises) | lucky | analysis wrong |

## Entry-point gate (Ensure Ideal Entry Point)
| Check | Finding (source) | Pass / Caution / Fail |
|---|---|---|
| FaVeS differentiation present (forecast ≥ threshold, or justified valuation change) | ADViCE verdict "DIFFERENTIATED on forecast": J = −16.8% (calc/advice_target.json, v2). The red team showed the gap leans on contested judgements (GW count; first build had an unsourced slip haircut, since removed); evidence graded **inconclusive**; our FY27 EPS sits $0.14 above the lowest of 49 estimates | Caution |
| Current-quarter consensus vs our near-term view (opposite = wait) | Q4-26 consensus EPS $2.93 (n=38) vs our model's Q4 (implied by FY26 $8.03 − 9M $5.12 = $2.91; calc/entry_checks.json): no conflict near term; the gap is in 2027 (calc/consensus_Q4_26_eps.json; 06_model.md) | Pass |
| Investor class still exiting / holder base shift | AI-semis de-rating since 2026-10-06 (SMH −30.4%); growth/momentum holders have been selling the group (inference from price; calc/episode_returns.json) | Caution |
| Economic-cycle position for this stock | AI build-out in a high-growth phase funded increasingly by debt and vendor finance; hyperscaler FCF negative [E328][E348]; late-cycle risk for the capex wave is debated | Caution |
| Lock-up / large insider or secondary supply | ~$11bn of deal stock (World Labs, Taalas) closing in Q4-26; up to 320M warrant shares over 2026–31 [E135][E124] | Caution |
| Short interest & squeeze risk | 2.97% of float, up 28.6% m/m; days to cover 1.5 (snapshot; calc/expectations_ratios.json) — low | Pass |
| Insider transactions / management skin in the game | No buys; $307.6M of planned sales; CEO holds ~$1.25bn (calc/insider_summary.json) | Pass (neutral) |
| Herd check: % buy ratings, "who is left to buy/sell?", our greed–fear vs consensus | 48 of 54 ratings buy/strong buy (88.9%; calc/entry_checks.json); every price target above the price (mean +53.1%); the sell side is fully long — little room for upgrades; our view is more fearful than consensus on 2027 | Caution (crowded long on paper) |
| Momentum/technical context (descriptive only) | −35.5% from the 52-week high, +125.6% above the low (calc/key_data.json); downtrend since Oct-6 | n/a (descriptive) |
| Market risk appetite vs stock quality | Risk appetite for AI semis has fallen; AMD's quality (ROIC < WACC, vendor-financed growth) is lower than NVIDIA's at a higher multiple | Caution |
| Risk-adjusted return vs alternatives (predictability, catalyst conviction, mgmt reliability, timing) | Base +11.2% vs market EPS growth proxy +16.8% (relative slightly negative); scenarios −64.0% / +11.2% / +85.0% (ratio 1.33; 1.10 with full warrant dilution per red team); predictability low (FY27 EPS range 52% of mean); catalyst MEDIUM (15–16/20) and dated; management reliable on quarterly guides; peers trade at 9–19x forward | Fail for a rated call |

## Decision rule (TIER card)
| Condition | Met? |
|---|---|
| Out-of-consensus element well researched (evidence gates passed) | **No** — every assumption tested, but graded inconclusive; the red team found the first build's gap leaned on an unsourced slip haircut (removed); the remaining gap (2.4 vs ~3.1 GW in FY2027) rests on public timing language, not independent volume data. CLAUDE.md rule 5: assume we are wrong until independent evidence substantiates it |
| Catalyst likely within the horizon | Yes — 2027-02-02 Q4-26 print and Q1-27 guide |
| Risk-adjusted return beats alternatives | No — base case slightly below the benchmark's EPS-growth proxy; −64% downside vs +85% upside with low predictability |
| No clear near-term risk offering a better entry | Partly — the Feb-2027 print resolves much of F1 |

**Decision (confirmed after the red team, 2026-11-28): PROVISIONAL VIEW — no rated call (Not Rated).** Provisional view: 2027 consensus looks too high (FY27 adjusted EPS $14.65 vs $17.61, −16.8%) because fewer GW of MI450/MI455X are likely to be recognised in FY2027 (2.4 vs ~3.1) on back-end-loaded deployment schedules, with Data Center margins also below the implied ~38.9%. With today's NTM multiple held flat, the 12-month base value is $472 (+11.2%, all time passage) — slightly behind the market's EPS-growth proxy, so even if we are right AMD is a relative market-performer-to-laggard, not a short; if we are wrong, the consensus-path value is ~$567. The red team independently reached the same verdict (no-call / provisional). Avoiding a forced call on a 52%-wide estimate range is the value delivered.
Sleep-on-it note: re-checked after the red team — unchanged (provisional); conviction stays LOW.

Thesis documented before rating? **Y** (thesis-log entry below; appended in Phase 10).
Stop-loss / review triggers: (1) Q4-26 / Q1-27 guide (2027-02-02): Q4 Data Center revenue ≥ $12.35bn **and** a Q1-27 guide > $19bn → abandon the below-consensus view; a Q1-27 guide ≤ the Q4-26 actual → raise conviction; (2) Q4 Data Center margin ≥ 35% → margin view falsified; (3) any customer GW agreement cancelled/deferred or a guarantee called → move toward the downside; (4) price ≤ $290 or ≥ $567 → re-underwrite; (5) relative move vs SPY of ±20% → review.

## Thesis-log entry (draft)
- 2026-11-28 · AMD · **Provisional view, Not Rated** · price $424.54 · 12-month value range $152.80 / $472.00 / $785.31 (downside/base/upside; calc/scenarios.json) · conviction LOW.
- Critical factor: F1 2027 Data Center AI GPU revenue — GW recognised in FY2027 2.42 (ours) vs ~3.09 (consensus-implied at $13.83bn net per GW); server CPU at management's +70% in both. Secondary: Data Center margin 35.9% vs ~38.9% implied.
- Ours vs consensus: FY27 revenue $86.54bn vs $95.77bn; FY27 adjusted EPS $14.65 vs $17.61.
- Catalyst: Q4-26 results and Q1-27 guide, 2027-02-02 (16/20); HBM4 contracts and Sanmina FQ1-27, late Jan-2027.
- Review triggers as above. Research basis: public-source-only; any edge is a differentiated synthesis of public deployment timing, graded inconclusive.

## v3 decision (2026-11-29): no call
- FaVeS (calc/advice_target.json): J = -17.7% one year out, verdict "DIFFERENTIATED on forecast (J)" by the calculator; N = 0.
- Why still no rating (decision rule, item 1 "well researched out-of-consensus element" fails):
  - FY2027 EPS gap -10.5% is 1.12x the materiality threshold but splits into volume 0.43x and margin 0.69x (calc/critical_factor_build.json); neither factor clears the threshold alone.
  - After the 2026-11-03 server guidance [E904], consensus implies ~2.5-2.7 GW vs our 2.42 GW: inside the 1.4-3.5 GW range of public schedules; not a differentiated volume view.
  - Most of J comes from FY2028 (-19.3% vs Capital IQ consensus), where our 30% Data Center growth is a fade assumption (OUR_ESTIMATE), not researched; CLAUDE.md rule 5: assume we are wrong until evidence says otherwise.
- Base value $507.91 (+19.6%) is almost all time passage (+$192.42) less our forecast (-$109.05); no target issued.
- Catalysts unchanged (2027-02-02 Q4-26 results and Q1-27 guide; HBM4 pricing; Sanmina FQ1-27). New watch item: Q1-27 guide vs $19.07bn consensus (our phased estimate $18.40bn).

## v4 decision (2026-11-29) — supersedes the v3 numbers above
- FY2027 adjusted EPS $15.52 vs $17.61 (-11.9%); DC operating profit gap -$4.74bn = 1.53x threshold, volume 0.84x, margin 0.69x (calc/critical_factor_build.json). Consensus-implied GW 2.5-3.2 across FY2026 server bases vs our 2.42.
- ADViCE J = -19.3% (DIFFERENTIATED on forecast) overridden: FY2028 (-20.4%) is an unresearched fade; FY2027 factors each below threshold and below management's markers. Rating: none (no-call, below-consensus bias).
- Review triggers: Q4 DC >= $12.8bn and Q1-27 guide > $19bn (move to consensus); Q4 DC < ~$12.0bn, GW cancellation or guarantee called (toward downside); Q1-27 guide <= Q4-26 revenue or Q4 DC margin < 33% (a below-consensus call becomes possible); Q4 DC margin >= 35% (margin view wrong); price <= $312 or >= $674 (review).

## Addendum v5 (2026-11-29, later): FY2028–30 research and judgement test
- FY2028 Data Center built from customer contracts (3.62 GW, probability-weighted tranches); FY2029–30 from AMD's share of AI-chip spending (SemiAnalysis 13-Nov-2026), share +0.5pt/yr; server CPUs to 46.2% of a $170bn 2030 market. calc/fy28_30_dc_build.json; evidence E1001–E1030, E1101–E1135, E1201–E1223.
- Judgement inputs set to neutral values (cautious / neutral / generous table in the build). Model rg_dc base FY2028–30 = +48.4% / +18.5% / +24.6%; Excel model rebuilt, gates G1–G10 PASS (G4 waived: no annual EPS guidance).
- Adjusted EPS FY2027–30: $15.52 / $22.73 / $27.36 / $34.10 vs Capital IQ $17.61 / $25.40 / $33.68 / $43.96.
- Valuation: base $594 (+40.0%, time passage), fully diluted $499, DCF $230; scenarios $191 / $594 / $917; ADViCE J −11.9%.
- Differentiation check (calc/differentiation_check.json): material at neutral in every year but not robust at the generous end (−2.5% / −5.9% / −4.6%) → **not differentiated; no call**. Mechanical ADViCE "DIFFERENTIATED" overridden.
- Not yet tested: Data Center margins after FY2027 and FY2027 inputs on the cautious/neutral/generous basis.
- **v5 review triggers (replace the v4 price trigger of $312):** price at or below $341 (our base FY2028-basis EPS at the peer median, calc/scenario_inputs_note.json) or at or above $674 (today's multiple on consensus EPS); a customer dating its second GW or the first warrant tranche vesting (FY2028 toward consensus); cloud providers' 2027 spending plans clearly above about $1.2tn [E1110] or a second independent forecaster raising 2029 AI-chip spending (FY2029–30 toward consensus); plans well below would open a below-consensus view.
