---
name: er-expectations
description: "Phase 3 of equity research. Establishes exactly what the market expects and what is priced in. It covers consensus quality (n, dispersion, staleness, revisions, adjusted vs. GAAP), reverse-DCF implied growth, valuation vs. history and peers, sentiment and positioning, and the bull and bear narratives. Use before forming any out-of-consensus view, or when asked \"what's priced in\"."
---

# Market expectations (the "C" of EPIC and the baseline for FaVeS)

You cannot be differentiated from something you have not measured. Fill `03_expectations.md`.

## 1. Consensus quality (TIER 3.9)
For FY1, FY2, NTM and the current quarter, from `01_data/snapshot_*.json`, run:
```
python3 tools/er_calc.py --save <run>/calc/consensus_<period>.json consensus --mean M --low L --high H --n N [--ours X]
```
Record:
- **Provider and retrieval time.**
- **Definition**: adjusted or GAAP; which items are excluded.
- **n**: outer years are often thin. Flag fewer than 3 contributors.
- **Spread**: a wide spread means the factor is debated. Find out what bull and bear camps assume. Use public sources: sell-side commentary quoted in the press, upgrade/downgrade notes, transcript questions.
- **Revision trend over 7, 30, 60 and 90 days.**
- **Staleness.**
- **Whisper evidence.** Use only public proxies, such as options-implied move and the stock's reaction to "in-line" prints. Label them as proxies.

Keep separate:
- **Published consensus**: provider and date.
- **Management guidance**: date and range, weighted by management's record (`calc/guidance_track.json`, `01_governance.md` hand-off 3: optimistic, accurate or conservative guider).
- **Investor expectations.** Infer these from price reactions, positioning and narrative, and label them as inference.

Never substitute one of these for another.

## 2. What is priced in
- **Reverse DCF.** Run:
  ```
  python3 tools/er_calc.py --save <run>/calc/reverse_dcf.json reverse-dcf --price P --shares S --net-debt ND --fcff0 F --wacc W --g G
  ```
  Use **the research WACC** from `calc/wacc.json`, never a round number:
  ```
  python3 tools/er_calc.py --save <run>/calc/wacc.json wacc --model-export <run>/calc/model_export.json --rd <pre-tax marginal cost of debt> --tax <rate> --equity <market cap $m> --debt <debt incl. leases $m>
  ```
  This takes rf, beta and ERP from the model of record, so research and model share one cost of equity (bridge gate G10). If the model is not exported yet, run the `valuation-inputs` skill for rf, ERP and beta, and pass `--rf --beta --erp`; G10 later requires the model to use the same inputs. Sensitivity runs at other rates are fine, but save them under other names (`reverse_dcf_w90.json`), and keep the central file at the research WACC. Then compare the implied FCFF CAGR to:
  - 5- and 10-year history (from `facts`),
  - consensus growth,
  - the reference class (`base-rate`).
- **Relative multiple.**
  - The stock's NTM P/E (or its primary metric) relative to the market or peers, against its own 5–10-year history: mean, peak, trough, percentile.
  - Provider forward P/E is usually FY-based. Re-base it to NTM before comparing.
  - If historical NTM consensus series are unavailable (free data), use trailing relative P/E from filed EPS and prices as a labelled proxy. Ask the user for terminal data if this metric is decisive.
- **Expectations translated into the critical factors.** What volume, price or margin path does consensus imply? This is the line-item view the FaVeS comparison needs.

## 3. Sentiment and positioning (FaVeS "S", and inputs for entry point)
Record each with date and source:
- rating distribution and price-target dispersion;
- short interest as % of float and its trend, plus days to cover;
- insider transactions over 12 months;
- institutional holder changes and investor-style shift (growth → value, etc.) where observable;
- price reaction asymmetry: good news ignored or bad news shrugged off;
- media tone ("it's different this time" / "nothing can go wrong");
- market risk appetite: VIX, credit spreads, small vs. large caps.

## 4. Narrative map
Summarise in a short table the strongest bull case and the strongest bear case currently argued, with evidence ids. This is what "consensus is missing" will be measured against, and it feeds the red team.

## Exit criterion
- Consensus is characterised with flags.
- Priced-in growth and relative valuation are quantified.
- Sentiment rows are filled.
- Bull and bear narratives are documented with sources.
