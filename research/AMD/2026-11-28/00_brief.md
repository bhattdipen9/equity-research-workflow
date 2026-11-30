# Decision brief — AMD

| Field | Value |
|---|---|
| Company / ticker / exchange | Advanced Micro Devices, Inc. / AMD / Nasdaq (single share class) |
| Research question & deliverable | Initiation: full research run, 16-section report and broker-format company report |
| As-of date (UTC) and price (currency, close date, source) | 2026-11-28; $424.54 USD, close 2026-11-27, Yahoo Finance via yfinance (retrieved 2026-11-28 19:46 UTC) [01_data/snapshot_AMD.json] |
| Investment horizon (default 12 months; course range 6–18) | 12 months (default) |
| Benchmark (relative-return default: broad index + sector proxy) | SPY + SMH (VanEck Semiconductor ETF) as sector proxy (default; SMH chosen because AMD is a semiconductor company) |
| Evaluated on relative or absolute return? | Relative to SPY (default) |
| Materiality threshold & rationale (default 10% of NTM EPS; 5% for fast money, ≥15% large long-only) | 10% of NTM consensus adjusted EPS $16.14 → Magic Number $3.09bn pre-tax (calc/materiality.json; NTM basis calc/ntm_basis.json) |
| Status | background → provisional thesis (to be decided by the gates) |
| Research basis | public-source-only (no user-supplied live sources) |
| Time budget for this run (Parkinson's law) | One working session; effort weighted to Phase 4 (information edge) |
| Prior thesis on file? (research/AMD/thesis_log.md) | No — first run (template copied) |

Defaults chosen without asking: horizon, threshold, benchmark (above). Fiscal year ends on the last Saturday of December; FY1 = FY2026 (ends 2026-12-26), FY2 = FY2027, NTM = Q4-26 + ¾ of FY2027 consensus.

## Pre-commitment (written BEFORE research — confirmation-bias guard)
Timing note: this section was written after the Phase 1 data pull and the Phase 1a–1c write-ups, but before any critical-factor scoring, forecast, valuation or rating work.
- I have NOT decided a rating. Prior lean (if any) and why: none stated. Facts that could bias me either way: the stock is down 35% from its 2026-10-06 high (sector-wide: SMH −30%, NVDA −37%, calc/episode_returns.json) while FY2027 consensus EPS rose ~15% in 90 days — tempting as "cheap"; and AMD's anchor deals use warrants, guarantees and equity commitments — tempting as "low quality". Neither is a thesis.
- What would I need to see to be positive? Independent evidence (outside AMD's own statements) that 2027 MI450/MI455X GW deployments arrive on time and at a revenue per GW that puts Data Center revenue above the ~$75–80bn consensus implies, with Data Center margins holding ≥ the Q3-26 level after contra-revenue; and a valuation that does not already price that in.
- What would I need to see to be negative? Evidence that GW deployments slip into 2028 (TrendForce-type production timing, grid power, customer financing), that buyers shift volume to ASICs or NVIDIA, or that contra-revenue, rack-scale mix and HBM costs push Data Center margins below consensus — or that fully diluted EPS (warrants + deal stock) is materially below the headline consensus.
- If none of these can be resolved better than consensus from public sources, the output is a no-call / provisional view.

## Data foundation
| Item | Value | Source |
|---|---|---|
| Last close / date | $424.54 / 2026-11-27 | snapshot (Yahoo) |
| Market cap (provider) | $702.6bn | snapshot |
| Diluted shares | 1,661M (Q3-26 weighted, 10-Q); Q4-26 guide ~1,668M incl. potential World Labs/Taalas shares | 8-K 2026-11-03 [E147] |
| Market cap check (price × 1,661M) | $705.2bn, within 0.4% of provider (calc/data_checks.json) | calc |
| Cash + short-term investments | $15,776M (cash $7,404M + STI $8,372M) at 2026-09-26 | Q3-26 release [E144] |
| Debt | $7,079M (no current portion); operating leases $2,132M | [E143][E144] |
| Net cash (ex leases) | $8,697M (calc/data_checks.json) | calc |
| Consensus adjusted EPS (provider) | FY26 $8.09 (n=45, $7.85–8.72); FY27 $17.61 (n=49, $14.51–23.66); Q4-26 $2.93 (n=38); 90-day revision FY27 +14.9% | snapshot |
| Consensus revenue | FY26 $52.2bn (n=45); FY27 $95.8bn (n=50, $80.7–120.3bn) | snapshot |
| Price targets / ratings | mean $649.89, median $650, low $525, high $1,250; 6 strong buy / 42 buy / 6 hold / 0 sell | snapshot |
| Short interest | 2.97% of float (49.0M shares; prior month 38.1M) | snapshot |
| Next earnings | 2027-02-02 (provider) | snapshot |
| Provider quality flags | "+1q: high-low spread 37% of mean — debated"; "+1y: high-low spread 52% of mean — debated"; "0q/+1q/0y/+1y: consensus revised +10.5%/+11.4%/+6.9%/+14.9% over 90 days — expectations are moving" | snapshot quality_flags (verbatim, shortened list) |
| GAAP vs adjusted | Provider consensus is non-GAAP (AMD definition: excludes SBC, amortization, acquisition costs, warrant fair-value changes, investment gains; 13% tax). FY2025 GAAP $2.65 vs non-GAAP $4.17 | [E146] |
| Reconciliation | Historicals FY2023–25 tie to the 10-K (segments, EBT bridge, EPS, cash roll asserted in configs/amd_historicals.py) | model folder |
| Corporate actions (24 months) | ZT Systems bought (Mar-2025), manufacturing sold to Sanmina (Oct-2025); treasury shares retired 2026; World Labs and Taalas pending; no split | [E134][E135] |

### Health and red-flag review
| Area | Rating | Evidence |
|---|---|---|
| Liquidity and maturities | OK — $15.8bn cash+STI, $5.0bn undrawn revolver, no debt due before 2028 | [E143][E144] |
| Cash conversion | Watch — Q3-26 CFO $1,202M, FCF $554M; inventory +$3.0bn in Q3 | [E144]; 01_governance.md §6 |
| Accounting | Watch — warrant contra-revenue ($4.5bn to come); three CAOs in ~13 months; SBC 4.7% of revenue | 01_governance.md |
| Off-balance-sheet commitments | Watch — purchase commitments $48.8bn; guarantees $8.5bn; leases to assign $13.3bn; compute backstop $6.2bn; equity commitments $5.1bn | [E129][E131][E216] |
| Governance (first look) | OK — single class; independent board ex-CEO | 01_governance.md |
| Litigation / regulatory | OK on litigation (none material); Watch on export controls | [E526][E238] |
