# Red team & bias audit — NVT

The independent `er-red-team` agent read 02, 03, 04, 06, 07, calc/ and 01_data/. It did not see REPORT.md, 08 or 00, our rating, or our rationale. Its full output is in 01_data/red_team_output.md. It re-ran the anchor, order bridge, implied legacy growth, base rate, comps median, valuation and reverse DCF. All reproduced.

## Strongest opposing case (red team, summarised)
- **Bull side.** The −6.3% gap in the draft rested on one unsupported input: a 2027 book-to-bill of 1.03.
  - Management said legacy backlog is "around the right level" and is being worked down to shorten lead times (Q2'26 call).
  - At 1.00 the gap halves; at 0.97 FY2027 EPS equals consensus.
- **The +11% order rate is the floor of the evidence, not the centre.**
  - It comes from the two quarters with the hardest comparisons (two-year stacks +61%, +33%, +83%).
  - The CFO agreed ("Yes, Brian, they are") when an analyst asked whether trailing-12-month order growth is much higher.
  - Q4 laps an easier +30% comparison, and October was "very strong".
  - At a Q4 book-to-bill of 1.25–1.35, FY2027 EPS is $6.92–7.09.
- **Bear side.** The draft "downside" still grew revenue and EPS. A real data-center digestion (orders down against a +40% Q1 comparison, the 11% customer pausing, 35% decrementals) gives EPS of about $4.1–4.7 and a value of $35–48.
- **Multiples.** The draft's negative skew (U/D 0.42, −9.6% probability-weighted) came from multiple choices, not evidence.
  - The 10.24x downside was 2020 price over *realized* 2021 EPS, which beat guidance by 20%. On an expected basis it is 12.31x.
  - The 15.98x upside included low-growth AYI/ATKR and fiscal-year-mismatched MOD. The data-center peers' median is 18.08x.

## Who is on the other side, and why they might be right
| Our draft view | Other side | Why they could be right |
|---|---|---|
| FY2027 EPS modestly below consensus | Sell side (19/20 Buy, mean PT $193) [E5] | Management beat initial guidance in the four completed comparable years since 2021 and is on track in 2026E [E24]; peers' DC orders +100% [E62][E63]; Maverick backlog not yet reported [E73] |
| Price near value (no long) | Value/GARP buyers at 14.75x | 2025's realized forward P/E was 14.9x and EPS then rose 60%; the market under-priced growth last time |
| No short either | AI-capex bears (price action) | 2027 "peak year" [E61]; 35–40% capacity at risk [E67]; one customer at 11% [E18]; ~40 CDU vendors [E92] |

## Disconfirming evidence found
- [E24] (beats, now with the 2019/2020 misses [E95]).
- [E43]: the CFO agreed that trailing-12-month orders are much higher.
- [E94]: legacy backlog "around the right level".
- [E55]–[E57], [E60], [E62]–[E66]: market demand.

## Point-by-point responses
| # | Red-team point (severity) | Response | Change made |
|---|---|---|---|
| 1 | Base book-to-bill 1.03 unsupported; management said legacy backlog is at the "right level" (High) | **Incorporate.** Verified in the Q2'26 transcript (logged [E94]) | Base and upside book-to-bill set to **1.00**. Base FY2027 EPS $6.59 → **$6.81 (−3.1% vs consensus)**; legacy growth +14.1% → **+17.6%** |
| 2 | +11% orders is the hard-comp floor; Q4 book-to-bill set without evidence (High) | **Partly incorporate / open gap.** We keep +11% as the base: it is the only disclosed recent rate, and the Q4 book-to-bill has no better evidence than the 9M rate. The sign of our gap is now explicitly sensitive: at a Q4 book-to-bill ≥1.25 our EPS reaches consensus | Disclosed as the main uncertainty; conviction stays low; **the negative lean is dropped** |
| 3 | Scenario multiples asymmetric (High) | **Incorporate.** Verified the 2019/2020/2021 guidance figures in the FY releases | Downside multiple → **12.31x** (industrial-era low on an expected basis: price ÷ initial guidance midpoint). Upside → **18.07x** (data-center peers VRT, ETN, POWL, HUBB). U/D 0.42 → **1.03**; probability-weighted −9.6% → **−1.3%** |
| 4 | Downside not a real downside (Medium) | **Incorporate (partly).** Downside now: orders −10%, book-to-bill 0.97 → legacy revenue **−1.7%**, 35% decremental, margin −1 pt → EPS **$5.22** (−2.8% vs FY2026), value **$64.32**. Maverick is held constant by design (F2 is a non-factor); the red team's harsher variant with Maverick cut is shown as the worst case | Worst case: downside EPS × historical trough 8.6x = **$44.98** |
| 5 | F1 support is mostly nVent's own data; E68 is not independent; E18/E19 are weak SUPPORTS (Medium) | **Incorporate.** E68 regrouped as NVT-derived; E18 and E19 set to NEUTRAL. Independent support for "below consensus" is two macro views [E61][E67] against nine market-strength groups | Conviction low; report states the asymmetry of evidence |
| 6 | 03 calls 14.75x the "low end"; 07 says the 60th percentile; 2024 mixes Thermal basis (Medium) | **Incorporate.** 2023 and 2024 are now excluded from the realized-forward history. Today: **72nd percentile** of 8.6–21.3x (median 12.6x). 03 wording corrected | 03 and 07 updated |
| 7 | Largest-customer sizing used 2025 revenue (Medium) | **Incorporate.** On FY2027 consensus revenue: $125.7m = 0.85x the magic number (calc/materiality_items.json) | 02 updated; E score for F5 raised to 4; still fails P and I (watch list) |
| 8 | "Beat every year" omits 2019 (−3.8%) and 2020 (−21.1%) (Low) | **Incorporate.** Verified and logged [E95]; E24 text updated | 03 and REPORT reworded: 5 beats and 2 misses in 7 years |
| 9 | 90-day revision window does not span the Maverick announcement (Low) | **Incorporate** | 03 wording fixed |
| 10 | Stale input file; Q2 book-to-bill 0.94; reverse-DCF FCFF0 has one quarter of Maverick; peer fiscal-year mismatch; base-rate sample small (Low) | **Incorporate / disclose.** Stale materiality_items_input.json deleted (inputs are coded in calc/expectations_inputs.py). 02 text fixed. Reverse-DCF limitation disclosed (with a full year of Maverick, implied growth is lower, per the red team's illustration). Peer FY mismatch disclosed. Base-rate sample (6 years) disclosed as weak | 02, 03, 07 updated |

Unanswered material points: none; point 2 is carried as an open gap. Conviction remains **low** and the output a **no-call**.

## Bias audit
| Mind trap | Test applied | Finding | Fix made |
|---|---|---|---|
| Confirmation | Rating decided only in Phase 7, after research (pre-commitment in 00_brief.md); 22 CONTRADICTS rows logged | The draft leaned on the hard-comp quarters and an unsupported book-to-bill | Book-to-bill corrected; lean dropped |
| Optimism / pessimism | base_rate.json: our FY2027 EPS growth +26.8% is at the 50th percentile; consensus +30.8% at the 83rd | No extreme forecast | None |
| Overconfidence | Downside built from contrary evidence? Conviction vs independent evidence? | Draft downside too mild; independent support thin | Real revenue-decline downside; conviction low |
| Recency / familiarity | Does the thesis lean on the latest two quarters? | Yes: +11% orders is a two-quarter rate | Disclosed; the catalyst tests it in 10 weeks |
| Heuristics | "Revenue follows orders at book-to-bill ≈1" | Checked against 2025 (orders >> sales, backlog tripled) and 2026 (book-to-bill ~1.06); reasonable, but the Q2/Q3 RPO is rounded to $0.1bn (±1.7% of orders) | Sensitivities disclosed |
| Herd / momentum | Chasing the fall? Multiple outside history? | Not chasing (no call). 14.75x is inside the realized range (72nd percentile) | — |
| Anchoring on management | MGMT share of critical-factor evidence | 30% (< 50%); the base book-to-bill now uses a management statement [E94], disclosed | — |
| Sunk cost / falling in love | "If I had found nothing new, what would I output?" | A no-call, which is the output | — |
| Snakebite | Is the stock dismissed due to the 2024–25 sell-off? | The 2024-10 → 2025-04 sell-off reversed on beats (HELP-H); kept as a bull argument | — |

## Blind test
Stock X: forward P/E 14.75x; our EPS 3% below consensus; upside/downside ratio 1.03; probability-weighted −1.3%; peers at 13–19x with stronger order momentum. The numbers alone support **no rating**. A relative-return manager has better-evidenced alternatives on either side.

## Changes made as a result
- calc/model_scenarios_input.json (book-to-bill, downside drivers).
- calc/valuation_inputs.py (expected-basis downside multiple, DC-peer upside multiple, 2023–24 exclusion).
- calc/data_foundation.py (2019–20 guidance).
- calc/expectations_inputs.py (largest-customer sizing on FY2027 revenue).
- calc/build_evidence_log.py (E18/E19 NEUTRAL, E68 regrouped, E94/E95 added).
- 02, 03, 05, 06, 07, 08 and REPORT rewritten to match.
- The view changed from "No-call (provisional negative lean)" to **"No-call"**, with a value of $100.50 (range $64.32–$144.11).
