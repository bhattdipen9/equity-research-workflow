# Thesis log — {TICKER}
Append-only. Never edit past entries; add a new dated entry with the reason for any change.

| Date | Event | View / PT / conviction | Critical factors & key assumptions | Catalyst & window | Stop/review triggers | Price | Benchmark level | Notes |
|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | Initiation (full research run incl. Excel model of record; public-source-only) | PROVISIONAL — no rated call (Not Rated); base value $472.00 (+11.2%, all time passage; range $152.80–785.31; model DCF $188.95); conviction low | F1 FY2027 AI GPU GW recognised 2.42 vs ~3.09 consensus-implied (server CPU at mgmt's +70% in both); Data Center revenue $66.62bn vs ~$75.85bn implied; secondary: DC margin 35.9% vs ~38.9% implied; FY2027 adj EPS $14.65 vs $17.61 (−16.8%) | Q4-26 results + Q1-27 guide 2027-02-02 (16/20); HBM4 contract pricing and Sanmina FQ1-27, late Jan-2027 | Q4 DC ≥ $12.35bn and Q1-27 guide > $19bn → abandon view; Q1-27 guide ≤ Q4-26 actual → raise conviction; Q4 DC < ~$11.5bn → toward downside; Q4 DC margin ≥ 35% → margin view falsified; GW cancellation or guarantee call; price ≤ $290 or ≥ $567; ±20% relative move vs SPY | $424.54 (close 2026-11-27) | SPY 728.32 (close 2026-11-27) | Red team (independent; same verdict) incorporated as model v2; numbers audit 0 material / 11 minor fixed. Run folder research/AMD/2026-11-28 |

## 2026-11-29 — AMD — revision with S&P Capital IQ data (append-only)
- **View:** No-call (no rating), below-consensus bias. Supersedes the 2026-11-28 provisional view.
- **Why it changed:** original S&P transcripts (via the user's Capital IQ) showed management raised FY2027 server guidance to "double" (from >70%) and guided Q4 Client & Gaming down >20% with PC units down double digits in 2027; our v1 used superseded guidance. Red team also found our NTM EPS approximation 7% too high.
- **Numbers:** FY2027 adjusted EPS $15.52 vs $17.61 consensus (-11.9%); FY2028 $20.22 vs $25.40 (Capital IQ, -20.4%). Consensus-implied AI GPU 2.5-3.2 GW vs our 2.42 GW. Data Center margin ours 35.9% vs ~38.2% implied.
- **Values (no target):** $543.93 at today's forward P/E (28.1x) on our one-year-out EPS; $457.00 fully diluted; DCF $202.03; scenarios $142.93 / $543.93 / $875.68.
- **Review triggers:** 2027-02-02 Q4-26 results and Q1-27 guide — Q4 DC >= $12.8bn and Q1 guide > $19bn (move to consensus); Q4 DC < ~$12.0bn, GW cancellation or guarantee called (toward downside); Q1 guide <= Q4-26 revenue or Q4 DC margin < 33% (a below-consensus call becomes possible); price <= $312 or >= $674 (review).
- **Next research:** FY2028 (MI500 orders, Data Center growth after 2027) — the largest unresearched gap.

## 2026-11-29 (later) — AMD — FY2028–30 research and neutrality re-check (append-only)
- **View:** No-call (no rating). **Not differentiated** — replaces "below-consensus bias".
- **What was done:** FY2028 Data Center built bottom-up from customer contracts (probability-weighted gigawatts x revenue per GW plus server CPUs); FY2029–30 from AMD's share of the AI accelerator market (SemiAnalysis 13-Nov-2026). 88 evidence rows E1001–E1030, E1101–E1135, E1201–E1223. Build: calc/fy28_30_dc_build.json.
- **Neutrality re-check (user's standing rule):** the first build stacked cautious judgement calls (tranche probabilities, revenue/GW growth, flat share, server CPU market midpoint that used a bear case). Re-centred at neutral values with a cautious/neutral/generous table in the build.
- **Numbers (neutral):** Data Center growth FY2028 +48.4%, FY2029 +18.5%, FY2030 +24.6%. Adjusted EPS FY2027 $15.52 / FY2028 $22.73 / FY2029 $27.36 / FY2030 $34.10 vs consensus $17.61 / $25.40 / $33.68 / $43.96 (-11.9% / -10.5% / -18.8% / -22.4%).
- **Differentiation check (calc/differentiation_check.json):** gaps exceed the 10% threshold at neutral inputs but shrink to -2.5% / -5.9% / -4.6% (FY2028–30) at the generous end of the evidenced range; FY2027's gap disappears at $15.6bn revenue per GW. No year is robust, so no differentiated forecast. ADViCE J -11.9% is mechanically "differentiated" and is overridden for that reason.
- **Values (no target):** $594 at today's forward P/E (28.1x) on our one-year-out EPS (time passage, not differentiation); DCF $230; scenarios $191 / $594 / $917.
- **What would create an edge:** dated second-GW tranches or warrant vesting (toward consensus); hyperscaler 2027 capex guides (Jan–Feb 2027); a second independent 2029 accelerator-market forecast; AMD Instinct revenue disclosure.

## 2026-11-29 (correction, append-only) — AMD
- The FY2027 break-even revenue per GW in the entry above ($15.6bn) was computed on the superseded v3 consensus proxy. On the current proxy it is about $17.0bn (calc/fy27_breakeven.json, E1301), still inside analysts' $15–20bn range. Conclusion unchanged: not differentiated, no call. Found by the independent numbers audit (01_data/agents/numbers_audit_v5.md).
