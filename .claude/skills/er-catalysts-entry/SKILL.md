---
name: er-catalysts-entry
description: "Phase 7 of equity research (TIER steps I and E). Identifies and scores the catalysts that will bring consensus to our view, builds the event calendar, and runs the ideal-entry-point gate. That gate covers FaVeS differentiation, near-term danger, positioning, herd and momentum, risk-adjusted return and risk appetite. The rating is decided here. Use when deciding whether and when a stock call should be made."
---

# Catalysts and entry point

Fill `08_catalysts_entry.md`. **The rating is decided in this phase and nowhere earlier.**

## 1. Catalysts (TIER I)
A catalyst is the specific, dated development that makes the market adopt our view.

- "They'll beat someday" is not a catalyst. Name the line it shows up in (pricing, volume, costs, margins, FCF, returns, EPS growth) and the expected change in consensus.
- For each critical factor, score the catalyst:
  ```
  python3 tools/er_calc.py --save <run>/calc/catalyst_<n>.json catalyst --material M --horizon H --unappreciated U --forecastable F [--timing-known]
  ```
  - Target a total in the mid-to-high teens out of 20.
  - Unknown timing means a low-quality catalyst.
  - M&A take-out hopes are low quality: the timing is unforecastable and often already priced.
  - Weak boxes (scored 3 or less) become research to-dos.
- Build the calendar from the snapshot (next earnings date), IR events and other public schedules:
  - earnings releases and analyst days;
  - annual pricing or guidance events;
  - regulatory, legislative and court deadlines;
  - customer, competitor and supplier events or data releases;
  - product launches;
  - industry data releases (monthly or quarterly statistics);
  - lock-up expiries.
- Separate **confirmed** dates from **estimated windows**.
- List **negative catalysts** inside the window.
- Outcome matrix to pre-register:

  | | Alpha | No alpha |
  |---|---|---|
  | **Catalyst occurs** | great call | not a critical factor after all |
  | **Catalyst doesn't occur** | lucky | analysis wrong |

## 2. Ideal entry point (TIER E). Complete every row with source and date.
- **FaVeS.** Is `advice_target.json` verdict DIFFERENTIATED, **and** does `calc/differentiation_check.json` say the gap is robust across the evidenced range (`"differentiated": true`)? A mechanical DIFFERENTIATED that fails the robustness test counts as not differentiated: no-call, with the reason stated. "No edge" is an acceptable outcome.
  - A valuation-only or sentiment-only call needs an explicit inflection argument, and is downgraded to provisional otherwise.
- **Imminent danger** (any one is a reason to wait or lower conviction):
  - current-quarter consensus opposite to our long-term view;
  - an investor class still exiting;
  - late-cycle exposure;
  - lock-up or secondary supply;
  - an impending negative catalyst.
- **Positioning.** Short interest level and trend, insider buying or selling, management skin in the game, holder-base shift, debt and CDS behaviour vs. equity.
- **Herd check:**
  - % of buy ratings;
  - "who is left to buy?";
  - does the stock still react to good or bad news?;
  - our position on the greed–fear spectrum vs. consensus;
  - did we miss the move and are now chasing it?
- **Technical/momentum context.** Descriptive only; it cannot predict an inflection.
- **Market risk appetite** vs. the quality of this company.
- **Risk-adjusted attractiveness vs. alternatives.** Assess:
  - predictability of the forecast;
  - conviction in the catalyst;
  - management reliability;
  - catalyst timing;
  - the upside/downside ratio from `scenarios.json`.
  - Compare against the peer set's upside and downside in the comp table, not in isolation.
- **Management-influenced factors.**
  - Always-bullish guidance; shrinking lead times; "it's different this time"; growth via cost cuts or asset sales.
  - Companies that attack short sellers.
  - "Minor" issues that may be cockroaches.

## 3. Decision rule (from the TIER card)
**Recommend only if all four hold:**
- the out-of-consensus element is well researched (evidence gates passed);
- the catalyst is likely within the horizon;
- the risk-adjusted return beats the alternatives;
- there is no clear near-term risk that offers a better entry.

Otherwise:
- output **Provisional view** (thesis promising, but a gate is open), or
- **No call** (no differentiated edge).

Do not force a rating. Avoiding blow-ups is also value; say so.

If the decision is driven by a just-released event, record a "sleep on it" note: re-check the rating after the red-team phase rather than immediately.

## 4. Document before rating (loss-aversion guard)
Draft the thesis-log entry:
- view and target range, conviction;
- critical factors and assumptions;
- catalyst and window;
- **stop-loss / review triggers** (e.g. a relative drawdown of 20% or more, a catalyst failing, a catalyst occurring with no price response, a thesis assumption falsified).

It is appended in the quality-gate phase.

## Exit criterion
- Every critical factor has a scored, dated catalyst.
- The entry table is complete.
- The decision rule has been applied and its outcome justified.
- The thesis-log entry is drafted.
