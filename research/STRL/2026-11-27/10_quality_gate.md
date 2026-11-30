# Quality gate — STRL

## ENTER checklist (answer Yes / No / Not clear, with evidence)
| # | Element | Question | Answer | Evidence / fix |
|---|---|---|---|---|
| 1 | Expectational | Forward-looking view on the stock and its critical factor(s)? | Yes | FY2027 E-Infrastructure margin and growth vs consensus-implied values (06_model.md; calc/ours_vs_cons.json) |
| 2 | Expectational | Catalyst(s) and the dates they should move the stock identified? | Yes | ERCOT 2026-12-10; PUCT 2026-12-17; Georgia inauguration 2027-01-11; Coweta vote 2027-01-12; Texas ~2027-01-19; Q4-26 results est. late Feb-2027 (08_catalysts_entry.md) |
| 3 | Expectational | Management's forecast framed against our independent forecast (not repeated)? | Yes | Our view first; management's "meet or exceed" framework and conservative-guider record after it (REPORT §8) |
| 4 | Novel | Insight that is new / not widely understood (or a market misinterpretation)? | Yes | (synthesis, not a call) Consensus needs only a flat E-Infrastructure margin (H1); stated moratorium scopes cover new approvals and most committed load is under construction (H4); close-out releases scale with revenue (H3) — differentiated synthesis of public data, which removes rather than creates an edge |
| 5 | Novel | FaVeS location stated (Forecast / Valuation / Sentiment)? | Yes | Forecast −5.4% (J), valuation 0% (N): not differentiated → no-call (calc/advice_target.json) |
| 6 | Novel | We know why the market does not hold our view? | Yes | The market is more bearish than us: the price discounts 6.4–10.3% FCFF growth (calc/reverse_dcf*.json) after the election and backlog dip; the sell side is more bullish (9/9 Buy) |
| 7 | Thorough | >1 independent source for each critical factor? | Yes | F1: 36 non-management independence groups; F2: 68 (04_evidence_log.csv) |
| 8 | Thorough | Detailed modeling around the critical factor(s)? | Yes | Mix build (calc/critical_factor_build.py), model-of-record sizing and consensus replication (calc/model_sizing.json), Excel model with Worst/Base/Best cases (gates G1–G10 PASS) |
| 9 | Thorough | Management guidance NOT the primary justification? | Yes | Management rows are 24.7% of F1 and 7.4% of F2 evidence; the FY2026 anchor uses guidance by rule, FY2027 does not |
| 10 | Examinable | Data, forecast and valuation traceable (evidence ids, calc files)? | Yes | Every figure maps to calc/ or 01_data/; validator S5/S7 checks; numbers audit (below) |
| 11 | Examinable | Facts vs others' views vs our opinion clearly separated? | Yes | claim_type column; report labels management claims, third-party views and our estimates |
| 12 | Revealing | Downside / base / upside scenarios with explicit math? | Yes | calc/scenarios.json from the model's cases; downside-multiple sensitivity in calc/valuation_inputs.json |
| 13 | Revealing | Specific risks beyond macro + conviction level stated? | Yes | Policy scope, CEC mix, close-out reversion, cash conversion, CEO selling; conviction "not applicable — no call" (REPORT §12) |

## 10 questions before communicating (ADViCE)
1. Opens with action/direction? Yes — "No call", with the failed gate named in the first sentence.
2. PT vs price material? No target issued; base value −5.4% is below the 10% threshold.
3. Forecast and/or multiple vs consensus? Forecast −5.4% (FY2027 adjusted EPS); multiple held flat.
4. Which critical factor is consensus wrong on? Neither materially: F1 margin −0.8 pt, F2 growth −3.3 pt.
5. If valuation differs, why will the market change its view? Not applicable; no valuation difference is claimed.
6. Validated by >1 independent informed non-management source? Yes for the factual picture (BLS, Census, TDLR, Georgia Power, law-firm analyses, peer filings); no live sources.
7. Why the market doesn't hold the view + catalyst + when? The market is more bearish than our forecast; January order texts and the late-February guide will show who is right.
8. Scenarios quantified for the factors + conviction? Yes; conviction n/a.
9. Where could we be wrong? Close-out reversion (−$225.3m pre-tax), broad Texas orders (stress $108.50), or the opposite — a beatable Q4 guide and peer re-rating ($480.41 at the peer median).
10. Easy to digest, no jargon? Yes — tables carry the numbers; acronyms defined.

## Communication checklist (1–5; strive for ≥ 32)
| Item | Score |
|---|---|
| Focus on something not widely known | 4 |
| Focus on the future | 5 |
| Begins with brief conclusion (direction + how view changes/reinforced) | 5 |
| (Recommended stock) PT + how we differ in forecast / multiple / method | n/a (no-call) |
| (Forecast differs) why consensus wrong, beyond mgmt view + model shows difference | 4 |
| (Valuation differs) why the market will change its view before PT date | n/a |
| Catalyst and timing identified | 5 |
| Scenarios + alternative views + risks beyond macro | 5 |
| Easy for a generalist PM | 4 |
Communication checklist score: 32
(Seven applicable items; the output is labelled no-call, so the ≥ 32 threshold is informative rather than binding.)

## Validator output (`python3 tools/validate_report.py research/STRL/2026-11-27`)
Final run after charts and export: 2171 checks ok, 0 warnings, 0 blocking failures — RESULT: PASS.

## Numbers audit (numbers-auditor agent) result
First audit: **NOT CLEAN** — every core figure re-ran exactly (materiality $121.74m, consensus −5.45%, ADViCE $257.414, invariance $272.25, waterfall −$14.836, scenarios $127.22/$257.41/$354.18 and ratio 0.565, WACC 10.80%, reverse DCF 6.43% and 10.30%, key data, base rate, section 14 = calc/statements.md, FY2027 EPS = model export). One material and ten minor findings, all fixed at source:
1. (material) Red-team stress-case value ($108.50) had no calc file and cited E601 → dollar value dropped from REPORT; described qualitatively; 09_red_team.md labels it as the red team's figure.
2. Exhibit 6 takeaway → "97th percentile of the 2019–23 range".
3. Building cycle label → "MATURE by the tool, cyclical in practice".
4. Market share → FY2025 and scope mismatch stated.
5. Debt → "$95.3m incl. the $95.0m revolver draw".
6. "June-2026 high" → "52-week high ($1,005.68)".
7. "~$613 average" buyback (hand-computed) → replaced with filed figures ($107.3m, 175k shares; $681.20 in July).
8. Appendix A STRL market cap labelled as provider basic-share basis.
9. Reverse-DCF net-debt basis stated (−$74.7m, excl. leases, incl. NCI).
10. 06_model.md sha256 updated to the exported model.
11. 01_industry.md 2025 ROIC minimum → 18.7%.
After fixes: charts redrawn, report re-exported, validator PASS.

## Open items / unresolved gaps (stay visible in the report)
- E-Infrastructure revenue by end market and by state; CEC profit since Q3-26; gross margin in backlog for 2026 (REPORT Appendix D).
- Text of the Texas and Georgia executive orders (January 2027).
- Beta choice for what is priced in (6.4% at 1.425 vs 10.3% at 1.975) and the downside multiple (6.41x vs 8.24x–9.76x) — disclosed sensitivities.
- No live sources; interview guides in 05_insight_plan.md.

## Gate status: PASS
- Validator: 2171 checks ok, 0 warnings, 0 blocking failures.
- Numbers audit: all core figures re-run exactly; the material finding and ten minor findings fixed at source.
- ENTER: 13/13 answered (all Yes).
- Communication checklist: 32 (no-call; threshold informative).
- Model of record: gates G1–G10 PASS (calc/model_check.json).
- Thesis log appended (research/STRL/thesis_log.md).
