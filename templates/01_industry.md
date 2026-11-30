# Industry and competitive analysis — {TICKER}
Method: CFA L1 Equities LM9 (Define → Survey → Five Forces → PESTLE → Competitive position). As-of {YYYY-MM-DD}. Every figure cites [E#] or calc/*.json.

## 1. Classification
| Scheme | Label | Source / date |
|---|---|---|
| SEC SIC | | 01_data/profile_{TICKER}.json |
| Provider sector / industry (Yahoo scheme) | | 01_data/snapshot_{TICKER}.json |
| GICS / ICB (only if citable) | | |

Segment → economic industry map:
| Segment | % revenue | % op. profit | Economic industry we use | Geography of market (global / national / local) |
|---|---|---|---|---|

Classification limitations (verdict for each):
| Limitation | Verdict and evidence |
|---|---|
| Business-model variation within the group | |
| Multi-industry company / competitors classified elsewhere | |
| Geography / segmented markets | |
| Reclassification or composition change over time | |

Cycle-sensitivity group (cyclical / defensive / growth): {from calc/industry_growth.json}
Peer set (chosen on economics): {tickers} · Excluded label peers and why: {…}
**What this changes:** {…}

## 2. Industry survey
### Size (top-down vs bottom-up; calc/market_share.json)
| Estimate | Approach | Value | Period | Scope | Source [E#] |
|---|---|---|---|---|---|
Bottom-up coverage of median size: {x%} → {fragmented / concentrated read}. Flags: {…}

### Growth vs the economy (calc/industry_growth.json)
| Industry CAGR | GDP CAGR | Elasticity (β) | Correlation | Years industry ↓ while GDP ↑ | Indicative class | Life-cycle stage |
|---|---|---|---|---|---|---|
Key life-cycle question: {…}

### Profitability (calc/roic_spread.json)
| Year | Industry op. margin | Industry ROIC | WACC | Spread | ROIC/WACC | Min–max ROIC across firms |
|---|---|---|---|---|---|---|
Read: {industry-wide value creation or firm-specific?}

### Market share and concentration (calc/market_share.json, calc/hhi.json)
| Firm | Share range (low–high) | 3–5 yr trend | Organic vs acquired | Basis (segment) |
|---|---|---|---|---|
HHI: {base 1} = {…}; {base 2} = {…}; assumptions: {…}. Entrants / exits: {…}
**What this changes:** {…}

## 3. Porter's Five Forces (intensity: Low / Moderate / High)
| Force | Rating | Direction over horizon | Key drivers and evidence [E#] |
|---|---|---|---|
| Threat of entrants | | | |
| Threat of substitutes | | | |
| Supplier power | | | |
| Customer power | | | |
| Rivalry | | | |
Consistency with ROIC − WACC: {…}
Strategic responses observed (vertical integration, JVs, consolidation): {…}
Force most likely to dominate in the horizon, and that scenario: {…}
**What this changes:** {…}

## 4. Economic moat
| Source | {TICKER} | Rival 1 | Rival 2 | Durability (finite date / indefinite) | Evidence [E#] |
|---|---|---|---|---|---|
| Intangible assets | | | | | |
| Switching costs | | | | | |
| Network effect | | | | | |
| Cost advantage | | | | | |
| Efficient scale | | | | | |
Moat is: {industry-wide / firm-specific / none}. **What this changes:** {…}

## 5. PESTLE (external influences on growth and share)
| Influence | Specific item | Direction (industry / company vs peers) | Moves growth, share, margin or risk | Timing | Rough pre-tax impact | K / U-R / U-I | Evidence [E#] |
|---|---|---|---|---|---|---|---|
| Political | | | | | | | |
| Economic | | | | | | | |
| Social | | | | | | | |
| Technological | | | | | | | |
| Legal | | | | | | | |
| Environmental | | | | | | | |
Innovation matrix placement (basic research / breakthrough / sustaining / disruptive): {…}
**What this changes:** {…}

## 6. Competitive position
| Metric | {TICKER} | Rival 1 | Rival 2 | Rival 3 |
|---|---|---|---|---|
| Organic share trend | | | | |
| Revenue growth | | | | |
| Operating margin | | | | |
| ROIC − WACC | | | | |
| Exposure to dominant force | | | | |
Strategy and whether evidence supports it: {…}

## 7. Data gaps (visible, never filled with guesses)
- {…}

## 8. Hand-offs
1. Candidate factors for HELP-E (forward event · zone · first-pass impact): {…}
2. Industry non-factors (and why): {…}
3. Peer set and reference classes: {…}
4. Forecast constraints (implied share check, margin vs forces, ROIC fade): {…}
5. Valuation inputs (spread, moat durability → premium/discount, terminal fade): {…}
6. Structural bear case for the red team (facts only): {…}
