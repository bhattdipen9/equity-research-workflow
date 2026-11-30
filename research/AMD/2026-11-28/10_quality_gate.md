# Quality gate — AMD

## ENTER checklist (answer Yes / No / Not clear, with evidence)
| # | Element | Question | Answer | Evidence / fix |
|---|---|---|---|---|
| 1 | Expectational | Forward-looking view on the stock and its critical factor(s)? | Yes | FY2027 GW recognised (2.42 vs ~3.1) and EPS ($14.65 vs $17.61); REPORT.md §1, §6 |
| 2 | Expectational | Catalyst(s) and the dates they should move the stock identified? | Yes | 2027-02-02 Q4-26 results and Q1-27 guide; late Jan-2027 HBM4 and Sanmina (calc/catalyst_1–3.json) |
| 3 | Expectational | Management's forecast framed against our independent forecast (not repeated)? | Yes | REPORT.md §8 "Our numbers vs guidance" states our view first; the ">80%" marker is labelled second-hand |
| 4 | Novel | Insight that is new / not widely understood (or a market misinterpretation)? | Not clear | A synthesis of public deployment-timing language; graded inconclusive (05_insight_plan.md); our EPS sits near the low end of the street range |
| 5 | Novel | FaVeS location stated (Forecast / Valuation / Sentiment)? | Yes | Forecast (J = −16.8%); valuation unchanged (calc/advice_target.json, calc/waterfall.json) |
| 6 | Novel | We know why the market does not hold our view? | Yes | Consensus anchors on management's 2027 marker and long-term targets; sellers focus on financing risk, not timing (03_expectations.md, 09_red_team.md) |
| 7 | Thorough | >1 independent source for each critical factor? | Not clear | F1: multiple independent groups (Sanmina [E607], Anthropic/HUMAIN releases [E610][E613], TrendForce [E608], Fermi [E612], Sightline [E616]) — but each is timing language, not measured volume; blocks a rated call → provisional |
| 8 | Thorough | Detailed modeling around the critical factor(s)? | Yes | calc/critical_factor_build.json (v2); Excel model of record with rg_dc/m_dc scenario drivers; bridge G1–G10 PASS |
| 9 | Thorough | Management guidance NOT the primary justification? | Yes | Our view is below management's marker; guidance used only to calibrate FY2026 |
| 10 | Examinable | Data, forecast and valuation traceable (evidence ids, calc files)? | Yes | 301-row evidence log; calc/*.json for every figure; validator S1–S23 |
| 11 | Examinable | Facts vs others' views vs our opinion clearly separated? | Yes | claim types in 04_evidence_log.csv; MGMT_CLAIM and OUR_ESTIMATE labelled in text |
| 12 | Revealing | Downside / base / upside scenarios with explicit math? | Yes | calc/scenarios.json; EPS × multiple in REPORT.md §10; G8 PASS |
| 13 | Revealing | Specific risks beyond macro + conviction level stated? | Yes | REPORT.md §12; conviction low |
Blocking items for a rated call: #7 is "Not clear" → the output stays **provisional / Not Rated** (consistent with Phase 7).

## 10 questions before communicating (ADViCE)
1. Opens with action/direction? — Yes: "We are not rating AMD; provisional view that 2027 consensus is too high."
2. PT vs price material? — No target; base value +11.2% (all time passage), range −64% to +85%.
3. Forecast and/or multiple vs consensus? — Forecast −16.8% on FY2027 EPS; multiple unchanged.
4. Which critical factor is consensus wrong on? — GW of MI450/MI455X recognised in FY2027 (2.42 vs ~3.1).
5. If valuation differs, why will the market change its view? — Not applicable (no valuation difference).
6. Validated by >1 independent informed non-management source? — Partly: several independent timing sources, no measured volume; no live sources.
7. Why the market doesn't hold the view + catalyst + when? — Consensus anchors on management markers; Q1-27 guide on 2027-02-02.
8. Scenarios quantified for the factors + conviction? — Yes; conviction low.
9. Where could we be wrong? — Revenue at shipment not energisation; pre-booked supply; AI "more than double" (bull); financing stress (bear).
10. Easy to digest, no jargon? — Mostly; GW and contra-revenue are defined in context.

## Communication checklist (1–5; strive for ≥ 32)
| Item | Score |
|---|---|
| Focus on something not widely known | 3 |
| Focus on the future | 5 |
| Begins with brief conclusion (direction + how view changes/reinforced) | 5 |
| (Recommended stock) PT + how we differ in forecast / multiple / method | n/a (not rated) |
| (Forecast differs) why consensus wrong, beyond mgmt view + model shows difference | 4 |
| (Valuation differs) why the market will change its view before PT date | n/a |
| Catalyst and timing identified | 5 |
| Scenarios + alternative views + risks beyond macro | 5 |
| Easy for a generalist PM | 4 |
Communication checklist score: 31
(7 applicable items, maximum 35. Below 32 → the output stays labelled provisional, which it is.)

## Validator output (`python3 tools/validate_report.py <run>`)
RESULT: PASS — 1774 checks ok, 1 warning, 0 blocking failures (2026-11-28, after export and company-report build). WARN S11 (false precision: 2.97%, 10.55%, 13.09%, 13.21%) is justified: these are the provider's short-interest figure and the published/calculated cost-of-capital inputs, quoted at source precision. Bridge gates G1–G10 PASS (G4 waived: no annual EPS guidance).

## Numbers audit (numbers-auditor agent) result
0 material and 11 minor discrepancies; all 11 fixed at source and the v1 leftovers in 05/08 corrected (01_data/agents/numbers_audit.md). UNRESOLVED MATERIAL DISCREPANCIES: 0.

## Final integrity sweep
- Gaps marked unknown are listed in REPORT.md Appendix D and §12 (open red-team points).
- Research basis says public-source-only; no sentence implies interviews or channel checks (live-source questions are drafted for the user, not conducted).
- Dates: as-of 2026-11-28; price close 2026-11-27; consensus retrieved 2026-11-28 19:46 UTC; filings to 2026-11-04 — consistent.
- No personalised advice and no trade instructions.

## Open items / unresolved gaps (stay visible in the report)
- The 2.42 GW base is the midpoint of judgement ranges built from public timing language.
- AMD's GW definition (IT vs facility vs GPU power); Instinct vs EPYC revenue; quarterly contra-revenue; warrant tranche sizes.
- FY2028 consensus (proxied); historical NTM P/E series (not available free).
- Upside multiple may be conservative (red-team point 8).

## v4 re-check (2026-11-29, revision with S&P Capital IQ data)
- View changed from provisional (below consensus) to **no-call with a below-consensus bias**: FY2027 EPS gap -11.9% splits into factors each below the threshold (0.88x, 0.57x); FY2028 gap (-20.4%) rests on an unresearched fade; ADViCE 'DIFFERENTIATED on forecast' overridden with the reason stated in REPORT.md Sections 1 and 4.
- ENTER #7 (independent sources for the critical factor): still 'Not clear'. #5: forecast (J = -19.3%). Others unchanged.
- Red team on v3: 01_data/agents/red_team_v3.md; 5 material points incorporated (09_red_team.md).
- Numbers audit v4: 4 material + 12 minor found; all material fixed at source (01_data/agents/numbers_audit_v4.md). UNRESOLVED MATERIAL DISCREPANCIES: 0.
- Validator: RESULT PASS (1,879 checks, 0 warnings, 0 blocking). Bridge gates G1-G10 PASS (G4 waived).
- Communication checklist score: 31 (no-call; threshold informative).

## Addendum v5 (2026-11-29, later): FY2028–30 research and judgement test
- FY2028 Data Center built from customer contracts (3.62 GW, probability-weighted tranches); FY2029–30 from AMD's share of AI-chip spending (SemiAnalysis 13-Nov-2026), share +0.5pt/yr; server CPUs to 46.2% of a $170bn 2030 market. calc/fy28_30_dc_build.json; evidence E1001–E1030, E1101–E1135, E1201–E1223.
- Judgement inputs set to neutral values (cautious / neutral / generous table in the build). Model rg_dc base FY2028–30 = +48.4% / +18.5% / +24.6%; Excel model rebuilt, gates G1–G10 PASS (G4 waived: no annual EPS guidance).
- Adjusted EPS FY2027–30: $15.52 / $22.73 / $27.36 / $34.10 vs Capital IQ $17.61 / $25.40 / $33.68 / $43.96.
- Valuation: base $594 (+40.0%, time passage), fully diluted $499, DCF $230; scenarios $191 / $594 / $917; ADViCE J −11.9%.
- Differentiation check (calc/differentiation_check.json): material at neutral in every year but not robust at the generous end (−2.5% / −5.9% / −4.6%) → **not differentiated; no call**. Mechanical ADViCE "DIFFERENTIATED" overridden.
- Not yet tested: Data Center margins after FY2027 and FY2027 inputs on the cautious/neutral/generous basis.
