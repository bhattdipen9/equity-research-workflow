# Framework quick reference

This is a paraphrase of the Guidance materials (CFA Institute / AnalystSolutions / J. Valentine). The originals are in `Guidance/`, and the trademarks belong to their owners.

| Framework | Expansion | Used in | Source (Guidance/) |
|---|---|---|---|
| **GAMMA PI** | The course's overall map. It starts with **G**enerate informed insights, then **A**ccurately forecast, then the stock-call and communication steps. | whole flow | TIER DRC p.2–3 |
| **HELP** | **H**istorical data & documents; **E**xplore emerging data & documents; validate/refute with **L**ive sources; **P**rioritise with EPIC | Phase 2 | *Identify a Stock's Critical Factors* DRC; slides pp.55–57 |
| **EPIC** | **E**xceeds materiality; **P**robably occurs in horizon; **I** can forecast it (and its catalyst); **C**onsensus is poor at it. All four must pass. Score 1–5 each, total out of 20. | Phase 2 | DRC Exhibit 2; slides p.52; workbook TAP §1 |
| **Magic Number** | ΔEPS × shares ÷ (1 − tax) = the pre-tax change that is material. Volume test = Magic ÷ margin; price test = Magic ÷ revenue; expense test = Magic. | Phase 2 | lessons 1.3–1.5; workbook FDX table |
| **K / U-R / U-I** | Known; Unknown but Researchable; Unknown and Impossible. U-I cannot be a critical factor. | Phase 2 | lesson 1.7; TAP §1 |
| **FaVeS** | Out-of-consensus **F**orecast (≥85% of successful calls); **V**aluation multiple or method; **S**entiment (short-term). | Phases 3, 6, 7, 9 | lesson 4.6; slides pp.227–235 |
| **ASPIRE** | **A**ssumptions for critical factors; **S**ources of insight; **P**repare; **I**ntroduce & interview; **R**espond with follow-up; **E**valuate benefit. | Phase 4 | ASPIRE QRC; slides p.74 |
| **ICE** | Question design: **I**dentifiable parameters; **C**alm their concerns; **E**ntice a response. | Phase 4 | slides p.127 |
| **PRACTICE** | **P**repare; **R**apport; **A**sk about needs (WIIFT); **C**onform; **T**rustworthy; **I**gnore distractions; **C**ommunicate persuasively; **E**nsure needs are met. | Phase 4 | PRACTICE DRC |
| **SHARE** | (pre-step: an accurate forecast) **S**elect method; **H**istorical & current sentiment; **A**djust for the future period; **R**ange of multiples & targets; **E**valuate as circumstances change. | Phase 6 | TIER DRC p.4; slides p.136 |
| **TIER** | **T**arget realistic prices; **I**dentify & forecast catalysts; **E**nsure ideal entry point; **R**eview performance & thesis. | Phases 6–7, monitor | TIER DRC + checklist |
| **ENTER** | **E**xpectational; **N**ovel; **T**horough; **E**xaminable; **R**evealing. Judges the content. | Phase 10 | ENTER QRCs; workbook 13-item checklist |
| **ADViCE** | **A**ware; **D**ifferentiated; **V**alidated; **C**onclusion-oriented; **E**asy to consume. Judges the message. Template order: conclusion → target math → FaVeS change → research → quantify → when consensus adopts → what could go wrong. | Phase 9 | ADViCE framework and template QRCs; slides p.309 |

| **Industry & competitive analysis** | Define (classification) → Survey (size, growth, profitability, share) → Structure (Five Forces) → External influences (PESTLE) → Competitive position | Phase 1b | CFA L1 2027 Equities LM9 Exhibit 1 |
| **Porter's Five Forces** | Threat of entrants; threat of substitutes; supplier power; customer power; rivalry. Intense forces → returns unlikely to exceed the cost of capital. Explains **profitability**. | Phase 1b | LM9 Exhibits 3–4 |
| **Moat sources** | Intangible assets; switching costs; network effect; cost advantage; efficient scale. Finite (patent) vs indefinite. | Phase 1b | LM9 Example 10 and text |
| **PESTLE** | **P**olitical, **E**conomic, **S**ocial, **T**echnological, **L**egal, **E**nvironmental. Explains **growth rate and share dynamics**. | Phase 1b | LM9 Exhibit 4 and text |
| **Innovation matrix** | Basic research; breakthrough; sustaining (incumbent-led); disruptive (new value proposition, often entrant-led) | Phase 1b | LM9 Exhibit 12 |
| **HHI** | Σ (share in whole %)²; monopoly 10,000; >1,800 highly concentrated in some jurisdictions; +100 in such markets draws scrutiny | Phase 1b | LM9 eq. 2 |
| **ROIC vs WACC** | ROIC = NOPAT ÷ average invested capital; spread or ratio vs WACC = excess return | Phase 1b, 6 | LM9 eq. 1 |

| **Sum of the parts** | Segment metric × segment-peer multiple, less capitalised corporate cost, less net debt and other claims, plus investments; a discount only with a rationale. Primary only with a catalyst; otherwise a cross-check; a gap at peer multiples is a valuation (N) difference. | Phase 6 | house method (`er_calc.py sotp`) |

## Worked answer keys (encoded as regression tests in `tests/`)
- **FedEx FY22 at a 10% threshold.** Magic number ≈ $490m.
  - Fuel surcharge +1pt: material (+19% EPS).
  - Pension +$150m: not material (3%).
  - $1bn USPS contract: not material (1%).
- **ADViCE / FaVeS tables:**
  - MCD: $115.86, +21%, forecast-only.
  - SBUX: $68.40.
  - CMG: $720. Not differentiated: the upside is mostly time passage plus the multiple.
- **Four scenarios:** $50 → $56 / $60 / $66 / $79.20. The waterfall for D is 6 + 10 + 13.20.
- **Relative P/E:** $1.10 × 14 × 1.10 = $16.94, against an outside view of $14.
- **GBM:** 11x × $6.80 = $74.80 (the course rounds to $75); downside $60; upside $85.
- **LM9 market share:** Woolworths AUD50.741bn ÷ AUD170.45bn = 29.8%; Coles AUD39.042bn ÷ AUD170.45bn = 22.9% (segment revenue, not total revenue).
- **LM9 HHI:** shares 30/20/5×10 → 1,800; two 10% firms merge → 2,000.
- **LM9 beer:** BICS-based shares + 90 firms at 0.4% → HHI 759.92; top-down USD750bn shares + 196 firms at 0.4% → 114.33. Bottom-up USD250.87bn covers about a third of the market.
