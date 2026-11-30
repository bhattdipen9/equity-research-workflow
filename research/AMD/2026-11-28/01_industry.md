# Industry and competitive analysis — AMD
Method: CFA L1 Equities LM9 (Define → Survey → Five Forces → PESTLE → Competitive position). As-of 2026-11-28. Every figure cites [E#] or calc/*.json. Agent working files: 01_data/agents/industry_ai_accel.md, industry_cpu.md.

## 1. Classification
| Scheme | Label | Source / date |
|---|---|---|
| SEC SIC | 3674 Semiconductors & Related Devices | 01_data/profile_AMD.json (2026-11-28) |
| Provider sector / industry (Yahoo scheme) | Technology / Semiconductors | 01_data/snapshot_AMD.json (2026-11-28) |
| GICS / ICB (only if citable) | not used (no citable public source retrieved) | — |

Segment → economic industry map (9M-26 shares from calc/company_ratios.json):
| Segment | % revenue | % segment op. profit | Economic industry we use | Geography of market |
|---|---|---|---|---|
| Data Center — Instinct GPUs | part of 59.8% (split not disclosed) | part of 69.4% | Data-center AI accelerators (merchant GPUs + custom ASICs) | Global ex-China (China gated by export licences) |
| Data Center — EPYC | part of 59.8% | part of 69.4% | Server CPUs (x86 + Arm) | Global |
| Client | 25.3% | Client and Gaming 18.2% | PC CPUs (x86 + Arm) | Global; China government PCs closing to US vendors |
| Gaming | 6.5% | (in Client and Gaming) | Discrete gaming GPUs; console SoCs | Global — context only (<10% revenue) |
| Embedded | 8.4% | 12.4% | Embedded processors / FPGAs | Global — context only (<10% revenue) |

Client and Gaming and Embedded shares of 9M-26 segment operating income: 1,730 and 1,177 of 9,491 (calc/company_ratios.json, segment_oi_9m_total).

Classification limitations (verdict for each):
| Limitation | Verdict and evidence |
|---|---|
| Business-model variation within the group | Material. SIC 3674 mixes fabless designers (AMD, NVIDIA), an IDM with foundry losses (Intel: FY2025 ROIC −1.3%) and custom-silicon design partners (Broadcom, Marvell). Margin structures differ widely: NVIDIA Compute & Networking 67.3% vs AMD Data Center 21.7% (FY2025) [E331][E332]. |
| Multi-industry company / competitors classified elsewhere | Material. AMD's two biggest AI competitors after NVIDIA are its own customers' in-house chips (TPU, Trainium, MTIA) and Broadcom's custom ASICs; Arm server CPUs are captive inside AWS, Google, Microsoft [E406][E409][E413]. |
| Geography / segmented markets | China is a segmented market for AI accelerators: licences, a 25% US-inspection tariff and Huawei's 28% of China units in 1H26 [E339][E344][E345]. |
| Reclassification or composition change over time | AMD combined Client and Gaming in 2025 (history recast) [E107]; NVIDIA stopped splitting compute vs networking in FY27 [E316]. Use restated series. |

Cycle-sensitivity group: AI accelerators GROWTH (calc/industry_growth.json: NVIDIA Data Center proxy CAGR 83.3% vs US nominal GDP 5.7%, 0 years down while GDP rose). PC units MATURE / DECLINING (calc/cpu_industry_growth.json: 0.30% CAGR vs world real GDP 2.77%) [E422][E423].
Peer set (chosen on economics): NVDA, AVGO, MRVL, INTC, QCOM · Excluded label peers and why: NXPI and LSCC (embedded/FPGA only, <10% of AMD revenue); ARM (Arm-based competitor but files as a foreign private issuer, no 10-Q LTM); proxy pay peers outside AMD's competitor categories (Adobe, Cisco, Oracle, IBM, Salesforce, Intuit, SAP) and suppliers (Micron, Applied Materials, Lam Research, Analog Devices).
**What this changes:** value — AMD is valued against AI-compute peers (NVDA, AVGO, MRVL) and CPU peers (INTC, QCOM), not the SIC group; the Excel Comps sheet must carry the same five tickers (gate G10).

## 2. Industry survey
### Size (top-down vs bottom-up; calc/market_share.json, calc/market_share_2024.json)
| Estimate | Approach | Value | Period | Scope | Source [E#] |
|---|---|---|---|---|---|
| Omdia | Top-down (third party) | $123bn | 2024 | GPU + AI accelerators | [E303] |
| Yole | Top-down (third party) | $110bn | 2024 | DC GPU + AI ASIC | [E304] |
| Omdia | Top-down (third party) | ~$207bn | 2025 | AI DC chips | [E303] |
| Futurum | Top-down (third party) | $205.6bn | 2025 | DC GPU + custom XPU | [E305] |
| Dell'Oro | Top-down (third party) | $446bn | 2029 | DC accelerators | [E306] |
| AMD | Management TAM | $500bn+ | 2028 | AI accelerators | [E301] (MGMT_CLAIM) |
| NVIDIA DC compute + Broadcom AI + Marvell XPU | Bottom-up (segment revenue) | 89% of the 2025 size estimate | 2025 | merchant + custom | calc/market_share.json |
| Server CPUs (FactSet, from company announcements) | Top-down | $30–35bn | 2025 | all architectures | [E413] |

Bottom-up coverage: 89% of the 2025 range from three named firms; AMD Instinct is a disclosed gap (only "more than $5bn" for 2024 [E318]). 2024 inputs flag bottom-up > top-down (scope mismatch: NVIDIA compute includes systems and CPUs, Broadcom includes networking) — so 2024 shares are indicative only. AMD's own TAM ($500bn+ in 2028) sits above every third-party figure found (Dell'Oro $446bn for 2029, Omdia $286bn for 2030) [E301][E303][E306].

### Growth vs the economy (calc/industry_growth.json, calc/cpu_industry_growth.json)
| Industry | Industry CAGR | GDP CAGR | Elasticity (β) | Correlation | Years industry ↓ while GDP ↑ | Indicative class | Life-cycle stage |
|---|---|---|---|---|---|---|---|
| AI accelerators (NVIDIA DC proxy, CY2016–25) | 83.3% | 5.7% (US nominal) | −3.92 | −0.20 | 0 | GROWTH | Growth (early, capex-funded) |
| PC units (IDC, 2015–25) | 0.30% | 2.77% (world real) | −0.59 | — | — | MATURE / DECLINING | Mature; 2026 shipments −20.1% y/y in Q3 on the DRAM shortage [E422] |

Server CPU units: TrendForce +31% in 2026 and >40% in 2027 (THIRD_PARTY_VIEW) [E407]; no revenue series exists to test against GDP (gap).
Key life-cycle question: how long the AI build-out keeps above-trend growth when hyperscaler free cash flow has turned negative (Amazon TTM FCF −$42.4bn; Alphabet Q3-26 −$9.1bn) and capex is increasingly debt- and vendor-funded [E328][E348]. Omdia calls growth "likely peaking" [E303].

### Profitability (calc/roic_spread.json, calc/cpu_roic_spread.json)
| Year | Industry op. margin | Industry ROIC (IC-weighted) | WACC | Spread | ROIC/WACC | Min–max ROIC across firms |
|---|---|---|---|---|---|---|
| CY2024 (NVIDIA, AMD) | n/a | 81.1% | 10.55% | +70.6 pts | 7.7x | 2.9% (AMD) – 198.2% (NVIDIA) |
| CY2025 (NVIDIA, AVGO, MRVL, AMD, INTC) | n/a | 32.7% | 10.55% | +22.1 pts | 3.1x | −1.3% (Intel) – 149.8% (NVIDIA) |

WACC 10.55% = Damodaran US semiconductors (Jan-2026), one industry WACC for all firms [E330]. AMD CY2025 ROIC 5.3% (AI-accelerator input, 21% tax fallback) or 5.9% (CPU input, different tax treatment) — both below WACC, held down by ~$41.8bn of Xilinx goodwill and acquired intangibles in invested capital [E437].
Read: value creation is **firm-specific** (NVIDIA ~15x WACC; Broadcom modestly above; AMD, Marvell, Intel below). Segment margins: NVIDIA Compute & Networking 67.3%, Broadcom semiconductors 57.6%, AMD Data Center 21.7% (FY2025) → 33.7% (Q3-26) [E331][E332].

### Market share and concentration (calc/market_share*.json, calc/hhi*.json)
| Firm | Share range (low–high) | 3–5 yr trend | Organic vs acquired | Basis (segment) |
|---|---|---|---|---|
| NVIDIA (AI accelerators) | 78.4–79.0% (2025); 83.1–92.9% (2024) | Falling slowly as ASICs grow | Organic (Mellanox 2020 in networking) | DC compute revenue / top-down size |
| Broadcom (AI, incl. networking) | 9.7% (2025); 9.9–11.1% (2024) | Rising fastest: AI revenue $12.2bn FY24 → $57.6bn FY26 incl. Q4 guide | Organic | AI semiconductor revenue [E321][E322] |
| AMD Instinct | ≥4.1–4.5% (2024); 2025–26 gap | Unknown (not disclosed) | ZT design team (2025) | "more than $5bn" 2024 [E318] |
| AMD x86 server units | 35.5% (Q3-26) vs 7.1% (Q4-20) | Rising steadily | Organic | Mercury Research via press [E401][E406] |
| AMD x86 client units | 29.3% (Q3-26) vs 30.3% (Q2-26) | Desktop −5 pts in Q3-26 | Organic | Mercury via press [E402][E403] |
| Arm in servers (all architectures) | >10% (2025) → >20% (2026E) → ~30% (2027E) | Rising | — | TrendForce [E407] |

HHI: AI accelerators 2025 (named firms only) = 6,288 (calc/hhi.json; lower bound, 10.9% unallocated); x86 server units Q3-26 = 5,420.5 (calc/hhi_x86_server.json); x86 client units Q3-26 = 5,857.0 (calc/hhi_x86_client.json). Assumptions: shares as reported; x86-only bases ignore Arm. All highly concentrated (>1,800).
Entrants / exits: OpenAI–Broadcom 10 GW ASIC programme (from 2H26, slip reported) [E336]; Google selling TPUs to Anthropic, Meta and others [E337]; Qualcomm AI200 with Humain [E338]; Huawei and Cambricon in China [E339]; NVIDIA Vera CPU, Intel 18A Xeons in servers; Intel Gaudi effectively exited [E326].
**What this changes:** forecast — AMD's 2027 consensus implies a step-change in AI share from a base it does not disclose; any forecast must show the implied share of a third-party market size and evidence for a gain beyond trend (Phase 5 constraint).

## 3. Porter's Five Forces (intensity: Low / Moderate / High)
| Force | Rating | Direction over horizon | Key drivers and evidence [E#] |
|---|---|---|---|
| Threat of entrants | Moderate (merchant GPU: High barriers; ASIC: Low) | Rising | CUDA vs ROCm software, CoWoS allocation and rack integration protect merchant GPUs; hyperscaler ASICs enter via Broadcom/Marvell/MediaTek; Qualcomm, Huawei entering [E336]–[E339] |
| Threat of substitutes | High | Rising | Custom ASICs grow faster than GPUs (Counterpoint: ASIC units ×3 2024–27; Dell'Oro: custom 50% of units by 2029); Arm replacing x86 in hyperscaler CPUs [E306][E310][E407][E409] |
| Supplier power | High | Stable-to-rising | TSMC sole source; CoWoS ~120–130k wafers/month with NVIDIA ~50–60% vs AMD ~11% (low confidence); HBM from three suppliers, SK hynix 56.4% and demand > supply; DRAM shortage hitting PCs [E340][E341][E424] |
| Customer power | High | Rising | NVIDIA's two largest direct customers 22% and 14% of FY26 revenue; Broadcom top-5 ~40%; AMD pays in equity (warrants on 320M shares, $4.5bn contra-revenue) and balance-sheet support to win GW deployments [E333][E324][E334][E216] |
| Rivalry | High | Rising | Annual cadence (Vera Rubin shipping Nov-2026 vs MI450/Helios ramp from Q3-26; MI500 vs Rubin Ultra in 2027); Intel regaining desktop share; Intel raised prices on select CPUs in 2026 [E315][E343][E403][E432] |

Consistency with ROIC − WACC: forces are intense, yet the industry spread is +22 pts — explained entirely by NVIDIA's firm-level moat; AMD's negative spread is what intense forces predict for a challenger.
Strategic responses observed: vertical integration into systems (AMD–ZT Systems, Helios; NVIDIA racks); vendor financing (NVIDIA $22.3bn of equity stakes and lease guarantees; AMD warrants, guarantees, equity commitments) [E348]; customers integrating backward into silicon.
Force most likely to dominate in the horizon: **customer power combined with substitutes** — a handful of buyers with in-house alternatives can extract price (warrants, contra-revenue) and shift volume between AMD, NVIDIA and their ASICs. Scenario: AMD wins GW-scale volume but at Data Center margins well below NVIDIA's, with part of the price paid in stock.
**What this changes:** forecast — Data Center margin should not be assumed to converge to NVIDIA's; contra-revenue and dilution are part of the price. Risk — a buyer shifting a GW to ASICs or NVIDIA moves AMD revenue by more than the Magic Number.

## 4. Economic moat
| Source | AMD | NVIDIA | Broadcom (custom ASIC) | Durability | Evidence [E#] |
|---|---|---|---|---|---|
| Intangible assets | x86 licence (cross-licence with Intel); chiplet/packaging IP; ROCm (behind CUDA) | CUDA ecosystem, NVLink | Custom-silicon design IP, SerDes | x86 licence: indefinite but x86 itself being substituted; ROCm: weak | [E101][E350] |
| Switching costs | Low–moderate (customers dual-source deliberately) | High (software) | High once a chip is co-designed | Finite | [E350] |
| Network effect | Weak (developer base smaller: 46% use/evaluate AMD vs 85% NVIDIA) | Strong | None | — | [E350] |
| Cost advantage | None demonstrated (DC margin below peers) | Scale | Scale in networking | — | [E331][E332] |
| Efficient scale | Duopoly in x86 | Leader in merchant GPU | Few ASIC partners | Eroding as Arm/ASICs scale | calc/hhi_x86_server.json |
Moat is: **firm-specific to NVIDIA** in accelerators; AMD's moat is narrow — the x86 duopoly position (eroding) plus its role as the credible second merchant source that buyers want to keep alive. **What this changes:** valuation — no basis for a premium to NVIDIA's multiple on moat grounds; terminal returns should fade toward WACC.

## 5. PESTLE (external influences on growth and share)
| Influence | Specific item | Direction (industry / AMD vs peers) | Moves growth, share, margin or risk | Timing | Rough pre-tax impact | K / U-R / U-I | Evidence [E#] |
|---|---|---|---|---|---|---|---|
| Political | US export licences for China (MI308/MI325); 15% revenue-share expectation never codified | Negative industry; AMD ≈ NVIDIA | Growth, risk | Ongoing | ±$0.45bn (±$1bn China revenue × 45%), calc/materiality.json | U-I | [E344][E346][E522][E523] |
| Economic | AI capex financing: hyperscaler FCF negative, debt- and vendor-funded capex | Negative industry risk; AMD more exposed (smaller, uses guarantees/warrants) | Growth, risk | 2027 | Swing in GW orders: > Magic Number | U-R | [E328][E348][E349] |
| Social | Enterprise adoption of AMD GPUs (46% use/evaluate vs 85% NVIDIA) | Mildly positive for AMD | Share | 2026–28 | small | U-R | [E350] |
| Technological | Shift to inference favours ASICs; agentic AI raises CPU:GPU ratios (1:8 → 1:2–1:1 claims) | Mixed: negative for GPU share, positive for EPYC | Share, growth | 2026–28 | CPU: ±$0.75bn pretax (calc/materiality.json F-d) | U-R | [E408][E413][E406] |
| Legal | Section 232 25% tariff on chips routed through US inspection; US data-center use exempt | Neutral-negative | Margin (China shipments) | 2026 | small | K | [E345][E524] |
| Environmental | Power-grid limits (PJM at cap, 6,831 MW shortfall; AEP 190 GW queue) set deployment timing; AMD commitments could require payments if partners' sites slip | Negative industry timing risk; AMD exposed via guarantees | Growth timing, risk | 2027 | Timing of GW revenue | U-R | [E347][E140] |
Innovation matrix placement: AI accelerators are **sustaining** innovation on an annual cadence for incumbents; custom ASICs are a **disruptive** substitute for merchant GPUs in inference.
**What this changes:** scenarios — export policy and grid power are scenario inputs (U-I / timing), not critical factors; AI-capex financing feeds the bear case.

## 6. Competitive position
| Metric | AMD | NVIDIA | Broadcom | Intel |
|---|---|---|---|---|
| Organic share trend | Server CPU up strongly; AI GPU undisclosed; client flat-down | AI accelerators slowly down from ~80% | AI share rising fastest | x86 server units down; desktop up in Q3-26 |
| Revenue growth | 9M-26 +44.3% (calc/company_ratios.json) | Q3 FY27 DC $107.6bn [E315] | AI $12.2bn → $57.6bn FY24–26 [E321][E322] | Flat |
| Operating margin | DC 21.7% FY25 → 33.7% Q3-26 | C&N 67.3% | Semis 57.6% | DCAI 41.5% (Q3-26) [E416] |
| ROIC − WACC (CY2025) | −5.2 pts | +139.2 pts | +5.2 pts | −11.9 pts |
| Exposure to dominant force (buyer power + substitutes) | Highest (few GW buyers, paid partly in equity) | High but with software lock-in | Is the substitute | Moderate |
ROIC − WACC from calc/roic_spread.json.
Strategy and whether evidence supports it: AMD's strategy is to be the open, full-stack second source (GPUs + EPYC + networking + Helios design, ROCm), winning anchor GW customers with equity incentives. Evidence supports demand (Data Center +97% y/y in Q3-26; five customers running Helios) [E512]; evidence does not yet show it earns its cost of capital, and the anchor deals are price-concessionary.

## 7. Data gaps (visible, never filled with guesses)
- AMD Instinct revenue for 2025–26; EPYC revenue; therefore AMD's AI share is unknown after 2024.
- Year-by-year third-party accelerator market size for 2026–27 (paywalled); NVIDIA compute/networking split from FY27; Broadcom XPU vs networking split; internal TPU/Trainium/MTIA value.
- Server and PC CPU revenue market size; Mercury revenue shares for Q3-26; Arm vendor split.
- HBM4 contract prices and CoWoS allocation by customer (only low-confidence press).
- Alphabet and Microsoft 2026 capex guides (secondary only).

## 8. Hand-offs
1. **Candidate factors for HELP-E** (forward event · zone · first-pass impact) — (a) GW-scale MI450/MI455X deployments in 2027 — timing and $/GW · V · ±$10bn revenue ≈ $4.5bn pretax (> Magic Number $3.09bn); (b) Data Center margin under buyer power: rack-scale mix, HBM cost, $4.5bn contra-revenue · P/OC · ±3 pts ≈ $2.25bn + contra ~$1.1bn/yr; (c) dilution: warrants (320M shares) and ~$11bn deal stock · O · up to ~19% of the 1,668M share count; (d) server CPU share vs Arm and Intel 18A · V · ±$0.75bn pretax; (e) PC demand under the DRAM shortage · V · ±$0.36bn.
2. **Industry non-factors (and why):** gaming GPUs and consoles (<7% of revenue; late-cycle trough; ±$0.18bn); embedded (8% of revenue; ±$0.18bn); Section 232 tariffs (US data-center use exempt); x86 licence risk (no change signalled).
3. **Peer set and reference classes:** peers NVDA, AVGO, MRVL, INTC, QCOM. Reference classes for base rates: NVIDIA Data Center revenue growth after its first $30bn+ year; Broadcom AI revenue growth FY24–26; semiconductor companies' revenue growth after +50% years (outside view).
4. **Forecast constraints:** AMD AI GPU revenue implied by consensus must be shown as a share of third-party 2027 size (no public 2027 point: interpolate between 2025 ~$206bn and Dell'Oro 2029 $446bn — state it as OUR_ESTIMATE); share gains beyond ~10% need evidence; Data Center margin direction capped by buyer power (no convergence to NVIDIA); ROIC fades toward WACC.
5. **Valuation inputs:** AMD's ROIC − WACC is negative on GAAP invested capital; moat narrow → no premium to NVIDIA justified; terminal growth ≤ nominal GDP with fade.
6. **Structural bear case for the red team (facts only):** custom ASICs are the fastest-growing non-NVIDIA pool [E321][E322]; AMD buys volume with equity and guarantees [E334][E216]; AMD's TAM sits above every third-party forecast [E301][E306]; Arm server share rising to ~30% by 2027E [E407]; hyperscaler FCF negative [E328]; CoWoS allocation favours NVIDIA [E340].
