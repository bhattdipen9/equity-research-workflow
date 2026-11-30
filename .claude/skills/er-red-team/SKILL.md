---
name: er-red-team
description: "Phase 8 of equity research. Runs an independent adversarial review and a psychological-bias audit of a draft stock call. Spawns the er-red-team agent to write the strongest opposing case from the evidence alone, then checks confirmation, optimism, overconfidence, recency, familiarity, heuristics, herd and sunk-cost traps. Use before finalising any recommendation or price target, or when the user asks to stress-test a thesis."
---

# Red team and bias audit

Fill `09_red_team.md`.

## 1. Independent opposing case (do not anchor it)
Spawn the `er-red-team` agent. Give it:
- the run-folder path;
- the instruction to read `01_industry.md` (especially the structural bear case in hand-off 6), `01_governance.md` (hand-off 4), `03_expectations.md`, `04_evidence_log.csv`, `06_model.md`, `07_valuation.md` and `calc/`.

Do **not** give it `REPORT.md`, our rating rationale or our preferred answer. Ask it for:
- the strongest case **against** our forecast differences and our multiple;
- who is on the other side of the trade and why they could be right;
- evidence we under-weighted or missed (it may search);
- arithmetic or consistency errors;
- the scenario that loses the most money, and its probability drivers;
- an industry-structure attack: which of the Five Forces or which PESTLE item breaks the forecast, and whether the implied market share is credible.

## 2. Respond point by point
For each material red-team point, choose one:
- **Rebut**, with an evidence id;
- **Incorporate**: change a scenario, driver, multiple, conviction or rating;
- **Open gap**: carried to the report's risks and open items.

Unanswered material points lower conviction one notch.

## 3. Bias audit (the psychological-biases card; all rows required)
| Trap | Test |
|---|---|
| Confirmation | Was the rating decided after the research (check `00_brief.md` pre-commitment)? Are there CONTRADICTS rows in the evidence log? Did we turn over the "red card", i.e. look for the observation that would falsify the thesis? |
| Optimism | `calc/base_rate.json` percentile; target multiple vs. historical range; time spent on risks vs. upside. |
| Overconfidence / self-attribution | Is the downside built from real contrary evidence? Is conviction proportionate to the independent evidence count? |
| Recency / familiarity / availability | Does the thesis lean on the latest headline or a company-initiated meeting? Were peers examined equally? |
| Heuristics | Every rule of thumb used, and whether it was back-tested on this stock's history. |
| Herd / momentum / overreaction | Are we chasing? Is the multiple beyond its historical peak? Is it "different this time"? |
| Anchoring on management | Management's share of critical-factor evidence; is guidance framed after our view? |
| Sunk cost / falling in love | "If I had found nothing new, what would I output?" A no-call must remain acceptable. |
| Snakebite | Is the stock dismissed due to past pain without checking whether the causes were company-specific and still present? |

## 4. Blind test
Strip names from the comp-table row and compare the risk-adjusted upside with the alternatives. Would the numbers alone support this rating?

## Exit criterion
- Opposing case received.
- Every material point resolved, as rebutted, incorporated or an open gap.
- Bias table complete.
- Changes made are listed.
