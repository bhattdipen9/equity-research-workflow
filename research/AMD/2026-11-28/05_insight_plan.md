# Insight & information-asymmetry plan — AMD (ASPIRE)
Public-source-only. Any edge below is at best a **differentiated synthesis / interpretation** of public data, not proprietary information. Agent working files: 01_data/agents/ph4_a11.md, ph4_a12.md, ph4_a21.md, ph4_a22.md (evidence rows E601–E771).

## A — Assumptions to research (from 02_critical_factors §5)
- **A1.1** (F1) GW of AMD GPUs deployed and recognised as AMD revenue in FY2027.
- **A1.2** (F1) AMD revenue per GW (content, pricing vs NVIDIA, share of the rack AMD invoices).
- **A2.1** (F2) Contra-revenue from customer warrants per $ of qualifying revenue, and whether reported figures are net of it.
- **A2.2** (F2) 2027 Data Center margin trajectory under rack-scale mix, HBM4/CoWoS/N2 cost and competitive pricing.

## S — Sources mapped per assumption
| Assumption | Desk sources an AI can use now (and what data point each yields) | Live roles that could answer it (for the user) | Differentiation 1–3 | Status |
|---|---|---|---|---|
| A1.1 | Customer releases and timing language (OpenAI, Meta, Anthropic, HUMAIN, Vultr/HPE, TensorWave); Sanmina rack-integration commentary; TrendForce/Taiwan press on MI455 production; SK hynix/Samsung HBM allocation; Fermi project-finance disclosure; Sightline data-center slippage survey [E601–E626] | Former hyperscaler capacity planners; neocloud site developers; ODM/rack-integration program managers (former AMD/ZT/Sanmina only); utility large-load engineers; AI-infrastructure credit analysts | 2 | Tested — inconclusive |
| A1.2 | Bottom-up rack arithmetic (Helios 72 GPUs, 230–246 kW racks, 85–93% of IT power) × price evidence (SemiAnalysis ~$30k, S&P ~$30.9k, Futurum $5.0–5.5M per rack); NVIDIA $/GW statements; Bernstein/MS/Epoch cost per GW; 10-Q "we do not sell the completed Helios rack" [E651–E671] | Former hyperscaler/neocloud procurement leads; ODM/OEM product managers (Celestica, Sanmina, Wiwynn, HPE, Supermicro); independent cost analysts | 2 | Tested — inconclusive, leaning below sell-side |
| A2.1 | 10-Q Note 2/14 policy; cash-flow add-back vs fair-value change; warrant exhibits (redacted tranche tables); release reconciliation and outlook footnote [E701–E716] | Accounting specialists (ASC 606 consideration payable to customer); sell-side accounting analysts | 1 | Tested — confirmation (moderate, already netted in guidance) |
| A2.2 | AMD segment history (incremental margins in MI300 and MI450 ramps); HBM4 price forecasts (TrendForce, KB Securities, Micron); TSMC price-rise reports; NVIDIA/Broadcom/Marvell margin read-across; management GM commentary [E751–E771] | Memory pricing analysts; former GPU pricing/supply-chain managers (former only); neocloud buyers; Taiwan ODMs; packaging specialists | 2 | Tested — inconclusive, leaning below consensus |

## Asymmetry hypotheses (each must name: data → mechanism → P&L line → vs consensus)
| # | Hypothesis | Underused source / analytical angle | Test performed | Result [E#] | Decays when… |
|---|---|---|---|---|---|
| H1 (A1.1) | Public deployment schedules are back-end loaded, so fewer GW are recognised in FY2027 than consensus dollars imply (data: customer timing language + rack-integrator volumes → GW recognised → Data Center revenue → FY27 revenue below consensus) | Supply-chain read-across (Sanmina "small quantities", back-end-loaded FY27), customer site/financing disclosures (Fermi/TensorWave lease failed its financing close), triangulated across ≥2 independent groups | Bottom-up GW by customer from public timing language: 1.36–3.48 GW in CY2027 (OUR_ESTIMATE ranges), 1H ~35–45% of the year; consensus dollars at our $/GW implied 2.66 GW in v1 (server at $39.0bn); ~3.09 GW in v2 with server at management's +70% (calc/critical_factor_build.json) | Inconclusive, leaning CONTRADICTS: 7 supporting rows (AMD statements = one group; Meta/OpenAI release timing; HBM pre-booking) vs 5 contradicting (Fermi lease failure [E612], OpenAI compute target cut [E615], Meta TPU/MTIA [E622], Sightline slippage [E616], SemiAnalysis Q2-27 ramp [E609]); base 2.1 GW in v1; 2.42 GW (midpoint, no slip haircut) in v2 after the red team (calc/critical_factor_build.json) | AMD Q4-26 results and Q1-27 guide (early Feb-2027); Sanmina FQ1-27 (late Jan-2027); first warrant-tranche vesting disclosure |
| H2 (A1.2) | AMD's revenue per GW is below the $15–20bn the sell side uses because AMD sells components, not racks, at prices below NVIDIA (data: rack BOM arithmetic + price estimates → $/GW → Data Center AI revenue) | Analytical edge: transparent bottom-up arithmetic from rack specs and public price estimates; 10-Q rack-sale language | Python bottom-up: $8.65bn / $14.21bn / $19.21bn per IT GW (low/mid/high) [E671]; cross-checked with More than Moore ~$15bn/GW [E668] and an independent model at $30.3bn [E670] | Inconclusive, leaning CONTRADICTS: 3 SUPPORTS (management "significant double-digit billions" [E651], sell-side $15–20bn not contradicted [E653], independent $30bn model [E670]) vs 5 CONTRADICTS (10-Q rack language [E655], contra-revenue [E656], price estimates ~$30k [E666][E667], Futurum rack price [E665]); GW definition (IT vs facility vs GPU power) undisclosed — a ±30% swing on its own | AMD disclosing Data Center AI revenue vs GW online; a primary MI455X price; Q4-26 results |
| H3 (A2.1) | Contra-revenue makes reported Data Center revenue and margin lower than headline GW economics, and consensus may not model it | Filing footnote forensics (cash-flow add-back − fair-value change) | Derived Q3-26 contra-revenue $82M (0.61% of revenue, ~0.28 pt GM) [E703]; illustrative $0.38bn per GW (even spread) [E707]; guidance and non-GAAP are net of it [E708][E709][E710] | Consensus-confirming: real but moderate (0.7–1.8 pt margin drag at 1–4 GW; $0.4–1.5bn in 2027) — below the Magic Number on its own; management says guidance already nets it | Quarterly disclosure of contra-revenue; ASU 2025-04 adoption (FY2027) |
| H4 (A2.2) | 2027 Data Center margin rises less than consensus implies because HBM4/N2/CoWoS costs rise in the same year (data: input prices → GPU cost → Data Center margin → EPS) | Supplier price read-across (TrendForce HBM +121% blended ASP in 2027; KB Securities; Micron), AMD's own incremental margins in past ramps, competitor GM guides (NVIDIA 74.9% → 71–72%) | Rollforward of FY26E at 35–43% incremental margins → 33.8–38.5% FY27 DC margin; consensus-implied ~38.9% [E752][E753] | Inconclusive, leaning CONTRADICTS: 10 contradicting rows (HBM, TSMC, NVIDIA GM guide, management "slightly lower" GM [E757][E758][E761]–[E765]) vs 6 supporting (no rack resale [E759], server CPU GM-accretive and doubling [E770], cost-sharing LTAs [E756], MI300 ramp GM rose 51→54% [E769]); central 36.75% | Q4-26 DC margin and Q1-27 GM guide (early Feb-2027); HBM4 contract settlements (late Jan-2027); TSMC Jan-2027 call |

**Combined (calc/critical_factor_build.json, v2 after the red team):** base FY2027 Data Center revenue $66.6bn = server $19.5bn × 1.70 ($33.2bn; CFO ">70%" [E802]) + 2.42 GW (bottom-up midpoint; the earlier unsourced 0.3 GW slip haircut was removed) × ($14.21bn − $0.38bn contra) = $33.5bn AI, vs consensus-implied $75.9bn (−12.2%); consensus implies ~3.1 GW at our $/GW (AI +207% vs our +141%; both comply with management's "significantly more than double"). Data Center margin 35.9% (contra charged at 100%) vs ~38.9%. Exact Data Center OI gap −$5.6bn → FY27 EPS −$2.92 (−16.6%; 1.81x the Magic Number), of which volume (F1) 1.16x and margin 0.65x. Best $93.8bn; worst $44.1bn.
After the red team, the disagreement is mainly **how many GW land in FY2027 (2.4 vs ~3.1)**; the $/GW leg is no longer a separate difference (consensus also sits near ~$14bn/GW once server is at +70% [E808]).
**Grade overall: inconclusive — not yet a differentiated synthesis.** Each leg leans below consensus, but the contradicting evidence is mostly third-party estimates and secondary press (low–medium confidence), and the supporting evidence is management's own statements (one independence group). Rule 5 (CLAUDE.md): we assume our below-consensus view is wrong until independent evidence says otherwise. What would upgrade it: (a) Q4-26 Data Center revenue/margin and a Q1-27 guide that do not step up, (b) a primary $/GW or MI455X price, (c) HBM4 contract prices settling at the TrendForce range.

## P — Interview guides (user to conduct; never contact current employees of the company; no MNPI)
### Guide 1 for role: former hyperscaler or neocloud AI-infrastructure capacity planner (WIIFT: they follow the GPU market and value a two-way exchange on supply-chain timing; we share our public-data synthesis)
Opening: "I'm [name] doing independent research on AI-accelerator supply for 2027 — not selling, not quoting you. Can you help me understand how deployments are being scheduled, or do you know someone who can?"
| # | Question (specific parameter · calming · enticing; neutral, not leading) | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | In your experience, what share of a GW-scale GPU order typically reaches production use in the first two quarters after first racks ship? | A1.1 | >50% → raise 1H-27 GW and base toward 2.6 GW; <30% → hold or lower |
| 2 | What are the gating items for a new GPU platform ramp today — power, buildings, liquid cooling, HBM, or rack integration — and how long does each typically add? | A1.1 | Power/site gating >2 quarters → lower GW |
| 3 | How do buyers compare the cost per useful GW of a second-source GPU platform against the incumbent's newest rack? | A1.2 | A discount >25% → lower $/GW |
| 4 | When a GPU vendor says "1 GW", is that typically IT load, facility power or GPU power? | A1.2 | Facility basis → $/GW ×0.75–0.9 |
| 5 | How common is it for buyers to source networking, memory and power for a reference-design rack themselves? | A1.2 | Common → AMD content per GW lower |
| 6 | How are 2027 data-center projects being financed, and what share depends on vendor support (guarantees, equity, capacity backstops)? | A1.1 / F7 | High vendor-support share → raise slip risk |
| 7 | What would make a buyer move a committed GW from one GPU vendor to custom silicon? | A1.1 | Low switching barriers → widen worst case |
Close: "Who else should I speak to on deployment timing? May I follow up after the February earnings season?"

### Guide 2 for role: memory/packaging pricing analyst (TrendForce/DRAMeXchange-type, Korean brokerage memory analyst) (WIIFT: they publish and like informed debate; we cite them correctly)
Opening: as above; "Can you help me understand 2027 HBM4 and CoWoS pricing, or point me to someone who can?"
| # | Question | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | What range do you see for 2027 HBM4 contract prices per Gb, and how much is already settled? | A2.2 | >$4/Gb settled → lower DC margin toward worst |
| 2 | Do second-source GPU vendors pay more or less per Gb than the largest buyer, and why? | A2.2 | Premium → lower margin |
| 3 | How do floor/ceiling clauses in 2027 HBM contracts work — who bears increases? | A2.2 | Cost-sharing with customers → raise margin |
| 4 | What CoWoS price change is being negotiated for 2027, and how is capacity allocated between the top three customers? | A1.1 / A2.2 | AMD allocation below ~15% → lower GW |
| 5 | How long do HBM4 qualification and yield ramps typically take for a new 12-high stack? | A1.1 | Longer → timing slip |
Close: referral and follow-up after January contract settlements.

### Guide 3 for role: ODM / rack-integration product manager (former AMD/ZT/Sanmina staff only, or current ODM staff at non-AMD companies speaking about public products) (WIIFT: industry visibility; no confidential customer data requested)
| # | Question | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | For a 72-GPU liquid-cooled rack today, what share of the bill of materials is the GPU vendor's silicon vs memory, networking, power and mechanical? | A1.2 | GPU-vendor share <60% → lower $/GW |
| 2 | How many quarters typically pass between first production racks and volume (>1,000 racks per quarter) for a new rack design? | A1.1 | >3 quarters → lower FY27 GW |
| 3 | What yields or test issues are typical in the first quarters of a new rack-scale design? | A1.1 / A2.2 | Yield issues → timing and margin risk |
Close: referral; follow-up.

Compliance for all guides: no current AMD employees; no non-public AMD or customer financials, orders or guidance; no pretexting; questions drafted for the user to ask — nothing is sent.

### Top 5 highest-value questions (for the final summary)
1. Of a GW-scale order, what share typically reaches production in the first two quarters after first racks ship? (A1.1)
2. When a GPU vendor says "1 GW", is it IT load, facility power or GPU power? (A1.2)
3. What range is settled for 2027 HBM4 contract prices, and who bears increases? (A2.2)
4. What share of a 72-GPU rack's bill of materials goes to the GPU vendor? (A1.2)
5. What share of 2027 AI data-center projects depends on vendor financing support? (A1.1 / F7)

## R/E — Results returned by the user (log in 04_evidence_log.csv as source_type=LIVE)
None yet.
