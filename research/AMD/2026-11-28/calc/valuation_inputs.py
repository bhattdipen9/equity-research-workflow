"""Every multiple used in 07_valuation.md, with its source. P/E on FY2027 adjusted EPS (provider forward P/E = next fiscal year = FY2027
for AMD; one month of FY2026 remains, so NTM ~ FY2027). Peers-only statistics exclude AMD."""
import json, statistics, os
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
snap = json.load(open(f"{RUN}/01_data/snapshot_AMD.json")); comps = json.load(open(f"{RUN}/01_data/comps.json"))
sm = json.load(open(f"{RUN}/calc/scenario_metrics.json")); pec = json.load(open(f"{RUN}/calc/pe_context.json"))
hist = json.load(open(f"{RUN}/calc/pe_history_stats.json"))
price = 424.54; cons27 = snap["consensus_eps"]["+1y"]["avg"]
peers = {r["ticker"]: r["fwd_pe"] for r in comps["rows"] if r["ticker"] != "AMD"}
pv = sorted(v for v in peers.values() if v)
q = statistics.quantiles(pv, n=4)
current = price / cons27
out = dict(price=price, cons_fy27_adj_eps=cons27, current_multiple_fy27=current,
           peer_fwd_pe=peers, peer_fwd_pe_stats=dict(min=min(pv), q1=q[0], median=statistics.median(pv), q3=q[2], max=max(pv)),
           amd_fy27_pe_2026_09_01=pec["~2026-08-30 (90 days ago) price 459.6 on 2026-09-01"]["fy27_pe"],
           amd_fy27_pe_2026_10_06=pec["2026-10-06 peak price vs 60-day-ago FY27 EPS (~2026-09-29)"]["fy27_pe"],
           trailing_nongaap_pe_history=dict((k, hist[k]) for k in ("n", "mean", "median", "min", "max", "current", "pctile", "z")),
           eps={k: sm[k]["adj_eps_2027"] for k in ("worst", "base", "best")})
out["multiples_chosen"] = {"Downside": out["peer_fwd_pe_stats"]["median"], "Base": current, "Upside": out["amd_fy27_pe_2026_09_01"]}
out["multiples_rationale"] = {
  "Downside": "Peers-only median provider forward P/E (NVDA, AVGO, MRVL, INTC, QCOM): if the 2027 ramp disappoints, AMD's premium to peers (no ROIC-WACC spread, narrow moat) has no support",
  "Base": "Today's FY2027 multiple held flat (ADViCE default, N = 0)",
  "Upside": "AMD's own FY2027 P/E on 2026-09-01 (before the October peak and the sector de-rating): a recovery of sector risk appetite, not a re-rating above recent history"}
out["fy27_basis_values_not_targets"] = {k: out["eps"][{"Downside": "worst", "Base": "base", "Upside": "best"}[k]] * m for k, m in out["multiples_chosen"].items()}
out["pe_fy27_on_our_eps"] = price / out["eps"]["base"]
out["invariance_check_target_at_consensus_eps"] = cons27 * current
out["sensitivities"] = {"base_eps_at_peer_median": out["eps"]["base"] * out["peer_fwd_pe_stats"]["median"],
                        "base_eps_at_oct_peak_multiple": out["eps"]["base"] * out["amd_fy27_pe_2026_10_06"],
                        "worst_eps_at_current_multiple": out["eps"]["worst"] * current,
                        "best_eps_at_current_multiple": out["eps"]["best"] * current,
                        "time_passage_fy28_base_eps_at_current_multiple": 19.63 * current}
json.dump(out, open(f"{RUN}/calc/valuation_inputs.json", "w"), indent=1); print(json.dumps(out, indent=1))
