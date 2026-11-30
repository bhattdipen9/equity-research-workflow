---
name: er-quality-gate
description: "Phase 10 of equity research, the final gate before any report is called done. Runs the mechanical validator, an independent numbers audit, the ENTER 13-question checklist, the \"10 questions before communicating a stock call\", and the communication checklist (\u226532). It then appends the thesis log. Use before delivering or sharing any stock research output."
---

# Quality gate

Nothing is "final" until every step below passes. Record everything in `10_quality_gate.md`.

## 1. Mechanical validator
Run `python3 tools/validate_report.py research/<TICKER>/<date>`.
- Fix every **FAIL**, then re-run until it reports PASS.
- Resolve each WARN or justify it in writing.
- Never edit the validator or its thresholds to get a pass.
- S22 checks a sum of the parts, when one exists: parts that add up to the group metric, corporate costs included, the value per share shown in the valuation section, any discount explained, and the SOTP chart embedded.
- S21 checks the PDF and Word export: both exist and are unmodified, were made from the current `REPORT.md` and charts, the PDF has pages, and the Word round trip kept every heading, table and image. Order: charts → export → validate. Any later edit means re-export and re-validate.
- S23 checks the broker-format company report (the final deliverable): `calc/company_report.json` exists, the PDF is unmodified, it was built from the current `REPORT.md`, `company_report.json`, calc and data files, charts and `config/publisher.json`, its rating agrees with the report's View (no-call → Not Rated; a rated call → the `advice_target.json` price target), and every number in `company_report.json` traces to `REPORT.md` or `thesis_log.md`. Order: charts → export → company report → validate.
- S20 checks the charts: the five required exhibits drawn by `tools/charts.py`, embedded as "Exhibit N" images, and none stale (sources unchanged since drawing).
- S19 checks management and governance: eight ratings, the four calc files, the DEF 14A cited, the guidance hit rate shown, and section 13's ratings identical to `01_governance.md`.
- S18 checks the company overview: all sections, mix tables that add up, the news sweep's independent-group count and topic coverage, and a cited section 5 that shows the segment total.
- S17 checks the model of record: `model_check.json` PASS with all gates G1–G10, on the same model version as the export and the current `calc/scenarios.json`; the model archived unchanged in `06_model/`; estimates EPS equal to the model's; its DCF in section 9 and its revenue in section 14.
- S16 checks the report format: for a full report, all 16 sections in order, the key data box and estimates table tied to `calc/key_data.json` and `calc/estimates.json`, the three financial statements, the governance review and honest disclosures.

## 2. Independent numbers audit
Spawn the `er-numbers-auditor` agent with the run-folder path. It:
- re-derives every number in `REPORT.md` from `calc/`, `01_data/` and the evidence log;
- re-runs the key `er_calc.py` commands from the stated inputs;
- checks internal consistency: price vs. date, target vs. % upside, scenario ordering, period labels, units;
- traces the industry figures used from `01_industry.md` (size, shares, HHI, growth, ROIC vs WACC) to their calc files and checks scope consistency.

Every discrepancy is fixed at its source, and the calc is re-run.

## 3. ENTER checklist (13 items)
Answer each item Yes / No / Not clear, with the evidence or the fix. A "No" on any of the following blocks a rated call:
- **Item 5** (FaVeS location)
- **Item 7** (more than one independent source)
- **Item 9** (management guidance not the primary justification)
- **Item 12** (scenarios)

When one of these is No, downgrade to provisional, or fix it.

## 4. "10 questions before communicating" and the communication checklist
- Answer the 10 questions in one line each.
- Score the communication checklist, using only the items that apply.
- Write the line `Communication checklist score: NN`.
- If a rated call scores below 32, improve it or downgrade it.

## 5. Final integrity sweep
- Every gap marked "unknown" is visible in the report's open items, not silently dropped.
- Research basis: if it says *public-source-only*, no sentence implies interviews, channel checks or proprietary surveys.
- Dates are consistent: as-of date, price date and consensus retrieval date, all within the same session or explicitly reconciled.
- No personalised advice and no trade instructions.
- **Neutrality:** `calc/differentiation_check.json` exists and the report's differentiation claim matches its verdict. Judgement inputs are at neutral values, and no stack of judgement calls leans one way without a stated, evidenced reason. A mechanical ADViCE "DIFFERENTIATED" that fails the robustness test is overridden in the report, with the reason.

## 6. Thesis log
Append the entry drafted in Phase 7 to `research/<TICKER>/thesis_log.md`. It includes the price, benchmark level and the review triggers. Never edit past entries.

## Exit
Report PASS to the orchestrator together with the validator summary line and the auditor verdict.
