#!/usr/bin/env python3
"""
charts.py — the standard exhibits of the full research report, drawn only from files
already in the run folder (never from new data), with a manifest that records each
chart's source files and their SHA-256 so a stale chart is detectable.

Usage
  python3 tools/charts.py --run research/<TICKER>/<date> [--only id,id]
    -> <run>/charts/<id>.png  and  <run>/calc/charts.json  (calc "Charts")

Standard set (REQUIRED in a full report when the run is complete)
  price_vs_benchmark  01_data/relperf_<T>.csv            stock and sector relative to the benchmark
  revenue_margin      calc/model_export.json             revenue (actual vs forecast) | margin, two panels
                      (fallback: 01_data/facts_<T>_annual.csv, history only)
  estimates           calc/estimates.json                our EPS vs consensus by year
  scenarios           calc/scenarios.json                downside / base / upside vs price (+ model DCF)
  segment_mix         calc/mix_check.json                first value table: segment revenue
Optional (drawn when the data exist)
  valuation_history   01_data/pe_history.csv (date,pe)   forward P/E history with its median
  guidance_track      calc/guidance_track.json           guided range vs actual, by period
  market_share        calc/market_share.json             share ranges by participant
  sotp                calc/sotp.json                     per-share bridge: segments -> equity value vs price

Design (dataviz skill, reference palette, light print surface): one axis per panel (never
dual-axis); categorical slots 1-3 only (blue, orange, aqua: the slots validated for all
pairs); lines 2 CSS px (1.5 pt at print size); bars capped at 24 CSS px (0.25 in); solid
hairline grid; text in ink tokens, never series color; a legend for >= 2 series; selective
direct labels on a surface patch so no mark crosses them. Deviation: bar ends are square, not
rounded (matplotlib distorts rounded corners on non-square data scales and leaves a seam).
These are static exhibits: the report's tables are their table view.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import hashlib
import json
import os
import statistics
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

# Reference palette (dataviz references/palette.md), light mode
SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
GRID, AXIS = "#e1e0d9", "#c3c2b7"
S1, S2, S3 = "#2a78d6", "#eb6834", "#1baf7a"          # categorical slots 1-3
S1_LIGHT = "#86b6ef"                                     # blue step 250: forecast columns (ordinal "estimate")
PALETTE_NOTE = ("dataviz reference palette, light mode, slots 1-3 (documented as validated all-pairs); "
                "validate_palette.js not run on this machine (Node.js unavailable)")
REQUIRED = ["price_vs_benchmark", "revenue_margin", "estimates", "scenarios", "segment_mix"]

plt.rcParams.update({"text.parse_math": False} if "text.parse_math" in plt.rcParams else {})
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 9, "axes.facecolor": SURFACE, "figure.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.8, "axes.labelcolor": INK2, "xtick.color": MUTED,
    "ytick.color": MUTED, "text.color": INK, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "grid.linestyle": "-", "axes.axisbelow": True, "legend.frameon": False, "axes.spines.top": False,
    "axes.spines.right": False, "lines.linewidth": 2, "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round"})
LW = 1.5                     # 2 CSS px at print size (8 in wide ~ 768 CSS px)
BAR_IN = 0.25                # 24 CSS px bar cap
LABEL = dict(fc=SURFACE, ec="none", pad=0.6)
DPI = 200


class ChartError(RuntimeError):
    pass


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _calc(run, name, title=None):
    p = os.path.join(run, "calc", name)
    if not os.path.exists(p):
        return None, p
    raw = json.load(open(p))
    if title and raw.get("calc") != title:
        raise ChartError(f"{p} is not a '{title}' file")
    return raw.get("result", raw), p


def _title(fig, title, subtitle):
    H = fig.get_size_inches()[1]
    fig.text(0.012, 1 - 0.18 / H, title, ha="left", va="top", fontsize=11, fontweight="semibold", color=INK)
    fig.text(0.012, 1 - 0.46 / H, subtitle, ha="left", va="top", fontsize=8.5, color=INK2)


def _source(fig, text):
    fig.text(0.012, 0.06 / fig.get_size_inches()[1], "Source: " + text, ha="left", va="bottom", fontsize=7,
             color=MUTED)


def _cap(ax, w, horizontal=False):
    """Band width `w` (data units) capped to BAR_IN inches."""
    fig_w, fig_h = ax.figure.get_size_inches()
    pos = ax.get_position()
    if horizontal:
        span = abs(ax.get_ylim()[1] - ax.get_ylim()[0]) or 1
        return min(w, BAR_IN / (pos.height * fig_h) * span)
    span = abs(ax.get_xlim()[1] - ax.get_xlim()[0]) or 1
    return min(w, BAR_IN / (pos.width * fig_w) * span)


def _bar(ax, x, h, w, color, horizontal=False):
    """Square-ended bar from the baseline. `w` is the band width in data units; the drawn
    thickness is capped at BAR_IN inches (24 CSS px)."""
    fig_w, fig_h = ax.figure.get_size_inches()
    pos = ax.get_position()
    if horizontal:
        span = abs(ax.get_ylim()[1] - ax.get_ylim()[0]) or 1
        cap = BAR_IN / (pos.height * fig_h) * span
    else:
        span = abs(ax.get_xlim()[1] - ax.get_xlim()[0]) or 1
        cap = BAR_IN / (pos.width * fig_w) * span
    w = min(w, cap)
    if horizontal:
        ax.add_patch(Rectangle((min(0, h), x - w / 2), abs(h), w, color=color, lw=0, zorder=2))
    else:
        ax.add_patch(Rectangle((x - w / 2, min(0, h)), w, abs(h), color=color, lw=0, zorder=2))


def _fig(w=8, h=4.2):
    return plt.figure(figsize=(w, h), dpi=DPI)


def _axes(fig, left=0.75, right=0.35, top=1.0, bottom=0.65):
    """Axes placed by margins in inches, so short figures keep title and axis room."""
    W, H = fig.get_size_inches()
    return fig.add_axes((left / W, bottom / H, 1 - (left + right) / W, 1 - (top + bottom) / H))


def _plot_area(fig):
    return _axes(fig)


def _money(v):
    return f"{v:,.0f}" if abs(v) >= 100 else f"{v:,.2f}"


# --------------------------------------------------------------------------- #
# Charts. Each returns (title, list of source paths) and saves to `out`.
# --------------------------------------------------------------------------- #
def price_vs_benchmark(run, ticker, out):
    p = os.path.join(run, "01_data", f"relperf_{ticker}.csv")
    meta_p = os.path.join(run, "01_data", f"relperf_{ticker}.json")
    if not os.path.exists(p):
        raise ChartError(f"missing {p} (market_data.py relperf --out)")
    rows = list(csv.DictReader(open(p)))
    cols = [c for c in rows[0] if c != "Date"]
    rel = next(c for c in cols if c.startswith("relative_to_"))
    bench = rel.replace("relative_to_", "")
    sec = next((c for c in cols if c.startswith("sector_relative")), None)
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    dates = [dt.date.fromisoformat(r["Date"][:10]) for r in rows]
    fig = _fig()
    ax = _plot_area(fig)
    series = [(rel, ticker, S1)] + ([(sec, f"Sector proxy ({meta.get('sector_proxy', 'sector')})", S2)] if sec else [])
    for col, label, color in series:
        ys = [100 * float(r[col]) for r in rows]
        ax.plot(dates, ys, color=color, lw=LW, label=label)
        ax.plot(dates[-1], ys[-1], "o", ms=5, color=color, mec=SURFACE, mew=1.2)
        ax.annotate(f"{ys[-1]:.0f}", (dates[-1], ys[-1]), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=8, color=INK2)
    ax.axhline(100, color=AXIS, lw=0.8)
    ax.set_ylabel(f"Index, relative to {bench} (start = 100)")
    ax.legend(loc="upper left", fontsize=8)
    _title(fig, f"{ticker} relative to {bench}", f"Price-only total relative performance, monthly, "
           f"{dates[0]:%b %Y} to {dates[-1]:%b %Y}; above 100 = outperformed {bench} since the start")
    _source(fig, f"{meta.get('provider', 'Yahoo Finance via yfinance')}, retrieved "
                 f"{meta.get('retrieved_utc', 'n/a')}; 01_data/relperf_{ticker}.csv")
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker} relative to {bench}", [p] + ([meta_p] if os.path.exists(meta_p) else [])


def revenue_margin(run, ticker, out):
    ex, p = _calc(run, "model_export.json", "Model export")
    src = [p]
    if ex:
        hist, fc = ex["historical_years"], ex["forecast_years"][:3]
        years = hist + fc
        isg = ex["statements"]["income_statement"]
        rev = [isg["rev_tot"]["values"][str(y)] for y in years]
        mkey = "is_aebit" if "is_aebit" in isg else "is_ebit"
        mlabel = "Adjusted operating margin" if mkey == "is_aebit" else "Operating margin"
        mar = [100 * isg[mkey]["values"][str(y)] / r for y, r in zip(years, rev)]
        srcnote = f"model of record ({os.path.basename(ex['source']['xlsx'])}); history ties to SEC filings"
    else:
        fp = sorted(glob.glob(os.path.join(run, "01_data", "facts_*_annual.csv")))
        if not fp:
            raise ChartError("no calc/model_export.json and no facts CSV")
        src = [fp[0]]
        rows = [r for r in csv.DictReader(open(fp[0])) if r.get("revenue") and r.get("operating_income")][-6:]
        years = [int(r["period_end"][:4]) for r in rows]
        hist, fc = years, []
        rev = [float(r["revenue"]) / 1e6 for r in rows]
        mar = [100 * float(r["operating_income"]) / float(r["revenue"]) for r in rows]
        mlabel = "Operating margin (GAAP)"
        srcnote = "SEC XBRL facts (history only; no model of record)"
    fig = _fig()
    a1 = _axes(fig, left=0.7, right=4.35, top=1.2)
    a2 = _axes(fig, left=4.6, right=0.35, top=1.2)
    a1.set_xlim(-0.6, len(years) - 0.4)
    a1.set_ylim(0, max(rev) * 1.15)
    for i, (y, r) in enumerate(zip(years, rev)):
        _bar(a1, i, r, 0.5, S1 if y in hist else S1_LIGHT)
    a1.set_xticks(range(len(years)), [f"{y}{'E' if y in fc else 'A'}" for y in years])
    a1.grid(axis="x", visible=False)
    a1.set_title("Revenue ($m)", loc="left", fontsize=9, color=INK2)
    a1.annotate(_money(rev[-1]), (len(years) - 1, rev[-1]), xytext=(0, 3), textcoords="offset points",
                ha="center", fontsize=8, color=INK2)
    a1.annotate(_money(rev[len(hist) - 1]), (len(hist) - 1, rev[len(hist) - 1]), xytext=(0, 3),
                textcoords="offset points", ha="center", fontsize=8, color=INK2)
    xs = list(range(len(years)))
    a2.plot(xs[:len(hist)], mar[:len(hist)], color=S1, lw=LW)
    if fc:
        a2.plot(xs[len(hist) - 1:], mar[len(hist) - 1:], color=S1_LIGHT, lw=LW)
    for i in (len(hist) - 1, len(years) - 1):
        a2.plot(i, mar[i], "o", ms=5, color=S1 if i < len(hist) else S1_LIGHT, mec=SURFACE, mew=1.2)
        nb = [mar[k] for k in (i - 1, i + 1) if 0 <= k < len(mar)]
        below = bool(nb) and mar[i] < sum(nb) / len(nb)    # a local dip: label under the point
        a2.annotate(f"{mar[i]:.1f}%", (i, mar[i]), xytext=(0, -14 if below else 9), textcoords="offset points",
                    ha="center", va="center" if below else "bottom", fontsize=8, color=INK2, bbox=LABEL, zorder=5)
    a2.set_xticks(xs, [f"{y}{'E' if y in fc else 'A'}" for y in years])
    a2.set_ylim(min(mar) - 3, max(mar) + 3)
    a2.set_title(mlabel + " (%)", loc="left", fontsize=9, color=INK2)
    if fc:
        from matplotlib.patches import Patch
        fig.legend(handles=[Patch(color=S1, label="Actual"), Patch(color=S1_LIGHT, label="Our forecast")],
                   loc="upper right", bbox_to_anchor=(0.985, 0.975), ncol=2, fontsize=8)
    _title(fig, f"{ticker}: revenue and margin", "Two panels, one axis each; forecast years are our base case")
    _source(fig, srcnote)
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: revenue and margin", src


def estimates(run, ticker, out):
    e, p = _calc(run, "estimates.json", "Estimates table")
    if not e:
        raise ChartError("missing calc/estimates.json")
    yrs = e["years"]
    fig = _fig()
    ax = _axes(fig, bottom=0.9)
    w = 0.26
    vals = [v for y in yrs for v in (y.get("eps_ours"), y.get("eps_consensus")) if v is not None]
    ax.set_xlim(-0.6, len(yrs) - 0.4)
    ax.set_ylim(0, max(vals) * 1.18)
    bw = _cap(ax, w)
    gap = bw * 0.12                                        # small surface gap between the pair
    for i, y in enumerate(yrs):
        for j, (side, color) in enumerate((("ours", S1), ("consensus", S2))):
            v = y.get(f"eps_{side}")
            x = i + (j - 0.5) * (bw + gap)
            if v is None:
                ax.annotate("n/a", (x, 0), xytext=(0, 3), textcoords="offset points", ha="center",
                            fontsize=7.5, color=MUTED)
                continue
            _bar(ax, x, v, w, color)
            ax.annotate(f"{v:.2f}", (x, v), xytext=(0, 3), textcoords="offset points", ha="center",
                        fontsize=8, color=INK2)
        d = y.get("eps_diff")
        if d is not None:
            ax.annotate(f"{d:+.1%} vs consensus", (i, 0), xytext=(0, -26), textcoords="offset points",
                        ha="center", fontsize=7.5, color=INK2, annotation_clip=False)
    ax.set_xticks(range(len(yrs)), [y["label"] for y in yrs])
    ax.grid(axis="x", visible=False)
    ax.set_ylabel(f"EPS ($, {e.get('eps_basis', 'as defined in section 3')})")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=S1, label="Ours"), Patch(color=S2, label="Consensus")], loc="upper left",
              fontsize=8)
    _title(fig, f"{ticker}: our EPS vs consensus", "n/a = no consensus available from the provider")
    _source(fig, "calc/estimates.json (ours: model of record; consensus: snapshot, unrounded)")
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: our EPS vs consensus", [p]


def scenarios(run, ticker, out):
    s, p = _calc(run, "scenarios.json", "Scenarios")
    if not s:
        raise ChartError("missing calc/scenarios.json")
    src = [p]
    cases = [(c["name"], c["target"]) for c in s["cases"]]
    order = {"downside": 0, "bear": 0, "base": 1, "upside": 2, "bull": 2}
    cases.sort(key=lambda c: order.get(c[0].lower().split()[0], 1))
    refs = []
    ex, pe = _calc(run, "model_export.json", "Model export")
    if ex and ex.get("valuation", {}).get("t_px", {}).get("value"):
        refs.append(("Model DCF (cross-check)", ex["valuation"]["t_px"]["value"]))
        src.append(pe)
    rows = cases + refs
    fig = _fig(8, 1.9 + 0.45 * len(rows))
    ax = _axes(fig, left=1.9)
    price = s.get("price")
    ax.set_ylim(-0.6, len(rows) - 0.2)
    ax.set_xlim(0, max(v for _, v in rows + [("p", price)]) * 1.18)
    ax.axvline(price, color=INK2, lw=1, zorder=3)
    for i, (name, v) in enumerate(rows):
        color = S1 if i < len(cases) else S3
        _bar(ax, len(rows) - 1 - i, v, 0.5, color, horizontal=True)
        near = abs(v - price) < 0.12 * ax.get_xlim()[1] and v < price * 1.12
        if near:   # the price line would cross an outside label: put the value inside the bar end
            ax.annotate(f"${v:,.2f}", (v, len(rows) - 1 - i), xytext=(-4, 0), textcoords="offset points",
                        va="center", ha="right", fontsize=8, color="#ffffff", zorder=5)
        else:
            ax.annotate(f"${v:,.2f}", (v, len(rows) - 1 - i), xytext=(4, 0), textcoords="offset points",
                        va="center", fontsize=8, color=INK2, bbox=LABEL, zorder=5)
    ax.annotate(f"Price ${price:,.2f}", (price, len(rows) - 0.45), xytext=(3, 0), textcoords="offset points",
                fontsize=8, color=INK2)
    ax.set_yticks(range(len(rows)), [n for n, _ in rows][::-1])
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Value per share ($)")
    _title(fig, f"{ticker}: scenario values vs price", "Our scenarios (blue) and the model's DCF (aqua); "
                                                         "vertical line = price on the as-of date")
    _source(fig, "calc/scenarios.json" + ("; calc/model_export.json" if refs else ""))
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: scenario values vs price", src


def segment_mix(run, ticker, out):
    m, p = _calc(run, "mix_check.json", "Mix check")
    if not m:
        raise ChartError("missing calc/mix_check.json")
    t = next((x for x in m["tables"] if x["unit"] == "value"), None)
    if not t:
        raise ChartError("mix_check.json has no value table")
    rows = sorted(t["shares_pct"].items(), key=lambda kv: -kv[1])
    fig = _fig(8, 1.9 + 0.45 * len(rows))
    ax = _axes(fig, left=2.0)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    for i, (name, share) in enumerate(rows):
        _bar(ax, len(rows) - 1 - i, share, 0.5, S1, horizontal=True)
        ax.annotate(f"{share:.1f}%", (share, len(rows) - 1 - i), xytext=(4, 0), textcoords="offset points",
                    va="center", fontsize=8, color=INK2)
    ax.set_yticks(range(len(rows)), [n for n, _ in rows][::-1])
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(f"% of {t['period']} total ({t['total']:,.1f})")
    _title(fig, f"{ticker}: {t['name']}", "Share of reported total; the table adds up (calc/mix_check.json)")
    _source(fig, f"{t['source']}; calc/mix_check.json")
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: {t['name']}", [p]


def valuation_history(run, ticker, out):
    p = os.path.join(run, "01_data", "pe_history_ntm.csv")          # forward (NTM) series preferred when present
    if not os.path.exists(p):
        p = os.path.join(run, "01_data", "pe_history.csv")
    if not os.path.exists(p):
        raise ChartError("no 01_data/pe_history.csv (date,pe[,basis])")
    rows = [r for r in csv.DictReader(open(p)) if r.get("pe") not in (None, "")]
    d = [dt.date.fromisoformat(r["date"][:10]) for r in rows]
    v = [float(r["pe"]) for r in rows]
    med = statistics.median(v)
    fig = _fig()
    ax = _plot_area(fig)
    ax.plot(d, v, color=S1, lw=LW)
    ax.plot(d[-1], v[-1], "o", ms=5, color=S1, mec=SURFACE, mew=1.2)
    ax.annotate(f"{v[-1]:.1f}x", (d[-1], v[-1]), xytext=(6, 0), textcoords="offset points", va="center",
                fontsize=8, color=INK2)
    ax.axhline(med, color=MUTED, lw=0.8)
    ax.annotate(f"median {med:.1f}x", (d[0], med), xytext=(0, 4), textcoords="offset points", fontsize=8,
                color=INK2)
    basis = rows[0].get("basis") or "forward P/E"
    ax.set_ylabel(f"{basis} (x)")
    _title(fig, f"{ticker}: valuation history", f"{basis}, {d[0]:%b %Y} to {d[-1]:%b %Y}")
    _source(fig, "01_data/" + os.path.basename(p))
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: valuation history", [p]


def guidance_track(run, ticker, out):
    g, p = _calc(run, "guidance_track.json", "Guidance track record")
    if not g:
        raise ChartError("no calc/guidance_track.json")
    rows = [r for r in g["rows"] if r["kind"] == "initial" and r.get("actual") is not None]
    if not rows:
        raise ChartError("no scored initial guides")
    fig = _fig()
    ax = _plot_area(fig)
    for i, r in enumerate(rows):
        ax.plot([i, i], [r["low"], r["high"]], color=S1_LIGHT, lw=7, solid_capstyle="round")
        ax.plot(i, float(r["actual"]), "o", ms=6, color=S2, mec=SURFACE, mew=1.2)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([], [], color=S1_LIGHT, lw=7, label="Initial guided range"),
                       Line2D([], [], marker="o", ls="", color=S2, label="Reported actual")],
              loc="upper left", fontsize=8)
    ax.set_xticks(range(len(rows)), [r["period"] for r in rows])
    ax.grid(axis="x", visible=False)
    ax.set_ylabel(rows[0]["metric"])
    _title(fig, f"{ticker}: guidance track record",
           f"Hit rate {g.get('hit_rate', 0):.0%} · {g.get('read', '').split(' — ')[0].title()}")
    _source(fig, "calc/guidance_track.json")
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: guidance track record", [p]


def market_share(run, ticker, out):
    m, p = _calc(run, "market_share.json", "Industry size and market share")
    if not m:
        raise ChartError("no calc/market_share.json")
    rows = sorted(m["participants"], key=lambda r: -r["share_mid_pct"])[:8]
    fig = _fig(8, 1.9 + 0.45 * len(rows))
    ax = _axes(fig, left=2.0)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xlim(0, max(r["share_high_pct"] for r in rows) * 1.2)
    for i, r in enumerate(rows):
        y = len(rows) - 1 - i
        _bar(ax, y, r["share_mid_pct"], 0.5, S1, horizontal=True)
        if r["share_high_pct"] > r["share_low_pct"]:
            ax.plot([r["share_low_pct"], r["share_high_pct"]], [y, y], color=INK2, lw=1)
        ax.annotate(f"{r['share_mid_pct']:.1f}%", (r["share_high_pct"], y), xytext=(4, 0),
                    textcoords="offset points", va="center", fontsize=8, color=INK2)
    ax.set_yticks(range(len(rows)), [r["name"] for r in rows][::-1])
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Market share (%), bar = median size estimate, line = range across estimates")
    _title(fig, f"{ticker}: market share", f"Industry size estimates: {', '.join(m['size_sources'])}")
    _source(fig, "calc/market_share.json")
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: market share", [p]


NEG = "#e34948"        # diverging pole (reference palette red) for value deductions
TOTAL = "#1c5cab"      # blue step 550: the resulting per-share value


def sotp(run, ticker, out):
    d, p = _calc(run, "sotp.json", "Sum of the parts")
    if not d:
        raise ChartError("no calc/sotp.json")
    steps = [(r["name"], r["per_share"]) for r in d["segments"]]
    b = d["bridge_per_share"]
    for key, label in (("corporate", "Corporate costs"),
                       ("discount", f"Discount ({d.get('discount', 0):.0%})"), ("net_debt", "Net debt"),
                       ("other_claims", "Other claims"), ("investments", "Investments")):
        if abs(b.get(key, 0)) > 1e-9:
            steps.append((label, b[key]))
    n = len(steps) + 1
    fig = _fig(8, 1.9 + 0.42 * n)
    ax = _axes(fig, left=1.9, right=0.85)            # value column sits outside the plot
    run_total, lo, hi = 0.0, 0.0, 0.0
    for v in (x for _, x in steps):
        run_total += v
        lo, hi = min(lo, run_total), max(hi, run_total)
    hi = max(hi, d["price"], d["per_share"])
    ax.set_xlim(min(0, lo) * 1.1, hi * 1.12)
    ax.set_ylim(-0.6, n - 0.4)
    bw = _cap(ax, 0.55, horizontal=True)
    acc = 0.0
    for i, (name, v) in enumerate(steps):
        y = n - 1 - i
        start, end = acc, acc + v
        ax.add_patch(Rectangle((min(start, end), y - bw / 2), abs(v), bw, color=S1 if v >= 0 else NEG, lw=0,
                               zorder=2))
        ax.annotate(f"{v:+,.2f}", (1.0, y), xycoords=("axes fraction", "data"), xytext=(6, 0),
                    textcoords="offset points", va="center", ha="left", fontsize=8, color=INK2)
        acc = end
    ax.add_patch(Rectangle((0, -bw / 2), d["per_share"], bw, color=TOTAL, lw=0, zorder=2))
    ax.annotate(f"${d['per_share']:,.2f}", (1.0, 0), xycoords=("axes fraction", "data"), xytext=(6, 0),
                textcoords="offset points", va="center", ha="left", fontsize=8, color=INK, fontweight="semibold")
    ax.axvline(d["price"], color=INK2, lw=1, zorder=3)
    ax.annotate(f"Price ${d['price']:,.2f}", (d["price"], n - 0.55), xytext=(3, 0), textcoords="offset points",
                fontsize=8, color=INK2)
    ax.axvline(0, color=AXIS, lw=0.8)
    ax.set_yticks(range(n), ([nm for nm, _ in steps] + ["SOTP value per share"])[::-1])
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("$ per share")
    _title(fig, f"{ticker}: sum of the parts", f"Blue adds value, red deducts it; range "
           f"${d['per_share_low']:,.2f}–${d['per_share_high']:,.2f} across segment multiple ranges")
    _source(fig, "calc/sotp.json")
    fig.savefig(out)
    plt.close(fig)
    return f"{ticker}: sum of the parts", [p]


def _factor_specs(run):
    d, p = _calc(run, "factor_charts.json", "Factor charts")
    return (d or {}).get("charts", []), p


def factor_chart(run, ticker, out, spec, spec_path):
    """A critical-factor exhibit from calc/factor_charts.json (written by the run's own calc script
    from calc files, never typed). Types:
      ranges  one row per item: low-high line with a mid bar; optional vertical markers
      cases   one bar per case (category) for each panel; optional reference line per panel"""
    t = spec["type"]
    if t == "ranges":
        rows = spec["items"]
        fig = _fig(8, 2.1 + 0.42 * len(rows))
        ax = _axes(fig, left=spec.get("label_width", 3.2), right=0.5, top=1.05)
        hi = max([r["high"] for r in rows] + [m["value"] for m in spec.get("markers", [])])
        ax.set_xlim(0, hi * 1.15)
        ax.set_ylim(-0.6, len(rows) - 0.4)
        for i, r in enumerate(rows):
            y = len(rows) - 1 - i
            col = S2 if r.get("emphasis") else S1
            if r["high"] > r["low"]:
                ax.plot([r["low"], r["high"]], [y, y], color=col, lw=6, solid_capstyle="butt", alpha=0.35)
            ax.plot([r["low"], r["high"]], [y, y], color=col, lw=0, marker="|", ms=10)
            ax.annotate(f"{r['low']:g}–{r['high']:g}", (r["high"], y), xytext=(5, 0),
                        textcoords="offset points", va="center", fontsize=8, color=INK2)
        for k, m in enumerate(spec.get("markers", [])):
            c = [INK2, S3, S2][k % 3]
            ax.axvline(m["value"], color=c, lw=1.2, ls="--" if k else "-", zorder=3)
            ax.annotate(f"{m['label']} {m['value']:g}", (m["value"], len(rows) - 0.5), xytext=(3, 2 + 10 * k),
                        textcoords="offset points", fontsize=8, color=c)
        ax.set_yticks(range(len(rows)), [r["label"] for r in rows][::-1])
        ax.grid(axis="y", visible=False)
        ax.set_xlabel(spec.get("unit", ""))
    elif t == "cases":
        panels = spec["panels"]
        fig = _fig(8, 3.9)
        W = 1.0 / len(panels)
        for k, pnl in enumerate(panels):
            ax = fig.add_axes((k * W + 0.075, 0.17, W - 0.11, 0.55))
            cats = [c["label"] for c in pnl["bars"]]
            vals = [c["value"] for c in pnl["bars"]]
            top = max(vals + [pnl.get("reference", {}).get("value", 0)])
            low = min(0, min(vals))
            ax.set_xlim(-0.6, len(cats) - 0.4)
            ax.set_ylim(low, top * 1.25)
            for i, (c, val) in enumerate(zip(pnl["bars"], vals)):
                _bar(ax, i, val, 0.6, S2 if c.get("emphasis") else S1)
                ax.annotate(pnl.get("fmt", "{:.1f}").format(val), (i, val), xytext=(0, 3),
                            textcoords="offset points", ha="center", fontsize=8, color=INK2, bbox=LABEL,
                            zorder=4)
            ref = pnl.get("reference")
            title = pnl["title"]
            if ref:
                ax.axhline(ref["value"], color=INK2, lw=1, ls="--", zorder=3)
                title += f"\n– – {ref['label']}: {pnl.get('fmt', '{:.1f}').format(ref['value'])}"
            ax.set_xticks(range(len(cats)), cats)
            ax.grid(axis="x", visible=False)
            ax.set_title(title, fontsize=9, color=INK2, loc="left")
    else:
        raise ChartError(f"unknown factor chart type {t}")
    _title(fig, spec["title"], spec.get("subtitle", ""))
    _source(fig, spec.get("source_note", "calc/factor_charts.json"))
    fig.savefig(out)
    plt.close(fig)
    srcs = [spec_path] + [os.path.join(run, s) for s in spec.get("sources", []) if os.path.exists(os.path.join(run, s))]
    return spec["title"], srcs


CHARTS = {"price_vs_benchmark": price_vs_benchmark, "revenue_margin": revenue_margin, "estimates": estimates,
          "scenarios": scenarios, "segment_mix": segment_mix, "valuation_history": valuation_history,
          "guidance_track": guidance_track, "market_share": market_share, "sotp": sotp}


def build(run: str, only: list[str] | None = None) -> dict:
    ticker = os.path.basename(os.path.dirname(os.path.abspath(run))).upper()
    os.makedirs(os.path.join(run, "charts"), exist_ok=True)
    made, skipped = [], []
    for cid, fn in CHARTS.items():
        if only and cid not in only:
            continue
        out = os.path.join(run, "charts", f"{cid}.png")
        try:
            title, srcs = fn(run, ticker, out)
        except ChartError as e:
            skipped.append({"id": cid, "required": cid in REQUIRED, "reason": str(e)})
            continue
        made.append({"id": cid, "file": f"charts/{cid}.png", "title": title, "required": cid in REQUIRED,
                     "sha256": _sha(out),
                     "sources": [{"path": os.path.relpath(s, run), "sha256": _sha(s)} for s in srcs]})
    specs, sp = _factor_specs(run)
    for spec in specs:
        cid = spec["id"]
        if only and cid not in only:
            continue
        out = os.path.join(run, "charts", f"{cid}.png")
        try:
            title, srcs = factor_chart(run, ticker, out, spec, sp)
        except (ChartError, KeyError) as e:
            skipped.append({"id": cid, "required": False, "reason": str(e)})
            continue
        made.append({"id": cid, "file": f"charts/{cid}.png", "title": title, "required": False,
                     "sha256": _sha(out),
                     "sources": [{"path": os.path.relpath(s, run), "sha256": _sha(s)} for s in srcs]})
    return {"charts": made, "skipped": skipped, "palette": PALETTE_NOTE,
            "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True)
    p.add_argument("--only", help="comma list of chart ids")
    x = p.parse_args(argv)
    res = build(x.run, x.only.split(",") if x.only else None)
    path = os.path.join(x.run, "calc", "charts.json")
    if x.only and os.path.exists(path):                     # merge a partial rebuild into the manifest
        old = json.load(open(path))["result"]
        keep = [c for c in old["charts"] if c["id"] not in {m["id"] for m in res["charts"]}]
        res["charts"] = keep + res["charts"]
    json.dump({"calc": "Charts", "result": res}, open(path, "w"), indent=2)
    for c in res["charts"]:
        print(f"made     {c['file']}  ({c['title']})")
    for s in res["skipped"]:
        print(f"{'MISSING' if s['required'] else 'skipped'}  {s['id']}: {s['reason']}")
    print(f"saved -> {path}")
    return 1 if any(s["required"] for s in res["skipped"]) else 0


if __name__ == "__main__":
    sys.exit(main())
