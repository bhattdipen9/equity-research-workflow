# Quality gate — NVT

## ENTER checklist (answer Yes / No / Not clear, with evidence)
| # | Element | Question | Answer | Evidence / fix |
|---|---|---|---|---|
| 1 | Expectational | Forward-looking view on the stock and its critical factor(s)? | Yes | FY2027 EPS $6.81 and value $100.50 built on F1 (2027 order conversion) and F3 (margin); REPORT Conclusion |
| 2 | Expectational | Catalyst(s) and the dates they should move the stock identified? | Yes | Q4 2026 results / 2027 guide est. 2027-02-05; Q1 2027 ~May; 10-K ~mid-Feb (08_catalysts_entry.md) |
| 3 | Expectational | Management's forecast framed against our independent forecast (not repeated)? | Yes | Our view first; the Investor Day framework (10–13%) and "record year" claims follow [E51][E30] |
| 4 | Novel | Insight that is new / not widely understood (or a market misinterpretation)? | Not clear | The order-bridge synthesis (consensus needs orders +14–17% after two quarters at LDD; the lag is nVent-specific vs peers at +100%) is a differentiated reading of public data. The sell side asked about it [E30], so it is partly known, and it is immaterial to EPS |
| 5 | Novel | FaVeS location stated (Forecast / Valuation / Sentiment)? | Yes | Forecast −3.1%, valuation 0, time passage 0 → NOT DIFFERENTIATED, stated explicitly; the disagreement with sell-side targets is a sentiment observation, not a call |
| 6 | Novel | We know why the market does not hold our view? | Yes | The price already sits near our value. The sell side holds higher targets because of the beat history and peer DC orders [E24][E62] |
| 7 | Thorough | >1 independent source for each critical factor? | Yes | F1: filings RPO [E10], Bernstein [E67], Pantheon/Wells Fargo [E61], peers and Census (contrary) [E55][E62]–[E66]. F3: BLS PPI [E87], IMF copper [E84], Nucor/Kallanish [E86], Hubbell [E91], Dell'Oro [E92] |
| 8 | Thorough | Detailed modeling around the critical factor(s)? | Yes | Order bridge, book-to-bill grid and margin drivers in calc/model_build.py; anchor test passed |
| 9 | Thorough | Management guidance NOT the primary justification? | Yes | MGMT is 30% of critical-factor evidence; the base book-to-bill uses one management statement [E94], disclosed |
| 10 | Examinable | Data, forecast and valuation traceable (evidence ids, calc files)? | Yes | 97 evidence rows (E96–E97 added 2026-11-26 for REPORT_full.md; E94 speaker corrected to the CEO after the full-report audit); every number from calc/*.json or 01_data; validator S5/S7 pass |
| 11 | Examinable | Facts vs others' views vs our opinion clearly separated? | Yes | claim_type on every row; the report labels consensus, management claims, third-party views and our estimates |
| 12 | Revealing | Downside / base / upside scenarios with explicit math? | Yes | $64.32 / $100.50 / $144.11 with EPS × multiple (calc/scenarios.json) |
| 13 | Revealing | Specific risks beyond macro + conviction level stated? | Yes | Customer concentration, LC pricing, metals, order timing vs share; conviction low with reasons |
No blocking item (5, 7, 9, 12) is "No". The output is a no-call in any case.

## 10 questions before communicating (ADViCE)
1. **Opens with action/direction?** Yes: "No-call" in the headline and the first sentence, with NVT named.
2. **PT vs price material?** No. Base value −3.1%, so no target is issued.
3. **Forecast and/or multiple vs consensus?** EPS −3.1%; multiple held flat.
4. **Which critical factor is consensus wrong on?** None materially. F1 (order conversion) is where consensus is exposed if orders don't re-accelerate.
5. **If valuation differs, why will the market change its view?** n/a. No valuation difference.
6. **Validated by >1 independent informed non-management source?** Public sources only. Two independent views support caution and nine show market strength. No live validation (gap).
7. **Why the market doesn't hold the view, the catalyst and when?** The market roughly does already. The catalyst is Q4 orders and the 2027 guide on 2027-02-05.
8. **Scenarios quantified for the factors, plus conviction?** Yes. Three order/margin driver sets; conviction low.
9. **Where could we be wrong?** The Q4 legacy book-to-bill (1.15 erases the gap); the order lag being timing; a DC digestion we under-weight.
10. **Easy to digest, no jargon?** Yes. Acronyms are defined (RPO, CDU) or avoided.

## Communication checklist (1–5; items that apply to a no-call)
| Item | Score |
|---|---|
| Focus on something not widely known | 3 |
| Focus on the future | 5 |
| Begins with brief conclusion (direction + how view changes/reinforced) | 5 |
| (Recommended stock) PT + how we differ in forecast / multiple / method | n/a (no-call) |
| (Forecast differs) why consensus wrong, beyond mgmt view + model shows difference | n/a (difference immaterial) |
| (Valuation differs) why the market will change its view before PT date | n/a |
| Catalyst and timing identified | 5 |
| Scenarios + alternative views + risks beyond macro | 5 |
| Easy for a generalist PM | 4 |
Communication checklist score: 27

A score of 27 out of a possible 30 on the six applicable items. Below 32 by construction, because three rated-call items do not apply; the output is labelled **No-call**, as the skill requires.

## Validator output (`python3 tools/validate_report.py research/NVT/2026-11-26`)
`475 checks ok, 0 warnings, 0 blocking failures` → **RESULT: PASS** (final run, 2026-11-26, after the red-team and audit fixes).

## Numbers audit (er-numbers-auditor agent) result
- **Round 1: DISCREPANCIES (11), all minor.**
  - Unsupported EPS-CAGR clause.
  - Misattributed "much higher" quote.
  - 2026E beat shown as an actual.
  - Rounding band.
  - Trigger logic inconsistent across files.
  - E68 described as independent.
  - Eaton figure not labelled secondary.
  - Missing revision trend and revenue range in the header.
  - Worst-case basis not stated.
  - Zero time passage not explained.
  - Stale E25.
- All 11 were fixed at source: calc/data_foundation.py, calc/valuation_inputs.py, calc/build_evidence_log.py, then REPORT, 03, 05, 06, 07, 08 and 09. Calcs were re-run.
- **Round 2: VERDICT: CLEAN.** The auditor's independent re-run of every calc script produced byte-identical outputs.

## Thesis log
Entry from 08_catalysts_entry.md appended to research/NVT/thesis_log.md on 2026-11-26.

## Final integrity sweep
- Gaps marked unknown appear in REPORT Exhibit 5 (open gaps).
- Research basis: public-source-only. No sentence implies interviews, channel checks or surveys; interview guides are drafts for the user.
- Dates:
  - Price close 2026-11-25.
  - Consensus, comps and benchmarks retrieved 2026-11-26.
  - Filings to 2026-10-30.
  - Peer and government data dated in the evidence log.
- No personalised advice and no trade instructions.
- **Tool limitation noted (follow-up, not fixed here).** `market_data.py relperf` returned an empty NVT relative series with `--years 10` because the window starts before NVT's 2018 listing (normalisation on a NaN first value). The run used `--years 8`.

## Open items / unresolved gaps (stay visible in the report)
- Q4 2026 order trajectory and legacy backlog (decisive).
- Maverick earnout metrics and fair value.
- Organic order definition (EPG after May 2026).
- Exact Q2/Q3 RPO.
- Identity of the 11% customer.
- New-capacity start-up costs (A3.2).
- DEF 14A metrics.
- 13F turnover.
- Peer fiscal-year mismatches.
- Reverse-DCF FCFF0 with one quarter of Maverick.
