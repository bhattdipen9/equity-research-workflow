# Red team & bias audit — AMD
Opposing case written by the independent er-red-team agent from the run folder alone (it did not see REPORT.md or 08_catalysts_entry.md): 01_data/agents/red_team.md; new evidence E801–E810 (RT1–RT10); recomputations in 01_data/agents/red_team_calc/. Its verdict: "no-call / provisional view; do not publish a rated call."

## Strongest opposing case (written by the red-team agent from the evidence, not our conclusion)
1. **(Bull) The first F1 build had the Data Center split backwards against management's own composition statements.** Q3 call: Data Center AI crosses over server revenue in Q4-26 and "will be much higher… in terms of dollars"; in 2027 AI will "significantly more than double" while server "about doubles" [E801]; CFO at Citi TMT (Sep-2026): server "more than 70%" in 2027 [E802]. Our v1 base held server at $39.0bn (a single relayed marker [E605]) while AI was $29.0bn — only +14% above the Q4-26 AI exit run-rate.
2. **(Bull) The $/GW leg may not differ from consensus.** With server at +70% ($33.15bn), consensus-implied AI is $42.7bn = 3.09 GW at our own $13.83bn net per GW [E808] — consensus may already sit near ~$14bn/GW; the real disagreement is the GW count.
3. **(Bull) The differentiation gate leaned on an unsourced 0.3 GW slip haircut.** Without it (bottom-up midpoint 2.42 GW, server unchanged at $39.0bn) the FY27 EPS gap was −8.5% (0.93x the Magic Number) [E809].
4. **(Industry) The 2027 market size was stale by ≥1.5x.** 2026 filings floor ≈ $464bn (NVIDIA FY27 Data Center ~$392.7bn + Broadcom AI $57.6bn + AMD AI ~$13.9bn) [E806]; Dell'Oro revised its outlook sharply upward [E807]. The "share > 10% needs evidence" constraint does not bind.
5. **(Bear) No scenario contained the risk the market is pricing:** AI-capex financing stress (F7), the off-balance-sheet support ($8.5bn guarantees, $6.2bn compute backstop, $5.1bn equity commitments, $13.3bn leases [E216]), GW customer defection [E514][E612][E615]; the worst case still grew Data Center +25% in FY2028; NVIDIA trades at 9.06x next-year EPS.
6. **(Bear) The base multiple is generous and dilution is ignored:** today's 26.31x NTM held flat while growth falls from ~+118% to ~+20–30%; warrant shares excluded although the upside is the world where tranches vest.
7. **Arithmetic:** the v1 EPS bridge overlapped (exact Data Center OI gap $4,500m, −$2.35, 1.45x — not $4,979m); contra-revenue was under-counted (netted in revenue, then margin applied to net revenue: OI hit $293m not $798m) [E810]; F2 alone was 0.47x the Magic Number; calc/valuation_inputs.json carried stale FY2027-basis "targets" ($367) that contradicted 07_valuation.md.

## Who is on the other side of the trade, and why might they be right?
- **Buyers on paper:** 48 buy / 6 hold / 0 sell; lowest price target $525 (+23.7%); FY27 EPS high $23.66 (consistent with 3–4 GW at $15–20bn/GW; Oppenheimer 4 GW in 2028 [E604]). They believe management's markers are conservative (92.5% guidance hit rate), supply is pre-booked ($22.2bn of 2027 purchase commitments [E129]) and demand exceeds supply [E801]. They could be right because AMD recognises revenue at chip shipment, not at site energisation, and management says it knows which data centers the GPUs go to [E602].
- **Sellers in the tape:** AMD −34.6% since 2026-10-06 with SMH −30.4% and NVDA −37.1%; short interest +28.6% m/m from a low base. Their thesis is AI-capex financing (F7) and peak earnings (NVIDIA at 9x), not GW timing.
- **Implication (red team):** our below-consensus timing view is a small version of the bear thesis; the outcome distribution is bimodal, and a middle forecast is the least likely place for the outcome to land.

## Disconfirming evidence found [E#]
- Against our below-consensus view: [E801] (AI > server in Q4, "significantly more than double"), [E802] (server ">70%"), [E804] (FY2028 consensus ~$22.80 pre-Q3), [E805] (UBS ~1.9M AMD AI GPUs in 2027, second-hand), [E806][E807] (market far larger than assumed), [E601][E602][E606] (management: volume shipments in Q3, "big step up" in Q4, $30bn Instinct "too low").
- Against the base case from the bear side: [E612][E615][E616][E622][E514] (financing failures, OpenAI plan cut, project slippage, customers diversifying), [E216] (vendor support), [E810] (dilution and loss path).

## Point-by-point response
| # | Red-team point | Response | Action |
|---|---|---|---|
| 1 | Data Center split backwards vs management | **Incorporate.** F1 rebuilt (v2): server = $19.5bn FY26 base [E605] × 1.70 [E802] = $33.15bn; AI = 2.42 GW × $13.83bn = $33.5bn (+141% y/y — complies with "significantly more than double"; AI > server) | calc/critical_factor_build.json v2; model rebuilt |
| 2 | $/GW leg not a difference | **Incorporate.** The disagreement is restated as GW recognised in FY2027: 2.42 (ours) vs ~3.09 (consensus-implied); $/GW no longer claimed as an out-of-consensus forecast | 05_insight_plan.md; 06_model.md |
| 3 | Gate depends on the unsourced slip haircut | **Incorporate.** Haircut removed (2.42 GW midpoint). With server at management's +70% in both views, the gap is −16.8% (volume alone 1.16x the Magic Number). **Open gap:** the 2.42 GW midpoint is itself a judgement range, not measured data — conviction stays LOW | calc/critical_factor_build.json; calc/advice_target.json |
| 4 | Market size stale | **Incorporate.** Implied share recomputed on the filings floor: ours ≤7.2%, consensus ≤9.2%; the share constraint does not bind | calc/implied_share.json; 06_model.md |
| 5 | Bear case missing | **Incorporate.** Worst case now has a flat FY2028 (AI-capex digestion) and Data Center margin falling to 30%; loss-path sensitivities added ($112.41 at peers' Q1 multiple, $85.69 at NVIDIA's) | model Worst case; calc/scenario_inputs_note.json |
| 6a | Flat base multiple generous | **Rebut (house rule)** — today's multiple held flat is the ADViCE default (N = 0) absent an inflection; **shown as a sensitivity**: base at the peers-only median $289.93 (−31.7%) | 07_valuation.md |
| 6b | Dilution ignored | **Incorporate as sensitivities**: base with first tranches $457.50 (+7.8%); upside with all 320M shares $659.79 (+55.4%) | calc/scenario_inputs_note.json |
| 7a | Overlapping EPS bridge | **Fixed** — exact Data Center OI bridge (v2: −$5,605m, −$2.92, 1.81x) | calc/critical_factor_build.json |
| 7b | Contra-revenue under-counted | **Fixed** — contra charged at 100% in Data Center OI | calc/critical_factor_build.json v2 |
| 7c | F2 fails E on its own | **Incorporate** — F2 deprioritised to secondary/watch (0.65x alone in v2); one critical factor remains | calc/epic.json; 02_critical_factors.md |
| 7d | Stale targets in valuation_inputs.json | **Fixed** — relabelled "fy27_basis_values_not_targets" | calc/valuation_inputs.py |
| 8 | Upside multiple mis-based (FY27 P/E of 2026-09-01 treated as NTM; understated) | **Open gap** — no free NTM P/E history; the upside multiple may be conservative by the FY27/NTM ratio on that date | 07_valuation.md |
| 9 | One NTM→FY28 conversion ratio for all cases (own-case ratios would give $222.16 / $771.67 on v1) | **Accept as a disclosed simplification**; values move by <5% | 07_valuation.md |
| 10 | Timing thesis implies slipped GW land in FY2028, narrowing the FY28 gap | **Partly rebut:** our FY2028 Data Center growth is +30% (base) and consensus FY2028 is unavailable; **open gap** — if slipped GW land in FY2028, the 12-month value moves toward the consensus path ($567) | 08_catalysts_entry.md |
| 11 | Revenue is recognised at chip shipment, not energisation | **Open gap** — weakens the site-power/financing timing argument; Sanmina's "back-end loaded… where customers will accept the deliveries" [E607] is the main counter | conviction LOW |

## Bias audit
| Mind trap | Test applied | Finding | Fix made |
|---|---|---|---|
| Confirmation | Rating decided only after research? contradicting evidence logged? | Pre-commitment in 00_brief.md written before scoring (timing note disclosed); rating decided in Phase 7 only; CONTRADICTS rows logged in every Phase 4 assumption and by the red team. But v1 applied asymmetric scepticism (haircut the AI marker, accepted the server marker) | v2 uses management's server guide and the unhaircut GW midpoint |
| Optimism | Forecast growth vs reference class percentile (`base-rate`) | Data Center FY27 at the 56th percentile of NVIDIA's ramp; total FY27 at the 89th percentile of AMD's history; target values inside AMD's multiple history | none needed (we are below consensus) |
| Overconfidence / self-attribution | Downside rigorously built? | v1 downside was not a true bear case | Worst case rebuilt with FY2028 digestion; loss-path sensitivities added |
| Recency / familiarity | Thesis rests on months of evidence, not latest headline/mgmt meeting? | The October drawdown and TrendForce timing report coincide; the thesis uses multi-source timing language (Sanmina, customer releases) but leans on recent press | Conviction LOW; catalyst-dated review |
| Heuristics | Any rule of thumb used — back-tested? | $/GW bottom-up and the 45% incremental margin are not back-tested; the 0.3 GW slip was a rule of thumb | Slip removed; $/GW no longer claimed as a difference |
| Herd / momentum | Chasing a move? multiple outside history? | Not chasing (below consensus, after a drawdown); the sell side is the herd (89% buy) | none |
| Anchoring to management | Mgmt share of critical-factor evidence | Supporting evidence is mostly management (one independence group); v2 now anchors the server leg on management's own +70% | Disclosed; management claims labelled MGMT_CLAIM |
| Sunk cost | "What would I do if I discovered nothing new?" → no-call acceptable | Yes — output is a provisional view, Not Rated | none |
| Snakebite | Dismissed due to past pain? | 2024 "Instinct disappointment" episode [E318] could bias toward doubting the ramp; v2 removed the unsourced haircut | addressed |

## Blind test: would the numbers alone (no name) justify this rating vs alternatives?
A stock at 26.3x NTM EPS whose base case returns +11.2% (all time passage) against a market EPS-growth proxy of +16.8%, with −64% / +85% scenario values (ratio 1.33; 1.10 with full dilution) and a forecast 16.8% below a 52%-wide consensus range, does not justify a rated call versus peers trading at 9–19x forward. The numbers support **no rated call / provisional view** — consistent with Phase 7.

## Changes made as a result
1. calc/critical_factor_build.json rebuilt (v2): server at management's +70%; 2.42 GW (no slip haircut); contra-revenue at 100%; exact Data Center OI bridge.
2. Excel model of record rebuilt with v2 drivers (rg_dc, m_dc base/best/worst; Worst case with an FY2028 digestion year), re-exported; bridge gates G1–G10 PASS (G4 waived).
3. F2 deprioritised to secondary/watch (calc/epic.json); one critical factor (F1).
4. Implied share recomputed on a filings-based market floor (calc/implied_share.json).
5. Valuation re-run: base value $472.00 (+11.2%), scenarios $152.80 / $472.00 / $785.31; sensitivities for peer-median multiple, dilution and loss path added.
6. valuation_inputs.json stale "targets" relabelled.
7. Rating unchanged: **Provisional view, Not Rated; conviction LOW.**

## Red team on v3 (2026-11-29) and responses (v4)
Full review: 01_data/agents/red_team_v3.md; evidence E921-E929; calculations in 01_data/agents/red_team_calc/.

| Point | Material? | Response (v4) |
|---|---|---|
| NTM EPS approximated as Q4 + 3/4 FY27 ($16.14) overstates the quarterly sum ($15.08) by 7% [E922] | Material | Incorporated: NTM = sum of Capital IQ quarterly consensus for both years; ours phased by consensus quarterly shares (calc/valuation_v4.py) |
| Scenario multiples on three different bases | Material | Incorporated: all on Capital IQ forward P/E (low since 2022 14.3x, today 28.1x, median since 2022 32.0x); peer median kept only as a labelled sensitivity |
| Consensus-implied GW rests on the $19.5bn server base and a +5% Client & Gaming proxy [E923][E924] | Material | Incorporated: Q4 split set to the guide (DC ~+50% q/q, C&G down >20%), FY27 C&G -15% (PC units down double digits); implied GW shown as a range 2.5-3.2 across server bases (calc/critical_factor_build.json) |
| Our FY27 base sits below management's markers (>80% revenue growth; opex < half of revenue growth; AI 'dilutive') [E924][E926][E929] | Material | Partly incorporated: shown as the main 'too low' risk with the red team's +$0.64 EPS opex estimate; our margin view (HBM costs) kept as research view; base not changed |
| Valuations disagree: DCF $203.77 vs multiple value; fully diluted base [E928] | Material | Incorporated: the report shows multiple-based, fully diluted and DCF values side by side; no headline return on its own |
| ADViCE says 'DIFFERENTIATED on forecast (J)' while we issue no call | Material | Incorporated: the override and its reason (FY2028 unresearched; FY2027 factors each below threshold) stated in Sections 1 and 4 |
| Quote gaps E904-E908 (approximately double 'from a fairly high point'; GW framing is the analyst's; $30bn 'too low' figure; Sanmina reports net of consigned GPUs) | Minor | Incorporated in Section 6 wording |
| Capital IQ EBITDA and EBIT come from different analyst sets | Minor | Noted in Appendix E; not cited together |
| Upside multiple (median since 2022) spans regimes | Minor | Kept, labelled; the grid shows other multiples |
