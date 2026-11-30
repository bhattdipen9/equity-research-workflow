#!/usr/bin/env python3
"""
er_calc.py — deterministic calculation engine for the equity research workflow.

RULE: every number that appears in a research output (materiality, price target,
scenario return, decomposition, consensus statistics, DCF) must be produced by
this file (or by market_data.py), never by mental arithmetic. Each subcommand
prints a Markdown table plus a JSON block so results can be pasted into the
run folder and re-verified.

Frameworks implemented (from the Guidance folder, CFA Institute / AnalystSolutions
"Equity Analyst Skills"):
  materiality   EPIC "E" test / Magic Number                      [lessons 1.3-1.5]
  epic          EPIC scoring with all-four gate, T = E+P+I+C      [1.5-1.9, DRC exhibit 2]
  catalyst      4-test catalyst quality score (target mid/high teens of 20) [4.4]
  consensus     consensus quality: count, dispersion, staleness   [TIER 3.9]
  advice-target ADViCE template rows A-P (price target vs consensus) [ADViCE template card]
  waterfall     FaVeS decomposition: time / forecast / valuation effects [4.6]
  relpe-target  outside-view baseline vs inside-view relative-P/E target [3.6]
  relative-pe   historical relative P/E statistics (peak/trough/mean/z)  [3.6, SHARE "H"]
  scenarios     upside/base/downside targets, returns, skew, optional probabilities [TIER 1.5]
  ev-bridge     enterprise value -> equity value per diluted share
  dcf           FCFF DCF with terminal value share + WACC/g sensitivity grid [3.7]
  reverse-dcf   growth implied by the current price (what is priced in)
  base-rate     reference-class check: where a forecast sits vs history  [3.5]
  market-share  industry size (top-down vs bottom-up) and share ranges [CFA L1 Equities LM9]
  hhi           Herfindahl-Hirschman concentration, residual tail, merger delta [LM9 eq. 2]
  roic-spread   ROIC vs WACC per firm-year and capital-weighted industry [LM9 eq. 1]
  industry-growth  industry vs GDP growth: CAGR, elasticity, cycle class [LM9]
  key-data      front-page key data box: market cap (diluted), net debt, EV, yield, range
  estimates     estimates table: ours vs consensus by year, P/E, EV/EBITDA, EV/Sales
  mix-check     overview breakdowns (segments, product, geography...) add up to their totals
  news-coverage news sweep: independent groups, topic coverage, tiers, recency
  guidance-track   management's guidance record: hit/beat rate, surprise, bias
  capital-allocation  uses of cash, payout vs FCF, buyback price, deal entry multiples
  insider-summary  Form 4 activity: open-market buys vs sells, 10b5-1, cluster buying
  accounting-quality  cash conversion, accruals, SBC, adjusted-vs-GAAP EPS gap
  wacc          CAPM cost of equity and WACC (from the model of record's rf/beta/ERP)
  sotp          sum of the parts: segment EV, corporate cost, claims, discount -> per share

All functions are pure and covered by tests/test_er_calc.py.
"""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from dataclasses import dataclass, asdict
from typing import Iterable, Sequence


class InputError(ValueError):
    """Raised when inputs are economically invalid. Never silently 'fix' inputs."""


def _req(cond: bool, msg: str) -> None:
    if not cond:
        raise InputError(msg)


def pct(x: float | None, nd: int = 1) -> str:
    return "n/a" if x is None else f"{x * 100:.{nd}f}%"


def money(x: float | None, nd: int = 2) -> str:
    return "n/a" if x is None else f"{x:,.{nd}f}"


def md_table(headers: Sequence[str], rows: Iterable[Sequence]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# 1. Materiality / Magic Number  (EPIC "E")
# --------------------------------------------------------------------------- #
def materiality(eps: float, shares: float, threshold: float, tax_rate: float,
                revenue: float | None = None, operating_margin: float | None = None,
                incremental_margin: float | None = None) -> dict:
    """Work backwards from an EPS-change threshold to the pre-tax profit change
    ("Magic Number") and translate it into volume / price / expense tests.

    eps: base EPS the threshold applies to (state whether forward consensus or LTM).
    shares: diluted shares (same units as you want profit in, e.g. millions).
    threshold: e.g. 0.05 for 5%.
    incremental_margin: preferred for the volume test; falls back to operating margin
        (the course's simplification) and the output says which was used.
    """
    _req(eps > 0, "EPS must be positive for an EPS-based materiality test; "
                  "use a cash-flow or EBIT-based threshold for loss-makers.")
    _req(shares > 0, "shares must be > 0")
    _req(0 < threshold < 1, "threshold must be a fraction, e.g. 0.05")
    _req(0 <= tax_rate < 1, "tax_rate must be a fraction in [0,1)")
    d_eps = eps * threshold
    d_ni = d_eps * shares
    magic = d_ni / (1 - tax_rate)
    res = {
        "inputs": dict(eps=eps, shares=shares, threshold=threshold, tax_rate=tax_rate,
                       revenue=revenue, operating_margin=operating_margin,
                       incremental_margin=incremental_margin),
        "delta_eps": d_eps,
        "delta_net_income": d_ni,
        "magic_number_pretax": magic,
        "expense_test": magic,
    }
    m = incremental_margin if incremental_margin is not None else operating_margin
    if m is not None:
        _req(m > 0, "margin for the volume test must be > 0")
        res["volume_test_revenue"] = magic / m
        res["volume_margin_used"] = "incremental" if incremental_margin is not None else \
            "average operating (course simplification — prefer incremental)"
    if revenue is not None:
        _req(revenue > 0, "revenue must be > 0")
        res["price_test_pct_of_revenue"] = magic / revenue
        if m is not None:
            res["volume_test_pct_of_revenue"] = res["volume_test_revenue"] / revenue
    res["caveats"] = [
        "Price test assumes no associated cost and no volume response.",
        "Expense test assumes a one-off change; cost cuts are not a sustainable growth driver.",
        "EPS sensitivity is not stock-return sensitivity.",
    ]
    return res


def classify_item(pretax_impact: float, magic_number: float) -> str:
    return "MATERIAL" if abs(pretax_impact) >= magic_number else "NOT MATERIAL"


# --------------------------------------------------------------------------- #
# 2. EPIC scoring with gate
# --------------------------------------------------------------------------- #
@dataclass
class EpicRow:
    factor: str
    E: int
    P: int
    I: int
    C: int
    total: int = 0
    weighted: float = 0.0
    gate: str = ""
    failing: str = ""


def epic_rank(rows: list[dict], gate_min: int = 3, weights=(1.0, 1.0, 1.0, 1.0),
              max_critical: int = 4) -> list[EpicRow]:
    """Score 1-5 each (5 = strongly agree). A factor is CRITICAL only if every
    element >= gate_min (all four EPIC tests must pass); the sum never overrides a
    failing element. Ranked by weighted total, then E, then P."""
    out = []
    for r in rows:
        vals = [int(r[k]) for k in ("E", "P", "I", "C")]
        for k, v in zip("EPIC", vals):
            _req(1 <= v <= 5, f"{r.get('factor')}: {k} score {v} outside 1-5")
        er = EpicRow(r["factor"], *vals)
        er.total = sum(vals)
        er.weighted = round(sum(w * v for w, v in zip(weights, vals)), 2)
        fails = [k for k, v in zip("EPIC", vals) if v < gate_min]
        er.failing = ",".join(fails)
        er.gate = "PASS" if not fails else "FAIL"
        out.append(er)
    out.sort(key=lambda x: (x.gate == "PASS", x.weighted, x.E, x.P), reverse=True)
    n = 0
    for er in out:
        if er.gate == "PASS":
            n += 1
            er.gate = "CRITICAL" if n <= max_critical else "PASS-overflow (secondary list)"
        else:
            # Low probability but high materiality is a watch-list item [1.6]
            er.gate = "WATCH (low P, high E)" if er.E >= 4 and er.P < gate_min else \
                      f"DEPRIORITISE (fails {er.failing})"
    return out


# --------------------------------------------------------------------------- #
# 3. Catalyst quality score
# --------------------------------------------------------------------------- #
def catalyst_score(material: int, within_horizon: int, not_appreciated: int,
                   forecastable: int, timing_known: bool) -> dict:
    vals = [material, within_horizon, not_appreciated, forecastable]
    for v in vals:
        _req(1 <= v <= 5, "catalyst scores must be 1-5")
    t = sum(vals)
    grade = "HIGH" if t >= 17 else "MEDIUM" if t >= 14 else "LOW"
    if not timing_known:
        grade = "LOW (unknown timing => low-quality catalyst)"
    weak = [n for n, v in zip(["material", "within_horizon", "not_appreciated",
                               "forecastable"], vals) if v <= 3]
    return {"total_of_20": t, "grade": grade, "research_to_raise": weak}


# --------------------------------------------------------------------------- #
# 4. Consensus quality
# --------------------------------------------------------------------------- #
def consensus_quality(estimates: Sequence[float] | None = None, *, mean: float | None = None,
                      low: float | None = None, high: float | None = None,
                      n: int | None = None, trend: dict | None = None,
                      our_estimate: float | None = None, threshold: float = 0.05) -> dict:
    """Accepts either individual estimates or provider summary (mean/low/high/n).
    trend: {"current": x, "30daysAgo": y, "90daysAgo": z} revision trend."""
    res: dict = {}
    if estimates:
        est = [float(e) for e in estimates]
        n = len(est)
        mean = statistics.fmean(est)
        low, high = min(est), max(est)
        res["median"] = statistics.median(est)
        res["stdev"] = statistics.stdev(est) if n > 1 else 0.0
        res["cv"] = res["stdev"] / abs(mean) if mean else None
    _req(mean is not None, "need estimates or mean")
    res.update(n=n, mean=mean, low=low, high=high)
    flags = []
    if n is not None and n < 3:
        flags.append(f"THIN: only {n} estimate(s) — treat as a weak consensus proxy")
    if low is not None and high is not None and mean:
        spread = (high - low) / abs(mean)
        res["range_pct_of_mean"] = spread
        if spread > 0.20:
            flags.append(f"WIDE DISPERSION: high-low = {pct(spread)} of mean — "
                         "critical factor likely debated; learn the high and low bull/bear cases")
    if trend:
        cur = trend.get("current")
        for k in ("7daysAgo", "30daysAgo", "60daysAgo", "90daysAgo"):
            if trend.get(k):
                res[f"revision_vs_{k}"] = cur / trend[k] - 1
    if our_estimate is not None:
        diff = our_estimate / mean - 1
        res["our_vs_consensus"] = diff
        res["differentiated_forecast"] = abs(diff) >= threshold
        if abs(diff) >= threshold:
            flags.append("Our estimate differs materially: ASSUME WE ARE WRONG until "
                         "independent evidence substantiates it")
    res["flags"] = flags
    return res


# --------------------------------------------------------------------------- #
# 5. ADViCE template (rows A-P) and FaVeS waterfall
# --------------------------------------------------------------------------- #
def advice_target(price: float, cons_y1: float, cons_y2: float, analyst_y2: float,
                  market_mult_now: float, market_mult_future: float | None = None,
                  future_premium: float | None = None, threshold: float = 0.10) -> dict:
    """Implements the ADViCE template table. If future_premium is None the stock's
    current premium/discount to the market is held (row N = 0)."""
    for v, nm in [(price, "price"), (cons_y1, "cons_y1"), (cons_y2, "cons_y2"),
                  (analyst_y2, "analyst_y2"), (market_mult_now, "market_mult_now")]:
        _req(v > 0, f"{nm} must be > 0 (P/E-based template requires positive earnings)")
    A, B, D = price, cons_y1, market_mult_now
    C = A / B
    E = C / D - 1
    F = cons_y2
    G = F / B - 1
    H = analyst_y2
    J = H / F - 1
    K = market_mult_future if market_mult_future is not None else D
    L = E if future_premium is None else future_premium
    M = K * (1 + L)
    N = M / C - 1
    O = H * M
    P = O / A - 1
    rows = {"A_price": A, "B_cons_NTM_EPS_Y1": B, "C_current_multiple": C,
            "D_market_multiple": D, "E_premium_to_market": E, "F_cons_NTM_EPS_Y2": F,
            "G_cons_growth_time_passage": G, "H_analyst_NTM_EPS_Y2": H,
            "J_analyst_vs_cons_Y2": J, "K_market_multiple_future": K,
            "L_future_premium": L, "M_target_multiple": M,
            "N_target_vs_current_multiple": N, "O_price_target": O, "P_return": P}
    # Multiplicative attribution: (1+P) = (1+G)(1+J)(1+N)
    rows["check_product"] = (1 + G) * (1 + J) * (1 + N) - 1
    _req(abs(rows["check_product"] - P) < 1e-9, "internal decomposition mismatch")
    diff_f = abs(J) >= threshold
    diff_v = abs(N) >= threshold
    rows["verdict"] = (
        "DIFFERENTIATED on " + " & ".join(x for x, f in [("forecast (J)", diff_f),
                                                          ("valuation (N)", diff_v)] if f)
        if (diff_f or diff_v) else
        "NOT DIFFERENTIATED: J and N below threshold — return is time passage; no stock call")
    if diff_v and not diff_f:
        rows["warning"] = ("Valuation-only call: historically fails ~85% of the time unless a "
                           "forecast change or a cycle/life-cycle/transformation inflection "
                           "justifies the re-rating.")
    rows["threshold"] = threshold
    return rows


def waterfall(price: float, cons_y1: float, cons_y2: float, analyst_y2: float,
              target_multiple: float) -> dict:
    """Additive FaVeS waterfall in $ per share [4.6]:
    price -> + consensus time effect -> + analyst forecast effect -> + valuation effect = target."""
    _req(min(price, cons_y1, cons_y2, analyst_y2, target_multiple) > 0, "inputs must be > 0")
    cur_mult = price / cons_y1
    time_eff = (cons_y2 - cons_y1) * cur_mult
    fc_eff = (analyst_y2 - cons_y2) * cur_mult
    val_eff = (target_multiple - cur_mult) * analyst_y2
    target = price + time_eff + fc_eff + val_eff
    _req(abs(target - analyst_y2 * target_multiple) < 1e-6, "waterfall does not tie out")
    return {"price": price, "current_multiple": cur_mult, "time_passage_effect": time_eff,
            "forecast_effect": fc_eff, "valuation_effect": val_eff, "target": target,
            "upside": target / price - 1,
            "share_of_upside_from_time": time_eff / (target - price) if target != price else None}


# --------------------------------------------------------------------------- #
# 6. Relative P/E
# --------------------------------------------------------------------------- #
def relpe_target(baseline_eps: float, inside_eps: float, market_mult_now: float,
                 hist_relative: float, target_relative: float,
                 market_mult_mean: float | None = None, revert_band: float = 0.15) -> dict:
    """Outside view = run-rate EPS x market multiple x historical relative.
    Inside view = researched EPS x (future market multiple) x judged relative.
    The market multiple is mean-reverted only if it deviates more than revert_band
    from its 5-10y mean (analyst is not a strategist)."""
    _req(min(baseline_eps, inside_eps, market_mult_now, hist_relative, target_relative) > 0,
         "inputs must be > 0")
    mkt_future = market_mult_now
    note = "market multiple held flat"
    if market_mult_mean:
        dev = market_mult_now / market_mult_mean - 1
        if abs(dev) > revert_band:
            mkt_future = market_mult_mean
            note = f"market multiple {pct(dev)} from mean -> reverted to mean"
    outside = baseline_eps * market_mult_now * hist_relative
    inside_mult = mkt_future * target_relative
    inside = inside_eps * inside_mult
    return {"outside_view_target": outside, "inside_view_target": inside,
            "target_multiple": inside_mult, "future_market_multiple": mkt_future,
            "note": note, "inside_vs_outside": inside / outside - 1}


def relative_pe_stats(stock_pe: Sequence[float], market_pe: Sequence[float]) -> dict:
    _req(len(stock_pe) == len(market_pe) and len(stock_pe) >= 8,
         "need aligned series with >= 8 observations")
    rel = [s / m for s, m in zip(stock_pe, market_pe) if s > 0 and m > 0]
    _req(len(rel) >= 8, "too few valid (positive) observations")
    mu, sd = statistics.fmean(rel), statistics.stdev(rel)
    cur = rel[-1]
    srt = sorted(rel)
    pctile = sum(1 for x in srt if x <= cur) / len(srt)
    return {"n": len(rel), "current": cur, "mean": mu, "median": statistics.median(rel),
            "min": srt[0], "max": srt[-1], "stdev": sd, "z": (cur - mu) / sd if sd else 0.0,
            "percentile": pctile}


# --------------------------------------------------------------------------- #
# 7. Scenarios
# --------------------------------------------------------------------------- #
def scenarios(price: float, cases: list[dict], dividend: float = 0.0) -> dict:
    """cases: [{name, metric (EPS etc), multiple, prob?}] or [{name, target, prob?}].
    Requires downside, base, upside. Probabilities optional; if any given, all must be
    and sum to 1. Reports price return and total return (with dividend)."""
    _req(price > 0, "price must be > 0")
    names = {c["name"].lower() for c in cases}
    _req({"downside", "base", "upside"} <= names,
         "scenarios must include downside, base and upside (ENTER 'Revealing')")
    out = []
    probs = [c.get("prob") for c in cases]
    use_p = any(p is not None for p in probs)
    if use_p:
        _req(all(p is not None for p in probs), "give a probability for every case or none")
        _req(abs(sum(probs) - 1) < 1e-6, f"probabilities sum to {sum(probs)}, not 1")
    for c in cases:
        if "target" in c:
            t = float(c["target"])
        else:
            t = float(c["metric"]) * float(c["multiple"])
        out.append({"name": c["name"], "target": t, "price_return": t / price - 1,
                    "total_return": (t + dividend) / price - 1, "prob": c.get("prob"),
                    "metric": c.get("metric"), "multiple": c.get("multiple")})
    by = {o["name"].lower(): o for o in out}
    _req(by["downside"]["target"] <= by["base"]["target"] <= by["upside"]["target"],
         "targets must satisfy downside <= base <= upside")
    up = by["upside"]["target"] - price
    dn = price - by["downside"]["target"]
    res = {"price": price, "cases": out,
           "upside_to_downside_ratio": (up / dn) if dn > 0 else None,
           "note": "ratio = (upside target - price)/(price - downside target)"}
    if dn <= 0:
        res["warning"] = "Downside target >= price: downside case is not a downside."
    if use_p:
        ev = sum(o["target"] * o["prob"] for o in out)
        res["prob_weighted_target"] = ev
        res["prob_weighted_return"] = ev / price - 1
        res["prob_caveat"] = ("Probabilities are explicit judgements, not measurements; "
                              "a probability-weighted return is not a complete risk measure.")
    return res


# --------------------------------------------------------------------------- #
# 8. EV bridge, DCF, reverse DCF
# --------------------------------------------------------------------------- #
def ev_bridge(ev: float, debt: float, cash: float, diluted_shares: float,
              minorities: float = 0.0, preferred: float = 0.0, leases: float = 0.0,
              pension_deficit: float = 0.0, associates: float = 0.0,
              other_claims: float = 0.0) -> dict:
    _req(diluted_shares > 0, "diluted_shares must be > 0")
    equity = ev - debt - leases - minorities - preferred - pension_deficit - other_claims \
        + cash + associates
    return {"enterprise_value": ev, "equity_value": equity,
            "per_share": equity / diluted_shares,
            "bridge": dict(debt=-debt, leases=-leases, minorities=-minorities,
                           preferred=-preferred, pension_deficit=-pension_deficit,
                           other_claims=-other_claims, cash=cash, associates=associates)}


def dcf(fcff: Sequence[float], wacc: float, terminal_growth: float, net_debt: float,
        diluted_shares: float, mid_year: bool = True, other_claims: float = 0.0) -> dict:
    """FCFF DCF, Gordon terminal value on final-year FCFF*(1+g)."""
    _req(len(fcff) >= 3, "need at least 3 explicit forecast years")
    _req(wacc > terminal_growth, "WACC must exceed terminal growth")
    _req(terminal_growth <= 0.04, "terminal growth > 4% nominal exceeds long-run GDP — justify "
                                  "explicitly or lower it")
    _req(diluted_shares > 0, "shares must be > 0")
    off = 0.5 if mid_year else 1.0
    pv = [cf / (1 + wacc) ** (i + off) for i, cf in enumerate(fcff)]
    tv = fcff[-1] * (1 + terminal_growth) / (wacc - terminal_growth)
    pv_tv = tv / (1 + wacc) ** (len(fcff) - 1 + off)
    ev = sum(pv) + pv_tv
    eq = ev - net_debt - other_claims
    res = {"pv_explicit": sum(pv), "terminal_value": tv, "pv_terminal": pv_tv,
           "enterprise_value": ev, "tv_share_of_ev": pv_tv / ev,
           "equity_value": eq, "per_share": eq / diluted_shares,
           "implied_exit_ev_to_fcff": tv / fcff[-1],
           "assumptions": dict(wacc=wacc, terminal_growth=terminal_growth, mid_year=mid_year)}
    if res["tv_share_of_ev"] > 0.75:
        res["warning"] = "Terminal value > 75% of EV: value rests on the unforecastable; " \
                         "do not use DCF as the primary method."
    return res


def dcf_grid(fcff, wacc, g, net_debt, shares, dw=0.01, dg=0.005, **kw) -> dict:
    waccs = [wacc - dw, wacc, wacc + dw]
    gs = [g - dg, g, g + dg]
    grid = {}
    for w in waccs:
        for gg in gs:
            try:
                grid[f"wacc={w:.3f}|g={gg:.3f}"] = dcf(fcff, w, gg, net_debt, shares, **kw)["per_share"]
            except InputError as e:
                grid[f"wacc={w:.3f}|g={gg:.3f}"] = f"invalid: {e}"
    return grid


def reverse_dcf(price: float, diluted_shares: float, net_debt: float, fcff0: float,
                wacc: float, terminal_growth: float, years: int = 10) -> dict:
    """Solve the constant FCFF growth over `years` that equates DCF value to price.
    Answers: what growth is the market pricing in?"""
    _req(fcff0 > 0, "reverse DCF needs positive base FCFF")
    target_ev = price * diluted_shares + net_debt

    def value(gr):
        cfs = [fcff0 * (1 + gr) ** (i + 1) for i in range(years)]
        return dcf(cfs, wacc, terminal_growth, 0.0, 1.0)["enterprise_value"]

    lo, hi = -0.5, 1.0
    _req(value(lo) <= target_ev <= value(hi), "implied growth outside [-50%, 100%]")
    for _ in range(200):
        mid = (lo + hi) / 2
        if value(mid) < target_ev:
            lo = mid
        else:
            hi = mid
    return {"implied_fcff_cagr": (lo + hi) / 2, "years": years, "target_ev": target_ev,
            "assumptions": dict(wacc=wacc, terminal_growth=terminal_growth, fcff0=fcff0)}


# --------------------------------------------------------------------------- #
# 9. Reference-class (outside view) check
# --------------------------------------------------------------------------- #
def base_rate(forecast_growth: float, history: Sequence[float]) -> dict:
    """Where does our forecast growth sit vs. the company's (or peer set's) own
    historical growth distribution? Flags optimism bias."""
    _req(len(history) >= 5, "need >= 5 historical observations")
    h = sorted(history)
    pctile = sum(1 for x in h if x <= forecast_growth) / len(h)
    mu = statistics.fmean(h)
    res = {"forecast": forecast_growth, "hist_mean": mu, "hist_median": statistics.median(h),
           "hist_min": h[0], "hist_max": h[-1], "percentile_of_forecast": pctile}
    if pctile >= 0.9 or pctile <= 0.1:
        res["flag"] = ("Forecast is at an extreme of the reference class — requires an explicit, "
                       "evidenced reason (optimism/pessimism bias check)")
    return res


# --------------------------------------------------------------------------- #
# 10. Industry and competitive analysis  [CFA L1 2027 Equities LM9]
# --------------------------------------------------------------------------- #
def market_share(size_estimates: list[dict], participants: list[dict]) -> dict:
    """Industry size (top-down estimates) vs. bottom-up participant revenue, and each
    participant's market share as a RANGE across the size estimates (LM9: shares
    'should be interpreted as a range rather than a point estimate').

    size_estimates: [{"source": str, "value": float}]  (same currency, period, scope)
    participants:   [{"name": str, "revenue": float, "basis": str}]  -- revenue must be
        the SEGMENT revenue that matches the industry definition, never total company
        revenue when the firm operates in several industries (LM9 Woolworths/Coles).
    """
    _req(len(size_estimates) >= 1, "need at least one industry size estimate")
    _req(len(participants) >= 1, "need at least one participant")
    sizes = [float(s["value"]) for s in size_estimates]
    _req(all(v > 0 for v in sizes), "industry size estimates must be > 0")
    lo, hi = min(sizes), max(sizes)
    rows = []
    for p in participants:
        r = float(p["revenue"])
        _req(r >= 0, f"{p.get('name')}: revenue must be >= 0")
        _req(bool(str(p.get("basis", "")).strip()),
             f"{p.get('name')}: state the revenue basis (segment / product line) used")
        rows.append({"name": p["name"], "revenue": r, "basis": p["basis"],
                     "share_low_pct": 100 * r / hi, "share_high_pct": 100 * r / lo,
                     "share_mid_pct": 100 * r / statistics.median(sizes)})
    bottom_up = sum(x["revenue"] for x in rows)
    res = {"size_low": lo, "size_high": hi, "size_median": statistics.median(sizes),
           "size_spread_pct_of_median": (hi - lo) / statistics.median(sizes),
           "size_sources": [s["source"] for s in size_estimates],
           "bottom_up_sum": bottom_up,
           "coverage_of_median": bottom_up / statistics.median(sizes),
           "participants": rows, "flags": []}
    if bottom_up > lo * 1.0001:
        res["flags"].append("BOTTOM-UP EXCEEDS A TOP-DOWN ESTIMATE — scope mismatch (total vs. segment "
                            "revenue, geography or period). Fix the definitions before using shares.")
    if res["coverage_of_median"] < 0.5:
        res["flags"].append("FRAGMENTED / SEGMENTED — listed participants cover under half of the "
                            "industry; private and local firms dominate (LM9 beer example).")
    if len(sizes) == 1:
        res["flags"].append("SINGLE SIZE ESTIMATE — share is a point estimate; find a second source.")
    return res


def hhi(shares_pct: Sequence[float], residual_unit_pct: float | None = None,
        merge: tuple[int, int] | None = None, residual_firms: float | None = None) -> dict:
    """Herfindahl-Hirschman Index = sum of squared market shares in whole percent
    (LM9 eq. 2; monopoly = 10,000). Optional residual: the share not allocated to the
    named firms is split into equal firms of `residual_unit_pct` each (LM9 beer
    knowledge check); pass residual_firms to fix the tail count instead of deriving it
    (the curriculum states 90 firms although its rounded shares leave 35.4%). Optional merge=(i, j): zero-based indices of two named firms.
    Thresholds (LM9): >1,800 = highly concentrated in some jurisdictions; a deal that
    raises HHI by >100 there draws scrutiny."""
    s = [float(v) for v in shares_pct]
    _req(len(s) >= 1, "need at least one share")
    _req(all(0 <= v <= 100 for v in s), "shares must be whole percents in [0, 100] (50% = 50)")
    named = sum(s)
    _req(named <= 100.0001, f"named shares sum to {named:.2f}% (>100%)")
    resid = 100 - named
    n_resid = 0.0
    full = list(s)
    if residual_unit_pct is not None:
        _req(residual_unit_pct > 0, "residual unit share must be > 0")
        n_resid = resid / residual_unit_pct if residual_firms is None else float(residual_firms)
        _req(n_resid >= 0, "residual firm count must be >= 0")
        full_resid_hhi = n_resid * residual_unit_pct ** 2
    else:
        _req(residual_firms is None, "residual_firms needs residual_unit_pct")
        full_resid_hhi = 0.0

    def _h(vals):
        return sum(v * v for v in vals)

    h = _h(full) + full_resid_hhi
    res = {"inputs": {"shares_pct": s, "residual_unit_pct": residual_unit_pct, "merge": merge},
           "named_share_pct": named, "residual_pct": resid, "residual_firms": n_resid,
           "hhi": h, "equivalent_equal_firms": 10000 / h if h > 0 else None,
           "cr4_pct": sum(sorted(s, reverse=True)[:4]),
           "concentration": "HIGHLY CONCENTRATED (>1,800)" if h > 1800 else "not highly concentrated (<=1,800)",
           "flags": []}
    if residual_firms is not None and abs(named + n_resid * residual_unit_pct - 100) > 0.5:
        res["flags"].append(f"Named shares + tail ({named + n_resid * residual_unit_pct:.1f}%) do not sum "
                            "to 100% — rounding or scope mismatch; state it.")
    if residual_unit_pct is None and resid > 0.5:
        res["flags"].append(f"{resid:.1f}% of the market is unallocated and excluded — HHI is a lower "
                            "bound; pass --residual-unit to model the tail explicitly.")
    if merge is not None:
        i, j = merge
        _req(0 <= i < len(s) and 0 <= j < len(s) and i != j, "merge indices out of range")
        post = [v for k, v in enumerate(s) if k not in (i, j)] + [s[i] + s[j]]
        hp = _h(post) + full_resid_hhi
        res.update({"hhi_post_merger": hp, "delta_hhi": hp - h,
                    "merger_scrutiny_flag": hp > 1800 and (hp - h) > 100})
    return res


def wacc(*, rf: float, beta: float, erp: float, cost_of_debt: float, tax_rate: float,
         equity_value: float, debt: float, re: float | None = None, source: str = "") -> dict:
    """WACC from CAPM: Re = rf + beta x ERP; Rd after tax = Rd x (1 - t); market-value weights.
    With a model of record pass its rf, beta, ERP and Re (model_export.json inputs), so the
    research discounts at the same cost of equity as the model. A given Re must equal CAPM."""
    _req(equity_value > 0 and debt >= 0, "equity value must be > 0 and debt >= 0 (market values)")
    _req(0 <= tax_rate < 1, "tax rate must be in [0, 1)")
    capm = rf + beta * erp
    flags = []
    if re is not None and abs(re - capm) > 1e-6:
        flags.append(f"RE MISMATCH: given Re {re:.6f} is not rf + beta x ERP = {capm:.6f}")
    if cost_of_debt < rf:
        flags.append("COST OF DEBT BELOW RISK-FREE: check the yield (use the marginal pre-tax rate)")
    v = equity_value + debt
    rd_at = cost_of_debt * (1 - tax_rate)
    w = equity_value / v * capm + debt / v * rd_at
    return {"re": capm, "rd_pre_tax": cost_of_debt, "rd_after_tax": rd_at, "weight_equity": equity_value / v,
            "weight_debt": debt / v, "wacc": w, "flags": flags,
            "inputs": dict(rf=rf, beta=beta, erp=erp, tax_rate=tax_rate, equity_value=equity_value, debt=debt,
                           re_given=re, source=source)}


def roic_spread(rows: list[dict]) -> dict:
    """ROIC = NOPAT / average invested capital (LM9 eq. 1); excess return = ROIC - WACC,
    also shown as ROIC/WACC. rows: [{"name","year","wacc", and either "nopat" or
    "ebit"+"tax_rate", "ic_begin","ic_end"}]. Aggregates per year as sum(NOPAT) /
    sum(avg IC) (capital-weighted industry ROIC) and reports cross-firm dispersion."""
    _req(len(rows) >= 1, "need at least one firm-year")
    out, by_year = [], {}
    for r in rows:
        if "nopat" in r:
            nopat = float(r["nopat"])
        else:
            _req("ebit" in r and "tax_rate" in r, f"{r.get('name')}: give nopat, or ebit and tax_rate")
            _req(0 <= float(r["tax_rate"]) < 1, "tax_rate must be a fraction")
            nopat = float(r["ebit"]) * (1 - float(r["tax_rate"]))
        ic = (float(r["ic_begin"]) + float(r["ic_end"])) / 2
        _req(ic > 0, f"{r.get('name')} {r.get('year')}: average invested capital must be > 0")
        w = float(r["wacc"])
        _req(0 < w < 1, "wacc must be a fraction, e.g. 0.09")
        roic = nopat / ic
        out.append({"name": r["name"], "year": r["year"], "nopat": nopat, "avg_invested_capital": ic,
                    "roic": roic, "wacc": w, "spread": roic - w, "roic_to_wacc": roic / w})
        y = by_year.setdefault(str(r["year"]), {"nopat": 0.0, "ic": 0.0, "wacc_x_ic": 0.0, "roics": []})
        y["nopat"] += nopat; y["ic"] += ic; y["wacc_x_ic"] += w * ic; y["roics"].append(roic)
    agg = {}
    for y, v in sorted(by_year.items()):
        roic = v["nopat"] / v["ic"]; w = v["wacc_x_ic"] / v["ic"]
        agg[y] = {"industry_roic": roic, "ic_weighted_wacc": w, "spread": roic - w,
                  "roic_to_wacc": roic / w, "n_firms": len(v["roics"]),
                  "roic_min": min(v["roics"]), "roic_max": max(v["roics"])}
    spreads = [v["spread"] for v in agg.values()]
    res = {"firm_years": out, "industry_by_year": agg,
           "years_value_creating": sum(1 for s in spreads if s > 0), "years": len(spreads),
           "mean_spread": statistics.fmean(spreads)}
    res["read"] = ("Industry earned above its cost of capital in "
                   f"{res['years_value_creating']}/{res['years']} years. Compare with the Five Forces "
                   "ratings: intense forces + sustained positive spread needs a firm-level moat explanation.")
    return res


def industry_growth(industry: Sequence[float], gdp: Sequence[float], *,
                    growth_margin: float = 0.02, cyclical_beta: float = 1.5,
                    defensive_beta: float = 0.5) -> dict:
    """Industry growth vs. the economy over a cycle (LM9 'industry growth characteristics').
    industry, gdp: aligned annual LEVEL series (same currency basis, nominal or real for
    both), oldest -> newest, >= 6 points. Reports CAGRs, relative growth, the elasticity
    (OLS beta of industry growth on GDP growth), volatility ratio, correlation, and years
    the industry fell while GDP rose. The classification is a HOUSE HEURISTIC with stated
    thresholds — the curriculum defines the categories, not the cut-offs."""
    a, g = [float(v) for v in industry], [float(v) for v in gdp]
    _req(len(a) == len(g) and len(a) >= 6, "need aligned level series with >= 6 points")
    _req(all(v > 0 for v in a + g), "levels must be > 0")
    n = len(a) - 1
    ia = [a[k + 1] / a[k] - 1 for k in range(n)]
    ig = [g[k + 1] / g[k] - 1 for k in range(n)]
    cagr_i = (a[-1] / a[0]) ** (1 / n) - 1
    cagr_g = (g[-1] / g[0]) ** (1 / n) - 1
    mi, mg = statistics.fmean(ia), statistics.fmean(ig)
    cov = sum((x - mi) * (y - mg) for x, y in zip(ia, ig)) / (n - 1)
    vg = statistics.variance(ig)
    beta = cov / vg if vg > 0 else None
    sd_i, sd_g = statistics.stdev(ia), statistics.stdev(ig)
    corr = cov / (sd_i * sd_g) if sd_i > 0 and sd_g > 0 else None
    res = {"periods": n, "industry_cagr": cagr_i, "gdp_cagr": cagr_g, "relative_cagr": cagr_i - cagr_g,
           "elasticity_beta": beta, "correlation": corr, "volatility_ratio": sd_i / sd_g if sd_g > 0 else None,
           "years_industry_down_gdp_up": sum(1 for x, y in zip(ia, ig) if x < 0 < y),
           "industry_growth": ia, "gdp_growth": ig,
           "thresholds": dict(growth_margin=growth_margin, cyclical_beta=cyclical_beta,
                              defensive_beta=defensive_beta)}
    if cagr_i - cagr_g >= growth_margin and (corr is None or corr < 0.5):
        c = "GROWTH (above-trend, little cycle sensitivity)"
    elif beta is not None and beta >= cyclical_beta:
        c = "CYCLICAL (amplifies the economy)"
    elif beta is not None and beta <= defensive_beta and res["volatility_ratio"] <= 1.5:
        c = "DEFENSIVE (muted cycle sensitivity)"
    elif cagr_i - cagr_g <= -growth_margin:
        c = "MATURE / DECLINING (below the economy)"
    else:
        c = "MATURE (grows near the economy)"
    res["indicative_class"] = c
    if n < 8:
        res["flag"] = "SHORT SERIES — fewer than 8 growth years rarely spans a full cycle; label as indicative."
    return res


# --------------------------------------------------------------------------- #
# 11. Front-page exhibits: key data box and estimates table  [full report §2-3]
# --------------------------------------------------------------------------- #
def key_data(price: float, diluted_shares: float, debt: float, cash: float,
             high_52w: float, low_52w: float, *, adv_shares: float | None = None,
             dividend_annual: float | None = None, other_claims: float = 0.0) -> dict:
    """Key data box. Market cap = price x DILUTED shares; net debt = debt (incl. leases if
    the report's EV definition includes them) - cash & investments; EV = market cap + net
    debt + other claims (minorities, preferred, pension deficit). Units: shares and money
    in the same scale (e.g. millions)."""
    _req(price > 0 and diluted_shares > 0, "price and diluted shares must be > 0")
    _req(debt >= 0 and cash >= 0, "debt and cash must be >= 0")
    _req(0 < low_52w <= high_52w, "52-week low must be > 0 and <= high")
    mcap = price * diluted_shares
    nd = debt - cash
    res = {"inputs": dict(price=price, diluted_shares=diluted_shares, debt=debt, cash=cash,
                          high_52w=high_52w, low_52w=low_52w, adv_shares=adv_shares,
                          dividend_annual=dividend_annual, other_claims=other_claims),
           "market_cap": mcap, "net_debt": nd, "enterprise_value": mcap + nd + other_claims,
           "net_debt_to_market_cap": nd / mcap,
           "pct_below_52w_high": 1 - price / high_52w, "pct_above_52w_low": price / low_52w - 1,
           "flags": []}
    if dividend_annual is not None:
        _req(dividend_annual >= 0, "dividend must be >= 0")
        res["dividend_yield"] = dividend_annual / price
    if adv_shares is not None:
        _req(adv_shares > 0, "average volume must be > 0")
        res["adv_value"] = adv_shares * price
        res["adv_pct_of_shares"] = adv_shares / diluted_shares
    if not (low_52w <= price <= high_52w):
        res["flags"].append("PRICE OUTSIDE 52-WEEK RANGE — stale range or wrong price date.")
    return res


def estimates_table(price: float, ev: float, years: list[dict]) -> dict:
    """Estimates table: ours vs consensus by year with multiples on both.
    years: [{"label": "FY2027E", "ours": {"revenue","ebitda","eps"}, "consensus": {...}}];
    any metric may be omitted or null (reported as a gap, never filled). Multiples:
    P/E = price / EPS; EV/EBITDA and EV/Sales use the CURRENT EV for every year (state it)."""
    _req(price > 0 and ev > 0, "price and EV must be > 0")
    _req(len(years) >= 1, "need at least one year")
    rows, gaps = [], []
    for y in years:
        r = {"label": y["label"]}
        for side in ("ours", "consensus"):
            d = y.get(side) or {}
            for m in ("revenue", "ebitda", "eps"):
                v = d.get(m)
                r[f"{m}_{side}"] = v
                if v is None:
                    gaps.append(f"{y['label']} {side} {m}")
            eps, ebitda, rev = d.get("eps"), d.get("ebitda"), d.get("revenue")
            r[f"pe_{side}"] = price / eps if eps and eps > 0 else None
            r[f"ev_ebitda_{side}"] = ev / ebitda if ebitda and ebitda > 0 else None
            r[f"ev_sales_{side}"] = ev / rev if rev and rev > 0 else None
        for m in ("revenue", "ebitda", "eps"):
            o, c = r[f"{m}_ours"], r[f"{m}_consensus"]
            r[f"{m}_diff"] = (o / c - 1) if (o is not None and c not in (None, 0)) else None
        rows.append(r)
    res = {"price": price, "ev": ev, "multiples_basis": "current price and current EV for every year",
           "years": rows, "gaps": gaps}
    if sum(1 for r in rows if r["eps_ours"] is not None) < 2:
        res["flag"] = "FEWER THAN 2 FORECAST YEARS — a full report shows 2-3 years of estimates."
    return res


# --------------------------------------------------------------------------- #
# 12. Company overview: mix tables and the news sweep  [full report §5]
# --------------------------------------------------------------------------- #
NEWS_TOPICS = ("deals", "customers_contracts", "management", "legal_regulatory", "operations")
NEWS_TIERS = {1: "filing / regulator", 2: "company release or presentation", 3: "wire service / major outlet",
              4: "trade press / industry body", 5: "other media"}


def mix_check(tables: list[dict]) -> dict:
    """Every breakdown in the overview (segments, product, end market, geography,
    customers) must add up to its stated total — this catches a missing segment, a
    total-vs-segment mix-up and a period mismatch. tables: [{"name", "period", "unit":
    "value"|"pct", "total" (value tables), "rows": [{"name","value"}], "reconciling":
    [{"name","value"}] (eliminations / corporate / other), "source", "tolerance"}]."""
    _req(len(tables) >= 1, "need at least one table")
    out, ok_all = [], True
    for t in tables:
        unit = t.get("unit", "value")
        _req(unit in ("value", "pct"), f"{t.get('name')}: unit must be 'value' or 'pct'")
        _req(len(t.get("rows", [])) >= 2, f"{t.get('name')}: a breakdown needs at least two rows")
        _req(bool(str(t.get("period", "")).strip()) and bool(str(t.get("source", "")).strip()),
             f"{t.get('name')}: state the period and the source")
        rows = [float(r["value"]) for r in t["rows"]]
        _req(all(v >= 0 for v in rows), f"{t.get('name')}: negative rows belong in 'reconciling'")
        recon = sum(float(r["value"]) for r in t.get("reconciling", []))
        total = 100.0 if unit == "pct" else float(t["total"])
        _req(total > 0, f"{t.get('name')}: total must be > 0")
        tol = float(t.get("tolerance", 0.5 if unit == "pct" else 0.005))
        s = sum(rows) + recon
        diff = s - total
        ok = abs(diff) <= (tol if unit == "pct" else tol * total)
        ok_all &= ok
        out.append({"name": t["name"], "period": t["period"], "unit": unit, "total": total, "sum": s,
                    "difference": diff, "tolerance": tol, "status": "PASS" if ok else "FAIL",
                    "shares_pct": {r["name"]: (100 * float(r["value"]) / total if unit == "value"
                                               else float(r["value"])) for r in t["rows"]},
                    "source": t["source"]})
    return {"tables": out, "verdict": "PASS" if ok_all else "FAIL"}


def news_coverage(items: list[dict], as_of: str, window_days: int = 365, min_groups: int = 8,
                  none_found: Sequence[str] = ()) -> dict:
    """News sweep quality: counts INDEPENDENT groups (syndicated copies of one story count
    once), checks every required topic is covered or explicitly declared 'searched, none
    found', and flags stale items and over-reliance on low tiers or the company's own
    releases. items: rows of 01_data/news_log.csv (id, date_published, outlet, tier, topic,
    headline, url, independence_group)."""
    import datetime as _dt
    asof = _dt.date.fromisoformat(as_of)
    _req(len(items) >= 1, "news log is empty")
    groups, topics, tiers, stale, bad = {}, {}, {}, [], []
    for it in items:
        try:
            d = _dt.date.fromisoformat(str(it["date_published"])[:10])
            tier = int(it["tier"])
        except (KeyError, ValueError):
            bad.append(it.get("id", "?"))
            continue
        top = str(it.get("topic", "")).strip()
        if tier not in NEWS_TIERS or top not in NEWS_TOPICS or not str(it.get("url", "")).strip():
            bad.append(it.get("id", "?"))
            continue
        if (asof - d).days > window_days or d > asof:
            stale.append(it.get("id"))
            continue
        g = str(it.get("independence_group", "")).strip() or it.get("id")
        groups.setdefault(g, {"tier": tier, "topics": set()})
        groups[g]["tier"] = min(groups[g]["tier"], tier)
        groups[g]["topics"].add(top)
        topics.setdefault(top, set()).add(g)
    for g in groups.values():
        tiers[g["tier"]] = tiers.get(g["tier"], 0) + 1
    nf = [t for t in none_found if t]
    _req(all(t in NEWS_TOPICS for t in nf), f"none_found topics must be among {NEWS_TOPICS}")
    missing = [t for t in NEWS_TOPICS if t not in topics and t not in nf]
    n = len(groups)
    res = {"as_of": as_of, "window_days": window_days, "items": len(items), "independent_groups": n,
           "min_groups": min_groups,
           "groups_by_topic": {t: len(topics.get(t, ())) for t in NEWS_TOPICS},
           "declared_none_found": nf, "topics_missing": missing,
           "groups_by_tier": {NEWS_TIERS[k]: v for k, v in sorted(tiers.items())},
           "stale_or_future_items": stale, "invalid_items": bad, "flags": []}
    if bad:
        res["flags"].append(f"INVALID ROWS {bad}: need a date, tier 1-5, a topic from {NEWS_TOPICS} and a URL.")
    if n and tiers.get(2, 0) / n > 0.5:
        res["flags"].append("MOSTLY COMPANY RELEASES — over half the groups are the company's own words.")
    if n and (tiers.get(4, 0) + tiers.get(5, 0)) / n > 0.5:
        res["flags"].append("MOSTLY LOW-TIER SOURCES — find filings, wires or major outlets.")
    res["verdict"] = "PASS" if (n >= min_groups and not missing and not bad) else "FAIL"
    if n < min_groups:
        res["flags"].append(f"ONLY {n} INDEPENDENT GROUPS (< {min_groups}). If the company is thinly covered, "
                            "lower --min-groups and say so in 01_company.md; never pad with weak sources.")
    return res


# --------------------------------------------------------------------------- #
# 13. Management and governance  [full report §13]
# --------------------------------------------------------------------------- #
def guidance_track(rows: list[dict]) -> dict:
    """Management's guidance record. rows: [{"period","metric","kind": "initial"|"update",
    "low","high","actual"}]. Scores each guide against the reported actual: below / within /
    above the range and the surprise vs the midpoint. Summary on INITIAL guides (the ones
    that set expectations): hit rate (actual >= low), beat rate (actual > high), mean
    surprise, and a read of the guider's bias. Revisions = updates vs the initial guide."""
    _req(len(rows) >= 1, "need at least one guidance row")
    out = []
    for r in rows:
        lo, hi, act = float(r["low"]), float(r["high"]), r.get("actual")
        _req(lo <= hi, f"{r.get('period')}: low must be <= high")
        kind = r.get("kind", "initial")
        _req(kind in ("initial", "update"), "kind must be 'initial' or 'update'")
        mid = (lo + hi) / 2
        row = {"period": r["period"], "metric": r["metric"], "kind": kind, "low": lo, "high": hi, "mid": mid,
               "actual": act}
        if act is not None:
            a = float(act)
            row["position"] = "below" if a < lo else ("above" if a > hi else "within")
            row["surprise_vs_mid"] = a / mid - 1 if mid else None
        out.append(row)
    init = [r for r in out if r["kind"] == "initial" and r["actual"] is not None]
    res = {"rows": out, "n_initial_scored": len(init)}
    if init:
        res["hit_rate"] = sum(1 for r in init if r["position"] != "below") / len(init)
        res["beat_rate"] = sum(1 for r in init if r["position"] == "above") / len(init)
        res["mean_surprise_vs_mid"] = statistics.fmean(r["surprise_vs_mid"] for r in init)
        if res["hit_rate"] < 0.5 or res["mean_surprise_vs_mid"] < -0.02:
            res["read"] = "OPTIMISTIC GUIDER — initial guides are usually missed; discount new guidance."
        elif res["beat_rate"] >= 0.7 and res["mean_surprise_vs_mid"] > 0.02:
            res["read"] = "CONSERVATIVE GUIDER — guides are usually beaten; consensus above guide may be normal."
        else:
            res["read"] = "ACCURATE GUIDER — actuals land near the guided range."
    revs = {}
    for r in out:
        key = (r["period"], r["metric"])
        revs.setdefault(key, []).append(r)
    raised = lowered = 0
    for lst in revs.values():
        first = next((x for x in lst if x["kind"] == "initial"), None)
        if first:
            for u in (x for x in lst if x["kind"] == "update"):
                raised += u["mid"] > first["mid"]
                lowered += u["mid"] < first["mid"]
    res["updates_raised"], res["updates_lowered"] = raised, lowered
    if len(init) < 4:
        res["flag"] = "FEWER THAN 4 SCORED INITIAL GUIDES — the record is indicative only."
    return res


def capital_allocation(years: list[dict], current_price: float, deals: list[dict] | None = None) -> dict:
    """Where the cash went and how well. years: [{"year","cfo","capex","acquisitions",
    "divestitures","buybacks","buyback_shares" (optional, same scale as shares),"dividends"}]
    with outflows as POSITIVE amounts. deals: [{"name","year","price","ebitda_at_deal",
    "ebit_latest" (optional, pre-tax profit the deal now earns)}]."""
    _req(len(years) >= 1, "need at least one year")
    _req(current_price > 0, "current price must be > 0")
    tot = {k: sum(float(y.get(k) or 0) for y in years)
           for k in ("cfo", "capex", "acquisitions", "divestitures", "buybacks", "dividends")}
    _req(tot["cfo"] > 0, "cumulative CFO must be > 0")
    fcf = tot["cfo"] - tot["capex"]
    res = {"years": [y["year"] for y in years], "cumulative": tot, "cumulative_fcf": fcf,
           "uses_pct_of_cfo": {k: tot[k] / tot["cfo"] for k in ("capex", "acquisitions", "buybacks", "dividends")},
           "net_acquisitions": tot["acquisitions"] - tot["divestitures"],
           "shareholder_payout_pct_of_fcf": (tot["buybacks"] + tot["dividends"]) / fcf if fcf > 0 else None,
           "flags": []}
    sh = sum(float(y.get("buyback_shares") or 0) for y in years if y.get("buyback_shares"))
    spent = sum(float(y.get("buybacks") or 0) for y in years if y.get("buyback_shares"))
    if sh > 0:
        res["avg_buyback_price"] = spent / sh
        res["buyback_return_to_date"] = current_price / res["avg_buyback_price"] - 1
        if res["buyback_return_to_date"] < 0:
            res["flags"].append("BUYBACKS UNDER WATER — shares were repurchased above today's price.")
    if fcf > 0 and (tot["buybacks"] + tot["dividends"] + res["net_acquisitions"]) > fcf * 1.1:
        res["flags"].append("SPENDING ABOVE FCF — payouts plus net acquisitions exceeded free cash flow "
                            "(funded by debt or cash).")
    if res["net_acquisitions"] / tot["cfo"] > 0.5:
        res["flags"].append("ACQUISITIVE — net M&A exceeds half of operating cash flow; deal returns decide value.")
    dl = []
    for d in deals or []:
        p = float(d["price"])
        _req(p > 0, f"{d.get('name')}: price must be > 0")
        row = {"name": d["name"], "year": d["year"], "price": p}
        if d.get("ebitda_at_deal"):
            row["entry_ev_ebitda"] = p / float(d["ebitda_at_deal"])
        if d.get("ebit_latest") is not None:
            row["pretax_return_on_price"] = float(d["ebit_latest"]) / p
        dl.append(row)
    res["deals"] = dl
    return res


def insider_summary(rows: list[dict], as_of: str, window_days: int = 365) -> dict:
    """Insider (Form 4) activity in the window. rows: [{"date","name","role","type":
    BUY|SELL|GIFT|EXERCISE|OTHER,"shares","price","plan" (Y if under a 10b5-1 plan)}].
    Open-market buys carry the most signal; planned sales the least."""
    import datetime as _dt
    asof = _dt.date.fromisoformat(as_of)
    buys = sells = 0.0
    nb = ns = planned = 0
    buyers, sellers, buy_dates, top_sell = set(), set(), [], []
    for r in rows:
        d = _dt.date.fromisoformat(str(r["date"])[:10])
        if not (0 <= (asof - d).days <= window_days):
            continue
        t = str(r["type"]).upper()
        _req(t in ("BUY", "SELL", "GIFT", "EXERCISE", "OTHER"), f"unknown type {t}")
        val = float(r.get("shares") or 0) * float(r.get("price") or 0)
        if t == "BUY":
            buys += val; nb += 1; buyers.add(r["name"]); buy_dates.append((d, r["name"]))
        elif t == "SELL":
            sells += val; ns += 1; sellers.add(r["name"])
            planned += str(r.get("plan", "")).upper().startswith("Y")
            if any(k in str(r.get("role", "")).upper() for k in ("CEO", "CFO", "CHIEF EXECUTIVE", "CHIEF FINANCIAL")):
                top_sell.append(r["name"])
    res = {"as_of": as_of, "window_days": window_days, "open_market_buys": nb, "buy_value": buys,
           "distinct_buyers": len(buyers), "sells": ns, "sell_value": sells, "distinct_sellers": len(sellers),
           "sells_under_10b5_1": planned, "net_value": buys - sells, "flags": []}
    buy_dates.sort()
    for i, (d0, _) in enumerate(buy_dates):
        names = {n for d, n in buy_dates[i:] if (d - d0).days <= 30}
        if len(names) >= 3:
            res["flags"].append("CLUSTER BUYING — 3+ insiders bought within 30 days (the strongest insider signal).")
            break
    if top_sell:
        res["flags"].append(f"CEO/CFO SELLING ({', '.join(sorted(set(top_sell)))}) — check plan status and the "
                            "share of holdings sold.")
    return res


def accounting_quality(facts_rows: list[dict], adj_eps: dict | None = None) -> dict:
    """Earnings-quality screens from SEC annual facts (01_data/facts_*_annual.csv): cash
    conversion (CFO / net income), accruals ((NI - CFO) / revenue), SBC as % of revenue,
    and, if adjusted EPS is given by year, the adjusted-vs-GAAP EPS gap. Facts net income
    includes discontinued operations; the output says so."""
    rows = []
    for r in facts_rows:
        try:
            y = str(r["period_end"])[:4]
            ni, cfo, rev = float(r["net_income"]), float(r["cfo"]), float(r["revenue"])
        except (KeyError, ValueError, TypeError):
            continue
        sbc = float(r["sbc"]) if r.get("sbc") not in (None, "") else None
        row = {"year": y, "cfo_to_ni": cfo / ni if ni > 0 else None, "accruals_to_revenue": (ni - cfo) / rev,
               "sbc_pct_revenue": sbc / rev if sbc is not None else None}
        eps = r.get("eps_diluted")
        if adj_eps and y in adj_eps and eps not in (None, ""):
            g = float(eps)
            row["adj_eps"], row["gaap_eps"] = float(adj_eps[y]), g
            row["adj_to_gaap_gap"] = float(adj_eps[y]) / g - 1 if g > 0 else None
        rows.append(row)
    _req(len(rows) >= 2, "need at least two fiscal years with net income, CFO and revenue")
    rows.sort(key=lambda x: x["year"])
    last3 = rows[-3:]
    res = {"years": rows, "basis": "net income incl. discontinued operations (SEC facts)", "flags": []}
    low = [r["year"] for r in last3 if r["cfo_to_ni"] is not None and r["cfo_to_ni"] < 0.8]
    if len(low) >= 2:
        res["flags"].append(f"WEAK CASH CONVERSION — CFO below 80% of net income in {low}.")
    if any((r["sbc_pct_revenue"] or 0) > 0.05 for r in last3):
        res["flags"].append("HIGH SBC — above 5% of revenue; treat as a real cost.")
    gaps = [r.get("adj_to_gaap_gap") for r in last3 if r.get("adj_to_gaap_gap") is not None]
    if gaps and gaps[-1] > 0.2:
        res["flags"].append(f"LARGE NON-GAAP GAP — adjusted EPS {gaps[-1]:.0%} above GAAP in the latest year"
                            + (" and widening." if len(gaps) >= 2 and gaps[-1] > gaps[0] else "."))
    return res


# --------------------------------------------------------------------------- #
# 14. Sum of the parts  [valuation, SHARE "S"]
# --------------------------------------------------------------------------- #
def sotp(segments: list[dict], *, net_debt: float, shares: float, price: float,
         corporate: dict | None = None, other_claims: list[dict] | None = None,
         investments: list[dict] | None = None, group_metric: float | None = None,
         discount: float = 0.0, discount_rationale: str = "", tolerance: float = 0.01) -> dict:
    """Sum-of-the-parts enterprise value -> equity value per share.

    segments: [{"name","metric" (e.g. "EBITDA FY2027E"),"value","multiple","low","high",
                "peers" (who the multiple comes from)}] — EV multiples on EV metrics only.
    corporate: {"value": <unallocated cost, NEGATIVE>, "multiple": <x>} — capitalised so the
               segments are not valued gross of the head-office cost (a common SOTP error).
    other_claims: [{"name","value"}] deducted from EV besides net debt (NCI, pension deficit,
               earn-outs, leases if excluded from the metric). investments: [{"name","value"}] added.
    group_metric: the consolidated metric on the same basis; segments + corporate must equal it
               within `tolerance`, or the parts don't add up to the company.
    discount: a holding-company / conglomerate discount applied to gross EV (needs a rationale)."""
    _req(len(segments) >= 2, "SOTP needs at least two segments")
    _req(shares > 0 and price > 0, "shares and price must be > 0")
    _req(0 <= discount < 0.5, "discount must be a fraction in [0, 0.5)")
    _req(discount == 0 or discount_rationale.strip(), "a SOTP discount needs a stated rationale")
    metric_names = {s.get("metric") for s in segments}
    rows, ev_lo, ev_hi = [], 0.0, 0.0
    for sg in segments:
        v, m = float(sg["value"]), float(sg["multiple"])
        _req(m > 0, f"{sg.get('name')}: multiple must be > 0")
        _req(bool(str(sg.get("peers", "")).strip()), f"{sg.get('name')}: state where the multiple comes from")
        lo, hi = float(sg.get("low", m)), float(sg.get("high", m))
        _req(lo <= m <= hi, f"{sg.get('name')}: multiple must lie within its low-high range")
        rows.append({"name": sg["name"], "metric": sg.get("metric"), "value": v, "multiple": m,
                     "ev": v * m, "ev_low": v * lo, "ev_high": v * hi, "peers": sg["peers"]})
        ev_lo += v * lo
        ev_hi += v * hi
    gross = sum(r["ev"] for r in rows)
    corp_ev = 0.0
    if corporate:
        cv, cm = float(corporate["value"]), float(corporate["multiple"])
        _req(cv <= 0, "corporate cost value must be negative (a cost)")
        corp_ev = cv * cm
    claims = sum(float(c["value"]) for c in (other_claims or []))
    inv = sum(float(i["value"]) for i in (investments or []))
    disc = discount * (gross + corp_ev)
    ev = gross + corp_ev - disc
    eq = ev - net_debt - claims + inv
    per_share = eq / shares
    eq_lo = (ev_lo + corp_ev) * (1 - discount) - net_debt - claims + inv
    eq_hi = (ev_hi + corp_ev) * (1 - discount) - net_debt - claims + inv
    for r in rows:
        r["pct_of_gross_ev"] = r["ev"] / gross
        r["per_share"] = r["ev"] / shares                  # gross; the discount is its own bridge step
    seg_metric = sum(r["value"] for r in rows) + (float(corporate["value"]) if corporate else 0.0)
    res = {"segments": rows, "gross_segment_ev": gross, "corporate_ev": corp_ev, "discount": discount,
           "discount_amount": disc, "discount_rationale": discount_rationale, "enterprise_value": ev,
           "net_debt": net_debt, "other_claims": claims, "investments": inv, "equity_value": eq,
           "shares": shares, "per_share": per_share, "per_share_low": eq_lo / shares,
           "per_share_high": eq_hi / shares, "price": price, "upside": per_share / price - 1,
           "implied_group_multiple": ev / seg_metric if seg_metric > 0 else None,
           "bridge_per_share": {"segments": gross / shares,
                                "corporate": corp_ev / shares,
                                "discount": -disc / shares,
                                "net_debt": -net_debt / shares, "other_claims": -claims / shares,
                                "investments": inv / shares},
           "flags": []}
    if len(metric_names) > 1:
        res["flags"].append(f"MIXED METRICS {sorted(map(str, metric_names))} — state why each segment uses its "
                            "metric and keep the same period.")
    if corporate is None:
        res["flags"].append("NO CORPORATE COSTS — segments look valued before head-office cost; add the "
                            "unallocated cost or state that segment profit is after it.")
    if group_metric is not None:
        res["group_metric"] = group_metric
        res["parts_vs_group"] = seg_metric / group_metric - 1 if group_metric else None
        if group_metric and abs(seg_metric / group_metric - 1) > tolerance:
            res["flags"].append(f"PARTS DON'T ADD UP — segments + corporate = {seg_metric:,.1f} vs group "
                                f"{group_metric:,.1f}; reconcile before using the SOTP.")
    return res


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
_SAVE: str | None = None


def _emit(title: str, obj) -> None:
    def conv(o):
        if hasattr(o, "__dataclass_fields__"):
            return asdict(o)
        raise TypeError(str(type(o)))
    print(f"### {title}\n")
    if isinstance(obj, dict):
        rows = []
        for k, v in obj.items():
            if isinstance(v, float):
                v = f"{v:,.4f}"
            rows.append((k, v if not isinstance(v, (dict, list)) else json.dumps(v, default=conv)))
        print(md_table(["item", "value"], rows))
    elif isinstance(obj, list) and obj and hasattr(obj[0], "__dataclass_fields__"):
        print(md_table(["factor", "E", "P", "I", "C", "T", "weighted", "status"],
                       [(r.factor, r.E, r.P, r.I, r.C, r.total, r.weighted, r.gate) for r in obj]))
    print("\n```json\n" + json.dumps(obj, default=conv, indent=2) + "\n```")
    if _SAVE:
        import os
        os.makedirs(os.path.dirname(os.path.abspath(_SAVE)), exist_ok=True)
        with open(_SAVE, "w") as fh:
            json.dump({"calc": title, "result": obj}, fh, default=conv, indent=2)
        print(f"\nsaved -> {_SAVE}")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--save", help="also write the JSON result to this path (run-folder calc/)")
    sp = p.add_subparsers(dest="cmd", required=True)

    a = sp.add_parser("materiality")
    a.add_argument("--eps", type=float, required=True)
    a.add_argument("--shares", type=float, required=True)
    a.add_argument("--threshold", type=float, default=0.05)
    a.add_argument("--tax", type=float, required=True)
    a.add_argument("--revenue", type=float)
    a.add_argument("--op-margin", type=float)
    a.add_argument("--incr-margin", type=float)
    a.add_argument("--items", help='JSON list [{"name":..,"pretax":..}] to classify')

    a = sp.add_parser("epic")
    a.add_argument("--json", required=True, help="file: [{factor,E,P,I,C},...]")
    a.add_argument("--gate-min", type=int, default=3)
    a.add_argument("--weights", default="1,1,1,1")

    a = sp.add_parser("catalyst")
    for k in ("material", "horizon", "unappreciated", "forecastable"):
        a.add_argument(f"--{k}", type=int, required=True)
    a.add_argument("--timing-known", action="store_true")

    a = sp.add_parser("consensus")
    a.add_argument("--estimates", help="comma list of individual estimates")
    a.add_argument("--mean", type=float)
    a.add_argument("--low", type=float)
    a.add_argument("--high", type=float)
    a.add_argument("--n", type=int)
    a.add_argument("--ours", type=float)
    a.add_argument("--threshold", type=float, default=0.05)

    a = sp.add_parser("advice-target")
    a.add_argument("--price", type=float, required=True)
    a.add_argument("--cons-y1", type=float, required=True)
    a.add_argument("--cons-y2", type=float, required=True)
    a.add_argument("--analyst-y2", type=float, required=True)
    a.add_argument("--mkt-mult", type=float, required=True)
    a.add_argument("--mkt-mult-future", type=float)
    a.add_argument("--future-premium", type=float)
    a.add_argument("--threshold", type=float, default=0.10)

    a = sp.add_parser("waterfall")
    for k in ("price", "cons-y1", "cons-y2", "analyst-y2", "target-mult"):
        a.add_argument(f"--{k}", type=float, required=True)

    a = sp.add_parser("relpe-target")
    for k in ("baseline-eps", "inside-eps", "mkt-mult", "hist-rel", "target-rel"):
        a.add_argument(f"--{k}", type=float, required=True)
    a.add_argument("--mkt-mean", type=float)

    a = sp.add_parser("relative-pe")
    a.add_argument("--stock-pe", required=True, help="comma list, oldest->newest")
    a.add_argument("--market-pe", required=True, help="comma list aligned with --stock-pe")

    a = sp.add_parser("scenarios")
    a.add_argument("--json", required=True, help='file: {"price":..,"dividend":..,"cases":[..]}')

    a = sp.add_parser("ev-bridge")
    for k in ("ev", "debt", "cash", "shares"):
        a.add_argument(f"--{k}", type=float, required=True)
    for k in ("minorities", "preferred", "leases", "pension", "associates", "other"):
        a.add_argument(f"--{k}", type=float, default=0.0)

    a = sp.add_parser("dcf")
    a.add_argument("--fcff", required=True, help="comma list")
    a.add_argument("--wacc", type=float, required=True)
    a.add_argument("--g", type=float, required=True)
    a.add_argument("--net-debt", type=float, required=True)
    a.add_argument("--shares", type=float, required=True)
    a.add_argument("--end-year", action="store_true", help="end-year discounting")

    a = sp.add_parser("reverse-dcf")
    for k in ("price", "shares", "net-debt", "fcff0", "wacc", "g"):
        a.add_argument(f"--{k}", type=float, required=True)
    a.add_argument("--years", type=int, default=10)

    a = sp.add_parser("base-rate")
    a.add_argument("--forecast", type=float, required=True)
    a.add_argument("--history", required=True, help="comma list of historical growth rates")

    a = sp.add_parser("market-share")
    a.add_argument("--json", required=True,
                   help='file: {"size_estimates":[{"source","value"}],"participants":[{"name","revenue","basis"}]}')

    a = sp.add_parser("hhi")
    a.add_argument("--shares", required=True, help="comma list of market shares in whole percent (50% = 50)")
    a.add_argument("--residual-unit", type=float, help="split the unallocated share into firms of this %% each")
    a.add_argument("--residual-firms", type=float, help="fix the number of tail firms (else derived)")
    a.add_argument("--merge", help="two zero-based indices into --shares, e.g. 3,4")

    a = sp.add_parser("roic-spread")
    a.add_argument("--json", required=True,
                   help='file: [{"name","year","wacc","nopat"|("ebit","tax_rate"),"ic_begin","ic_end"}]')

    a = sp.add_parser("industry-growth")
    a.add_argument("--industry", required=True, help="comma list of annual industry levels, oldest->newest")
    a.add_argument("--gdp", required=True, help="comma list of aligned GDP levels")
    a.add_argument("--growth-margin", type=float, default=0.02)
    a.add_argument("--cyclical-beta", type=float, default=1.5)
    a.add_argument("--defensive-beta", type=float, default=0.5)

    a = sp.add_parser("key-data")
    for k in ("price", "shares", "debt", "cash", "high", "low"):
        a.add_argument(f"--{k}", type=float, required=True)
    a.add_argument("--adv", type=float, help="average daily volume, shares (same scale as --shares)")
    a.add_argument("--dividend", type=float, help="annualised dividend per share")
    a.add_argument("--other-claims", type=float, default=0.0)

    a = sp.add_parser("estimates")
    a.add_argument("--json", required=True,
                   help='file: {"price":..,"ev":..,"years":[{"label","ours":{revenue,ebitda,eps},"consensus":{..}}]}')

    a = sp.add_parser("mix-check")
    a.add_argument("--json", required=True, help='file: [{"name","period","unit","total","rows":[..],'
                                                 '"reconciling":[..],"source"}]')

    a = sp.add_parser("news-coverage")
    a.add_argument("--csv", required=True, help="01_data/news_log.csv")
    a.add_argument("--as-of", required=True, help="YYYY-MM-DD")
    a.add_argument("--window-days", type=int, default=365)
    a.add_argument("--min-groups", type=int, default=8)
    a.add_argument("--none-found", default="", help="comma list of topics searched with nothing found")

    a = sp.add_parser("guidance-track")
    a.add_argument("--json", required=True, help='file: [{"period","metric","kind","low","high","actual"}]')

    a = sp.add_parser("capital-allocation")
    a.add_argument("--json", required=True, help='file: {"current_price":..,"years":[..],"deals":[..]}')

    a = sp.add_parser("insider-summary")
    a.add_argument("--csv", required=True, help="date,name,role,type,shares,price,plan")
    a.add_argument("--as-of", required=True)
    a.add_argument("--window-days", type=int, default=365)

    a = sp.add_parser("accounting-quality")
    a.add_argument("--facts", required=True, help="01_data/facts_<T>_annual.csv")
    a.add_argument("--adj-eps", default="", help="year:value list of company adjusted EPS, e.g. 2024:1.85,2025:3.40")

    a = sp.add_parser("wacc")
    a.add_argument("--model-export", help="calc/model_export.json: take rf, beta, ERP and Re from the model")
    for k in ("rf", "beta", "erp"):
        a.add_argument(f"--{k}", type=float)
    a.add_argument("--rd", type=float, required=True, help="pre-tax marginal cost of debt")
    a.add_argument("--tax", type=float, required=True)
    a.add_argument("--equity", type=float, required=True, help="market value of equity ($m)")
    a.add_argument("--debt", type=float, required=True, help="debt incl. leases ($m)")

    a = sp.add_parser("sotp")
    a.add_argument("--json", required=True, help='file: {"segments":[..],"corporate":{..},"net_debt":..,'
                                                 '"shares":..,"price":..,"other_claims":[..],"investments":[..],'
                                                 '"group_metric":..,"discount":..,"discount_rationale":".."}')

    x = p.parse_args(argv)
    global _SAVE
    _SAVE = x.save
    try:
        if x.cmd == "materiality":
            r = materiality(x.eps, x.shares, x.threshold, x.tax, x.revenue, x.op_margin, x.incr_margin)
            if x.items:
                r["classified"] = [{**it, "verdict": classify_item(it["pretax"], r["magic_number_pretax"])}
                                   for it in json.loads(x.items)]
            _emit("Materiality (Magic Number)", r)
        elif x.cmd == "epic":
            rows = json.load(open(x.json))
            w = tuple(float(v) for v in x.weights.split(","))
            _emit("EPIC ranking", epic_rank(rows, x.gate_min, w))
        elif x.cmd == "catalyst":
            _emit("Catalyst quality", catalyst_score(x.material, x.horizon, x.unappreciated,
                                                     x.forecastable, x.timing_known))
        elif x.cmd == "consensus":
            est = [float(v) for v in x.estimates.split(",")] if x.estimates else None
            _emit("Consensus quality", consensus_quality(est, mean=x.mean, low=x.low, high=x.high,
                                                         n=x.n, our_estimate=x.ours, threshold=x.threshold))
        elif x.cmd == "advice-target":
            _emit("ADViCE price-target table", advice_target(
                x.price, x.cons_y1, x.cons_y2, x.analyst_y2, x.mkt_mult, x.mkt_mult_future,
                x.future_premium, x.threshold))
        elif x.cmd == "waterfall":
            _emit("FaVeS waterfall", waterfall(x.price, x.cons_y1, x.cons_y2, x.analyst_y2, x.target_mult))
        elif x.cmd == "relpe-target":
            _emit("Relative P/E target", relpe_target(x.baseline_eps, x.inside_eps, x.mkt_mult,
                                                      x.hist_rel, x.target_rel, x.mkt_mean))
        elif x.cmd == "relative-pe":
            _emit("Relative P/E history", relative_pe_stats(
                [float(v) for v in x.stock_pe.split(",")], [float(v) for v in x.market_pe.split(",")]))
        elif x.cmd == "scenarios":
            d = json.load(open(x.json))
            _emit("Scenarios", scenarios(d["price"], d["cases"], d.get("dividend", 0.0)))
        elif x.cmd == "ev-bridge":
            _emit("EV bridge", ev_bridge(x.ev, x.debt, x.cash, x.shares, x.minorities, x.preferred,
                                         x.leases, x.pension, x.associates, x.other))
        elif x.cmd == "dcf":
            f = [float(v) for v in x.fcff.split(",")]
            r = dcf(f, x.wacc, x.g, x.net_debt, x.shares, mid_year=not x.end_year)
            r["sensitivity_per_share"] = dcf_grid(f, x.wacc, x.g, x.net_debt, x.shares,
                                                  mid_year=not x.end_year)
            _emit("DCF", r)
        elif x.cmd == "reverse-dcf":
            _emit("Reverse DCF (priced-in growth)", reverse_dcf(x.price, x.shares, x.net_debt,
                                                                x.fcff0, x.wacc, x.g, x.years))
        elif x.cmd == "base-rate":
            _emit("Reference-class check", base_rate(x.forecast, [float(v) for v in x.history.split(",")]))
        elif x.cmd == "key-data":
            _emit("Key data box", key_data(x.price, x.shares, x.debt, x.cash, x.high, x.low,
                                           adv_shares=x.adv, dividend_annual=x.dividend,
                                           other_claims=x.other_claims))
        elif x.cmd == "estimates":
            d = json.load(open(x.json))
            _emit("Estimates table", estimates_table(d["price"], d["ev"], d["years"]))
        elif x.cmd == "mix-check":
            _emit("Mix check", mix_check(json.load(open(x.json))))
        elif x.cmd == "news-coverage":
            import csv as _csv
            rows = list(_csv.DictReader(open(x.csv, newline="", encoding="utf-8")))
            _emit("News coverage", news_coverage(rows, x.as_of, x.window_days, x.min_groups,
                                                 [t.strip() for t in x.none_found.split(",")]))
        elif x.cmd == "guidance-track":
            _emit("Guidance track record", guidance_track(json.load(open(x.json))))
        elif x.cmd == "capital-allocation":
            d = json.load(open(x.json))
            _emit("Capital allocation", capital_allocation(d["years"], d["current_price"], d.get("deals")))
        elif x.cmd == "insider-summary":
            import csv as _csv
            _emit("Insider activity", insider_summary(list(_csv.DictReader(open(x.csv, newline=""))),
                                                      x.as_of, x.window_days))
        elif x.cmd == "accounting-quality":
            import csv as _csv
            adj = dict(kv.split(":") for kv in x.adj_eps.split(",") if kv) if x.adj_eps else None
            _emit("Accounting quality", accounting_quality(list(_csv.DictReader(open(x.facts, newline=""))), adj))
        elif x.cmd == "wacc":
            if x.model_export:
                mi = json.load(open(x.model_export))["result"]["inputs"]
                kw = dict(rf=mi["rf"], beta=mi["beta"], erp=mi["erp"], re=mi.get("re"),
                          source=f"model of record ({x.model_export})")
            else:
                _req(None not in (x.rf, x.beta, x.erp), "give --model-export or all of --rf --beta --erp")
                kw = dict(rf=x.rf, beta=x.beta, erp=x.erp, source="stated inputs")
            _emit("WACC", wacc(cost_of_debt=x.rd, tax_rate=x.tax, equity_value=x.equity, debt=x.debt, **kw))
        elif x.cmd == "sotp":
            d = json.load(open(x.json))
            _emit("Sum of the parts", sotp(
                d["segments"], net_debt=d["net_debt"], shares=d["shares"], price=d["price"],
                corporate=d.get("corporate"), other_claims=d.get("other_claims"),
                investments=d.get("investments"), group_metric=d.get("group_metric"),
                discount=d.get("discount", 0.0), discount_rationale=d.get("discount_rationale", ""),
                tolerance=d.get("tolerance", 0.01)))
        elif x.cmd == "market-share":
            d = json.load(open(x.json))
            _emit("Industry size and market share", market_share(d["size_estimates"], d["participants"]))
        elif x.cmd == "hhi":
            m = tuple(int(v) for v in x.merge.split(",")) if x.merge else None
            _req(m is None or len(m) == 2, "--merge takes exactly two indices")
            _emit("Herfindahl-Hirschman Index", hhi([float(v) for v in x.shares.split(",")],
                                                    x.residual_unit, m, x.residual_firms))
        elif x.cmd == "roic-spread":
            _emit("ROIC vs WACC (value creation)", roic_spread(json.load(open(x.json))))
        elif x.cmd == "industry-growth":
            _emit("Industry growth vs economy", industry_growth(
                [float(v) for v in x.industry.split(",")], [float(v) for v in x.gdp.split(",")],
                growth_margin=x.growth_margin, cyclical_beta=x.cyclical_beta,
                defensive_beta=x.defensive_beta))
    except InputError as e:
        print(f"INPUT ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
