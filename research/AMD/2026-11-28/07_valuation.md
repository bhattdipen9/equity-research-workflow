# Valuation — AMD
Every figure below is copied from calc/*.json (valuation_inputs.json, ntm_y2_basis.json, advice_target.json, waterfall.json, scenarios.json, scenario_inputs_note.json, pe_history_stats.json, model_export.json). Price $424.54 (2026-11-27). Horizon 12 months. Revised after the red team (09_red_team.md): model v2.

## S — Method selection (flowchart)
| Question | Answer | Evidence |
|---|---|---|
| 0. Relative or absolute mandate? | Relative (vs SPY; brief) → multiples | 00_brief.md |
| 2. Peers with similar growth, beta, capital structure? | Partly: AI-compute peers (NVDA, AVGO, MRVL) and CPU peers (INTC, QCOM); none has AMD's 2027 growth profile, and NVDA's ROIC is ~15x WACC vs AMD below WACC | 01_industry.md; calc/roic_spread.json |
| 3. Marked-to-market balance sheet? | No | — |
| 4. EBITDA positive in the forecast? | Yes → EV/EBITDA possible | model |
| 5. Consistent dividend? | No dividend | — |
| 6. After-tax earnings? | Yes → **P/E on adjusted EPS (NTM)** — the sector convention for profitable semis; justified (not complacent) because consensus, guidance and incentives are all on AMD's adjusted EPS | [E217]; calc/consensus_*.json |
| 7–9. PEG / P/FCF / DCF? | FCF is distorted in 2026 by inventory and prepayment builds; DCF used only as the model's cross-check | 06_model.md |
Denominator: NTM adjusted EPS (AMD definition, 13% tax). Today's NTM = Q4-26 + ¾ FY2027 consensus = $16.136 (calc/ntm_basis.json); NTM one year out = ¼ FY2027 + ¾ FY2028 (calc/ntm_y2_basis.json). Provider forward P/E (next FY) is shown for peers only, labelled.
**SOTP not run:** Embedded is 12.4% of 9M-26 segment operating income (<15%); Client and Gaming (18.2%) and Data Center share IP, foundry supply and platforms, and AMD does not disclose Data Center GPU vs CPU, so the economically distinct part (AI GPUs) cannot be valued separately; no separation catalyst exists.

## H — Historical and current context
- **AMD's own multiple** (01_data/pe_history.csv; calc/pe_history_stats.json): trailing-12-month non-GAAP P/E at each release since Q2-22: mean 49.98x, median 50.52x, range 15.82x–90.03x; today 63.84x on TTM EPS $6.65 — 74th percentile, z = +0.69. Context only (like-for-like rule: trailing P/E is not applied to forward EPS).
- **Forward multiple path** (calc/pe_context.json): FY2027 P/E 29.98x (2026-09-01) → 41.69x (2026-10-06 peak) → 24.11x today; NTM P/E 26.31x.
- **Why the market prices it here:** the AI-semis group de-rated ~30% since 2026-10-06 (SMH −30.4%, NVDA −37.1%) on AI-capex financing and timing worries, while AMD's FY27 consensus rose; AMD keeps a premium to peers because consensus has it doubling EPS in 2027.
- **Comp table** (provider forward P/E = price / next-FY adjusted EPS; not NTM-aligned; Yahoo 2026-11-28; 01_data/comps.json):

| Company | Fwd P/E (next FY) | TTM P/E | EV/EBITDA (TTM) | Op. margin | Rev. growth | View |
|---|---|---|---|---|---|---|
| AMD | 24.07x | 90.71x | 61.90x | 17.8% | 44.7% | Subject |
| NVDA | 9.06x (FY Jan-28) | 16.04x | 14.67x | 66.1% | 103.2% | Peer |
| AVGO | 16.16x | 39.89x | 29.21x | 48.8% | 85.5% | Peer |
| MRVL | 19.01x | 46.23x | 43.71x | 16.8% | 36.5% | Peer |
| INTC | 32.06x | n/m | 16.61x | 10.3% | 20.9% | Peer |
| QCOM | 14.72x | 14.12x | 18.85x | 20.8% | −8.4% | Peer |
Peers-only forward P/E: median 16.16x, Q1 11.89x, Q3 25.53x (AMD excluded; calc/valuation_inputs.json). Our vs consensus: FY2027 adjusted EPS $14.65 vs $17.61 (−16.8%); P/E on our FY2027 EPS 28.99x (calc/estimates.json).

## A — Adjust for the future
- **Premium/discount justification:** AMD's premium to the peer median (+49%: calc/pe_context.json) is not supported by returns — ROIC 5.3–5.9% vs a 10.55% industry WACC (calc/roic_spread.json, calc/cpu_roic_spread.json) and a narrow moat (01_industry.md §4) — only by the growth consensus expects. We do not re-rate upward and hold today's NTM multiple flat in the base case (ADViCE default, N = 0). The red team argues the flat multiple is generous because EPS growth decelerates from ~+118% (FY27 consensus) to ~+30% (FY28); we keep the default and show the peer-median sensitivity below ($289.93, −31.7%) — see 09_red_team.md point 5.
- No inflection (cycle trough, life-cycle transition or transformation) justifies a multiple change in the base case.

## R — Range of targets
### 1. ADViCE / FaVeS table (calc/advice_target.json)
| Row | Value |
|---|---|
| A Price | $424.54 |
| B Consensus NTM EPS (Y1) | $16.136 |
| C Current NTM multiple | 26.31x |
| D Market multiple used | 26.31x (relative premium held at 0) |
| F Consensus NTM EPS one year out (Y2) | $21.566 (FY2028 consensus proxied at our FY2028 growth: $22.89; cross-check TIKR pre-Q3 $22.80 [E804]; calc/ntm_y2_basis.json) |
| G Time passage (consensus growth) | +33.7% |
| H Our NTM EPS one year out | $17.940 |
| J Ours vs consensus (Y2) | **−16.8%** (−16.6% on the TIKR proxy: calc/advice_target_tikr_fy28.json) |
| M Target multiple | 26.31x (N = 0) |
| O Base value | **$472.00** |
| P Return | **+11.2%** |
| Verdict (tool) | DIFFERENTIATED on forecast (J) |
### 2. Waterfall (calc/waterfall.json)
Time passage **+$142.86**, forecast **−$95.40**, valuation $0.00 → $472.00 (+11.2%). The time-passage effect is 3.0x the total upside: **all of the absolute upside is time passage**; our forecast difference subtracts from it. Relative to the market: the provider's index EPS-growth proxy for next year is +16.8% (calc/ntm_y2_basis.json), so at flat multiples the base case trails the benchmark slightly — not a relative outperformance call.
### 3. Scenarios (calc/scenarios.json; metric = model case FY2028 adjusted EPS, bridge G8 PASS)
| Case | FY2028 adj. EPS (model case) | Multiple on FY2028 EPS | Value | Return | Driver set |
|---|---|---|---|---|---|
| Downside | $10.03 | 15.23x (peers-only median 16.16x, NTM-converted) | $152.80 | −64.0% | 1.4 GW × $11.0bn; server ×1.5; FY28 flat; DC margin 32.7% → 30% |
| Base | $19.04 | 24.79x (today's NTM 26.31x, NTM-converted) | $472.00 | +11.2% | 2.42 GW × $14.21bn; server ×1.7; DC margin 35.9% |
| Upside | $27.80 | 28.25x (AMD's 2026-09-01 FY27 multiple 29.98x, NTM-converted) | $785.31 | +85.0% | 3.2 GW × $17.5bn; server ×2.0; DC margin 38.2% |
Conversion: each NTM-basis multiple × (our NTM-Y2 EPS ÷ our FY2028 EPS = 0.942) so that Base × FY2028 EPS equals the ADViCE value (calc/scenario_inputs_note.json). Upside/downside ratio **1.33** (calc/scenarios.json). No probabilities assigned.
**Sensitivities added after the red team** (calc/scenario_inputs_note.json): base EPS at the peers-only median multiple $289.93 (−31.7%); base with first warrant tranches (+53.3M shares, OUR_ESTIMATE of tranche size) $457.50 (+7.8%); upside with all 320M warrant shares $659.79 (+55.4%); loss path — worst EPS at peers' Q1 multiple $112.41 (−73.5%), at NVIDIA's multiple $85.69 (−79.8%).
**Worst case and exit/review thresholds (set before the rating):** the downside needs F1 at its worst path, an AI-capex digestion year in FY2028 and the multiple at the peer median. Review triggers: (1) Q4-26 Data Center revenue below ~$11.5bn or a Q1-27 revenue guide below the Q4-26 actual → move toward the downside; (2) a Q1-27 guide implying >$19bn quarterly revenue with Q4 Data Center ≥ $12.35bn → our below-consensus view is likely wrong; (3) any first warrant-tranche vesting disclosure (1 GW shipped); (4) price ≥ $567 (consensus-path value, calc/advice_target_invariance.json) or ≤ $290 (base EPS at the peer median) → re-underwrite.
### 4. EV cross-check
Not used as a method (P/E primary). Key data: EV $698.6bn = market cap $705.2bn − net cash $6.6bn (calc/key_data.json).
### 5. DCF cross-check (model of record, 06_model/AMD Model.xlsx)
FCFE DCF at Re 13.21% (rf 4.94% + β 1.968 × ERP 4.20%), terminal growth 3.5%: **$188.95** per share (Best $299.04, Worst $82.10); terminal value 76% of equity value (calc/model_export.json). Gap to the P/E value: the DCF uses a high regression cost of equity (β ~2) and five explicit years with Data Center growth fading to 12% by FY2030, while a 26x NTM multiple capitalises growth well beyond 2030. Read with the reverse DCF: at the 13.09% WACC the price needs ~35% FCFF growth for ten years (calc/reverse_dcf.json). We do not average the two; the DCF says the price already discounts a long run of hyper-growth.

## E — Evaluate as circumstances change
The value changes only on: (a) a new forecast after Q4-26 results / Q1-27 guide (early Feb-2027) or HBM4 contract settlements; (b) a justified multiple change (sector risk appetite back to September levels, or AMD's premium to peers closing); (c) roll-forward to FY2028 as NTM at the next update. No small, repeated nudges.

## Integrity checks
- Inputs were fixed before the values were computed: multiples and rationales are recorded in calc/valuation_inputs.py (today's NTM multiple flat; peers-only median; AMD's own pre-peak multiple). After the red team the forecast (not the multiples) changed; the FY2027-basis values in valuation_inputs.json are labelled "fy27_basis_values_not_targets" and are not used as targets.
- No double counting: the forecast difference is in EPS only; the base multiple is unchanged (N = 0). Contra-revenue is now charged once, at 100%, in Data Center operating income (calc/critical_factor_build.json v2).
- **Invariance check:** with our EPS set to consensus, the value is $567.40 (+33.7% = time passage only; calc/advice_target_invariance.json); with our EPS it is $472.00 — the value moves with the forecast.
- Values sit within AMD's own multiple history (trailing non-GAAP P/E 15.8x–90.0x since 2022; forward FY27 24.1x–41.7x in the last 90 days).
- The FY2028 consensus proxy ($22.89) is close to the independent TIKR pre-Q3 figure ($22.80 [E804]); the proxy affects the "differentiated" label, not the value.
- All numbers above are copied from calc/*.json.

## v3 update (2026-11-29)
All figures from calc/valuation_v3.py, ntm_y2_basis.json, advice_target.json, waterfall.json, scenarios.json, scenario_inputs_note.json.
- Consensus NTM EPS one year out = 1/4 x $17.61 + 3/4 x $25.40 (Capital IQ FY2028, no longer proxied) = $23.45; ours $19.30 (J = -17.7%).
- Base value: $19.30 x 26.31x (today's NTM multiple held flat) = $507.91 (+19.6%). Time passage +$192.42; forecast -$109.05; valuation $0. Invariance: consensus EPS gives $616.96.
- Scenarios (FY2028 EPS x multiple converted at 0.942): Downside $10.70 x 15.23x = $162.89 (-61.6%); Base $20.49 x 24.79x = $507.91; Upside $28.90 x 28.18x = $814.63 (+91.9%). Upside multiple now AMD's median forward P/E since 2022 (32.0x Capital IQ) x 0.935 basis ratio = 29.9x NTM, close to the v2 choice (29.98x on 2026-09-01). Ratio 1.49.
- Model DCF $203.77 (13.2% cost of equity, 3.5% terminal growth).
- Forward P/E history (Capital IQ) replaces the trailing proxy in the valuation-history exhibit: today's 28.1x is in the cheapest fifth of 2017-2026.

## v4 update (2026-11-29) — replaces the v3 figures above
Source: calc/valuation_v4.py and the calc files it writes; red-team review 01_data/agents/red_team_v3.md.
- NTM EPS = sum of four quarters of Capital IQ quarterly consensus: $15.08 now, $23.95 one year out; ours $13.51 and $19.33 (phased by consensus quarterly shares). J = -19.3%.
- Base value: $19.33 x 28.15x (today's forward P/E) = $543.93 (+28.1%); time passage +$249.69, forecast -$130.30. Fully diluted (320m warrant shares) $457.00. Invariance $674.23. DCF $202.03.
- Scenarios, all on Capital IQ forward P/E converted at 0.956: Downside $10.43 x 13.70x = $142.93 (-66.3%; multiple = lowest since 2022, 14.3x, 2022-09-30); Base $20.22 x 26.90x = $543.93; Upside $28.63 x 30.58x = $875.68 (+106.3%; median since 2022, 32.0x). Ratio 1.60.
- No target: the methods disagree widely, and the forecast gap is not well evidenced (08_catalysts_entry.md).

## Addendum v5 (2026-11-29, later): FY2028–30 research and judgement test
- FY2028 Data Center built from customer contracts (3.62 GW, probability-weighted tranches); FY2029–30 from AMD's share of AI-chip spending (SemiAnalysis 13-Nov-2026), share +0.5pt/yr; server CPUs to 46.2% of a $170bn 2030 market. calc/fy28_30_dc_build.json; evidence E1001–E1030, E1101–E1135, E1201–E1223.
- Judgement inputs set to neutral values (cautious / neutral / generous table in the build). Model rg_dc base FY2028–30 = +48.4% / +18.5% / +24.6%; Excel model rebuilt, gates G1–G10 PASS (G4 waived: no annual EPS guidance).
- Adjusted EPS FY2027–30: $15.52 / $22.73 / $27.36 / $34.10 vs Capital IQ $17.61 / $25.40 / $33.68 / $43.96.
- Valuation: base $594 (+40.0%, time passage), fully diluted $499, DCF $230; scenarios $191 / $594 / $917; ADViCE J −11.9%.
- Differentiation check (calc/differentiation_check.json): material at neutral in every year but not robust at the generous end (−2.5% / −5.9% / −4.6%) → **not differentiated; no call**. Mechanical ADViCE "DIFFERENTIATED" overridden.
- Not yet tested: Data Center margins after FY2027 and FY2027 inputs on the cautious/neutral/generous basis.
