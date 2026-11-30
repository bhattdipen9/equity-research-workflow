# Critical factors — AMD

## 1. Magic Number (materiality) — from `er_calc.py materiality` (calc/materiality.json)
| Base EPS (basis & period) | Threshold | ΔNI | Magic Number (pre-tax) | Volume test (rev $, margin used) | Price test (% rev) | Expense test |
|---|---|---|---|---|---|---|
| $16.136 NTM consensus adjusted EPS (Q4-26 + ¾ FY2027; Yahoo, 2026-11-28; calc/ntm_basis.json) × 1,668M shares | 10% | $2,691.5M | **$3,093.7M** | $6,870.2M of revenue at 45.0% incremental margin (Q3 vs Q2-26 non-GAAP) = 7.7% of NTM revenue $88.9bn | 3.48% of revenue | $3,093.7M |
Tax 13% = AMD non-GAAP rate (same basis as the model's adjusted EPS). No NCI.

## 2. HELP discovery
### H — Historical episodes (`market_data.py relperf`; calc/episode_returns.json)
| Window | Rel. return vs bench | Stock-specific or sector-wide? | Consensus NTM EPS moved? | Cause (doc + page) | Can it recur in horizon? |
|---|---|---|---|---|---|
| 2026-03-03 → 2026-10-06 | AMD +240.1% vs SPY +15.4%, SMH +61.7%, NVDA +33.2% | Stock-specific on top of a sector rally | Yes: Meta 6 GW deal (Feb), Q1/Q2 beats, Anthropic 2 GW (Jul); FY27 consensus rose (+14.9% in the last 90 days alone) | Meta MPA [E511]; Anthropic [E509]; Q1/Q2 releases [E517][E518] | Yes — new GW deals or a pull-in of the ramp would repeat it |
| 2026-10-06 → 2026-11-27 | AMD −34.6% vs SPY −6.5%, SMH −30.4%, NVDA −37.1% | Sector-wide (AI semis de-rating) | No — consensus kept rising (FY27 $15.33 → $17.61 over 90 days) | No AMD-specific cause found by the news sweep; TrendForce MI455 timing report (2026-10-06) coincides with the peak [E527]; sector concerns on AI-capex financing [E349] | Yes — the multiple, not the estimates, moved: re-rating risk both ways |
| 2026-05-01 → 2026-11-01 (vs SMH) | −23.7% vs sector | Partly stock-specific | — | Q2 print: stock fell despite a beat; SpaceX/xAI "exclusively NVIDIA" (Aug) [E514][E517] | Customer-loss headlines can recur |
| 2024-08 → 2025-02 | −36.2% vs SPY | Stock-specific | Yes, down | Instinct 2024 "more than $5bn" seen as a disappointment [E318] | Yes — AI GPU revenue vs expectations is the recurring driver |
| 2025-04 → 2025-10 | +113.9% vs SPY | Stock-specific | Yes, up | OpenAI 6 GW agreement (Oct-2025) [E121] | Yes |
Read: every large AMD-specific move in the last two years came from **AI GPU revenue expectations** (deals, or disappointment vs them). The latest drawdown is a sector multiple compression while AMD's estimates rose.

### E — Emerging
| Item | Source [E#] | Why it might matter |
|---|---|---|
| 2027 revenue growth "above 80%" marker (secondary report of the Q3-26 call) | [E515][E208] | Consensus FY27 revenue $95.8bn (+83.4%) sits right on management's marker (calc/consensus_implied_dc.json): consensus has anchored to it |
| MI455X production timing: TrendForce/Taiwan press say 1H-27 production, volume in 2027; earlier SemiAnalysis claim of a Q2-27 ramp, denied by AMD | [E527][E532] | Timing of GW deliveries inside FY2027 drives the revenue number |
| Customer warrants booked as contra-revenue; $4.5bn unrecognised; quarterly amount undisclosed | [E123][E124] | Revenue and margin are reported net of an equity "discount" that consensus may not model consistently |
| Purchase commitments $48.8bn ($22.2bn in 2027), inventory $11.5bn | [E129][E144] | AMD has bought supply for a very large 2027; scale of commitments is a read on management's internal plan |
| Off-balance-sheet support: guarantees $8.5bn, leases $13.3bn, compute backstop $6.2bn, equity $5.1bn | [E216] | Revenue quality; AMD part-finances its customers |
| Consensus FY27 EPS range $14.51–23.66 (52% of mean); revenue $80.7–120.3bn; 90-day revisions +14.9% | snapshot quality_flags | Highly debated; estimates moving fast |
| Q4-26 guide: non-GAAP GM ~55% vs 56% in Q3 as Helios scales | [E147] | First sign of rack-scale mix pressure on margin |
| Custom ASICs (Broadcom AI $57.6bn FY26) and Google TPU sales to third parties | [E322][E337] | Substitution for AMD's GW customers |
| Arm server share >20% in 2026E, ~30% in 2027E | [E407] | EPYC growth risk (below materiality — see §6) |
| DRAM shortage: PC units −20.1% in Q3-26, IDC 2026 −11.3% | [E422][E424] | Client risk (below materiality) |

### L — Live
Public desk research cannot see deployment schedules or contract prices. Questions for the user's live sources (no current AMD employees; no MNPI) are in 05_insight_plan.md. F1's I score (3) and F2's C score depend partly on them.

## 3. "List Everything" table (forward-restated; 1–5, 5 = strongly agree)
Zones: V=volume, P=pricing, OC=operating cost, O=other (tax/buyback/shares), N=none. Knowability: K / U-R / U-I.
| # | Factor (restated as future event) | E | Zone | Pretax impact est. vs Magic # | P | K/U-R/U-I | Source to forecast it | I | C (5 = consensus poor) | T |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Will AMD's 2027 Data Center AI GPU revenue differ materially from the ~$75.9bn Data Center total consensus implies, because GW deployments land at a different time or revenue per GW? | 5 | V | ±$10bn revenue × 45% = $4.5bn (1.45x Magic #) | 4 | U-R | TSMC/CoWoS and HBM supplier commentary, customer capex and site/power filings, ODM/OEM disclosures, AMD purchase commitments and inventory | 3 | 4 — FY27 revenue range $80.7–120.3bn; consensus sits on a second-hand management marker | 16 |
| F2 | Will 2027 Data Center margin (after contra-revenue, rack-scale mix and HBM cost) differ materially from what consensus EPS implies? | 4 | P/OC | ±3 pts on ~$75bn = $2.25bn + contra-revenue ~$1.1bn/yr ≈ $3.4bn (1.1x Magic #) | 3 | K/U-R | Warrant terms and grant-date values (10-Q), Q4 GM guide, peers' rack-scale margins, HBM pricing | 4 | 4 — contra-revenue undisclosed by quarter; EPS range 52% of mean | 15 |
| F3 | Will per-share dilution in the next 12 months (first warrant tranches, deal stock) be material? | 2 | O | first tranche each: −3.1% EPS ≈ $0.96bn equivalent (calc/dilution_items.json) | 3 | K | Warrant exhibits, 10-Q vesting disclosures | 4 | 3 | 12 |
| F4 | Will EPYC revenue differ materially as Arm and Intel 18A compete? | 2 | V | ±$1.5bn × 50% = $0.75bn | 3 | U-R | Mercury/TrendForce share data, hyperscaler CPU announcements | 3 | 2 — share data widely followed | 10 |
| F5 | Will PC demand under the DRAM shortage cut Client revenue materially? | 1 | V | Client −10% (~$1.2bn) × 30% ≈ $0.36bn | 4 | K | IDC/Gartner shipments, DRAM prices | 4 | 2 — widely flagged | 11 |
| F6 | Will China licences/tariffs change AMD AI revenue materially? | 1 | V | ±$1bn × 45% = $0.45bn | 3 | U-I (policy) | — | 2 | 2 | 8 |
| F7 | Will AI-capex financing stress cut orders from AMD's GW customers or trigger AMD guarantees? | 5 | V/O | a lost GW customer ≫ Magic # | 2 | U-I/U-R (macro, financing markets) | Hyperscaler FCF, credit spreads, lease filings | 2 | 3 | 12 |
| F8 | Gaming / console cycle | 1 | V | ~$0.18bn | 3 | K | Console makers | 3 | 1 | 8 |
| F9 | Embedded recovery | 1 | V | ~$0.18bn | 3 | K | Distributor data | 3 | 1 | 8 |
Pre-tax impacts are from calc/materiality.json (items F-a to F-j) and calc/dilution_items.json.

## 4. EPIC gate (`er_calc.py epic`, calc/epic.json) — all four must pass; ranked
| Rank | Factor | E | P | I | C | T | Status |
|---|---|---|---|---|---|---|---|
| 1 | F1 2027 Data Center AI GPU revenue (GW timing × revenue per GW) | 5 | 4 | 3 | 4 | 16 | **CRITICAL** (volume gap alone 1.16x Magic Number after the red team) |
| 2 | F2 2027 Data Center margin (contra-revenue, rack-scale mix, HBM/CoWoS cost) | 2 | 3 | 4 | 4 | 13 | Deprioritise to **secondary / watch** after the red team (fails E: margin gap alone 0.65x Magic Number, calc/critical_factor_build.json v2); still in the model as m_dc |
| 3 | F7 AI-capex financing stress at customers | 5 | 2 | 2 | 3 | 12 | WATCH (low P, high E; knowability capped: macro/financing) |
| 4 | F3 Dilution in the horizon | 2 | 3 | 4 | 3 | 12 | Deprioritise (fails E in 12 months; full 320M is a valuation input) |
| 5 | F5 Client PC demand | 1 | 4 | 4 | 2 | 11 | Deprioritise (fails E, C) |
| 6 | F4 Server CPU share | 2 | 3 | 3 | 2 | 10 | Deprioritise (fails E, C) |
| 7 | F6 China licences | 1 | 3 | 2 | 2 | 8 | Deprioritise (fails E, I, C) |
| 8 | F8 Gaming | 1 | 3 | 3 | 1 | 8 | Deprioritise (fails E, C) |
| 9 | F9 Embedded | 1 | 3 | 3 | 1 | 8 | Deprioritise (fails E, C) |
Score note: F3 was first scored E=4 on full vesting (320M shares, −16.1% EPS); it was rescored E=2 because full vesting needs 6 GW per customer and share-price targets that run to 2030 — inside 12 months only first tranches are plausible (−3.1%). Full dilution goes into valuation per share (Phase 6).

Post-red-team note (2026-11-28): F2 was rescored E=2 because, on the exact Data Center OI bridge, the margin difference alone is 0.65x the Magic Number (calc/epic.json re-run). One critical factor remains (F1); the margin view stays as a secondary driver and a watch item. F1 itself was rebuilt: server CPU at management's +70% [E802], no unsourced slip haircut, 2.42 GW (calc/critical_factor_build.json).

## 5. Critical factors → assumptions (neutral wording; each answerable by a source)
| Critical factor | Mechanism → P&L line | Assumption #1 | Assumption #2 | Consensus assumption (source/date) | Falsifier (what would prove us wrong) |
|---|---|---|---|---|---|
| **F1** 2027 Data Center AI GPU revenue | GW deployed in FY2027 × AMD revenue per GW (GPU + CPU + NIC content, net of contra-revenue) → Data Center revenue → segment OI at ~45% incremental margin. Sensitivity: each $1bn of Data Center revenue ≈ $0.45bn pre-tax ≈ $0.235 EPS (1.46% of NTM EPS; calc/factor_sensitivity.json) | A1.1: Assess how many GW of AMD GPUs (OpenAI, Meta, Anthropic, Microsoft, OCI, HUMAIN, others) will be deployed and recognised as AMD revenue within FY2027, given MI455X production timing, CoWoS/HBM allocation and site power | A1.2: Assess AMD revenue per GW of deployment (AMD content per GW, pricing vs NVIDIA, share of the rack AMD actually invoices given Helios is licensed, not sold) | Unknown directly — proxy: consensus FY27 revenue $95.8bn (n=50; Yahoo 2026-11-28) implies ~$75.9bn Data Center (+127%), calc/consensus_implied_dc.json; management marker ">80% growth in 2027" (secondary, Q3 call) [E515] | Evidence that ≥ the consensus-implied GW volume ships on time (e.g., Q4-26 Data Center revenue ≥ $12.35bn (guide-implied, OUR_ESTIMATE split) and a Q1-27 guide implying a further step-up; TSMC/HBM suppliers confirming AMD allocation for 2027 volume) would refute a below-consensus view; the reverse refutes an above-consensus view |
| **F2** 2027 Data Center margin | Data Center segment OI margin = GPU/CPU mix × pricing − HBM/CoWoS cost − contra-revenue (warrant grant-date value recognised with revenue) → segment OI → non-GAAP EPS | A2.1: Assess the contra-revenue recognised per $ of qualifying revenue (grant-date value $4.5bn unrecognised; $14.25/share weighted grant-date fair value) and whether consensus revenue/margin is net of it | A2.2: Assess the 2027 Data Center gross/operating margin trajectory under rack-scale (Helios) mix and HBM4 pricing, vs Q3-26 33.7% segment margin and the Q4 55% GM guide | Unknown — proxy: consensus FY27 EPS $17.61 on $95.8bn revenue implies ~$29.4bn non-GAAP net income at 1,668M shares (30.7% net margin; calc/factor_sensitivity.json) | Q4-26/Q1-27 Data Center margin holding ≥ 34% while MI450 volume ramps, with contra-revenue disclosed below ~1.5% of revenue, would refute a margin-pressure view |

## 6. Explicitly ignored (non-factors & "vortex" items) and why
| Item | Fails which EPIC test | Quantified reason |
|---|---|---|
| Server CPU share vs Arm/Intel (F4) | E, C | ±$1.5bn revenue ≈ $0.75bn pre-tax = 24% of the Magic Number; Mercury share data are widely followed |
| Client PC demand / DRAM shortage (F5) | E, C | −10% Client ≈ $0.36bn pre-tax = 12% of Magic Number; IDC cuts already public |
| China AI licences and tariffs (F6) | E, I, C | ±$1bn China revenue ≈ $0.45bn pre-tax; policy outcomes unknowable (U-I) — scenario input |
| Gaming and consoles (F8) | E, C | ~$0.18bn pre-tax; late-cycle trough widely known |
| Embedded (F9) | E, C | ~$0.18bn pre-tax |
| Dilution inside 12 months (F3) | E | First tranches ≈ −3.1% EPS ≈ $0.96bn equivalent; full 320M shares (−16.1%) handled in valuation per share |
| Opex variance (F-i) | E | ±3% of ~$16bn ≈ $0.48bn |
| Interest and other income (F-j) | E | ±$0.1bn |
| Quarterly warrant fair-value swings | non-GAAP excluded; non-cash | Excluded from consensus EPS by definition |

## 7. Watch list (low P / high E — re-score after each earnings release)
- **F7 AI-capex financing stress** at AMD's GW customers (OpenAI, Anthropic, AI clouds): a lost or deferred GW is ≫ the Magic Number, and AMD's guarantees ($8.5bn) and compute backstop ($6.2bn) would turn into cash costs. Triggers: partner financing failures, hyperscaler capex cuts, credit-spread widening on AI-infrastructure debt.
- **Full warrant vesting** (320M shares; −16.1% EPS) — re-score when 10-Qs disclose vested tranches.
- **A GW customer moving to ASICs or NVIDIA** (e.g., SpaceX/xAI "exclusively NVIDIA" [E514]).
- **Export-policy change** allowing (or blocking) MI-series sales to China at scale.

## v4 update (2026-11-29)
Magic Number now on the Capital IQ quarterly NTM basis: 10% of $15.08 = $2,891.9m pre-tax, ~$6.42bn of revenue (calc/materiality.json). F1 (GW recognised in FY2027) stays the critical factor but its gap shrank after management's 2026-11-03 guidance (server ~double, PC units down double digits): consensus implies 2.5-3.2 GW vs our 2.42; volume effect 0.88x, margin effect 0.57x, combined 1.45x (calc/critical_factor_build.json). Consensus-implied DC revenue ~$79.2bn and margin ~38.2% (calc/consensus_implied_dc.json, calc/consensus_implied_margin.json).
