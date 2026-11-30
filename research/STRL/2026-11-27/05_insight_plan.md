# Insight & information-asymmetry plan — STRL (ASPIRE)
Research basis: **public-source-only**. Any edge here is at best a differentiated *synthesis* of public data; no live sources were used. Agent notes: 01_data/agents/ph4_f1_margin.md, ph4_f1_filings.md, ph4_f2_policy.md, ph4_f2_conversion.md.

## A — Assumptions to research (from 02_critical_factors §5)
- F1-A1: the margin gap between electrical/mechanical (CEC) and site development work, and CEC's share of FY2027 E-Infrastructure revenue.
- F1-A2: the level of favourable estimate changes in FY2027 vs 2026.
- F1-A3: the direction of bid pricing vs labour and input costs for data-center site and electrical work into 2027.
- F2-A1: the scope and timing of Texas and Georgia executive/regulatory actions on data-center approvals, and which project stages they reach.
- F2-A2: the timing of conversion of $2.0bn unsigned awards and ~$1.7bn next phases into signed backlog and revenue in 2027, and new site starts in STRL's regions.

## S — Sources mapped per assumption
| Assumption | Desk sources used (data point each yields) | Live roles that could answer it (for the user) | Differentiation 1–3 | Status |
|---|---|---|---|---|
| F1-A1 | 10-Q CEC contribution (Q1 $12.3m on $156.1m; Q2 $25.2m on $239.9m; dropped in Q3) [E432][E433]; call transcripts (CEC "roughly 12%" vs site "upper 20s") [E439]; CEC uplift timetable [E443]; mix arithmetic [E415] | Former CEC-type electrical estimators; competitors' estimators | 2 | Tested |
| F1-A2 | 10-Q/10-K estimate-change notes 2023–2026 quarterly [E449][E450]; wording change [E451]; unapproved change orders [E452]; dropped backlog-margin and gross-margin guide lines [E454][E455] | Former project controls staff at contractors; surety/cost consultants | 2 | Tested |
| F1-A3 | BLS PPI (electrical contractors +3.3% y/y; new nonresidential buildings +5.3–5.7%) [E401][E403]; ECI construction wages +3.0% [E404]; Texas data-center electrician premiums [E407][E408]; ABC backlog and margin expectations [E410]; JLL 2027 tender forecast [E411]; owner risk transfer [E412]; civil entrants [E414] | Private electrical and site contractors' estimators; cost consultants (JLL, Turner & Townsend, Linesight, RLB) | 2 | Tested |
| F2-A1 | Hinojosa pledge text and statements ("new" approvals) [E479][E482]; TCEQ stormwater NOI suspension and resumption [E472][E474]; legal analyses [E475][E488][E489]; pre-filed bills SB 296, SB 293, HB 167 [E485][E486]; Georgia Power large-load report (8,500 of 12,400 MW broken ground) [E491]; Bottoms scope [E493][E495] | Texas environmental/energy attorneys; ERCOT Large Load Working Group participants; Georgia county planners | 3 | Tested |
| F2-A2 | Unsigned-award history (prior years fell 54–65% by Q4) [E511]; CEC share of unsigned [E512]; TDLR data-center registrations Jun–Nov $3,976m vs $849m [E516]; CBRE Atlanta 2,882 MW under construction [E521]; Coweta vote 2027-01-12 [E519]; IIR start realisation ~one-third [E529]; Rystad pause scenarios [E518] | Former hyperscaler development managers; county planning directors; Cleanview/IIR analysts | 3 | Tested |

## Asymmetry hypotheses (each names: data → mechanism → P&L line → vs consensus)
| # | Hypothesis | Underused source / analytical angle | Test performed | Result [E#] | Decays when… |
|---|---|---|---|---|---|
| H1 | Consensus FY2027 EPS needs only a flat E-Infrastructure margin (~22.1%), not margin expansion; the "consensus margins too high" thesis of the 2026-11-23 run was overstated | Analytical: replicate consensus on the model of record (calc/model_sizing.json) | Bisection in Excel: consensus EPS $27.90 at revenue $5,768.7m ⇒ E-Infrastructure margin 22.1%, growth 29.7% | **Differentiated synthesis** (corrects our own prior view); consensus-neutral | Feb-2027 FY2027 guide |
| H2 | CEC mix keeps diluting E-Infrastructure margins in 2027: CEC share rises from 30.1% (FY2026E, filed quarters) to ~35%; at a ~11% GAAP CEC margin vs ~27% site margin, segment margin falls ~0.8 pt (base 21.25% vs 22.1% implied; corrected after red team) (each 1 pt = $46.8m pre-tax, calc/model_sizing.json) | Filing deltas (CEC contribution dropped from the Q3 10-Q), transcript forensics (CEO "doesn't take a lot of mix shift ... to dilute"), mix arithmetic | Triangulated across 10-Qs, three call transcripts and the deal deck; management will not predict the 2027 blended margin [E445] | Supports a modest margin miss, **inconclusive on size** (below materiality) [E432][E433][E439][E443][E446][E415] | CEC FY2026 disclosure in the 10-K (Feb-2027) |
| H3 | Close-out estimate releases are a hidden earnings driver that will normalise | 10-Q footnotes (quarterly series 2023–26) | Ratio to revenue: 6.8%, 7.1%, 6.8% in Q1–Q3 2026 (calc/critical_factor_build.json); scales with volume | **Contradicted** — releases are steady as a share of revenue, so no 2027 cliff in the base case; kept as a downside-scenario input [E449][E450] | Next 10-Q |
| H4 | Texas/Georgia executive actions will cut FY2027 revenue materially | Primary pledge texts, permit data (TCEQ, FracTracker), legal analyses, Georgia Power large-load report | Stage mapping: stated scopes cover *new* approvals; ~25 GW TX and 8.5 GW GA already under construction; one lever (TCEQ stormwater NOIs) reaches site work | **Inconclusive, leaning against a material hit**: likely a few months' delay for unpermitted Texas sites [E479][E482][E472][E483][E491][E495] | Order texts (TX ~2027-01-19; GA after 2027-01-11) |
| H5 | Unsigned awards ($2.0bn, mostly E-Infrastructure/CEC) convert late | Unsigned-award history; TDLR registrations; county votes | History: unsigned usually falls 54–65% by Q4 as awards sign; this year has stayed above $1.2bn for three quarters; slip sensitivity 1.4–2.9% of consensus revenue (base) to 8.7% (severe) | **Supports a small revenue haircut** (base −$124m), consensus-confirming on volume [E511][E512][E516][E521][E529] | Q4-26 unsigned and signed backlog (Feb-2027) |
| H6 | Pricing power is fading in data-center site and electrical work | BLS PPI vs ECI; Texas wage premiums; ABC; JLL; civil entrants | National prices +3–6% vs construction wages +3.0%; Texas DC electrician pay 60–90% above local averages; contractors with DC work report longer backlogs and positive margin expectations | **Inconclusive** — national data show pass-through holding; Texas labour premium is a risk to CEC [E401][E403][E404][E407][E410][E411] | ABC/JLL releases; Q4 call |
Net: Phase 4 and the red team moved our FY2027 view **closer to consensus** than the 2026-11-23 run (adj EPS $26.38 vs $27.90, −5.4%, below the 10% threshold). The out-of-consensus element is a modest margin-mix haircut, not a material forecast difference.

## P — Interview guides (user to conduct; never contact current employees of Sterling, CEC, Stone Ridge or their JVs; no MNPI; no pretexting; outreach drafted for the user, never sent)

### Guide 1 — Role: estimator or project executive at a private data-center electrical contractor in Texas or the Southeast (competitor of CEC; WIIFT: a read on how their market compares, shared benchmark notes, no attribution)
Opening: we are independent researchers studying data-center construction economics; we are not selling anything and will not quote you by name; can you help, or do you know someone who could?
| # | Question (specific parameter · calming · enticing; neutral, not leading) | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | Many firms describe 2026 bid margins differently — on data-center electrical packages you bid in the last six months, how did gross margin at bid compare with a year earlier (points up or down)? | F1-A3 | A drop of ≥2 pts supports a lower FY2027 E-Infrastructure margin; flat or up supports consensus |
| 2 | Roughly how many bidders do you now see on a hyperscale electrical package, versus 2025? | F1-A3 | More bidders → rivalry rising → margin pressure |
| 3 | How much have journeyman electrician all-in rates in DFW/Houston moved over 12 months, and how much of that can you pass through on fixed-price work? | F1-A3 | Pass-through below wage growth → margin compression |
| 4 | For a typical campus, what share of total electrical value is now prefabricated off-site, and has that changed? | F1-A1 | Higher prefab share may protect margins for firms with prefab hubs |
| 5 | When a hyperscaler issues a letter of intent for electrical work, how long does it usually take to become a signed contract, and how often does an LOI fall away? | F2-A2 | Long or uncertain conversion → FY2027 revenue risk |

### Guide 2 — Role: site-development / civil contractor executive (private) bidding data-center grading in Georgia, Virginia or Texas (WIIFT: benchmark exchange; anonymity)
| # | Question | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | On data-center mass-grading jobs, are bid margins today higher, the same or lower than in early 2026 — by roughly how many points? | F1-A3 | Lower → supports margin fade in site work |
| 2 | Have new competitors (civil or highway contractors) started bidding these jobs in your region in 2026? | F1-A3 | Yes → rivalry rising |
| 3 | Since the November elections, have any owners delayed notices to proceed, phase starts or land-disturbance permits on campuses you track? | F2-A1, F2-A2 | Delays → FY2027 revenue risk |
| 4 | What share of your 2027 pipeline is next phases on existing campuses versus new greenfield sites? | F2-A2 | Next phases are less exposed to new-approval moratoria |

### Guide 3 — Role: former (not current) data-center development or construction manager at a hyperscaler or colocation developer (WIIFT: share of industry view; anonymity)
| # | Question | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | For Texas projects that already hold grid and TCEQ permits, would a gubernatorial moratorium on approvals realistically stop work in progress or later phases? | F2-A1 | If only new approvals are affected, 2027 revenue risk is small |
| 2 | Are developers re-sequencing 2027 starts away from Texas and Georgia toward other states, and over what lag? | F2-A1, F2-A2 | Relocation outside STRL's regions → revenue risk |
| 3 | When owners pick a site contractor for a multi-phase campus, how often do they rebid later phases rather than continue with the incumbent? | F2-A2 | Frequent rebids weaken the "next phases" visibility |

### Guide 4 — Role: Texas energy / land-use attorney or ERCOT/PUCT practitioner (public commentators, law-firm authors of client alerts)
| # | Question | Assumption served | What answer would change our forecast |
|---|---|---|---|
| 1 | Which data-center approvals can a Texas governor halt by executive order (TCEQ air/stormwater permits, ERCOT interconnection, local permits), and which need legislation? | F2-A1 | Narrow authority → limited 2027 effect |
| 2 | What do the ERCOT audit (2026-12-10) and the PUCT large-load rule imply for projects already energised or under construction? | F2-A1 | Grandfathering → limited effect |
| 3 | Which pre-filed bills for the 2027 session would affect data-center construction, and how likely are they to pass? | F2-A1 | Passage before mid-2027 → second-half revenue risk |
Close: referral ask ("is there anyone else who could add to this?"); offer to share a short anonymised summary; agree follow-up timing.

## R/E — Results returned by the user (log in 04_evidence_log.csv as source_type=LIVE)
None yet. This run is public-source-only.
