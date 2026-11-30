# Market expectations — AMD
As-of 2026-11-28. Consensus provider: Yahoo Finance via yfinance, retrieved 2026-11-28 19:46 UTC (01_data/snapshot_AMD.json). Definition: adjusted (non-GAAP) EPS — AMD's definition excludes SBC, intangible amortization, acquisition costs, warrant fair-value changes and investment gains, at a 13% tax rate [E145][E146].

## 1. Consensus quality (calc/consensus_*.json)
| Period | Mean | Low–high | n | Range % of mean | 7 / 30 / 60 / 90-day trend | Flags |
|---|---|---|---|---|---|---|
| Q4-26 EPS (0q) | $2.93 | $2.72–3.05 | 38 | 11.3% | 2.93 / 2.65 / 2.65 / 2.65 (+10.5% in 90 days) | — |
| Q1-27 EPS (+1q) | $3.30 | $2.45–3.67 | 35 | 36.9% | 3.30 / 3.02 / 2.96 / 2.96 (+11.4%) | WIDE DISPERSION |
| FY2026 EPS (0y) | $8.09 | $7.85–8.72 | 45 | 10.8% | 8.08 / 7.58 / 7.59 / 7.56 (+6.9%) | — |
| FY2027 EPS (+1y) | $17.61 | $14.51–23.66 | 49 | 52.0% | 17.64 / 15.86 / 15.58 / 15.33 (+14.9%) | WIDE DISPERSION |
| FY2026 revenue | $52.2bn | $50.3–56.0bn | 45 | 11.0% | — | — |
| FY2027 revenue | $95.8bn | $80.7–120.3bn | 50 | 41.3% | — | WIDE DISPERSION |
| NTM EPS (Q4-26 + ¾ FY27) | $16.14 | — | — | — | — | calc/ntm_basis.json |
Revisions in the last 30 days: FY27 EPS 35 up / 3 down; FY26 32 up / 1 down (snapshot eps_revisions). Earnings history: four straight beats vs consensus (+15.5%, +5.8%, +3.2%, +7.4% surprises, Q4-25 to Q3-26). Staleness: none flagged; the jump in revisions followed the 2026-11-03 Q3 release.
Whisper proxy: none observable for free (options-implied move not pulled — gap). Price reaction to the Q3 beat and raise: −12.3% from 2026-11-03 to 2026-11-27 vs SMH −15.1% (calc/episode_returns.json) — good news did not lift the stock; the sector move dominated.

**Three things kept separate:**
- **Published consensus** (above): FY27 revenue $95.8bn (+83.4% on FY26 consensus), EPS $17.61.
- **Management guidance:** Q4-26 revenue ~$17.0bn ±3%, non-GAAP GM ~55%, opex ~$3.75bn, 1,668M shares (2026-11-03) [E147]; Nov-2025 3–5-year model: revenue CAGR >35%, Data Center >60%, Data Center AI >80%, op. margin >35%, EPS >$20 [E207]; 2027 "above 80% growth" marker reported second-hand from the Q3 call [E515]. Weighting: management is an accurate-to-conservative quarterly guider (hit rate 92.5%; recent beats +4.6% vs midpoint; 01_governance.md) — but the 2027 marker has no track record and is unverified at first hand.
- **Investor expectations (inference):** the forward P/E on FY27 fell from ~41.7x at the Oct-6 peak to 24.1x while FY27 EPS rose 13% (calc/pe_context.json) — investors are discounting the 2027 consensus (or the durability of it) more heavily than in October. AMD still trades at a 49% premium to the peer median forward P/E (16.2x) and 2.7x NVIDIA's (9.1x).

## 2. What is priced in
**Research WACC** (calc/wacc.json): Re 13.21% = rf 4.94% (10-yr UST, 2026-11-27) + β 1.968 (weekly regression since Jul-2015, data/amd/beta_tests.json) × ERP 4.20% (Damodaran, 2026-10-01) — the same inputs as the model config; rd 5.0% pre-tax (Aug-2026 notes 4.6–5.5% [E143]); weights at market: equity $705.2bn, debt incl. leases $9.2bn → **WACC 13.09%**. To be re-run from calc/model_export.json when the model of record exports (gate G10).
**Reverse DCF** (calc/reverse_dcf.json): price $424.54, 1,668M shares, net cash $6.6bn (debt + leases $9.2bn − cash and STI $15.8bn), LTM FCFF $6.9bn (calc/ltm_fcff.json), g 3.5%, 10 years → **implied FCFF CAGR 35.3%** for ten years (29.3% at a 10.55% industry WACC: calc/reverse_dcf_w110.json).
Comparison: AMD FCF history FY2021–25 ($3.2bn → $5.5bn; [E209]) is far below that pace, but the starting point is depressed by the 2026 inventory and prepayment build (Q3-26 FCF $554M). Consensus FY27 implies ~$29.4bn of non-GAAP net income (calc/factor_sensitivity.json) — 4.25x LTM FCFF in one year (calc/expectations_ratios.json). Read: the price discounts most of the 2027 step-up **and** high growth after it; it is not pricing a collapse. The reference-class check (base-rate) comes in Phase 5.
**Relative multiple** (calc/pe_context.json, 01_data/comps.json): NTM P/E 26.3x; FY27 P/E 24.1x; peers' provider forward P/E: NVDA 9.1x (FY Jan-28), AVGO 16.2x, MRVL 19.0x, INTC 32.1x, QCOM 14.7x — median 16.2x. Historical NTM P/E series are not available from free data (gap); the only history we can build is the 90-day path (30.0x → 41.7x → 24.1x on FY27 EPS).
**Expectations translated into the critical factors:**
- F1: consensus FY27 revenue implies ~$75.9bn Data Center revenue (+127% on our FY26E $33.4bn; range $60.8–100.3bn), i.e. ~79% of revenue from Data Center (calc/consensus_implied_dc.json). At the Q4 run-rate guide ($17bn total), FY27 needs an average quarter of ~$24bn.
- F2: FY27 EPS $17.61 × 1,668M ≈ $29.4bn non-GAAP NI → ~30.7% net margin, ≈ 35% pre-tax margin at 13% tax — i.e. consensus already sits at management's ">35% operating margin" long-term target in 2027.

## 3. Sentiment and positioning
| Item | Value | Date / source |
|---|---|---|
| Ratings | 6 strong buy / 42 buy / 6 hold / 0 sell (mean 1.33) | 2026-11-28, snapshot recommendations |
| Price targets | mean $649.89, median $650, low $525, high $1,250 — every target above the price | 2026-11-28, snapshot |
| Recent actions | William Blair and Oppenheimer upgrades (Nov-2026); BofA PT $650→$700; UBS $730→$700; MS EW $510→$550; JPM Neutral $550→$575; RBC Sector Perform $540 | snapshot upgrades_downgrades |
| Short interest | 2.97% of float, 49.0M shares (prior month 38.1M, +29%); days to cover 1.5 | snapshot (provider date code 1794528000) |
| Insiders | 0 buys; $307.6M of sales in 12 months, 19 of 23 under 10b5-1 | calc/insider_summary.json |
| Institutions | 75.3% held by institutions; insiders 0.45% | snapshot |
| Price reaction asymmetry | Q3 beat-and-raise (2026-11-03) followed by −12.3% to 2026-11-27 (SMH −15.1%) | calc/episode_returns.json |
| Media tone | Mixed: "AI capex financing / circularity" concerns [E349]; MI455 timing doubts [E527]; vs record-quarter coverage [E512] | news log |
| Risk appetite | AI-semis drawdown since 2026-10-06: SMH −30.4%, NVDA −37.1%, MU −38.1%; SPY −6.5% | calc/episode_returns.json |
Read: the sell side is near-unanimously positive with targets ~53% above the price — the herd is long on paper while the tape has de-rated the group. Rising short interest from a low base.

## 4. Narrative map
| Camp | Strongest argument | Evidence [E#] |
|---|---|---|
| Bull | AMD is now the second at-scale AI compute supplier: Helios running at Anthropic, Meta, Microsoft, OpenAI, OCI; GW-scale agreements with OpenAI (6 GW), Meta (6 GW), Anthropic (2 GW); purchase commitments of $48.8bn show supply secured for 2027; Q4 guide +66% y/y; management marker >80% growth in 2027; EPYC at record 35.5% x86 server unit share with agentic AI lifting CPU demand; stock de-rated from 42x to 24x FY27 EPS while estimates rose | [E512][E121][E122][E509][E129][E147][E515][E401][E408]; calc/pe_context.json |
| Bear | The GW deals are bought: warrants on 320M shares ($4.5bn contra-revenue to come), $8.5bn guarantees, $13.3bn leases to assign, $6.2bn compute backstop, $5.1bn equity commitments — AMD is financing its customers; MI455X volume may slip into 2027 (TrendForce); custom ASICs (Broadcom AI $57.6bn) and NVIDIA Rubin take the incremental GW; Data Center margin (34%) is half NVIDIA's and ROIC is below WACC; Q3-26 FCF only $554M; consensus already sits on management's marker and long-term margin target; still 49% premium to peers' P/E | [E124][E216][E527][E322][E343][E332][E331][E144]; calc/pe_context.json |

## v3 update (2026-11-29): S&P Capital IQ consensus (user-supplied export)
- FY2028 consensus now available: adjusted EPS $25.40 (35 of 36 analysts), revenue $134,300m (39), EBITDA $47,060m; FY2027 EBITDA $31,981m (calc/capiq_consensus.json) [E901]. FY2026-FY2027 EPS and revenue means equal the Yahoo snapshot.
- Revisions: FY2027 EPS consensus $10.04 a year ago, $15.33 three months ago, $17.61 now; 39 up vs 4 down in the last month [E902].
- Forward multiple history: Capital IQ P/NTM EPS 28.1x, 18th percentile of 2016-2026 monthly closes; median 37.6x, median since 2022 32.0x (calc/ntm_pe_history.json) [E903]. Capital IQ's NTM EPS ($15.08) differs from ours ($16.14) by definition; our-to-Capital-IQ multiple ratio 0.935.
- Management's FY2027 markers from the primary Q3-26 transcript: company revenue growth "greater than 80%", server about double, data center AI "significantly more than double" [E904]. Analysts on the call frame "roughly 3 gigawatts" of 2027 deployments [E905] and a "$15 billion to $20 billion per gigawatt" revenue range [E906].
