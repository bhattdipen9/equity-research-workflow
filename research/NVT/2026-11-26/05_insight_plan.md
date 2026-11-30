# Insight plan (ASPIRE) — NVT

Research basis: **public-source-only**. No live sources were contacted; all interview material below is drafted for the user and has not been sent. Any edge found here is at most a **differentiated synthesis or interpretation** of public data, not proprietary information.

## A — Assumptions (from 02_critical_factors.md §5)
| ID | Critical factor | Neutral assumption |
|---|---|---|
| A1.1 | F1 | Assess nVent's organic order growth and book-to-bill through 2025–26 relative to its organic sales growth, as an indicator of 2027 organic sales growth |
| A1.2 | F1 | Assess the direction and size of change in 2027 data-center electrical and thermal spending by nVent's customer base, and what peer order books imply for 2027 shipments |
| A2.1 | F2 (non-factor check) | Assess Maverick Power's 2027 revenue and operating margin, and its net EPS contribution after financing |
| A3.1 | F3 | Assess the 2027 change in nVent's price-cost balance and data-center product pricing |
| A3.2 | F3 | Assess the 2027 absorption cost of new capacity (Blaine 2, Arizona, Maverick fit-out) — **not separately tested; open gap** |

## S/P — Sources used and hypotheses tested
Four agents ran in parallel, each given one assumption, the consensus view and the evidence-log schema, and no preferred answer: er-filings-analyst (A1.1) and er-evidence-hunter (A1.2, A2.1, A3.1). Rows are in 04_evidence_log.csv.

| # | Hypothesis | Data → mechanism → P&L line → size | Test performed | Result | Decay condition | Grade |
|---|---|---|---|---|---|---|
| H1 (A1.1) | Consensus 2027 revenue requires nVent's orders to re-accelerate | Orders → backlog → legacy sales. Consensus implies legacy +20.7% (at $875m Maverick). With 2026E legacy orders of $5.92bn (9M implied orders + Q4 at the 9M book-to-bill), that needs **2027 orders +14% (book-to-bill 1.00) to +17% (1.03)** (calc/model.json order_bridge). The last two quarters ran at low double digits [E43][E44], both against the hardest comparisons; RPO flat since March [E10]; legacy backlog "around the right level" [E94]. At +11% orders and book-to-bill 1.00, legacy grows +17.6% and EPS is **−3.1% vs consensus** (−$0.22 = 0.31x the magic number; calc/model.json gaps_vs_consensus) | Triangulated three groups: management order disclosures by quarter [E41]–[E44]; filed RPO series [E10][E11]; our implied-order arithmetic [E12]. Sensitivity: a Q4 legacy book-to-bill of 1.15 instead of 1.06 gives $6.98; ±$100m Q3 RPO rounding = ±1.7% of 2026E orders | **Weakly supports** a slightly below-consensus 2027. The **sign is fragile** (red team, 09_red_team.md) | Q4 2026 orders, legacy backlog and the 2027 guide (est. 2027-02-05) | **Differentiated synthesis** of how to read the order lag, but immaterial and sign-fragile → treated as **inconclusive** for the call |
| H2 (A1.2) | The market for nVent's data-center products slows in 2027 | Census private data-center construction +90% y/y (Sep-26) [E55]; hyperscalers guide 2027 capex up [E56][E57]; peers' DC orders +100% [E62][E64][E65] (Eaton >100% rolling-12-month, secondary summaries [E63]); contrary: "peak year" and 35–40% capacity-at-risk views [E61][E67] | Seven independent groups for strength, two for weakness; checked for 2027 capex cuts (none announced as of 2026-11-26) | **Contradicts** a market slowdown. nVent's order lag is therefore **company-specific** (share, mix, lumpiness or timing), not market-driven [E68] | Hyperscaler Q4 calls (late Jan–early Feb 2027); Census monthly | **Consensus-confirming** on the market; raises the stakes of H1 |
| H3 (A2.1) | Maverick under-delivers in 2027 | Q4 exit run-rate ~$811m [E72]; deal price 11.5x 2026E EBITDA ≈ $152m (~22% EBITDA margin) [E70]; Powell op margin 21% [E78]; contrary: CEO's 2024 $1bn-by-~2029 target (12.6% CAGR) [E76] | Five independent groups | Supports ≥20% growth; margin uplift plausible but unproven. EPS range $0.16–0.51 (agent grid) — **not material** | FY2026 10-K PPA and earnout fair value | **Consensus-confirming** (non-factor) |
| H4 (A3.1) | Price-cost turns negative in 2027 | Switchgear PPI +13.5% y/y [E87]; Hubbell price-cost neutral to positive [E91]; vs copper +45% y/y (Sep) [E84], steel ~+55% [E86], gross margin −1.6 pts [E82]; ~40 CDU vendors [E92] | Six independent groups | **Inconclusive**. Agent's judgement: 2027 margin risk 50–150 bps, not modelled in base | Q4'26 Electrical Connections margin; 2027 guide price-cost commentary | **Inconclusive** |

Contradicting evidence was searched for every assumption (CONTRADICTS rows: E2, E23, E24, E30, E31, E41, E42, E46, E55–E57, E60, E62–E66, E76, E82, E84, E86, E92).

Independence notes:
- Management statements (NVT-mgmt) are one group and never count as validation.
- The Earnings Whispers analysis [E68] restates nVent's own disclosures. It is independent interpretation, not independent data.

**Net:** F1 has one differentiated synthesis (H1): the order lag is nVent-specific, and consensus needs a re-acceleration to ~+14–17%. Its EPS effect is small (−3.1%) and sign-fragile. F3 is inconclusive. Per the skill, a factor whose differentiated evidence is below materiality cannot carry a rated call. Conviction stays low.

## I — Interview guides (for the user to run; drafted, never sent)
Compliance for every guide:
- No current nVent (or Maverick) employees.
- No requests for non-public company financials, orders or guidance.
- No pretexting; introduce yourself truthfully.
- Former employees only on industry structure, never on confidential nVent data.

### Guide 1 — Data-center electrical contractors / EPC preconstruction and procurement leads (A1.1, A1.2)
- **Where to find names:** speaker lists at 7x24 Exchange, DCD Connect, Data Center World and NECA; public bylines (e.g. Rosendin, Cupertino Electric, M.C. Dean, Burns & McDonnell project leads).
- **WIIFT:** a peer view of how other contractors see 2027 equipment timing; a summary of the findings offered back.
- **Opening:** name and firm, role; "I research electrical-equipment suppliers; can you help me, or do you know someone who can? I'm not selling anything."
- **Questions (≈10 / 30 min, easiest first):**
  1. For projects energising in 2027 that you are pricing now, when do you typically release purchase orders for enclosures, PDUs/busway and liquid-cooling distribution: earlier, later or the same as a year ago? (If later, that supports order timing rather than demand loss → H1 is timing; if the same, it supports share or mix loss.)
  2. Roughly what share of your 2027 pipeline is hyperscale vs colocation vs neocloud? (A1.2 mix)
  3. Which 2–3 suppliers are specified most often for rack enclosures and row-level liquid-cooling distribution, and has that list changed this year? (share; never ask about a named supplier's confidential terms)
  4. How have lead times for those categories moved since mid-2026? (A shortening lead time with flat orders implies digestion.)
  5. What fraction of 2027 projects in your pipeline were deferred or re-scoped in the last six months? (Bernstein's capacity-at-risk view)
  6. Is modular, factory-built power and liquid-cooling integration (skids, e-houses) taking share from site-built installations? (Maverick / nVent modular)
  7–10. Follow-ups on answers; ask for a referral.
- **Close:** referral and a follow-up after the February 2027 results.

### Guide 2 — Former product or sales managers at peer thermal and power companies (Vertiv, Schneider/Motivair, Eaton/Boyd, CoolIT) (A1.2, A3.1)
- **Where to find names:** expert-network directories; public LinkedIn profiles of people who have left; OCP Global Summit panelists.
- **Questions:**
  1. In CDU and manifold awards over the past two quarters, how many qualified suppliers typically bid per project?
  2. How has awarded price per kW moved over the last year: up, flat, or down by more than 10%? (F3)
  3. Are hyperscalers dual-sourcing cold-plate and manifold components now that more vendors are qualified? (F3 erosion)
  4. Which customer segments are still single-sourcing? (share durability)
  5. How do you read a supplier whose orders grow ~10% while peers' grow ~100%: share loss, timing of a few large awards, or product-cycle gaps? (H1 interpretation; never ask about nVent's confidential data)

### Guide 3 — Electrical distributors' procurement and commodity managers (Graybar, Wesco, Rexel/Gexpro, Sonepar) (A3.1, F9)
- **Where to find names:** NAED conference speakers; distributor earnings-call participants.
- **Questions:**
  1. What net price increase do suppliers' January 2027 price lists carry for copper-intensive grounding and connectors?
  2. How much of 2026's copper rise has already been passed through?
  3. Is sell-through volume in commercial and industrial channels growing or slowing into 2027?

### Guide 4 — Industry analysts (Dell'Oro physical infrastructure, Uptime, Omdia) (A1.2)
- **Questions:**
  1. What growth in 2027 data-center power and thermal equipment *units or MW* do you model, as distinct from capex dollars after memory-price inflation?
  2. What share of 2027 deliveries is liquid-cooled?

## Highest-value questions (ranked)
1. **(Contractors)** For 2027-energising projects, are POs for enclosures, power distribution and liquid-cooling distribution being placed later than a year ago? This decides whether nVent's order lag is timing (bullish) or share or mix (bearish). It is the swing variable for F1.
2. **(Contractors / former peer managers)** Has the supplier shortlist for rack enclosures and row-level liquid cooling changed in 2026, and who has gained? (F1: share)
3. **(Former peer managers)** How many qualified bidders per CDU/manifold award, and the direction of price per kW over the past year? (F3)
4. **(Distributors)** The net January 2027 price increase on copper-intensive connectors and grounding, and how much copper cost is still to pass through. (F3)
5. **(Industry analysts)** 2027 data-center power and thermal equipment growth in MW, ex memory inflation. (A1.2 sizing)

## R/E — Responses
None yet. When the user reports conversations, log them as `source_type=LIVE` (role, date, finding), then re-score EPIC I and C for F1 and F3 and re-run the model's order-growth and margin drivers.
