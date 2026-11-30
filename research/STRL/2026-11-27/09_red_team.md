# Red team — STRL
Independent opposing case: `er-red-team` agent, given the run folder without REPORT.md, the rating rationale or 08_catalysts_entry.md. Full text: 01_data/agents/red_team.md; new evidence rows: 01_data/agents/red_team_evidence.csv (merged as E601+). The agent's verdict: **no-call** — do not publish even a provisional rating.

## 1. Opposing case and our responses
| # | Red-team point | Material? | Response | Change made |
|---|---|---|---|---|
| 1 | The F1 margin haircut rested on a wrong input: FY2026 CEC revenue set at management's "$1bn" floor, but filed quarters already total $821.6m for 9M. Corrected CEC share is ~30%, not 27%, which shrinks the haircut | Yes | **Incorporated.** calc/critical_factor_build.py now builds FY2026 CEC from filed quarters plus a seasonally scaled Q4 ($1,115.4m; 30.1% share) | FY2027 E-Infra margin 20.9% → 21.25%; adjusted EPS $26.03 → $26.38 (−5.4% vs consensus); model rebuilt, gates G1–G10 PASS |
| 2 | CEC margin input on an adjusted basis (12%) while the segment margin is GAAP (CEC 10.5% in Q2 on that basis) | Minor | **Incorporated**: CEC margin = 6M-26 GAAP contribution 9.5% (incl. amortization) | Implied FY2026 site margin 27.3%; base mix 35% CEC at ~11.0% + site ~26.8% |
| 3 | Historical-multiple conversion ratio (1.565) uses provider TTM EPS ($17.83) while the P/E series it converts is lagged (latest point uses $13.88); consistent ratio 2.01 → 2019–23 mean = 6.41x, not 8.24x | Yes (downside value) | **Incorporated**: lag-consistent ratio used; the alternative is shown as a sensitivity (calc/valuation_inputs.json) | Downside $164.00 → $127.22 (−53.3%); sensitivity $127.22–193.53 depending on multiple (6.41x, 8.24x, peer minimum 8.73x, today's 9.76x) |
| 4 | Materiality row F1b mis-framed: falling to the FY2025 share of revenue is immaterial; only a fall to the FY2023 share (3.0%) matters | Yes (framing) | **Incorporated**: two rows by share of revenue — FY2025 level $7.3m (not material), FY2023 level $225.3m (material) (calc/materiality.json) | 02_critical_factors.md updated |
| 5 | The best case capped the margin at the consensus-implied level, so no scenario beat consensus; at the peer median the upside is far larger | Yes | **Incorporated**: best case now CEC share flat at the FY2026 level, +300 bp CEC uplift and +0.5 pt site (phase shift) → 23.2%; peer-median upside shown as a sensitivity ($480.41) | Upside $340.15 → $354.18 (+30.1%) |
| 6 | FY2026 base has a Q4 cliff (guide midpoint implies Q4 revenue −28.2% q/q; model Q4 E-Infra margin ~19%), and FY2027 consensus is below the Q3 annualised run-rate; management is a conservative guider | Yes (risk to a negative lean) | **Open gap / disclosed**: we anchor to guidance by rule (G4); the conservative-guider record means FY2026 and the first FY2027 guide are more likely to be beaten than missed. Added to 03_expectations.md and the report's risks | Strengthens the no-call; no driver change |
| 7 | Provider beta is 1.975 vs the model's 1.425; at 1.975 the WACC is 13.07% and the price implies 10.3% FCFF growth, not 6.4% | Yes (for "what is priced in") | **Incorporated as a sensitivity** (calc/wacc_beta_provider.json, calc/reverse_dcf_beta_provider.json). The regression beta (Mar-2015 regime, t ≈ 10.5) stays the house input | "Priced in" stated as 6.4%–10.3% depending on beta |
| 8 | Forward-P/E basis stated inconsistently (FY2026 vs FY2027) | Minor | **Fixed**: provider forward P/E is on the next fiscal year (FY2027 for December filers) | 03_expectations.md |
| 9 | Time passage set to zero; our FY2028 EPS at the held multiple gives a higher value | Minor | **Disclosed**: no FY2028 consensus exists, so the ADViCE time-passage row stays zero; sensitivity $289.77 shown (calc/valuation_inputs.json) | 07_valuation.md |
| 10 | Bear: estimate-change releases (37% of 9M-26 operating income) could revert to the 2023 rate → EPS about −25% vs consensus; group margin 18.6% far above peers (median 7.6%); Texas governor-elect platform includes a union-labour requirement while STRL is ~4% union [E601+] | Yes (tail) | **Open gap**, carried to risks: a reversion to the 2023 share is the largest single tail (F1b $225.3m pre-tax); no evidence yet that it is starting (6.8–7.1% of revenue in each 2026 quarter) | Downside case and risks |
| 11 | Bull: worst-case EPS at today's multiple is $193.53; every peer trades above 9.76x; holding the post-election multiple while also cutting EPS for Texas risk double counts | Yes | **Partly rebutted**: the base holds the multiple flat by rule (no re-rating without an inflection); the downside uses history, with a sensitivity. **Partly incorporated**: the double-count risk is disclosed in 07_valuation.md | No change to base |
| 12 | Loss scenario (red team's figure, about $108.50, −60%; inputs not recorded in our calc files): broad Texas order + union condition + Georgia action, no conversion, estimate changes at 2023 rate, E-Infra margin 15%, EPS ~$16.92 at 6.41x | Yes (tail) | **Open gap**: kept as a stress beyond our downside; early warnings listed in the report (Q4 unsigned ≥ $2.0bn with signed < $4.0bn; zero TCEQ data-center approvals; estimate changes < ~5% of revenue; FY2027 margin guide ≤ 20%) | Report §12 |

## 2. Bias audit
| Trap | Test and finding |
|---|---|
| Confirmation | The pre-commitment in 00_brief.md disclosed the prior run's negative lean before research. The evidence log has CONTRADICTS rows on both factors (F1: 21 groups; F2: 33 groups). We turned the red card: Phase 4 overturned our prior margin thesis (H1) and the estimate-change cliff (H3). |
| Optimism | The forecast sits at the 25th percentile of STRL's own EPS-growth history (calc/base_rate.json), below consensus and below the lowest published estimate before the fix — a pessimism check is more relevant than an optimism one. After the fix, our EPS ($26.38) is above the lowest estimate ($26.14). |
| Overconfidence / self-attribution | The downside is built from documented contrary evidence (stormwater suspension [E472], Coweta vote [E519], IIR start realisation [E529]); the red team found our margin haircut leaned on one wrong input — corrected. No call issued, so conviction is not claimed. |
| Recency / familiarity / availability | The election move (2026-11-04) and Texas headlines are recent; we checked the stated scope against primary texts rather than headlines (H4). Peers examined with filings (FIX, EME, IESC, DY). |
| Heuristics | Rules of thumb used: "hold today's multiple flat" (house rule); seasonal scaling of Q4 CEC revenue by the segment's Q4/Q3 ratio (not back-tested on CEC; disclosed). |
| Herd / momentum / overreaction | Not chasing: the sell side is 9/9 Buy, and we neither follow nor fade it. The multiple (9.76x) is near its pre-data-center range, not beyond its peak. |
| Anchoring on management | Management claims are a large share of the F1 filings rows (calls), but the CEC contribution figures are filed facts; FY2027 views come first and guidance second. |
| Sunk cost / falling in love | "If we had found nothing new, what would we output?" — a no-call; that is what we output. The prior run's provisional negative bias was abandoned. |
| Snakebite | The 2014–15 low-bid losses are not used against the current business mix (low-bid highway is 9% of revenue). |

## 3. Blind test
Stripped of names: a contractor at 9.8x next-year consensus EPS with peers at 8.7–26.6x (median 16.1x), our EPS 5.4% below consensus, base value −5.4%, upside +30.1% vs downside −53.3% (ratio 0.56), and a DCF of +43.7%. The numbers alone support **no rating**: the forecast difference is immaterial, and the multiple-based skew and the DCF point in opposite directions.

## 4. Changes made
- calc/critical_factor_build.py: CEC FY2026 from filed quarters; CEC margin on a GAAP basis; best case lifted above consensus-implied.
- Model of record rebuilt (research_drivers.json, sterling_config.py basis text); tornado, snapshots, PDF, install, export re-run; calc/critical_drivers.json regenerated; gates G1–G10 PASS.
- calc/materiality_items.py: F1b reframed by share of revenue.
- calc/valuation_inputs.py: lag-consistent conversion ratio; downside multiple sensitivity; time-passage sensitivity; peer-median upside.
- calc/wacc_beta_provider.json and calc/reverse_dcf_beta_provider.json: beta sensitivity.
- Decision unchanged: **no call**.
