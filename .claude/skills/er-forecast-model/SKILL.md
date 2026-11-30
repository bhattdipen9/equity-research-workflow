---
name: er-forecast-model
description: "Phase 5 of equity research. Builds a lean, driver-based financial forecast that exposes the critical factors explicitly, anchored by an outside-view reference-class check, and shows our forecast against consensus line by line. Use when building or updating an earnings or cash-flow model for a stock call."
---

# Forecast model

The forecast drives most of the target. Spend more time here than on the multiple. Keep the model **lean**: about 50 rows covering the drivers that matter beats 300 rows covering everything. Output `06_model.md` plus `model.json`, and an `.xlsx` if the user wants it (use the xlsx skill).

## 1. Outside view first (reference class, the base-rate decision tree)
- Classify the company's history of EPS/FCF growth over a cycle, ex-recession:
  - **Stable grower**: tied to macro (GDP multiple, population, inflation) or to its own run rate (new regions or stores).
  - **Cyclical grower**.
  - **Secular decliner**: use the historical decline rate. Do not assume a turnaround without a specific catalyst; most turnarounds fail.
  - **Volatile from competitive pressure** ("hit a wall"): history is not predictive.
- Compute historical growth rates from `01_data/facts_*_annual.csv`.
- Use the industry as a second reference class: `calc/industry_growth.json` from Phase 1b (industry CAGR, elasticity to GDP, cycle class). A company forecast well above industry growth is a **share-gain** forecast and must be evidenced as one.
- Fade high growth for saturation and competition (law of large numbers).
- After drafting the forecast, run:
  ```
  python3 tools/er_calc.py --save <run>/calc/base_rate.json base-rate --forecast <our growth> --history <comma list>
  ```
  A forecast at or beyond the 90th percentile, or at or below the 10th, needs an explicit evidenced reason (optimism-bias check). Rookie error: forecasting above consensus on faith in management.

## 2. Inside view: driver build
- History: 3–5 years tied to filings (page refs in the evidence log), including segment data.
- Forecast: at least 2 years, preferably 3. Use NTM periods aligned with the valuation basis.
- Model each critical factor at its native driver. Example: a pricing call carries segment price, volume, mix, incremental margin and cash-flow effects. The model should let a reader see exactly which cell embodies the out-of-consensus view.
- Everything else uses simple, conservative assumptions (consensus-like or run-rate) and is labelled as such. **Do not hide differentiation in non-critical lines.**
- Close the model:
  - revenue → EBIT → interest → tax → NI → diluted shares (buybacks, SBC dilution) → EPS;
  - CFO, capex (maintenance vs. growth), FCF;
  - net debt roll-forward.
  - Check that the balance sheet and cash flow reconcile directionally.
- Do the arithmetic in Python (write `model.json` with inputs and computed lines, script kept in `calc/`). Never compute by hand.
- **Anchor test (mandatory):** the model must reproduce the latest company guidance (or the last reported year) for NI and EPS within rounding before it projects anything. The script aborts if it doesn't. Treat NCI from consolidated JVs as a pre-tax pass-through.
- **Period mapping:** when a gap is estimated on a next-12-months basis, map it to fiscal years explicitly, using the quarters it actually falls in and a recorded seasonality. Don't spread an NTM gap evenly over a fiscal year.
- **Quote sensitivities from unrounded calc output**, never by differencing rounded EPS figures.

## 2b. Industry consistency (from `01_industry.md` hand-off 4)
- **Implied market share.** Divide our segment revenue forecast by the projected industry size (industry growth from a cited source, or the historical CAGR, labelled). Show the share path next to the 3–5 year history. A gain beyond the trend needs evidence: a share-shift mechanism, capacity, wins.
- **Margins vs the Five Forces.** Margin expansion where rivalry or customer power is High, or rising, needs a firm-level reason (moat source, mix, cost programme) with evidence.
- **Returns fade.** ROIC beyond the explicit forecast fades toward WACC unless a durable moat source is documented in the moat table. State the fade assumption.
- Do these checks with `er_calc.py` or the model script; record the outputs in `06_model.md`.

## 2b-bis. Judgement inputs: neutral by default (lean test)
Facts first; judgement fills gaps, and judgement must not lean.
- **List every judgement input** (probabilities, growth steps, share paths, which source or scenario of a third-party forecast to use). For each, record a **cautious**, **neutral** and **generous** value, each tied to evidence ids, in the build script (e.g. a `JUDGEMENT` table).
- **Base case = neutral values.** Neutral is the midpoint of the evidenced range, or the median of independent third-party base cases. Never use a source's bear case, or a forecast its author has withdrawn, as a "midpoint" input.
- **Check the direction of the stack.** If most judgement calls sit on the same side of neutral, re-centre them before going further.
- **Apply scepticism symmetrically**: weigh evidence that supports consensus as carefully as evidence against it.
- **Run the lean test**: all inputs at cautious, all at neutral, all at generous; record each against consensus in the build output (`lean_test`).
- **Run the differentiation check** after the model is exported: EPS by lean level against consensus, per year, saved as `calc/differentiation_check.json` (see the AMD run's `calc/differentiation_check.py`). A year is differentiated only if the gap is material at neutral **and** keeps its sign and stays material at generous.
- **If no year is robust, the forecast is not differentiated.** Say so; it feeds Phase 7 as a no-call. Do not tune inputs to rescue a gap.

## 2c. Model of record: the Excel model from the Financial Modeling Workflow
There is **one forecast**. The full three-statement Excel model built by the modelling workflow (skills `build-company-model`, `sec-historicals`, `valuation-inputs`; project folder `$FMW_DIR`, default `~/Documents/Financial Modeling Workflow`) is the model of record. The lean critical-factor build above decides the **values of the critical drivers**; those values go into the Excel model's driver cells, and every reported number then comes from that model through `tools/model_bridge.py`. Never keep a second set of forecast numbers in the report.

1. **Map each critical factor to model drivers.** Name the driver keys (from the model's `.map.json` `drivers`, e.g. a segment growth or margin row). A factor with no matching driver gets one: add a `D(...)` driver to the company config (`build-company-model` → "Add an assumption"), or use the spare "Other revenue / Other operating expense" drivers.
2. **Set the base path.** Write the research base values into the config's driver `base` vectors and the downside/upside values into `worst`/`best`, with the evidence ids in each driver's `basis`. Make the critical drivers scenario drivers when the tornado ranking leaves them out, and say so.
3. **Build or refresh the model** by following `build-company-model` steps 6–10 in the modelling project: build, recalc, report (0 errors, ALL CHECKS OK), snapshots, visual check, install. It needs Microsoft Excel and asks the user before any logo download. If no model exists for the company, run the full skill. Never edit the installed `.xlsx` by hand.
4. **Record the mapping** in `calc/critical_drivers.json`: base `values`, and the research `best` and `worst` paths, which must equal the model's Best/Worst case rows. Add the `scenarios` block saying which model case each research scenario is and on which metric, so the scenarios in section 10 come from the same model:
   ```json
   {"drivers": {"rg_sp": {"critical_factor": "F1 legacy orders", "values": {"2027": 0.302},
                          "best": {"2027": 0.3686}, "worst": {"2027": 0.1592}, "evidence": "E41,E44"}},
    "scenarios": {"metric": "eps", "basis": "adjusted", "year": 2027,
                  "cases": {"Downside": "worst", "Base": "base", "Upside": "best"}}}
   ```
   A critical driver should be a model scenario driver. If the driver sensitivity leaves it out and you keep it out, give `"not_scenario_reason"`.
5. **Export and check:**
   ```
   python3 tools/model_bridge.py export --xlsx "$FMW_DIR/<Company> Model.xlsx" --run <run>
   python3 tools/model_bridge.py check  --run <run> --eps-basis adjusted --guide-low <L> --guide-high <H>
   ```
   `export` also archives the model, its row map and its PDF in `<run>/06_model/`, so the run keeps the exact version it used.

   All gates must pass:
   - **G1** integrity; **G2** Base case active; **G3** history ties to SEC facts; **G4** anchor test; **G5** price and diluted shares match the run; **G6** critical drivers equal the model's cells.
   - **G7 input freshness:** the price, valuation date and risk-free rate are at most 7 days old at the run date, comps prices 14, the beta sample's end 31, and the ERP 100. The dates come from the source notes `build-company-model` writes on those cells, so a refreshed model needs its notes refreshed too. A stale input means re-running `valuation-inputs` step 4, not raising the limit.
   - **G8 scenario alignment:** the critical drivers' Best/Worst paths equal the model's case rows; the model's snapshots are ordered Worst < Base < Best; and each research scenario's metric equals its model case. Adjusted EPS for Best/Worst is the case's GAAP EPS plus the Base case's adjustment per share, tested to 2%. G8 reads **PENDING** until the valuation phase writes `calc/scenarios.json`; re-run `check` then.
   - **G10 shared inputs:** the model's Re equals rf + beta × ERP; `calc/wacc.json` uses the model's Re; each DCF and reverse-DCF result has a central file at that WACC; the model's Comps tickers equal the `01_industry.md` peer set, with any difference explained in `critical_drivers.json` `"peer_differences": {"TICKER": "reason"}`. Like G8, re-run it after valuation.
   - **G9 deliverables:** the PDF was exported after the model was last saved, the Skeleton template exists, the driver sensitivity table's selected drivers equal the scenario drivers, and the `06_model/` copy is this model.

   Fix failures **in the config** and rebuild; never patch the export. Use `--no-guidance "<reason>"` only when the company gives no guidance.
6. **Use the export everywhere downstream:** the ours-vs-consensus table below, scenarios, `model_bridge.py estimates` (report section 3) and `model_bridge.py statements` (report section 14).

If a model cannot be built (non-US filer without XBRL, no Excel available), write `Model of record: research-only — <reason>` at the top of `06_model.md`. The validator then warns instead of blocking, and the report says the statements are historical only.

## 3. Our forecast vs. consensus
Table: line item | consensus (where available) | ours | difference | which critical factor explains it.
- Run `er_calc.py consensus ... --ours X`. If the gap is at least the threshold, mark "assume we are wrong until substantiated" and check that the evidence log supports it with independent evidence.
- Management guidance is shown separately, and our view is stated first.

## 4. Scenario drivers
Define downside, base and upside **driver values for the critical factors only**. With a model of record these are the model's Worst/Base/Best cases, and each scenario's metric comes from the model (G8). Other lines stay constant unless linked. These feed `er_calc.py scenarios`. The downside should be genuinely plausible, built from documented contrary evidence and historical troughs, not base minus 10%.

## Exit criterion
- The model of record is exported and archived, and `calc/model_check.json` reads PASS, or PENDING only on G8 until valuation (or the research-only waiver is recorded with its reason).
- The model reproduces reported history.
- Critical factors are explicit drivers.
- The base-rate check is saved.
- The ours-vs-consensus table explains every material gap through a critical factor.
- Scenario driver sets are defined.
