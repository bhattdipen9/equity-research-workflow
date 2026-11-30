#!/usr/bin/env python3
"""
market_data.py — market, consensus and positioning data with provenance.

Provider: Yahoo Finance via the `yfinance` package (free, unofficial, may be
delayed, revised or incomplete). EVERY output carries provider + retrieval
timestamp (UTC). Never present these numbers without that label, and cross-check
decisive figures (share count, net debt, reported EPS) against SEC filings.

Subcommands
  snapshot TICKER                 price, size, consensus (EPS/revenue by period, analyst
                                  count, low/high), revision trend, price targets, ratings,
                                  short interest, insider/holder data, next earnings date
  relperf  TICKER --bench SPY [--sector XLY] [--years 15]
                                  HELP step "H": price-only (split-adjusted, NOT dividend
                                  reinvested) relative performance vs benchmark & sector;
                                  lists the largest 6-month out/under-performance windows
  comps    T1,T2,...              peer valuation table (provider definitions stated)
  prices   TICKER [--bench SPY] [--period 1y]
                                  daily closes of the stock and benchmark -> price_1y.csv
                                  (the company report's price chart and performance table)
  insiders --snapshot FILE        convert the snapshot's insider transactions into
                                  01_data/insider_transactions.csv for er_calc insider-summary
All commands accept --out DIR to save JSON/CSV/PNG into the run folder.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import sys

import pandas as pd

try:
    import yfinance as yf
except ImportError:  # pragma: no cover
    sys.exit("yfinance not installed: pip install yfinance")

PROVIDER = "Yahoo Finance via yfinance (unofficial; verify decisive figures against filings)"


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _df(x):
    if x is None:
        return None
    try:
        if isinstance(x, pd.DataFrame) and not x.empty:
            d = x.copy()
            d.index = d.index.map(str)
            return json.loads(d.to_json(orient="index", date_format="iso"))
    except Exception:  # noqa: BLE001
        return None
    return None


def _safe(fn):
    try:
        return fn()
    except Exception as e:  # noqa: BLE001
        return {"_error": f"{type(e).__name__}: {e}"}


def snapshot(ticker: str) -> dict:
    t = yf.Ticker(ticker)
    info = _safe(lambda: t.info) or {}
    hist = _safe(lambda: t.history(period="1mo", auto_adjust=False))
    last_close, last_date = None, None
    if isinstance(hist, pd.DataFrame) and not hist.empty:
        last_close = float(hist["Close"].iloc[-1])
        last_date = str(hist.index[-1].date())
    keys = ["longName", "exchange", "currency", "financialCurrency", "sector", "industry",
            "marketCap", "enterpriseValue", "sharesOutstanding", "floatShares",
            "trailingPE", "forwardPE", "trailingEps", "forwardEps", "pegRatio",
            "priceToBook", "enterpriseToEbitda", "enterpriseToRevenue", "dividendYield",
            "payoutRatio", "beta", "totalDebt", "totalCash", "ebitda", "totalRevenue",
            "operatingMargins", "profitMargins", "returnOnEquity", "freeCashflow",
            "shortPercentOfFloat", "sharesShort", "sharesShortPriorMonth", "shortRatio",
            "dateShortInterest", "heldPercentInsiders", "heldPercentInstitutions",
            "numberOfAnalystOpinions", "recommendationKey", "recommendationMean",
            "targetMeanPrice", "targetMedianPrice", "targetLowPrice", "targetHighPrice",
            "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "lastFiscalYearEnd", "mostRecentQuarter"]
    out = {
        "ticker": ticker.upper(), "provider": PROVIDER, "retrieved_utc": now_utc(),
        "last_close": last_close, "last_close_date": last_date,
        "info": {k: info.get(k) for k in keys} if isinstance(info, dict) else info,
        "consensus_eps": _df(_safe(lambda: t.earnings_estimate)),
        "consensus_revenue": _df(_safe(lambda: t.revenue_estimate)),
        "eps_trend": _df(_safe(lambda: t.eps_trend)),
        "eps_revisions": _df(_safe(lambda: t.eps_revisions)),
        "growth_estimates": _df(_safe(lambda: t.growth_estimates)),
        "earnings_history": _df(_safe(lambda: t.earnings_history)),
        "analyst_price_targets": _safe(lambda: t.analyst_price_targets),
        "recommendations": _df(_safe(lambda: t.recommendations)),
        "upgrades_downgrades_recent": None,
        "calendar": _safe(lambda: {k: str(v) for k, v in (t.calendar or {}).items()}),
        "insider_transactions_recent": None,
        "major_holders": _df(_safe(lambda: t.major_holders)),
    }
    ud = _safe(lambda: t.upgrades_downgrades)
    if isinstance(ud, pd.DataFrame) and not ud.empty:
        out["upgrades_downgrades_recent"] = _df(ud.head(25))
    it = _safe(lambda: t.insider_transactions)
    if isinstance(it, pd.DataFrame) and not it.empty:
        out["insider_transactions_recent"] = _df(it.head(30))
    out["period_legend"] = ("consensus rows: 0q=current quarter, +1q=next quarter, "
                            "0y=current fiscal year (FY1), +1y=next fiscal year (FY2). "
                            "Provider consensus is typically ADJUSTED (non-GAAP) EPS — "
                            "confirm the definition before comparing with GAAP.")
    out["quality_flags"] = _consensus_flags(out)
    return out


def _consensus_flags(s: dict) -> list[str]:
    flags = []
    ce = s.get("consensus_eps") or {}
    for per, row in ce.items():
        if not isinstance(row, dict):
            continue
        n, avg, lo, hi = (row.get("numberOfAnalysts"), row.get("avg"), row.get("low"),
                          row.get("high"))
        if n is not None and n < 3:
            flags.append(f"{per}: only {n} analyst(s) — thin consensus")
        if avg and lo is not None and hi is not None and avg != 0:
            spread = (hi - lo) / abs(avg)
            if spread > 0.20:
                flags.append(f"{per}: high-low spread {spread:.0%} of mean — debated; "
                             "investigate the high and low estimates' reasoning")
    tr = s.get("eps_trend") or {}
    for per, row in tr.items():
        if isinstance(row, dict) and row.get("current") and row.get("90daysAgo"):
            ch = row["current"] / row["90daysAgo"] - 1
            if abs(ch) > 0.05:
                flags.append(f"{per}: consensus revised {ch:+.1%} over 90 days — "
                             "expectations are moving; identify what drove it")
    return flags


def _episodes(series: pd.Series, k: int, largest: bool, gap_months: int = 6) -> list[dict]:
    """Pick the k most extreme 6-month windows that do not overlap (distinct episodes)."""
    ordered = series.sort_values(ascending=not largest)
    picked: list[pd.Timestamp] = []
    for idx, _ in ordered.items():
        if all(abs((idx.year - p.year) * 12 + idx.month - p.month) >= gap_months for p in picked):
            picked.append(idx)
        if len(picked) == k:
            break
    return [{"window": f"{(i - pd.DateOffset(months=6)).date()} -> {i.date()}",
             "rel_return": round(float(series[i]), 4)} for i in picked]


def relperf(ticker: str, bench: str, sector: str | None, years: int, out: str | None) -> dict:
    tick = [ticker, bench] + ([sector] if sector else [])
    data = yf.download(tick, period=f"{years}y", interval="1mo", auto_adjust=False,
                       progress=False)["Close"].dropna(how="all")
    # Use Close (split-adjusted, dividends NOT reinvested) per DRC guidance: indices are price-return.
    rel = (data[ticker] / data[ticker].iloc[0]) / (data[bench] / data[bench].iloc[0])
    res = {"ticker": ticker, "benchmark": bench, "sector_proxy": sector, "provider": PROVIDER,
           "retrieved_utc": now_utc(), "basis": "monthly close, split-adjusted, price-only",
           "start": str(data.index[0].date()), "end": str(data.index[-1].date())}
    r6 = (rel / rel.shift(6) - 1).dropna()
    res["top_outperformance_6m"] = _episodes(r6, 5, largest=True)
    res["top_underperformance_6m"] = _episodes(r6, 5, largest=False)
    if sector:
        srel = (data[sector] / data[sector].iloc[0]) / (data[bench] / data[bench].iloc[0])
        s6 = (srel / srel.shift(6) - 1).dropna()
        res["sector_top_out_6m"] = _episodes(s6, 3, largest=True)
        res["sector_top_under_6m"] = _episodes(s6, 3, largest=False)
    res["instruction"] = ("For each window: was it stock-specific or sector-wide? Overlay "
                          "consensus revisions; read the FOLLOWING quarter's filing/transcript "
                          "(a January move is explained in the Q1 filing published ~May). "
                          "Record cause, materiality, and whether it can recur in the horizon.")
    if out:
        os.makedirs(out, exist_ok=True)
        frame = pd.DataFrame({"relative_to_" + bench: rel})
        if sector:
            frame["sector_relative_to_" + bench] = srel
        frame.to_csv(os.path.join(out, f"relperf_{ticker}.csv"))
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            ax = frame.plot(figsize=(10, 4), title=f"{ticker} relative performance (price-only)")
            ax.axhline(1.0, lw=0.8, color="grey")
            plt.tight_layout()
            plt.savefig(os.path.join(out, f"relperf_{ticker}.png"), dpi=120)
        except Exception:  # noqa: BLE001
            pass
    return res


def prices(ticker: str, bench: str, period: str, out: str | None) -> dict:
    """Daily closes of the stock and the benchmark (split-adjusted, price-only) -> price_1y.csv
    (date,<TICKER>,<BENCH>): the company report's 12-month price chart and performance table."""
    data = yf.download([ticker, bench], period=period, interval="1d", auto_adjust=False,
                       progress=False)["Close"].dropna()
    res = {"ticker": ticker, "benchmark": bench, "provider": PROVIDER, "retrieved_utc": now_utc(),
           "basis": "daily close, split-adjusted, price-only", "start": str(data.index[0].date()),
           "end": str(data.index[-1].date()), "rows": len(data)}
    if out:
        os.makedirs(out, exist_ok=True)
        frame = data[[ticker, bench]].copy()
        frame.index = [d.date().isoformat() for d in frame.index]
        frame.index.name = "date"
        frame.to_csv(os.path.join(out, "price_1y.csv"))
    return res


def comps(tickers: list[str]) -> dict:
    rows = []
    for tk in tickers:
        i = _safe(lambda: yf.Ticker(tk).info)
        if not isinstance(i, dict):
            rows.append({"ticker": tk, "error": str(i)})
            continue
        rows.append({"ticker": tk, "name": i.get("shortName"), "mkt_cap": i.get("marketCap"),
                     "price": i.get("currentPrice") or i.get("regularMarketPrice"),
                     "fwd_pe": i.get("forwardPE"), "ttm_pe": i.get("trailingPE"),
                     "ev_ebitda": i.get("enterpriseToEbitda"), "ev_sales": i.get("enterpriseToRevenue"),
                     "p_b": i.get("priceToBook"), "div_yield": i.get("dividendYield"),
                     "op_margin": i.get("operatingMargins"), "roe": i.get("returnOnEquity"),
                     "rev_growth": i.get("revenueGrowth"), "earn_growth": i.get("earningsGrowth"),
                     "beta": i.get("beta"), "net_debt": (i.get("totalDebt") or 0) - (i.get("totalCash") or 0)})
    df = pd.DataFrame(rows)
    num = df.select_dtypes("number")
    summary = {"median": num.median().to_dict(), "mean": num.mean().to_dict()}
    return {"provider": PROVIDER, "retrieved_utc": now_utc(),
            "definitions": {"fwd_pe": "price / provider forward EPS (typically next fiscal year, "
                                      "adjusted) — NOT NTM; re-base to a common NTM period before "
                                      "any relative valuation conclusion",
                            "ttm_pe": "price / trailing-12-month EPS",
                            "ev_ebitda": "provider EV / TTM EBITDA"},
            "rows": rows, "summary": summary,
            "flags": [f"median vs mean differ >5% on {k}" for k in summary["median"]
                      if summary["mean"].get(k) and summary["median"][k] and
                      abs(summary["median"][k] / summary["mean"][k] - 1) > 0.05]}


_INSIDER_TYPES = (("purchase", "BUY"), ("sale", "SELL"), ("gift", "GIFT"), ("exercise", "EXERCISE"),
                  ("conversion", "EXERCISE"), ("award", "OTHER"), ("grant", "OTHER"))


def insiders_csv(snapshot_path: str) -> tuple[list[dict], list[str]]:
    """Map the provider's free-text insider rows to date,name,role,type,shares,price,plan.
    Price = Value / Shares when both exist, else the stated price (midpoint of a range).
    The provider does not say whether a sale was under a 10b5-1 plan: 'plan' is left
    blank and must be filled from the Form 4 footnotes for any sale that matters."""
    import re as _re
    raw = json.load(open(snapshot_path)).get("insider_transactions_recent") or {}
    rows_in = list(raw.values()) if isinstance(raw, dict) else list(raw)
    out, unknown = [], []
    for r in rows_in:
        text = (r.get("Text") or r.get("Transaction") or "").strip()
        typ = next((t for k, t in _INSIDER_TYPES if k in text.lower()), None)
        if typ is None:
            unknown.append(text or "<empty>")
            typ = "OTHER"
        sh = float(r.get("Shares") or 0)
        val = float(r.get("Value") or 0)
        nums = [float(x) for x in _re.findall(r"(\d+(?:\.\d+)?)", text.replace(",", ""))]
        price = val / sh if (val > 0 and sh > 0) else ((sum(nums[:2]) / len(nums[:2])) if nums else 0.0)
        out.append({"date": str(r.get("Start Date") or "")[:10], "name": r.get("Insider", ""),
                    "role": r.get("Position", ""), "type": typ, "shares": sh, "price": round(price, 4),
                    "plan": ""})
    return out, unknown


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("snapshot"); a.add_argument("ticker"); a.add_argument("--out")
    a = sp.add_parser("relperf"); a.add_argument("ticker"); a.add_argument("--bench", default="SPY")
    a.add_argument("--sector"); a.add_argument("--years", type=int, default=15); a.add_argument("--out")
    a = sp.add_parser("comps"); a.add_argument("tickers"); a.add_argument("--out")
    a = sp.add_parser("prices"); a.add_argument("ticker"); a.add_argument("--bench", default="SPY")
    a.add_argument("--period", default="1y"); a.add_argument("--out")
    a = sp.add_parser("insiders"); a.add_argument("--snapshot", required=True); a.add_argument("--out")
    x = p.parse_args(argv)
    if x.cmd == "insiders":
        import csv as _csv
        rows, unknown = insiders_csv(x.snapshot)
        dst = os.path.join(x.out or os.path.dirname(x.snapshot), "insider_transactions.csv")
        with open(dst, "w", newline="") as fh:
            w = _csv.DictWriter(fh, ["date", "name", "role", "type", "shares", "price", "plan"])
            w.writeheader(); w.writerows(rows)
        print(f"saved {dst}: {len(rows)} rows; 10b5-1 'plan' column left blank (provider does not report it)")
        if unknown:
            print("UNRECOGNISED TEXT (typed OTHER):", unknown[:5])
        return 0
    if x.cmd == "snapshot":
        r = snapshot(x.ticker)
        name = f"snapshot_{x.ticker.upper()}.json"
    elif x.cmd == "prices":
        r = prices(x.ticker.upper(), x.bench, x.period, x.out)
        name = f"prices_{x.ticker.upper()}.json"
    elif x.cmd == "relperf":
        r = relperf(x.ticker.upper(), x.bench, x.sector, x.years, x.out)
        name = f"relperf_{x.ticker.upper()}.json"
    else:
        r = comps([t.strip().upper() for t in x.tickers.split(",") if t.strip()])
        name = "comps.json"
    txt = json.dumps(r, indent=2, default=str)
    if x.out:
        os.makedirs(x.out, exist_ok=True)
        with open(os.path.join(x.out, name), "w") as f:
            f.write(txt)
        print(f"saved {os.path.join(x.out, name)}")
    print(txt[:20000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
