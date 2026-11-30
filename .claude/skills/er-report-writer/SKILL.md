---
name: er-report-writer
description: "Phase 9 of equity research. Writes the full 16-section analyst research report and the final broker-format company report PDF (front page with rating, key data, estimates and investment summary; body with company overview, thesis, industry, financials, valuation, scenarios, catalysts, risks, management and governance; back matter with financial statements, appendices and disclosures), applying the ADViCE framework and professional style rules. Also writes update notes, PM emails and pitch scripts. Use when turning completed research into a report, initiation, note, pitch, PM email or presentation script."
---

# Report writer

Write only from the run-folder files. **Never introduce a new fact or number while writing.** If something is missing, go back to the phase that owns it, or write it as a visible gap.

Formats:
- **Full research report** (default for `/equity-research`): `REPORT.md` from `templates/REPORT.md`, 16 sections. Header line `Format: full research report (16 sections)`.
- **Update note** (thesis monitor, news, earnings): `REPORT.md` from `templates/NOTE.md`, the 7 ADViCE sections. Header line `Format: update note (ADViCE, 7 sections)`.

The validator checks the structure that matches the `Format:` line (S16). ADViCE governs both: the conclusion comes first, the difference from consensus is explicit, the evidence is validated, and risks close the argument.

## Before writing: build the two front-page exhibits with tools
```
python3 tools/er_calc.py --save <run>/calc/key_data.json key-data --price P --shares DILUTED --debt D --cash C --high H --low L [--adv SHARES] [--dividend DPS] [--other-claims X]
python3 tools/er_calc.py --save <run>/calc/estimates.json estimates --json <run>/calc/estimates_input.json
```
- Key data inputs come from `01_data/snapshot_*.json` and the latest balance sheet (`01_data/facts_*`, 10-Q).
- **With a model of record** (the normal case), build the estimates table from it instead of by hand: `python3 tools/model_bridge.py estimates --run <run> --eps-basis adjusted` writes `calc/estimates_input.json` and `calc/estimates.json` (our revenue, EBITDA and EPS for three forecast years; consensus from the snapshot, unrounded, in the same units). Section 14 is `python3 tools/model_bridge.py statements --run <run>` → paste `calc/statements.md`. Section 9 shows the model's DCF value per share as the cross-check.
- Say whether net debt includes leases, and use the same definition for EV everywhere.
- The estimates input covers FY0 actual plus 2–3 forecast years. Where consensus EBITDA or a third year is unavailable, pass `null`: the tool lists it as a gap.
- Copy the outputs; never retype or recompute them.
- Pass **unrounded** inputs (EPS from `calc/model.json` and the snapshot's consensus to full precision). Rounded inputs give multiples that differ in the second decimal from the ones computed elsewhere in the run.

## Section by section
The structure follows `templates/REPORT.md`. Headings are plain English; the validator accepts them ("Our view (Conclusion)", "Investment thesis: the evidence", "Where we differ from consensus", "How much it matters", "Forecasts and financial analysis").

| # | Section | Write from | What it must contain |
|---|---|---|---|
| 1 | Our view (Conclusion) | `08_catalysts_entry.md`, `calc/advice_target.json`, `calc/scenarios.json` | Bold first sentence with the view and the ticker; **Why we differ / Why we (do not) rate / What to watch**; the rating box. Each number appears once on the front page; later sections refer back. |
| 2 | Key data | `calc/key_data.json` | As before; every row sourced. |
| 3 | Estimates | `calc/estimates.json` | Ours vs consensus, P/E, EV/EBITDA; gaps shown. |
| 4 | Investment summary | `02`, `03`, `07` | The argument as numbered steps; **Key debates** (2–3 questions, our answer, pointer to Section 6); **Where we differ from consensus**: ONE table (consensus, ours, difference, EPS effect, cause) and the FaVeS verdict in a sentence. |
| 5 | Company overview | `01_company.md`, `calc/mix_check.json` | Business model, segment table with total, customers, backlog, disclosure changes. Acquisition history and news go to Appendix D. |
| 6 | Investment thesis: the evidence | `02`, `05`, `04_evidence_log.csv` | How much it matters; one subsection per debate/factor with the bold labels; factors set aside. |
| 7 | Industry and competition | `01_industry.md` | Market, growth, share, returns, a one-sentence forces summary (table in Appendix C), moat, outside influence that matters. |
| 8 | Forecasts and financial analysis | `calc/report_tables.md` (`tools/report_tables.py`), `06_model.md` | **Segment forecasts** and **Financial summary** pasted from `calc/report_tables.md`; **Quarterly estimates** (ours vs consensus, from `calc/quarterly_input.json` or a gap line); cash flow and balance sheet; ours vs guidance. |
| 9 | Valuation and price target | `07_valuation.md`, `calc/report_tables.md` | Method; base-value math; **what the price already assumes** (reverse DCF, Street ratings/targets); history; peers by name; DCF cross-check **with the sensitivity grid**; the **EPS × multiple grid**. Conversions and invariance checks go to Appendix E. |
| 10 | Scenarios | `calc/scenarios.json` | Numeric table (EPS, multiple, value, vs price); one bullet of assumptions per case. |
| 11 | Catalysts | `08`, `calc/catalyst_*.json` | Event table; ONE "What would change our view" list. |
| 12 | Risks: what could go wrong | `09_red_team.md` | Conviction; risks by group; **The case against us** in 2–4 sentences (the red-team table stays in `09_red_team.md`). |
| 13 | Management and governance | `01_governance.md`, DEF 14A, Capital IQ | Key people table; ownership; the eight-area ratings (same as `01_governance.md`); what matters for investors. |
| 14 | Financial statements | `calc/statements.md` | Pasted; drop rows that are zero in every year. |
| 15 | Appendices | | A comparables · B segment history · C competitive forces · D company history and news · E methodology and data notes · F key terms · G open gaps and questions for contacts **(for the author)**, which the company report leaves out. |
| 16 | Disclosures | this skill | The honest disclosures below. |

**Charts on the critical factor.** Besides the standard exhibits, write `calc/factor_charts.py` in the run (it reads calc files only and writes `calc/factor_charts.json`, calc "Factor charts") with one or two exhibits that make the main argument visible (types `ranges` and `cases`; see `tools/charts.py`). Chart and exhibit titles state the conclusion ("Public schedules support fewer GW than consensus needs"), not the topic.

### Disclosures (honest, never imitating sell-side boilerplate)
- State that this is independent research for the user's own evaluation: not sell-side research, not a solicitation, not personalised advice.
- **Analyst certification:** state that no registered research analyst has certified the report. Never write a certification that did not happen.
- **Ratings distribution and price-target history:** this workflow has no rated coverage universe. List prior calls on this ticker from `research/<TICKER>/thesis_log.md` if there are any.
- **Conflicts:** relationships if known; for personal holdings, state them or say the reader should ask.
- Information basis (public-source-only or LIVE sources by role), no MNPI, data-provider limitations and dates.

### No-call and provisional reports
Keep all 16 sections. The headline states the gate that failed (for example "FaVeS: not differentiated"). The value delivered is the critical-factor map, what is priced in, and what evidence would create a call.

## Charts and exhibits
Draw the standard exhibits **after** every calc they use is final (estimates, scenarios, mix check, model export):
```
python3 tools/charts.py --run <run>
```
It writes `charts/*.png` and `calc/charts.json` (each chart's source files and their SHA-256). Charts are drawn only from run-folder files, in the dataviz skill's reference palette.

| Chart | Goes in | Required |
|---|---|---|
| `estimates.png`: our EPS vs consensus | Section 3 | Yes |
| `segment_mix.png`: segment share | Section 5 | Yes |
| `revenue_margin.png`: revenue (actual vs forecast) and margin | Section 8 | Yes |
| `price_vs_benchmark.png`: stock and sector relative to the benchmark | Section 8 or 15 | Yes |
| `scenarios.png`: scenario values, model DCF and price | Section 10 | Yes |
| `valuation_history.png`: from `01_data/pe_history.csv` (date,pe,basis) | Section 9 | When the history exists |
| `guidance_track.png` | Section 13 | When guidance exists |
| `market_share.png` | Section 7 | When share data exist |
| `sotp.png`: per-share bridge from segment values to equity value | Section 9 | When a SOTP was run |

Embed each as `![Exhibit N: <title>](charts/<file>.png)`, numbered in reading order, and put a one-line source and takeaway under it. Every chart needs a table or text in the report carrying its numbers (the table view). **Re-run `charts.py` after any calc changes**: the validator (S20) fails a chart whose source changed after it was drawn. For a bespoke chart, load the `dataviz` skill first and follow it; never hand-draw a standard one.

Number every exhibit, tables included, as "Exhibit N".

## PDF and Word deliverables
After the charts, and whenever `REPORT.md` or a chart changes, export:
```
python3 tools/export_report.py --run <run> --preview <scratch folder>
```
- It writes `<Company> (<TICKER>) Equity Research Report <date>.pdf` (house style, US Letter, a footer with the report name and "Page X of Y") and `.docx` (house Word template `tools/assets/reference.docx`), plus `calc/export.json` with the fingerprints of the report and images it used.
- It converts the markdown as written; it never changes text or numbers. Fix the markdown, then re-export.
- **Look at every page** of the preview images before calling the report done: tables that break badly, charts split from their captions, text cut off. Fix the markdown or `tools/assets/report.css`, then re-export.
- The Word file is checked structurally (every heading, table and image must survive). It isn't rendered here, so say so when you deliver it.
- The validator (S21) fails an export that is older than the current `REPORT.md` or charts. Use a table whenever a paragraph would contain more than two numbers.

## Company report: the final deliverable
A full run ends with a broker-format ("sell-side style") company report, built **after** `REPORT.md` is final, the charts are drawn and the export is done. `REPORT.md` stays the working document of record; the company report restyles it for a client reader and adds a designed front page and an Important Disclosures page. It never introduces a new fact or number.

1. Price data for the sidebar chart: `python3 tools/market_data.py prices TICKER --bench SPY --out <run>/01_data` → `01_data/price_1y.csv`.
2. Copy `templates/company_report.json` into the run folder and fill it:
   - `rating`: `NR` for a no-call or provisional view (no price target, reference values only); `Buy` / `Hold` / `Sell` only when the report's View is that call (the price target then comes from `calc/advice_target.json`).
   - `headline`: the view as a claim; `lede`: two sentences; `bullets`: 3–5 key points (rating basis, each critical factor or what is priced in, catalysts with dates); `key_risks`; `scenario_note`.
   - `rating_history`: every prior call on the ticker from `thesis_log.md`, then this report.
   - `valuation_methodology`, `risks_to_value`, `information_basis` for the disclosures page.
   - Optional: `sector_line`, `chart_sources` (client-facing source line per chart id), `replacements` (cosmetic wording swaps for run-specific workflow terms in the body).
   - Write for a client: no FaVeS, EPIC, gate, red-team or file-path vocabulary. The tool already strips the common ones from the body.
   - **Numbers**: use `{tokens}` (listed in the template) for figures the tool reads from calc files. Any other number must already appear in `REPORT.md` or `thesis_log.md`; the build stops on an untraced number, and so does the validator (S23). Check first with `python3 tools/company_report.py --run <run> --check`.
3. Build: `python3 tools/company_report.py --run <run> --preview <scratch folder>`. It writes `<Company> (<TICKER>) - Company Report <as-of date>.pdf` in the run folder, `company_report/` (HTML, re-labelled charts, price chart) and `calc/company_report.json` (fingerprints of every input).
4. **Look at every preview page**: the front page must fit on page 1; exhibits are numbered in order; no file paths, raw HTML or workflow terms leak into the text. Fix `company_report.json` (or `REPORT.md`, then re-export) and rebuild.
5. Masthead and analyst come from `config/publisher.json`. Never use a real broker's name or branding, and never claim a Regulation AC certification or FINRA registration that does not exist; the disclosures page states this truthfully and asks the author to state any personal position before distributing.

Any later change to `REPORT.md`, a chart, a calc file or `company_report.json` makes the build stale (S23): rebuild, then re-run the validator.

## Style rules
**Plain, ordered writing (the user's standing preference).** The report must read easily for a generalist, in clear professional language, focused on the points that matter. Reference: `research/AMD/2026-11-28/REPORT.md`.
- Open every body section with one bold sentence that states its conclusion; then support it in logical order. Never jump between topics inside a paragraph.
- One idea per sentence; short paragraphs; label recurring paragraph types in bold ("How it works.", "What consensus assumes.", "What we assume.", "Evidence for our view.", "Evidence against our view.", "Our verdict.").
- Explain in words, not workflow jargon: no "F1", "EPIC 16", "Magic Number", "G3" or "FaVeS" in running text (headings required by the validator may keep them). Say "the materiality threshold (10% of NTM EPS)", "the GW factor".
- Define every technical term the first time it appears and add an "Appendix F — Key terms" glossary.
- State each number once and refer back ("see Section 4"); the front page carries the call, the body adds depth.
- Tables are numeric. Explanations go in prose or bullets below the table, never as paragraphs in cells.
- Exhibit captions and takeaways state the point ("Data Center is now most of AMD's profit"), not the topic.
- Values and targets in whole dollars in prose ($472, not $472.00); multiples to one decimal (24.8x); one unit per table ($m); dates written one way (2027-02-02 in tables, "2 February 2027" or "early February 2027" in prose).
- Caveats belong in the risks section and Appendix E; the body states the view plainly. Keep "about"/"implied" only where the number really is an estimate.
- Section 1 ends with a one-line guide to where the argument, evidence, valuation and risks are.
- Keep file paths out of the middle of sentences: put them in one parenthesis at the end of the sentence or paragraph. Never write a bare "Sources: a; b; c" line; write a sentence saying where the figures come from, then the parenthesis.
- Present lists of evidence, risks and review triggers as bullets, each a full sentence with its [E#].
- Active voice and specific claims: "We don't expect the company to meet our $0.40 EPS."
- Verbs: "we forecast" (best), "we expect" or "we believe"; never "we think".
- Refer to the company as "it", not "they".
- No hype words. The validator blocks: screaming buy, breakout, revolutionary, can't lose, no-brainer.
- No false precision: round to meaningful digits, e.g. "about 8% margin", not "8.37%".
- No backward-looking narration unless it explains the forward view. Ask "How does this change the forward view?"
- Write for a generalist PM. Define any unavoidable acronym once.
- Be concise: outline first, then cut, and don't repeat points across sections; refer back instead ("see Section 6").
- No attacks on people.
- At least one fact per paragraph or bullet. Cite every critical data point.
- Facts, management claims, third-party views and our estimates must be distinguishable (claim types in the evidence log).

## Update note (templates/NOTE.md), ADViCE order
1. Headline and metadata (same fields, `Format: update note`).
2. **Conclusion**: how the event changes forecast, value, risk or confidence; the ticker in the first two sentences; old and new values disclosed.
3. **Price target math.**
4. **How we differ (FaVeS)**, with the upside decomposition.
5. **Research supporting our view**, with `[E#]`.
6. **Quantifying the difference.**
7. **Catalyst: when and why consensus adopts our view.**
8. **What could go wrong**: conviction, the scenario table, specific risks, triggers.

## Other formats (same content, ADViCE order)
- **PM email**: subject line with ticker, rating and action; no more than half a page; the stock named in the first line.
- **Pitch script** (about 3 minutes): conclusion → target math → FaVeS difference → research → when consensus converges → what could go wrong.
