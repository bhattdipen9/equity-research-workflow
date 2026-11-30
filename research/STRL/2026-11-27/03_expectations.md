# Market expectations — STRL
Provider / retrieval: Yahoo Finance via yfinance, 2026-11-28 05:54 UTC (01_data/snapshot_STRL.json) [E33]. Provider EPS is **adjusted** on the company definition (adds back SBC, intangible amortization incl. RHB basis difference, acquisition costs, earn-out, debt extinguishment) [E27][E137]. Price $272.25, close 2026-11-27.

## 1. Consensus quality (calc/consensus_*.json)
| Period | Metric | Mean | Low | High | n | Spread % of mean | 90-day revision | Flags |
|---|---|---|---|---|---|---|---|---|
| Q4-26 (current quarter) | Adj. EPS | $4.85 | $4.77 | $4.92 | 8 | 3.1% | +7.6% ($4.51 → $4.85) | Pinned to the guide |
| Q1-27 | Adj. EPS | $4.74 | $3.98 | $6.16 | 6 | **46.0%** | +7.4% | **Debated** — provider flag; first quarter where 2027 margins and Texas show |
| FY2026 | Adj. EPS | $21.83 | $21.74 | $21.90 | 9 | 0.7% | +8.6% | Pinned to guide $21.70–21.96 [E144] |
| FY2027 | Adj. EPS | $27.90 | $26.14 | $30.38 | 10 | 15.2% | +10.4% ($25.28 → $27.90); 7 up / 0 down in 30 days | Every revision up, most after Q3 (2026-10-28) and before the election sell-off |
| FY2027 | Revenue | $5,768.7m | $5,168.0m | $6,282.3m | 9 | 19.3% | — | Implies +23% on the FY2026 guide midpoint ($4,680m) |
Staleness: FY2027 EPS was $28.10 seven days earlier and is $27.90 now, so a few estimates were trimmed after the election, but the 30-day trend is still up. Whisper evidence: none usable (no free options-implied-move data saved); the stock fell ~8% on the open after the Q3 beat-and-raise and later recovered [E314] — a public proxy that "in-line or better" prints no longer lift the shares.

Keep separate:
- **Published consensus:** above (Yahoo, 2026-11-28).
- **Management guidance:** FY2026 adj EPS $21.70–21.96 (2026-10-28). No written FY2027 guide; on the Q3 call management said 2027 is "shaping up to meet or exceed" its 20–30% organic profit-growth framework (MGMT, transcript) [E19][E147]. Weighting: a conservative guider (95.5% hit rate, +17.3% mean surprise; 01_governance.md hand-off 3), so the first FY2027 guide (late Feb-2027) is likely to sit below consensus and still be beaten.
- **Investor expectations (inference from price):** at 9.8x provider forward P/E and an implied 6.4% FCFF CAGR (below), the price discounts far less growth than consensus — the market does not believe consensus.

**Consensus translated into the critical factors** (model of record, calc/model_sizing.json): FY2027 E-Infrastructure growth 29.7% and E-Infrastructure margin 22.1% (roughly flat vs 2026); group operating margin 19.1%. So consensus is a volume call with flat E-Infrastructure margins, plus mix and lower deal costs.

## 2. What is priced in
- **Research WACC** (calc/wacc.json, `er_calc.py wacc --model-export`): cost of equity 10.92% = 4.94% + 1.425 × 4.20% (model of record: 10-year Treasury 2026-11-27, regime beta since Mar-2015, Damodaran implied ERP 2026-10-01); pre-tax cost of debt 6.0% (revolver); weights 98.1% equity / 1.9% debt → **WACC 10.80%**.
- **Reverse DCF** (calc/reverse_dcf.json; 10 years, terminal growth 3%, WACC 10.80%): from LTM free cash flow of $471.3m (LTM CFO $613.1m − capex $141.8m to 2026-09-30, calc/ltm.json) and net debt −$74.7m (debt $95.3m − cash $216.9m + NCI $47.0m), the price implies **6.4% a year** FCFF growth for ten years. Treating the $200.1m of JV cash as unavailable (net debt $125.5m): 6.8% (calc/reverse_dcf_jvcash_excluded.json). Comparisons: consensus FY2027 EPS growth +28%; data-center construction 2014–25 CAGR 35.2% (calc/einfra_industry_growth.json); STRL revenue FY2023–25 rose from $1,972.2m to $2,490.0m. The LTM FCF base is depressed by the receivables build (LTM CFO $613.1m vs LTM NI incl. NCI $593.8m), so the implied growth is a conservative read. Beta sensitivity (red team): at the provider's beta of 1.975 the WACC is 13.07% and the implied growth 10.3% (calc/wacc_beta_provider.json, calc/reverse_dcf_beta_provider.json). **Read: the price discounts 6.4%–10.3% a year of FCFF growth depending on beta — a plateau-and-fade, not the backlog.**
- **Exit-rate check (red team):** the FY2026 guide midpoint implies Q4-26 revenue of about $1,122m, a sharp q/q drop from Q3's $1,563.9m, and FY2027 consensus revenue sits below the Q3 annualised run-rate. With a conservative guider (+17.3% mean surprise), the guided Q4 is more likely to be beaten than missed; we anchor to the guide by rule (gate G4) and treat this as upside risk to any negative lean.
- **Multiples** (01_data/comps.json, Yahoo 2026-11-28; provider "forward P/E" is on the next fiscal year — FY2027 for December filers, the same basis as STRL's $27.90 — not NTM): STRL 9.8x forward / 15.3x trailing P/E, 9.2x EV/EBITDA; peers-only medians 16.1x forward P/E (IQR 11.9–19.3x, n=8), 23.2x trailing, 12.7x EV/EBITDA (IQR 11.1–15.3x, n=9) (calc/peer_multiples.json). On FY2027 consensus EPS, $272.25 is 9.8x (provider forwardPE uses $27.90).
- **Own history** (trailing GAAP P/E proxy, calc/pe_history_stats.json): latest 19.6x vs 2019–23 mean 12.9x (97th percentile of that window) and 2024–26 mean 33.4x (9th percentile). The stock trades above its pre-data-center range but at the bottom of its data-center range.

## 3. Sentiment and positioning
| Signal | Value (source/date) | Read |
|---|---|---|
| Ratings / targets | 9 Buy/Strong Buy, 0 Hold/Sell; mean target $679.88 (median $665; range $565–834) (Yahoo, 2026-11-28); cuts: Cantor $742 → $565 (2026-11-02), DA Davidson $700 → $680; JP Morgan initiated Overweight $585 (2026-11-10) [E33] | Sell side has not capitulated; targets imply 2–3x the price — the herd on paper is long |
| Short interest | 1.54m shares, 5.87% of float, up from 1.27m prior month; days to cover 1.37 (provider date 2026-11-13) | Rising, moderate |
| Insiders | No open-market buys in 12 months; $96.3m of sales (9 of 10 under 10b5-1); CEO plan to sell 190k shares from 2026-12-23 (calc/insider_summary.json) [E181] | Supply overhang into 2027; no insider value signal |
| Buybacks | $107.3m in 9M-26, mostly at ~$681 in July; $267.1m authorisation left [E17] | Company bought high; capacity remains |
| Price reaction | Q3 beat and raise → shares opened ~8% lower (2026-10-29); −14% to −21% intraday on 2026-11-04 (Texas election); a further ~8% on 2026-11-24 [E314][E334][E335][E336] | Good news ignored, bad news punished — psychology has shifted |
| Peer/theme | Data-center builders −44% to −71% from 2026 highs [E32] | Theme de-rating, not only STRL |
| Short report | Snowcap Research (2026-02-19, VIEW) disputes data-center exposure and margin quality; no company rebuttal found [E309] | Bear narrative pre-dates the sell-off |
| Risk appetite | Post-midterm tech sell-off; risk-off toward AI-capex beneficiaries (Fortune, 2026-11-05) [E28] | Theme-level de-risking |

## 4. Narrative map
| Camp | Core argument | Evidence |
|---|---|---|
| Bull (sell side, management) | Combined backlog $6.14bn plus ~$1.7bn next phases (~$8bn scoped work); 2027 to "meet or exceed" the 20–30% organic profit framework; hyperscaler 2027 capex guided higher; conservative guider; 9.8x forward P/E vs 16.1x peer median | [E5][E6][E19][E44][E83][E151] |
| Bear (price) | Signed backlog fell (0.9x book-to-burn); E-Infrastructure margin −3 pts y/y with CEC mix; profit leans on estimate-change releases; Texas governor-elect moratorium pledge and Georgia pause hit STRL's core regions; receivables doubled and generally available cash $16.8m; CEO selling; CFO churn | [E4][E110][E149][E54][E60][E13][E181][E174] |
The question this run must answer: is the price (6.4% implied FCFF growth) already below any plausible 2027 outcome, or are 2027 earnings at risk by more than the 10% materiality threshold?
