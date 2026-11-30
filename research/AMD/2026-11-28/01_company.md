# Company overview — AMD
As-of 2026-11-28. Sources: 10-K FY2025 (filed 2026-02-04), 10-K FY2024 (filed 2025-02-05), 10-Q Q3 FY2026 (period 2026-09-26, filed 2026-11-04), Q3-26 earnings release and slides (8-K 2026-11-03), Q4-25 release (8-K 2026-02-03), DEF 14A (filed 2026-03-27), news sweep (01_data/news_log.csv, calc/news_coverage.json). Every figure cites [E#]. The Q3-26 call transcript is not on AMD's IR site; call quotes come only via secondary media and are labelled as such.

## 1. Business model
- **What AMD sells.** Fabless designer of AI accelerators (Instinct GPUs), server CPUs (EPYC), client CPUs/APUs (Ryzen), discrete GPUs (Radeon), semi-custom console SoCs, DPUs/AI NICs (Pensando), FPGAs and adaptive SoCs (ex-Xilinx) and embedded processors [E101]. Revenue is almost entirely product sales; over-time revenue (custom products and development services) was ~3% of Q3-26 revenue vs 9% a year earlier [E102].
- **Helios is licensed, not sold as a rack.** AMD develops and licenses the Helios rack-scale design; customers and their manufacturing partners build the racks and source networking, memory, power and cooling. AMD sells the GPUs, CPUs and NICs that go in it [E103].
- **Channel.** Data Center sells to hyperscalers (directly and indirectly), OEMs, ODMs, system integrators and distributors; Client and Gaming to PC OEMs, distributors, AIBs and console makers; Embedded direct and via distributors. Distributors get price protection and limited return rights. Channel mix by revenue is not disclosed [E104].
- **Cost structure.** TSMC makes all CPU and GPU wafers at 7nm or below (sole source); GlobalFoundries larger nodes; assembly and test by the Tongfu JVs, SPIL and KYEC [E105]. Purchases from the related-party ATMP JVs were $1.8bn in 9M-26 [E106]. Q3-26 cost of sales ex-amortization was 44% of revenue, R&D $2,803M, MG&A $1,298M (release P&L). Fixed vs variable split not disclosed (gap).

What this changes: forecast — Data Center revenue is product shipments against purchase orders, so the year-ahead revenue path depends on customer deployments, not contracted backlog (see §4).

## 2. Segments
| Segment | What it sells | Main customers | Revenue FY2025 ($M) | % of total | Segment OI FY2025 / margin | 9M-26 revenue (y/y) |
|---|---|---|---|---|---|---|
| Data Center | Instinct GPUs, EPYC CPUs, DPUs/NICs, data-center FPGAs | Hyperscalers, AI labs, OEMs/ODMs | 16,635 | 48.0% | 3,603 / 21.7% | 21,039 (+86.9%) |
| Client and Gaming | Ryzen CPUs/APUs, Radeon GPUs, semi-custom SoCs | PC OEMs, distributors, Sony/Microsoft | 14,550 (Client 10,640; Gaming 3,910) | 42.0% | 2,855 / 19.6% | 11,168 (+5.3%; Client 8,896, Gaming 2,272) |
| Embedded | Embedded CPUs/APUs, FPGAs, adaptive SoCs, SOMs | Industrial, A&D, auto, comms | 3,454 | 10.0% | 1,243 / 36.0% | 2,959 (+18.2%) |
| All Other | SBC, intangible amortization, acquisition costs | — | — | — | (4,007) | (3,193) |
| **Total** | | | **34,639** | 100% | **3,694 / 10.7%** | **35,166 (+44.3%)** |

Sources: FY2025 [E107]; 9M-26 [E109]; Q3-26: DC 8,546 / 2,882, C&G 3,722 / 573, Embedded 1,109 / 453, All Other (1,076), total 13,377 / 2,832 [E110]. Prior-year 9M: DC 11,255, C&G 10,610, Embedded 2,504, total 24,369 [E109]. 9M-26 segment operating income: DC 6,584 + C&G 1,730 + Embedded 1,177 − All Other 3,193 = total operating income 6,298 [E109]. Shares, margins and y/y changes: calc/company_ratios.json (from these filed figures).
Segment-profit definition: segment operating income as reviewed by the CODM (CEO); All Other holds intangible amortization, employee SBC and acquisition-related and other costs (FY2025 also restructuring, inventory recovery and a licensing gain) [E111][E112]. FY2025 Data Center OI includes ~$440M net MI308 export-control charges [E118]. Adds up: calc/mix_check.json "Segment revenue FY2025", "Operating income FY2025", "All Other FY2025", "Segment revenue 9M 2026", "Operating income 9M 2026", "Segment revenue Q3 2026", "Operating income Q3 2026" — all PASS.

What this changes: forecast — Data Center was 60% of 9M-26 revenue and 69% of 9M-26 segment operating income (6,584 of 9,491); the stock is a Data Center call. Value — All Other ($4.0bn in FY2025) is why GAAP and non-GAAP EPS diverge.

## 3. Revenue mix
| By product / end market (9M-26) | Share | Growth y/y | By geography (FY2025, billing location) | Share |
|---|---|---|---|---|
| Data Center | 59.8% | +86.9% | United States | 32.8% |
| Client | 25.3% | +17.9% | China incl. Hong Kong | 22.4% |
| Gaming | 6.5% | -25.9% | Taiwan | 15.0% |
| Embedded | 8.4% | +18.2% | Singapore | 12.4% |
| | | | Other | 17.5% |

Sources: segment revenue [E109]; geography [E113] (basis: billing location of the customer, not ship-to or end user). 9M-26 country split is not disclosed; international sales (billing location of direct customers) were 57% of Q3-26 revenue vs 64% a year earlier [E114]. Adds up: calc/mix_check.json "Segment revenue 9M 2026" and "Revenue by billing location FY2025" — PASS.
- Data Center GPU vs CPU split: **not disclosed** (gap). Embedded end-market split: qualitative only [E512].
- MI308 China revenue: ~$390M in Q4-25 and ~$100M in the Q1-26 outlook [E119]; no 2026 China AI figure after that (gap).
- Customer type: hyperscalers "directly and indirectly purchase a substantial portion" of data-center products (management statement, 10-K) [E104].

What this changes: risk — China billing was 22% of FY2025 revenue, so export controls and tariffs (§9) are a standing risk even outside AI GPUs.

## 4. Concentration and backlog
- **Customers ≥10%.** No customer was ≥10% of revenue in FY2025 or FY2024 (one Client and Gaming customer was 18% in FY2023) [E115]. One unnamed customer was ~11% of receivables at FY2025 year-end (24% at FY2024) [E116]. Management expects a small number of customers to remain a significant part of revenue [E117].
- **Gigawatt-scale customer agreements (with warrants).** OpenAI (Oct-2025): deploy 6 GW of AMD GPUs, first GW on MI450; warrant for up to 160M AMD shares at $0.01 vesting on purchase milestones and share-price targets [E121]. Meta (Feb-2026): up to 6 GW, first GW on custom MI450 plus EPYC; warrant for up to 160M shares [E122]. Combined up to 320M shares. Grant-date fair value is booked as **contra-revenue** as qualifying revenue is recognised; $4.5bn remains unrecognised; the liability ($1.2bn at 2026-09-26) is remeasured through other income; no tranche had vested at 2026-09-26 [E123][E124]. Q3-26 notes stopped naming the two customers [E125]. Anthropic (Jul-2026): up to 2 GW of MI455X from 1H-27, with AMD committing up to $5bn of equity in Anthropic [E509].
- **Vendor support for partners (off balance sheet).** Guarantees of partners' lease and debt obligations up to $8.5bn [E126]; $13.3bn of data-center leases not yet commenced that AMD intends to assign or sublease to partners; $6.2bn of cloud-compute capacity commitments (GPU capacity AMD buys from cloud providers to the extent third parties do not); up to $5.1bn of equity-investment commitments through FY2028, plus $1.0bn put into an unnamed public company's equity offering in Oct-2026 [E131].
- **Supplier dependence.** TSMC is sole source for ≤7nm wafers [E105]. Unconditional purchase commitments rose from $12.2bn at FY2025 [E130] to **$48.8bn** ($48,761M) at 2026-09-26, of which $11.2bn falls in the rest of 2026 and $22.2bn in 2027 [E129] (calc/mix_check.json "Unconditional purchase commitments Q3 2026" — PASS). HBM supplier names and the split by supplier: not disclosed (gap); Samsung HBM4 MOU for MI455X (non-binding) [E530].
- **Backlog / RPO.** No backlog is reported (purchase orders cancellable without penalty). RPO (contracts over one year) was $246M at 2026-09-26, $180M within 12 months; it excludes the GW agreements [E128].

What this changes: forecast and risk — the 2027 Data Center number rests on four or five GW-scale customers whose agreements are framework deals, partly supported by AMD's own guarantees, compute backstops and equity commitments. This is a critical-factor candidate (revenue quality and circularity) and a balance-sheet risk.

## 5. Footprint and people
~31,000 employees at FY2025 year-end (~28,000 a year earlier); 2026 headcount not disclosed. ~6.8M sq ft of space (5.4M leased); HQ Santa Clara; major sites Austin, San Jose, Shanghai, Markham, Longmont, Dublin, Singapore, Bengaluru and Hyderabad. PP&E: US $1,717M of $2,312M [E132]. Assembly and test in China, Malaysia and Taiwan [E105]. Leases now include data centers tied to the AI build-out (lease term 9.08 years vs 6.95) [E131]. No union disclosure (gap; not material for a fabless company).

What this changes: no change.

## 6. Portfolio history (5 years)
| Year | Transaction | Value | Source |
|---|---|---|---|
| 2022 | Xilinx acquired (FPGAs, adaptive SoCs) | $48.8bn, mostly 429M AMD shares | [E133] |
| 2022 | Pensando acquired (DPUs) | ~$1.9bn | [E133] |
| 2023 | Mipsology, Nod.ai (AI software) | $134M total | [E134] |
| 2024 | Silo AI (AI lab) | $665M cash | [E134] |
| 2025 | ZT Systems acquired (rack-scale design and manufacturing) | $4.4bn (cash, 8.3M shares, contingent) | [E134] |
| 2025 | ZT manufacturing sold to Sanmina | $2.4bn cash + Sanmina shares; net cash $1.4bn; earn-out up to $450M | [E134] |
| 2025 | Enosemi, Brium, Untether AI team, MK1 | $90M aggregate (names from AMD blogs) | [E136] |
| 2026 | MEXT (memory optimization) | not disclosed | [E504] |
| 2026 (pending) | Taalas (inference silicon) | ~$2.9bn cash and stock, incl. up to ~$1.4bn contingent | [E135] |
| 2026 (pending) | World Labs (spatial-intelligence models) | ~$8.2bn all stock | [E135][E502] |

What this changes: value — the two pending deals add ~$11bn of mostly stock consideration; management's Q4-26 diluted share guide (~1,668M) already includes potential deal shares [E147]. Risk — Xilinx goodwill (~$21bn in Embedded) drives the low reported ROIC.

## 7. KPIs management uses
10-K/10-Q: segment revenue and operating income, Client/Gaming revenue, Client units and ASP (% change only), international sales %, gross margin. Release and deck (non-GAAP): gross margin, opex, operating income, EPS, adjusted EBITDA, free cash flow, cash plus short-term investments, total debt, diluted-share bridge [E137]. Non-GAAP net income bridges: Q3-26 GAAP $2,428M → non-GAAP $3,471M; FY2025 GAAP $4,335M → non-GAAP $6,831M (calc/mix_check.json "Non-GAAP NI bridge" tables PASS) [E145][E146]. Changes: Q3-26 added "change in fair value of warrant liability" as a non-GAAP adjustment; Q4-25 added a one-off adjusted gross margin excluding MI308 items; the licensing gain stopped being an adjustment in Q1-25; the Q4-26 outlook no longer quantifies China [E137][E145]. The DEF 14A bonus pays on revenue, a compensation-adjusted non-GAAP net income and adjusted FCF that "differ from" reported non-GAAP figures [E138].

What this changes: confidence — management guides one quarter at a time (revenue ±3%, non-GAAP GM, opex), plus long-range "markers"; no annual EPS guidance.

## 8. What changed vs the prior 10-K
- Segments: Client and Gaming combined from Q1-25 (history recast); no 2026 change [E107].
- Risk factors (01_data/riskdiff_AMD.json): FY2025 10-K removed the stand-alone "Intel dominance" and "Nvidia dominance" headline risks and added obligations under guarantees and commercial commitments [E139]. Q3-26 10-Q added warrant fair-value volatility, the Helios "we do not sell completed racks" statement, customers' custom accelerators as competition, data-center power/water/memory constraints that could trigger payments under AMD's commitments, and expanded cloud-compute, lease-assignment and equity-commitment risk [E140].
- Accounting: new customer-warrant policy (contra-revenue + liability remeasured in other income) and a new critical estimate (warrant valuation) [E123]. ASU 2025-04 (share-based consideration payable to a customer) effective FY2027, being evaluated [E140].
- Q3-26 P&L items: pre-tax income ($1,868M) below operating income ($2,832M) because other expense of $902M includes a $1,097M warrant remeasurement loss [E141]; the $555M tax benefit includes a $772M discrete SBC benefit [E142].
- Financing: $4.75bn senior notes issued 2026-08-17 (4.600% 2029, 5.000% 2031, 5.250% 2033, 5.500% 2036); $875M notes repaid; new $5.0bn revolver and $5.5bn CP programme, both undrawn [E143][E505]. Balance sheet 2026-09-26: cash $7,404M, short-term investments $8,372M, debt $7,079M, inventories $11,463M, AP $7,756M [E144].

What this changes: risk — the new disclosures (guarantees, cloud backstops, lease assignments, equity commitments, warrants) all point to AMD financing part of its customers' adoption. Phase 2 should treat revenue quality as a candidate factor.

## 9. Recent developments (12 months; calc/news_coverage.json)
Independent groups: 28 (target 8; PASS). Topics declared "searched, none found": none at topic level; within topics, no antitrust action, investigation, recall or cyber incident was found (queries in 01_data/agents/news_summary.md).
### Deals
- 2026-11-04 Taalas (~$2.9bn) and World Labs (~$8.2bn, all stock) pending, expected to close in Q4-26; $243M working-capital payment on the ZT manufacturing sale — 10-Q, tier 1 [E501]
- 2026-11-04 Customer-warrant remeasurement charge $1.2bn in Q3; $4.5bn of contra-revenue still to come — 10-Q, tier 1 [E507]
- 2026-09-28 World Labs deal announced; Fei-Fei Li to join as EVP and chief scientist — AMD newsroom, tier 2 [E502]
- 2026-08-17 $4.75bn senior notes closed — 8-K, tier 1 [E505]; launch covered by Reuters, tier 3 [E506]
- 2026-08-06 Taalas agreement announced — company release via Finviz, tier 2 [E503]
- 2026-06-16 MEXT acquisition (memory optimization; price undisclosed) — Latham & Watkins, tier 4 [E504]
### Customers and contracts
- 2026-11-03 Anthropic, Meta, Microsoft, OpenAI and OCI running workloads on the first Helios racks; no volumes disclosed — Q3 release, tier 1 [E512]
- 2026-08-31 HUMAIN/Cisco JV live on MI355X in Saudi Arabia; next phase up to 250 MW on MI400 — company release, tier 2 [E513]
- 2026-08-05 Musk says SpaceX/xAI will build "exclusively" with Nvidia; size of any lost AMD business undisclosed — media, tier 5 [E514]
- 2026-07-22 Anthropic: up to 2 GW of MI455X from 1H-27; AMD to invest up to $5bn in Anthropic equity — company release, tier 2 [E509]
- 2026-07-20 Microsoft Azure to deploy Helios; no terms — company release, tier 2 [E510]
- 2026-02-24 Meta: up to 6 GW; first GW custom MI450 from 2H-26; warrant for up to 160M shares — company release, tier 2 [E511]
### Management and board
- 2026-11-04 Q3 call (secondary report): CEO said 2027 revenue growth expected above 80% as a "marker", not formal guidance, and data center above 80% of revenue — 247wallst, tier 5 [E515]. This is a management claim reported second-hand; not used as a fact.
- 2026-11-03 Q4-26 guide ~$17.0bn ±3%, non-GAAP GM ~55% — 8-K, tier 1 [E516]
- 2026-08-19 Tim Ryan joined the board; KC McClure became Audit chair; one director retired — 8-K, tier 1 [E520]
- 2026-08-04 Q2 beat; Q3 guide ~$13bn; stock fell — media, tier 5 [E517]
- 2026-05-05 Q1 beat; Q2 guide ~$11.2bn — company release, tier 2 [E518]
- 2026-02-09 Ariel Kelman appointed CMO — company release, tier 2 [E521]
- 2026-02-03 Q4-25 results: ~$390M MI308 China revenue; Q1 guide $9.8bn incl. ~$100M MI308 China — company release, tier 2 [E519]
### Legal and regulatory
- 2026-11-04 MI325 China licences granted in 1H-26; shipments pay a 25% US tariff because they must be inspected in the US first — 10-Q, tier 1 [E522]
- 2026-11-04 The expected 15% US share of licensed MI308 China revenue is still not in a regulation — 10-Q, tier 1 [E523]
- 2026-11-04 No material legal proceedings; partner guarantees up to $8.5bn — 10-Q, tier 1 [E526]
- 2026-01-14 Section 232: 25% tariff on certain advanced chips (MI325X named), US data-center use exempt — White House fact sheet, tier 1 [E524]
- 2026-01-14 BIS case-by-case licensing for H200 and MI325X to China, capped at 50% of US volume — The Register, tier 4 [E525]
### Operations
- 2026-10-06 TrendForce (citing Taiwan press) reports MI455 production in 1H-27 and volume in 2027 — **contradicts** AMD's account that MI455X Helios ships in 2H-26 — tier 4 [E527]
- 2026-07-23 Helios in production; MI500 due 2027, MI600 2028 — company release, tier 2 [E528]
- 2026-05-20 Venice EPYC (up to 256 cores) ramping on TSMC N2 in Taiwan — company release, tier 2 [E529]
- 2026-05-06 Memory costs: 2H-26 gaming revenue guided down >20% h/h — Tom's Hardware, tier 4 [E531]
- 2026-03-18 Samsung HBM4 MOU for MI455X (non-binding) — company release, tier 2 [E530]
- 2026-02-23 SemiAnalysis claimed MI455X mass ramp slips to Q2-27; AMD (Norrod) denied it — The Next Platform, tier 4 [E532]

## 10. Gaps
- Data Center GPU vs CPU revenue split; Embedded end-market split; 9M-26 country revenue; 2026 China AI revenue.
- The contra-revenue amount booked in Q3-26; the OpenAI and Meta tranche schedules; deployed GW per customer (no free source).
- HBM supplier names and the split of the $48.8bn commitments by supplier.
- Names behind the 11% receivables customer, the guarantee counterparties and the $1.0bn public-equity investment.
- 2026 headcount; channel mix; fixed vs variable costs; prices of the 2025 tuck-ins and MEXT.
- Q3-26 call transcript (not on AMD IR; third-party copies not used).

## 11. Hand-offs
1. **Segment map for Phase 1b:** Data Center → (a) data-center AI accelerators (GPUs vs custom ASICs) and (b) server CPUs (x86 vs Arm); Client and Gaming → (c) PC CPUs and (d) gaming GPUs / console SoCs (Gaming 6.5% of 9M-26 revenue: context only); Embedded (8.4%) → embedded processors/FPGAs, below the 10% threshold: context only.
2. **Candidate factors for HELP-E:** (i) 2027 Data Center AI GPU revenue (MI450/MI455X/Helios ramp across OpenAI, Meta, Anthropic, Microsoft, OCI; TrendForce timing conflict); (ii) Data Center margin under rack-scale mix, HBM cost and $4.5bn contra-revenue; (iii) revenue quality / vendor financing (guarantees, cloud backstops, equity commitments); (iv) share dilution from 320M warrant shares and deal stock; (v) server CPU share and Arm substitution; (vi) PC demand under the memory shortage; (vii) China licences and tariffs.
3. **For report section 13:** Tim Ryan joined the board and KC McClure became Audit chair (Aug-2026) [E520]; Ariel Kelman CMO [E521]; Fei-Fei Li to join with World Labs [E502]; no CEO/CFO change; no material legal proceedings [E526]; bylaws amended Nov-2026 (8-K 2026-11-20).
4. **Concentration and backlog facts for the model and risks:** no 10% customer, but GW agreements with two warrant holders; $4.5bn unrecognised contra-revenue; $48.8bn purchase commitments ($22.2bn in 2027); $8.5bn guarantees, $13.3bn leases to assign, $6.2bn compute backstops, $5.1bn equity commitments; RPO only $246M; inventory $11.5bn.
