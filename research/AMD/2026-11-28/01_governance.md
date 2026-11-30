# Management and governance — AMD
As-of 2026-11-28. Sources: DEF 14A filed 2026-03-27, 10-K FY2025 (auditor's report, Item 9A, related parties), 10-Q Q3-26, 8-Ks (Item 2.02 releases Q4-21 to Q3-26; Item 5.02; 2026-02-17 special award; 2026-08-19 board; 2026-11-20 bylaws), Form 4 data (01_data/insider_transactions.csv, 01_data/form4/). Ratings are our assessment (OUR_ESTIMATE); facts beneath them cite [E#].

## 1. Ratings
| Area | Rating (OK / Watch / Red flag) | Finding | Evidence | What it changes |
|---|---|---|---|---|
| Guidance track record | OK | Revenue at or above the guided range in 18 of 19 quarters; above the top end in 6 of the last 7; one miss (Q3-22, PC correction) | [E201][E202][E203]; calc/guidance_track.json | Guidance weighting: treat the Q4-26 guide as a floor-ish midpoint; long-range "markers" are a different thing (see §2) |
| Capital allocation | Watch | Buybacks at an average $107.77 vs $424.54 today; but $11bn of pending stock deals and ~$33bn of off-balance-sheet ecosystem support committed in 2026 | [E210][E211][E214][E216]; calc/capital_allocation.json | Risk and value: dilution and vendor-financing exposure enter the model and the red team |
| Incentives | Watch | Bonus on non-GAAP NI (50%), revenue (40%), adjusted FCF (10%) + 30% strategic; PRSUs on relative TSR with an EPS modifier; a $75M special CEO award on stock-price hurdles up to $600 | [E217][E218][E219][E220] | Pay leans on revenue and share price, not returns on capital; supports a "grow at all costs" reading of the GW deals |
| Insider activity and ownership | OK | No open-market buys; ~$308M of sales in 12 months, 19 of 23 under 10b5-1 plans; CEO holds ~$1.25bn of stock (~150x guideline) | [E235][E236][E237]; calc/insider_summary.json | No change: planned sales by long-tenured, heavily invested executives carry little signal |
| Audit and accounting quality | Watch | EY since 1970, clean opinions, one CAM (inventory reserves); SBC 4.7% of revenue; non-GAAP 57% above GAAP in FY2025; new warrant contra-revenue policy; three CAOs in ~13 months | [E223][E224][E225][E227][E228][E229]; calc/accounting_quality.json | Confidence: model both GAAP and non-GAAP; contra-revenue ($4.5bn) must be in the forecast; SBC treated as a real cost in FCFE |
| Board and structure | OK | Su is chair and CEO; all other directors independent; lead independent director; single share class; no related-party transactions; Nov-2026 bylaws are defensive | [E230][E231][E232][E233] | No change |
| Management team and changes | OK | Core team unchanged for 24 months (CFO Hu since 2023); new CMO; Fei-Fei Li to join with World Labs | [E234][E521][E502] | No change |
| ESG (material items only) | Watch | Export controls are the material item (MI308/MI325 China licences, 25% inspection tariff, 15% revenue-share expectation); TSMC Taiwan concentration | [E238][E239] | Risk section and scenarios, not a critical factor (policy outcomes are unknowable: U-I) |

## 2. Guidance track record (calc/guidance_track.json — quarterly revenue; calc/guidance_track_all.json — revenue + gross margin)
Quarterly revenue guides (19 scored, Q1-22 to Q3-26): hit rate 94.7% · beat rate 36.8% · mean surprise vs midpoint +2.54% · read: "ACCURATE GUIDER — actuals land near the guided range". All metrics (40 scored, incl. non-GAAP gross margin): hit rate 92.5% · beat rate 30% · mean surprise +1.55%.
| Period | Metric | Initial guide | Updates | Actual | Position |
|---|---|---|---|---|---|
| Q3-22 | Revenue | $6.7bn ±$0.2bn | Pre-announced ~$5.6bn (2022-10-06) | $5,565M | Below (only miss) [E201][E202] |
| FY2022 | Revenue | ~$21.5bn (Feb) | ~$26.3bn incl. Xilinx (May, Aug) → $23.5bn ±$0.3bn (Nov) | $23,601M | Within final guide [E206] |
| Q1-25 to Q3-26 | Revenue | quarterly midpoints | — | above the top end in 6 of 7 quarters; mean +4.6% vs midpoint | Above [E203] |
| Q4-26 | Revenue / non-GAAP GM | ~$17.0bn ±3% / ~55% | — | pending | — [E205] |
| Nov-2025 analyst day | 3-5-year model | revenue CAGR >35%, DC >60%, DC AI >80%, non-GAAP op. margin >35%, non-GAAP EPS >$20; no base year | — | — | — [E207] |

Read: management sets quarterly guides it beats. (The all-metrics file counts FY2022 annual updates as "raised"; the November-2022 update was in fact a cut — E206.) The "2027 revenue growth above 80%" marker comes only from a secondary article quoting the Q3-26 call [E208][E515] — it is a management claim at second hand, not guidance.

## 3. Capital allocation (calc/capital_allocation.json)
| Use of cash (FY2021–9M-26) | Amount ($M) | % of CFO |
|---|---|---|
| Operating cash flow | 24,810 | 100% |
| Capex | 4,752 | 19.2% |
| Acquisitions (cash) | 4,112 | 16.6% |
| Divestitures (proceeds) | 1,113 | — |
| Buybacks | 8,848 | 35.7% |
| Dividends | 0 | 0% |

Payout vs FCF: 44.1% of cumulative FCF ($20,058M). Average buyback price $107.77 (82.1M shares) vs $424.54 today; return on buybacks to date 2.94x (calc). $9.2bn of the $14bn authorization remains; no program buybacks in Q2–Q3-26, while tax-withholding repurchases were $1,836M in 9M-26 [E210][E211].
Deals: Xilinx $48.8bn (mostly stock), Pensando $1,655M, Silo AI $665M, ZT Systems $4,409M (manufacturing resold to Sanmina for $2.4bn cash + shares + earn-out), pending World Labs ~$8.2bn all-stock and Taalas ~$2.9bn [E212][E213][E214]. Entry multiples on target EBITDA are not disclosed for any of them (gap); World Labs and Taalas are pre-revenue model/silicon teams, so the ~$11bn is a bet on capability, not acquired earnings.
Returns vs WACC: FY2025 ROIC on GAAP operating income ~5.9% vs a ~10.6% semiconductor WACC proxy, held down by Xilinx goodwill and amortization (01_data/agents/industry_cpu.md; calc/roic_spread.json in Phase 1b).
Off-balance-sheet support committed in 2026 (10-Q Q3-26): guarantees up to $8.5bn, $13.3bn of data-center leases to assign or sublease, $6.2bn cloud-compute backstop, $5.1bn equity commitments (incl. Anthropic up to $5bn) and $1.0bn already invested in an unnamed public company [E216]. These are capital-allocation decisions in substance: AMD is using its balance sheet to win GPU deployments.

## 4. Incentives (DEF 14A)
| Plan | Metrics and weights | Adjustments allowed | Aligned with the critical factors? |
|---|---|---|---|
| Annual bonus (EIP 2025) | 70% financial: adjusted non-GAAP net income 50%, net revenue 40%, adjusted FCF 10% (H1 40% / H2 60%); 30% strategic milestones. Payout 121% of target | Committee may increase or decrease; compensation "adjusted" figures differ from reported non-GAAP; numeric targets not disclosed | Partly: revenue and non-GAAP NI reward the Data Center ramp; nothing rewards return on the $33bn of commitments |
| PRSUs (2025) | 3-year relative TSR percentile vs S&P 500 constituents (25th = 25%, 50th = 100%, 75th+ = 200%), capped at 100% if absolute TSR negative; FY25–27 non-GAAP EPS growth modifier up to 150%; max 250% | EPS is company-defined non-GAAP | Partly: EPS modifier ties to the forecast, but non-GAAP excludes SBC and warrant charges |
| Special CEO award (2026-03-15) | Target $75M PRSU; four 90-day average price hurdles (5-yr CAGR 10% / 15% / 17.5% and $600) to 2031; 50% vests yr 3, 50% yr 5 | — | Share-price only; not described in the 2026 proxy text |

CEO pay: $55.2M in 2025 (vs $31.0M in 2024), pay ratio 341:1 [E219]. Say-on-pay 92.7% for in 2026 vs ~85% in 2025 [E221]. Clawback: Nasdaq restatement clawback plus misconduct recoupment; ownership guideline 6x salary for the CEO, 3x for other NEOs; hedging prohibited [E222].

## 5. Insider activity and ownership (calc/insider_summary.json)
Open-market buys: 0. Sells: 23 in 12 months, $307.6M, 8 sellers, 19 under 10b5-1 plans. Su sold 430,000 shares (~$204M) under plans adopted 2025-09-09 and 2026-06-08 (the latter up to 450,000 shares to 2027-06-16). Grasby (~$18.6M) and lead independent director Denzel (~$10.5M) sold without a 10b5-1 footnote [E235][E236]. Su holds 2,951,546 shares directly (~$1.25bn at $424.54), ~150x her guideline [E237]. Insiders held 0.45% of shares (provider) (01_data/snapshot_AMD.json). Flag from the tool: CEO/CFO selling — both under plans; we read no information in it (CLAUDE.md rule 8: no inference of non-public information).

## 6. Audit and accounting quality (calc/accounting_quality.json)
| Year | CFO / NI | Accruals / revenue | SBC % revenue | Adjusted vs GAAP EPS gap |
|---|---|---|---|---|
| 2021 | 1.11 | -2.2% | 2.3% | +8.6% ($2.79 vs $2.57) |
| 2022 | 2.70 | -9.5% | 4.6% | +317% ($3.50 vs $0.84) |
| 2023 | 1.95 | -3.6% | 6.1% | +400% ($2.65 vs $0.53) |
| 2024 | 1.85 | -5.4% | 5.5% | +231% ($3.31 vs $1.00) |
| 2025 | 1.78 | -9.7% | 4.7% | +57% ($4.17 vs $2.65) |

Tool flags: "HIGH SBC — above 5% of revenue" (2023–24) and "LARGE NON-GAAP GAP — 57% in the latest year". The gap is mostly Xilinx amortization and is shrinking; 9M-26 GAAP EPS was 72% of non-GAAP ($3.69 vs $5.12) [E228]. Cash conversion is above 1x in every year since 2021, but Q3-26 operating cash flow fell to $1,202M (FCF $554M) as inventory rose ~$3.0bn and supply prepayments rose [E144].
Auditor: Ernst & Young since 1970; unqualified opinions on the statements and ICFR (2026-02-03); one critical audit matter, inventory excess and obsolescence reserves; controls effective [E223]. No restatement [E224]. Policy changes: customer warrants booked as contra-revenue with the liability remeasured through other income; $4.5bn of grant-date value still to come; quarterly contra-revenue not disclosed [E225]. MI308 charges (~$800M in Q2-25, ~$360M released in Q4-25) were included in non-GAAP, which is to AMD's credit [E226]. Three chief accounting officers in ~13 months (Smith resigned Nov-2024; Carter appointed Nov-2024, left Aug-2025 for a CFO role, "not the result of any dispute"; Ellis appointed 2025-12-15) [E229].

## 7. Board, structure and team
- Eight directors after the May-2026 AGM; all independent except Su; Su chair since Feb-2022 and CEO since 2014; Nora Denzel lead independent director since Nov-2022. KC McClure joined Jan-2026 and became Audit chair after Joseph Householder retired; Tim Ryan (former PwC US chair) joined 2026-08-19 [E230][E520].
- Single class of common stock; no related-person transactions in FY2025; no rights plan [E232]. 2026 votes against directors were low (highest: Talwalkar 83.4M) [E233]. A stockholder special-meeting proposal failed [E221].
- Nov-2026 bylaw amendments: votes for nominees of holders not complying with universal-proxy rules may be disregarded; expanded advance-notice disclosure; board size set solely by the board; exclusive-forum fallback [E231] — defensive, but not unusual.
- Management: core team unchanged for 24 months — Jean Hu CFO since Jan-2023, Mark Papermaster CTO, Forrest Norrod (Data Center), Philip Guido (CCO), Jack Huynh (Computing and Graphics), Ava Hahn (GC) [E234]. New CMO Ariel Kelman (Feb-2026) [E521]; Fei-Fei Li to join as EVP and chief scientist with World Labs [E502]. Key-person risk: Su (CEO since 2014; no succession disclosure found — gap).

## 8. ESG (material only)
Export controls and trade policy are material: MI308 licence regime (2025 charges), 1H-26 MI325 licences to certain China customers requiring US inspection and a 25% import tariff, the unregulated 15% revenue-share expectation, and pending replacement of the AI Diffusion Rule [E238][E522][E523]. Supply concentration at TSMC in Taiwan is a geopolitical risk [E239][E105]. Data-center power and water constraints now appear in AMD's risk factors because they could trigger payments under AMD's commitments [E140]. Energy-efficiency goals are company claims and not material to the thesis.

## 9. Gaps
- Numeric bonus targets; the special award's dollar hurdles beyond $600; quarterly contra-revenue amounts.
- Entry multiples on any acquisition; returns earned on ZT/Silo/Pensando.
- CEO succession plan; Vamsi Boppana's role (not in filings).
- Q3-26 call transcript (secondary quotes only).

## 10. Hand-offs
1. **Risks and triggers for report section 12:** vendor-financing exposure (guarantees $8.5bn, leases $13.3bn, compute backstop $6.2bn, equity $5.1bn) — trigger: any partner default or a call on a guarantee; dilution from up to 320M warrant shares and ~$11bn of deal stock — trigger: tranche vesting disclosures; Q3-26 cash conversion — trigger: Q4 FCF below ~$1bn; export-control changes.
2. **Conviction effect:** governance does not lower conviction by itself; capital allocation and accounting are Watch, so any positive call must hold up on GAAP/FCF, not only on non-GAAP EPS.
3. **Guidance weighting for Phase 3:** quarterly guides are reliable and conservative (beats of ~+4.6% vs midpoint recently); long-range markers (">80% growth in 2027", analyst-day CAGRs) are aspirations with no record yet, weighted as MGMT_CLAIM.
4. **For the red team:** (a) incentives reward revenue and share price, which the GW deals deliver even if returns on the commitments are poor; (b) contra-revenue and warrant dilution make non-GAAP EPS flatter than economic EPS; (c) three CAOs in 13 months during the most complex accounting period in AMD's history.
