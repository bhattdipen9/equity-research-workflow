---
name: er-thesis-monitor
description: "TIER step R (review performance and thesis). Re-evaluates an existing stock call after earnings, news, a catalyst date or a price move. It measures benchmark-relative performance since the call, checks each critical-factor assumption and catalyst against outcomes, re-ranks factors, and decides to maintain or reverse without bias. Use when the user asks to review, update or monitor a stock they already researched, or reports news or earnings on it."
argument-hint: "TICKER [event description or \"periodic\"]"
---

# Thesis monitor (Review performance and thesis)

Inputs:
- `research/<TICKER>/thesis_log.md`;
- the latest run folder;
- the event, if any.

Create a new dated run folder for the update and keep the old one untouched.

## 1. Refresh
- Run `market_data.py snapshot`.
- For a new filing, run `sec_edgar.py filings` and `fetch`, plus `riskdiff` if it is a new 10-K.
- Read the new release or transcript **through the critical factors only**. Search for their keywords and read the deltas.
- For each item ask: "How does this change forecast, value, risk or confidence?"

- Extend the news sweep in `01_data/news_log.csv` from the last run's as-of date (agent `er-news-scanner`), re-run `news-coverage`, and update `01_company.md` for any segment, deal or leadership change.
- Update `01_governance.md` when the event touches it: score the new guide against the record (`guidance-track`), add new Form 4 trades (`insider-summary`), and note leadership changes and a new proxy. Re-rate any area that moved.
- Re-check `01_industry.md`: market-share data, a force whose direction has changed (entrant, substitute, pricing action, supplier or customer concentration), new PESTLE items. Update only what changed, and say whether it touches a critical factor. On a new 10-K, refresh the segment map and the HHI.

## 2. Performance (relative, never absolute)
- Compute the stock's return and the benchmark's return since the entry date in the thesis log, from tool data, and take the difference.
- If relative performance is positive, check whether the *thesis mechanism* caused it or luck did (self-attribution guard).
- If it is negative, check the pre-set review triggers. **The triggers decide, not hope.**

## 3. Thesis and catalyst check
| Critical factor / assumption | Original expectation (log) | Evidence now [E#] | Status: on track / early / falsified / not yet testable |
|---|---|---|---|

Map the catalyst outcome onto the matrix:
- **Occurred with no price response.** Re-think the call. Do not swap in a new catalyst to justify keeping it.
- **Thesis derailed by reliable new information.** Reverse quickly.
- **Occurred and the stock moved to target.** Re-underwrite from today's price as if new. Do not raise the target with momentum-driven multiples.

## 4. Re-rank and re-value
- Re-score the EPIC table, including the watch list.
- Update the model and re-run `advice-target`, `scenarios` and `waterfall` as of today. Remember that the NTM roll-forward changes the target mechanically.
- Avoid incrementalism.
- Unbiased checks:
  - **Blind comp test**: compare the stock with names removed from the comp table.
  - **"If I switched firms tomorrow, would I initiate with this rating?"**

## 5. Decide and record
Decide one of: **Maintain**, **Change target**, **Change rating**, or **Remove recommendation**. Remove it when:
- the risk-adjusted return is below the alternatives, or
- the edge or catalyst is no longer likely within the horizon.

Then:
- **Sleep-on-it rule.** If the decision is news-driven and intraday, record it as provisional and re-confirm in a later session unless the thesis is clearly broken.
- Write an update note with the report writer from `templates/NOTE.md` (`Format: update note`), disclosing old and new values. A change of rating or a re-initiation gets the full 16-section report instead.
- Run the quality gate.
- Append to the thesis log, including a post-mortem when the call failed:
  - What could have been known earlier?
  - Did anyone see it coming?
  - No blame.
