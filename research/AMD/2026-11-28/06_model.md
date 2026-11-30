# Model — AMD
Model of record: ~/Documents/Financial Modeling Workflow/AMD Model.xlsx (archived 06_model/AMD Model.xlsx, sha256 fbc1493aa1788ce9062dfaeff864923b8039a50cea8b2cf2b131ef9cd039c1fc; calc/model_export.json)
Critical drivers → model cells: calc/critical_drivers.json (rg_dc = F1 critical; m_dc = secondary margin view) · Model check: calc/model_check.json PASS (G4 waived — AMD gives no annual EPS guidance)
Basis: fiscal years (FY ends last Saturday of December); FY2026 = 9M actuals + Q4 guide; units $m and $/share · History FY2023–25 tied to the 10-K XBRL (configs/amd_historicals.py asserts; G3 PASS) · Config: configs/amd_config.py; research inputs data/amd/research_drivers.json written by calc/write_research_drivers.py from calc/critical_factor_build.json (v2, revised after the red team — 09_red_team.md)

## Outside view (reference class)
Classification: **volatile / cyclical grower** — AMD revenue growth FY2017–25 ranged −3.9% to +68.3% (median 23.3%) with share-gain and product-cycle swings (calc/base_rate_inputs.json).
- Data Center FY2027 growth +99.5% vs NVIDIA Data Center growth years CY2017–25 (median 68.2%, range 1.7%–216.7%): **56th percentile** (calc/base_rate.json) — inside the AI-accelerator leader's own ramp history.
- Total revenue FY2027 +65.9% vs AMD's own history: **89th percentile** (calc/base_rate_total.json), just inside the 90th-percentile flag. Evidenced reason: GW-scale agreements with OpenAI, Meta and Anthropic and $22.2bn of 2027 purchase commitments [E121][E122][E509][E129]. Consensus (+83.4%) sits beyond AMD's historical maximum.
- Industry consistency: our FY2027 AI GPU revenue $33.5bn is at most **7.2%** of a 2027 accelerator market that is at least $464bn (2026 filings floor: NVIDIA, Broadcom AI, AMD AI [E806]); consensus implies at most 9.2% (calc/implied_share.json). On the earlier interpolated $303bn size (superseded as too low) the shares were 11.0% and 14.1%. The share constraint does not bind. Customer power and ASIC substitution (Five Forces: High, rising) cap margins: Data Center margin held at ~37% from FY2029, well below NVIDIA's 67%. Terminal growth 3.5% (≤ nominal GDP).

## Drivers (critical factors are explicit rows)
| Line | FY2024A | FY2025A | FY2026E | FY2027E | FY2028E | FY2029E | Driver basis [E#] | Critical factor? |
|---|---|---|---|---|---|---|---|---|
| Data Center revenue ($M) | 12,579 | 16,635 | 33,390 | 66,619 | 86,605 | 103,926 | FY26: 9M + Q4 split (guide $17bn); FY27: server $19.5bn × 1.70 = $33.2bn [E605][E802] + 2.42 GW × ($14.21bn − $0.38bn contra) = $33.5bn AI [E601–E671][E707] | **F1** (rg_dc) |
| Data Center growth | 93.6% | 32.2% | 100.7% | 99.5% | 30.0% | 20.0% | as above; fade OUR_ESTIMATE | **F1** |
| Data Center segment margin | 27.7% | 21.7% | 33.5% | 35.9% | 36.5% | 37.0% | FY27: 36.75% pre-contra (rollforward net of HBM4/N2 inflation [E751–E771]) less contra-revenue at 100% [E810] | Secondary (m_dc) |
| Client and Gaming revenue ($M) | 9,649 | 14,550 | 14,668 | 15,401 | 16,171 | 16,818 | 9M + Q4 estimate; +5% FY27 (consensus-like) [E109] | No |
| Embedded revenue ($M) | 3,557 | 3,454 | 4,109 | 4,520 | 4,881 | 5,174 | 9M + Q4 estimate; +10% FY27 [E109] | No |
| Total revenue ($M) | 25,785 | 34,639 | 52,167 | 86,540 | 107,658 | 125,918 | sum | — |
| SBC % revenue | 5.5% | 4.7% | 3.9% | 3.0% | 2.8% | 2.7% | 9M $1,513M + Q4 ~$540M | No |
| Net income, GAAP ($M) | 1,641 | 4,335 | 9,949 | 20,435 | 27,749 | 34,490 | model | — |
| Diluted shares (M) | 1,637 | 1,636 | 1,661 | 1,677 | 1,682 | 1,682 | Q4 guide 1,668M incl. deal shares [E147]; warrants excluded (valuation sensitivity) | No |
| EPS, GAAP | $1.00 | $2.65 | $5.99 | $12.18 | $16.50 | $20.50 | model | — |
| EPS, adjusted (AMD definition) | $3.31 | $4.17 | $8.03 | $14.65 | $19.04 | $23.09 | model is_aeps (13% non-GAAP tax) | — |
| Free cash flow ($M) | 2,405 | 6,735 | 8,261 | 17,020 | 27,319 | 35,194 | CFO − capex; capex $2.5bn → $3.0bn | No |
Source: 06_model/AMD Model.xlsx Model sheet, Base case (calc/model_export.json). FY2025 FCF includes discontinued-operations cash flow ($6,735M vs $5,519M continuing).

## Ours vs consensus
| Line item | Consensus (source/date) | Ours | Diff | Explained by critical factor | Mgmt guidance (shown after our view) |
|---|---|---|---|---|---|
| FY2026 adjusted EPS | $8.09 (Yahoo, n=45, 2026-11-28) | $8.03 | −0.7% (calc/consensus_FY26_eps.json) | — (calibrated to Q4 guide) | Q4 revenue ~$17.0bn ±3%, GM ~55% [E147] |
| FY2027 revenue | $95.77bn (n=50) | $86.54bn | −9.6% (calc/consensus_FY27_rev.json) | F1: 2.42 GW recognised vs ~3.1 GW implied | 2027 ">80% growth" marker (secondary) [E515] |
| FY2027 Data Center revenue | ~$75.85bn implied (calc/consensus_implied_dc.json) | $66.62bn | −12.2% | F1 (server held at management's +70% in both) | Server CPU ">70%" [E802]; AI "significantly more than double" [E801] |
| FY2027 AI GPU revenue | ~$42.7bn implied (+207% y/y) | $33.5bn (+141%) | −21.6% (calc/model_vs_consensus_extra.json) | F1 | AI "significantly more than double" (both views comply) |
| FY2027 Data Center margin | ~38.9% implied (E753) | 35.9% | −3.0 pts | Secondary: HBM4/N2/CoWoS cost, contra-revenue | 2027 GM "slightly lower" than 56% [E758] |
| FY2027 adjusted EPS | $17.61 (n=49; range $14.51–23.66) | $14.65 | **−16.8%** (calc/consensus_FY27_eps.json: "ASSUME WE ARE WRONG until independent evidence substantiates it") | F1 (volume 1.16x Magic Number) + secondary margin (0.65x) — calc/critical_factor_build.json | LT model: EPS >$20 in 3–5 years [E207] |
Our FY2027 EPS sits $0.14 above the lowest of 49 estimates ($14.51): at the bear edge of the street (red-team point). The evidence behind the gap is graded **inconclusive** (05_insight_plan.md).

## Scenario driver sets (critical factors only)
| Driver | Downside (Worst) | Base | Upside (Best) | Basis [E#] |
|---|---|---|---|---|
| rg_dc FY2027 | +32.1% (1.4 GW × $11.0bn; server ×1.5) | +99.5% (2.42 GW × $14.21bn; server ×1.7) | +180.9% (3.2 GW × $17.5bn; server ×2.0) | calc/critical_factor_build.json |
| rg_dc FY2028–30 | 0% / 10% / 8% (AI-capex digestion, F7) | 30% / 20% / 12% | 35% / 22% / 15% | OUR_ESTIMATE |
| m_dc FY2027 | 32.7% | 35.9% | 38.2% | [E751–E771][E810] |
| m_dc FY2028–30 | 30% / 31% / 31% | 36.5% / 37% / 37% | 39% / 40% / 40% | OUR_ESTIMATE |
| d_inv (selected by sensitivity, not a critical factor) | 130 | 110 → 100 | 95 | config |
Model case outputs: FY2027 adjusted EPS Worst $10.08 / Base $14.65 / Best $20.41 (calc/scenario_metrics.json); FY2028 adjusted EPS $10.03 / $19.04 / $27.80 (calc/scenario_inputs_note.json); model FCFE DCF $82.10 / $188.95 / $299.04 per share (calc/model_export.json). The downside is built from documented contrary evidence (Fermi lease failure [E612], OpenAI compute cut [E615], ~$30k MI455X ASP [E666], HBM +121% [E762]) and the red team's AI-capex digestion path, not base minus a fixed percentage.

## v3 update (2026-11-29): server guidance and Capital IQ data
- **Why:** the primary S&P Global transcript of the Q3-26 call (via Capital IQ, supplied by the user) shows management raised FY2027 server CPU guidance to "double year-over-year" [E904]; v2 used the superseded ">70%" from the Q2 call and the September Citi conference [E907][E802].
- **Driver change:** server CPU $19.5bn x 2.0 = $39.0bn (was x 1.70); AI GPU unchanged at 2.42 GW x ($14.21bn - $0.38bn contra); Data Center FY2027 $72,469m (+117.0%) (calc/critical_factor_build.json; v2 kept as calc/critical_factor_build_v2.json). Best server x2.2, worst x1.7.
- **Model of record rebuilt and re-installed** (AMD Model.xlsx; ALL CHECKS OK; bridge gates G1-G10 PASS, G4 waived). FY2027 adjusted EPS $15.76 (was $14.65); FY2028 $20.49 (was $19.04); DCF $203.77 per share (was $188.95).
- The installed model had been re-saved on 2026-11-29 11:50 outside this workflow; a cell-by-cell comparison showed no input or formula change (only array-formula objects), so the rebuild started from the same configuration.

## v4 update (2026-11-29, after the red team on v3)
- Q4-26 segment split now follows the Q3-26 call guide [E913]: Data Center $12,819m (+50% q/q), Client & Gaming $2,940m (-21%), Embedded $1,241m (the rest of the $17.0bn midpoint). FY2026E Data Center $33,857m.
- FY2027 Client & Gaming -15% (management plans for PC unit shipments to fall by a double-digit percentage in 2027 [E913]); best -8%, worst -22%.
- Model of record rebuilt and re-installed; ALL CHECKS OK; bridge G1-G10 PASS. FY2027 adjusted EPS $15.52; FY2028 $20.22; revenue FY2027 $89,079m; DCF $202.03. These replace the v3 figures above.

## Addendum v5 (2026-11-29, later): FY2028–30 research and judgement test
- FY2028 Data Center built from customer contracts (3.62 GW, probability-weighted tranches); FY2029–30 from AMD's share of AI-chip spending (SemiAnalysis 13-Nov-2026), share +0.5pt/yr; server CPUs to 46.2% of a $170bn 2030 market. calc/fy28_30_dc_build.json; evidence E1001–E1030, E1101–E1135, E1201–E1223.
- Judgement inputs set to neutral values (cautious / neutral / generous table in the build). Model rg_dc base FY2028–30 = +48.4% / +18.5% / +24.6%; Excel model rebuilt, gates G1–G10 PASS (G4 waived: no annual EPS guidance).
- Adjusted EPS FY2027–30: $15.52 / $22.73 / $27.36 / $34.10 vs Capital IQ $17.61 / $25.40 / $33.68 / $43.96.
- Valuation: base $594 (+40.0%, time passage), fully diluted $499, DCF $230; scenarios $191 / $594 / $917; ADViCE J −11.9%.
- Differentiation check (calc/differentiation_check.json): material at neutral in every year but not robust at the generous end (−2.5% / −5.9% / −4.6%) → **not differentiated; no call**. Mechanical ADViCE "DIFFERENTIATED" overridden.
- Not yet tested: Data Center margins after FY2027 and FY2027 inputs on the cautious/neutral/generous basis.
