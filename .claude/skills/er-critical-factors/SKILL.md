---
name: er-critical-factors
description: "Phase 2 of equity research. Identifies the 1\u20134 critical factors that will move a stock, using the HELP discovery process (Historical, Emerging, Live, Prioritise), the Magic Number materiality test and the EPIC gate (Exceeds materiality, Probably occurs in horizon, I can forecast it, Consensus is poor at it). Use when deciding what actually matters for a stock, or when re-ranking factors after earnings or news."
---

# Critical factors (HELP + EPIC)

A critical factor is an under-appreciated, stock-specific factor that:
- can be forecast with reasonable accuracy,
- is likely to occur (or deviate from its expected trend) within the horizon, and
- would make the stock materially out- or under-perform.

It must pass **all four** EPIC tests. A high total score never overrides a failing test. Fill `02_critical_factors.md`.

## Step 1 — Magic Number (do this first; it is the filter for everything else)
Run:
```
python3 tools/er_calc.py --save <run>/calc/materiality.json materiality --eps <NTM consensus EPS> --shares <diluted, same units as $> --threshold <brief> --tax <effective rate> --revenue <NTM or LTM revenue> --op-margin <EBIT margin> [--incr-margin <if known>]
```
- State the EPS basis (NTM consensus preferred; the course examples use the prior FY).
- Use an **incremental** margin for the volume test when the cost structure is known. If you use the average margin, say so.
- Loss-makers: use an EBIT, EBITDA or FCF-based threshold instead and explain it.
- **Use the same tax and NCI basis as the model.** If the company has material non-controlling interests (consolidated JVs), use an equivalent tax rate = 1 − (1 − NCI share of operating income) × (1 − tax rate on pretax ex-NCI). Re-run materiality if the model's basis changes. (Live-run lesson: a 25.5%/no-NCI basis understated the Magic Number by 6%.)

How to classify any later item (zones V / P / OC / O / N), with sustainability noted:
- **Pricing**: falls to pre-tax profit in full unless it has a volume response or a cost attached.
- **Expense change**: equal to the magic number. A cost cut is not a sustainable growth driver.
- **Volume**: revenue × incremental margin.
- **Tax or share count**: one-offs; the share count also has a financing cost.

## Step 2 — HELP discovery
**H — Historical.** Use `01_data/relperf_*.json` episodes. For each top out- or under-performance window:
- Was it stock-specific or sector-wide?
- Did NTM consensus EPS move with it? (Use `eps_trend` for recent periods; for older ones, use filings and press.)
- What caused it? Read the documents published *after* the window: a January move is explained in the Q1 filing published in about May. Look at the MD&A, the call-transcript Q&A, upgrade/downgrade coverage and the trade press.
- Record cause, materiality and whether it can recur within the horizon.
- Do not try to learn the company's whole history.

**E — Emerging.** Start with the hand-offs in `01_industry.md` section 8 (Phase 1b): its candidate factors enter the List Everything table, and its industry non-factors go straight to section 6 with the reason already recorded. Then use these sources:
- the risk-factor diff and MD&A changes;
- the latest call Q&A: what analysts keep asking about, and what management deflected;
- consensus dispersion: wide high–low ranges point to debated factors;
- valuation anomalies vs. the stock's own history and peers;
- Five Forces ratings whose direction is changing, and PESTLE items rated K or U-R in the horizon (U-I items stay scenario inputs);
- industry/trade news from the last 12 months (stories with the company in the headline; skip generic "beat" headlines and macro);
- competitors' and suppliers' commentary.

Restate each past event as a **forward** possibility ("will X recur in the next 12 months?").

**L — Live.** Public desk research cannot replace live sources. Draft the questions that would confirm or refute each candidate factor; they go to `05_insight_plan.md`. Mark any factor whose I or C score depends on live validation.

**P — Prioritise.** Build the List Everything table. Score E, P, I and C from 1 to 5, with 5 = strongly agree. Write a one-line justification for each score.
- **E**: computed pre-tax impact vs. the magic number. It must be quantified, not guessed.
- **P**: probability the factor occurs or deviates materially from trend within the horizon.
- **I**: K (known), U-R (unknown but researchable) or U-I (impossible). **U-I caps I at 2.**
  - Macro factors, commodities, elections, rate decisions and court outcomes cannot be critical factors. Keep them as scenario inputs.
  - Aleatory events (catastrophes, an executive departure date) score low for the same reason.
  - Factors that machines forecast well (near-term card-spend data) score low for a human edge.
  - Name the specific source that would make the factor forecastable.
- **C**: evidence that consensus is poor on this factor. Examples:
  - NTM EPS revision volatility;
  - no sell-side mention of it in the transcript Q&A;
  - estimate dispersion;
  - the factor is "telegraphed" in disclosures but only partly reflected (the Walmart wage / Meta lesson);
  - a factor already priced in after a public study counts as decayed (score C low).

Then run:
```
python3 tools/er_calc.py --save <run>/calc/epic.json epic --json <run>/calc/epic_input.json --gate-min 3
```
Weights default to equal; `--weights 1.5,1.5,1,1` emphasises E and P, as the card allows. Paste the ranked table into the file.

## Step 3 — For each CRITICAL factor (max 4; usually 1–2)
- Write the mechanism down to the P&L line, and the sensitivity (e.g. "each 1 point of X is about Y% of EPS"), using `materiality --items`.
- Write **two or more neutral, source-answerable assumptions**.
  - Good: "assess the change in pass-through rate".
  - Bad: "the worsening pricing".
- Write consensus's implicit assumption on each, with source and date, or mark it "unknown — proxy: ...".
- Write a **falsifier**: the observation that would prove us wrong.
- Name the catalyst candidate that would reveal it (scored later).

Also list:
- **non-factors**, with the EPIC test each fails and a quantified reason (this is how 90% of noise gets ignored);
- a **watch list** of low-probability, high-materiality items to re-score after every earnings release.

## Exit criterion
- 1–4 factors are CRITICAL, or the run is declared no-edge.
- Every score has a justification.
- The magic number appears in the table.
- The assumptions are neutral and have falsifiers.
