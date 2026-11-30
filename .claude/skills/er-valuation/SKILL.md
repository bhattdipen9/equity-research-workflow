---
name: er-valuation
description: "Phase 6 of equity research. Sets realistic price targets with the SHARE framework (Select method via the valuation flowchart, Historical and current context, Adjust for the future, Range of targets, Evaluate). It builds the ADViCE/FaVeS price-target table, decomposes upside into time passage, forecast difference and valuation difference, adds scenarios and a comp table, and runs DCF cross-checks. Use whenever a price target, valuation or upside/downside is needed."
---

# Valuation (TIER step T, via SHARE)

Price target = forecast × multiple. A DCF is the same thing with an implied multiple. Fill `07_valuation.md`. **Every figure comes from `er_calc.py` with `--save` into `calc/`.**

## S — Select the method (flowchart: `Guidance/Equity Analyst Skills All PDF Cards/Considerations for Identifying the Optimal Valuation Method (flowchart).pdf`)
Walk the questions in order and record each answer with its evidence:
1. Relative or absolute mandate? Relative → multiples. Absolute → intrinsic.
2. Do peers have similar growth, beta and capital structure? If not, search other sectors for look-alikes.
3. Are assets and debt marked to market (banks, insurers, resources)? → P/B.
4. Is EBITDA positive in the forecast period? No → EV/Sales. Yes → EV/EBITDA.
5. Is the dividend consistent? → yield, as a *floor* only if sustainable.
6. After-tax earnings? → P/E (relative).
7. Is EPS growth forecastable over multiple periods? → PEG.
8. Is maintenance capex forecastable? → P/FCF.
9. Are capex and payout forecastable for multiple periods? → DCF.

Use the sector's conventional method unless there is a reason not to, and say whether the convention is justified or complacent. Add a second method **only** if it adds insight or guards against a blow-up.

Hard rules:
- Match stakeholders: EV ↔ Sales/EBITDA/EBIT; Price ↔ EPS/BV/FCF.
- One denominator convention everywhere: NTM = next four quarters (state it). Provider "forward P/E" is FY-based; re-base it.

## H — Historical and current sentiment
- Save the multiple history you use as `01_data/pe_history.csv` with columns `date,pe,basis` (basis stated, e.g. "P/E on next-12-month consensus EPS"), so `tools/charts.py` can draw the valuation-history exhibit.
- Show the stock's multiple **relative to the market or peers** over 5–10 years: mean, peak, trough, current percentile and z-score. Use `relative-pe` when you have aligned series.
- Explain *why* the market prices it where it does today.
- Comp table, per the comp-table card:
  - our vs. consensus FY1/FY2 metric and the difference;
  - forward multiples on both;
  - historical average multiple;
  - sector KPIs, market cap, view, target and upside;
  - mean and median, with outliers investigated;
  - peers chosen on economics, growth and risk, with exclusions justified: use **the one peer set** in `01_industry.md` (Phase 1b), not the provider's industry label. The Excel model's Comps sheet uses the same tickers; bridge gate G10 blocks a difference unless `critical_drivers.json` `peer_differences` gives the reason per ticker;
  - use `market_data.py comps` for the raw data and label the provider definitions.

## A — Adjust for the future
- **Industry economics justify the relative multiple.** A premium or discount to peers needs a reason from `01_industry.md`: ROIC − WACC spread vs peers (`calc/roic_spread.json`), moat durability (finite or indefinite), cycle class and position, or a structural force changing direction. In a DCF, the terminal value fades returns toward WACC unless a durable moat source is documented.
- **Outside view → inside view.** Run:
  ```
  python3 tools/er_calc.py --save <run>/calc/relpe.json relpe-target --baseline-eps <run-rate> --inside-eps <ours> --mkt-mult <market NTM P/E> --hist-rel <hist relative> --target-rel <judged relative> [--mkt-mean <5-10y mean>]
  ```
- Hold the market multiple flat unless it is far from its mean; the analyst is not a strategist.
- Any premium or discount change needs a fundamental reason: growth, returns or risk changing vs. history. A re-rating with no forecast change rarely works. Re-ratings happen at cycle peaks and troughs, life-cycle transitions, or transformations; name which one applies or don't re-rate.

## R — Range of targets (mandatory set)
1. **FaVeS / ADViCE table.** Run:
   ```
   python3 tools/er_calc.py --save <run>/calc/advice_target.json advice-target --price <last close> --cons-y1 <NTM cons EPS now> --cons-y2 <cons NTM EPS one year out> --analyst-y2 <our NTM EPS one year out> --mkt-mult <market NTM P/E> [--future-premium <judged>] --threshold <brief materiality>
   ```
   - Use a P/E basis when EPS is the right metric.
   - For EV or FCF-based methods, run `scenarios` with explicit metric × multiple and the `ev-bridge` instead. Report the same three effects manually from calc outputs.
2. **Waterfall.** Run `waterfall` and report the time-passage, forecast and valuation effects. If most of the upside is time passage, **there is no call**.
3. **Scenarios.** Run:
   ```
   python3 tools/er_calc.py --save <run>/calc/scenarios.json scenarios --json <run>/calc/scenarios_input.json
   ```
   - Include downside, base and upside, each from critical-factor driver sets and a multiple grounded in history (e.g. historical trough relative for the downside).
   - Probabilities are optional, explicit judgements; state their basis.
   - Also write a worst case and **exit/review thresholds set now**, before any recommendation.
   - With a model of record, take each case's metric from the model case it maps to (`calc/model_export.json` → `case_snapshots`, Base adjusted EPS from the statements). Then re-run `model_bridge.py check`: G8 must turn from PENDING to PASS. A mismatch means two forecasts exist, so fix the model's case drivers, not the scenario.
4. **EV-based methods.** Run `ev-bridge` with debt, leases, minorities, pension deficits and associates, then divide by **diluted** shares.
5. **DCF**, when the flowchart allows it or as a cross-check. With a model of record, the cross-check is **its** FCFE DCF (`calc/model_export.json` → `valuation.t_px`, cost of equity from the `valuation-inputs` skill). Any research FCFF `dcf` discounts at the WACC in `calc/wacc.json`, which is built on the model's cost of equity (G10). After saving `scenarios.json` (and any DCF), re-run `model_bridge.py check`: G8 and G10 must PASS. Show it beside the multiple-based target and explain any gap (growth beyond the explicit years, cost of equity, terminal value share); never average the two. `model_check` G5 guarantees it uses diluted shares and today's price.
   - Run `dcf` (mid-year, g ≤ 4%, g < WACC; the sensitivity grid is produced automatically).
   - Report the TV share and the implied exit multiple.
   - Separate maintenance from growth capex.
   - DCF must not be the primary method for speculative names "because others don't work".
   - Check against the known error list: tax rate, working capital, SBC, leases, terminal reinvestment consistent with growth (g = ROIC × reinvestment rate), double counting cash.

6. **Sum of the parts (SOTP).**
   - **When to use it:** the company has two or more segments with different economics, i.e. different growth, returns, cyclicality or peer multiples (use the segment map in `01_company.md` and the industry definitions in `01_industry.md`). A rule of thumb: each segment carries at least 15% of segment profit, and the peer multiples differ by more than about 20%. Otherwise one group multiple is simpler and just as good.
   - **Primary or cross-check:** SOTP is the primary method only with a catalyst that will make the market value the parts, such as a spin-off, a sale, new segment disclosure, or an activist with a stake. Without one it is a cross-check: a "hidden value" SOTP with no route to release can persist for years.
   - **Build it in `calc/sotp_input.json`, then run:**
     ```
     python3 tools/er_calc.py --save <run>/calc/sotp.json sotp --json <run>/calc/sotp_input.json
     ```
     - **Metric per segment:** segment profit from the model of record, on the period of the valuation (the same NTM or FY basis as the rest of the run). EV multiples on EV metrics only: EBITDA or EBIT, never segment net income.
     - **Multiple per segment:** from that segment's own peers (`market_data.py comps`, peers-only median, subject excluded), with a low–high range. The `peers` field names them. No multiple without a recorded source.
     - **Corporate costs, always.** Unallocated head-office cost is entered as a negative value and capitalised; valuing segments before it overstates the parts. The tool flags its absence.
     - **Parts must add up:** pass `group_metric` (the consolidated metric on the same basis). Segments plus corporate must equal it within 1%, or reconcile before using the SOTP. On nVent the model's FY2025 segment income ($537.0m + $372.6m) less corporate costs ($123.8m) ties exactly to adjusted EBIT of $785.8m.
     - **Bridge to equity:** net debt (including leases if the metric is after lease cost, consistently), minorities, pension deficits, earn-outs and other claims; add investments not in the segment metric. Diluted shares.
     - **A conglomerate or holding-company discount** only with a stated rationale (no catalyst, history of a discount, capital-allocation concerns, tax leakage on separation). The tool refuses a discount without one.
   - **FaVeS reading:** with segment multiples taken from peers, a SOTP gap to the price is a **valuation** difference (N), not a forecast one. It needs the same re-rating rationale as any valuation call (validator S14) and a catalyst.
   - **Report it** in section 9 with the SOTP chart (`charts.py` draws `sotp.png` from `calc/sotp.json`): the per-segment table (metric, multiple, peers, EV, share of EV), the bridge, the range and what would release the value.

## E — Evaluate as circumstances change
Write the triggers that would change the target:
- a new forecast or roll-forward;
- a justified multiple change;
- a method change (rare).

Avoid "incrementalism": no small, repeated target nudges.

## Hard rules learned from live runs (each caught by an independent audit, not by the author)
- **Like-for-like multiples.** Never apply a trailing-GAAP history band to forward-adjusted EPS. Convert history with a ratio that is **independent of our forecast** (e.g. consensus forward adj ÷ trailing GAAP, or a recorded historical ratio). Converting with our own EPS makes the target invariant to the forecast (circular).
- **Invariance check (mandatory):** re-run the base target with analyst EPS = consensus. With the multiple held flat it must equal today's price; in any case the target must move when the forecast moves. Record the result in `07_valuation.md`.
- **Peer statistics exclude the subject company.** Report the peers-only median, and label any figure that includes the subject.
- **Default multiple = today's multiple held flat** (ADViCE template, N = 0), unless a re-rating rationale names an inflection. Put history and peer multiples into the scenarios and a disclosed sensitivity rather than the base.
- **Record every multiple input in a calc file** (for example `calc/valuation_inputs.py`): band, conversion ratio, peer list and median. Prose must not contain a multiple without one.

## Integrity checks (write them out in the file)
- Inputs (multiple, WACC, g) were fixed *before* looking at the resulting target. No reverse-engineering, no "make it work".
- The same operating improvement is not counted in both EPS and the multiple.
- Targets outside the historical multiple range have an evidenced reason (momentum-bias check).
- All numbers in `07_valuation.md` are copied from `calc/*.json`.

## Exit criterion
- `advice_target.json`, `scenarios.json` and the waterfall are saved; `sotp.json` too when the SOTP test above applies, or the reason it doesn't is written.
- The method choice is justified.
- Historical context is shown.
- The integrity checks are written out.
