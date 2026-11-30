"""Every multiple used in 07_valuation.md, with its source (er-valuation hard rules). P/E on FY2027 adjusted EPS
(provider forward P/E = next fiscal year, FY2027 for December filers); NTM from 2026-11-27 ~ FY2027 (one month of FY2026 left)."""
import json
snap = json.load(open("01_data/snapshot_STRL.json")); pe = json.load(open("calc/pe_history_stats.json"))
peers = json.load(open("calc/peer_multiples.json")); sm = json.load(open("calc/scenario_metrics.json"))
price = snap["last_close"]; cons_fy27 = snap["consensus_eps"]["+1y"]["avg"]; ttm_gaap = snap["info"]["trailingEps"]
current = price / cons_fy27
import csv
_pe = list(csv.DictReader(open("01_data/ttm_pe_history.csv")))
ttm_lagged = float(_pe[-1]["ttm_eps"])   # the trailing EPS behind the latest point of the P/E series (45-day reporting lag)
conv = cons_fy27 / ttm_lagged        # forward-adjusted / trailing-GAAP ratio on the SAME EPS basis as the P/E series (red-team fix; was provider TTM $17.83)
conv_provider_ttm = cons_fy27 / ttm_gaap
hist = pe["by_window"]["2019-2023"]
out = {
 "price": price, "price_date": snap["last_close_date"], "cons_fy27_adj_eps": cons_fy27, "ttm_gaap_eps_provider": ttm_gaap,
 "current_multiple_fy27": current,
 "conversion_ratio_fwd_adj_to_ttm_gaap": conv, "ttm_eps_lagged_series": ttm_lagged,
 "conversion_ratio_alt_provider_ttm": conv_provider_ttm, "hist_2019_23_mean_as_fwd_adj_alt": hist["mean"] / conv_provider_ttm,
 "time_passage_sensitivity_fy28_at_current_multiple": sm["base_lines"]["2028"]["adj_eps"] * current,
 "hist_2019_23_ttm_mean": hist["mean"], "hist_2019_23_ttm_min": hist["min"], "hist_2019_23_ttm_max": hist["max"],
 "hist_2019_23_mean_as_fwd_adj": hist["mean"] / conv,
 "hist_2024_26_ttm_mean_as_fwd_adj": pe["by_window"]["2024-2026"]["mean"] / conv,
 "peer_fwd_pe": peers["fwd_pe"], "peer_list": peers["peers"],
 "multiples_chosen": {"Downside": hist["mean"] / conv, "Base": current, "Upside": peers["fwd_pe"]["q1"]},
 "multiples_rationale": {
   "Downside": "STRL's own 2019-2023 (pre-data-center) trailing GAAP P/E mean, converted to forward-adjusted with the consensus/trailing ratio",
   "Base": "Today's multiple on FY2027 consensus held flat (ADViCE default, N = 0)",
   "Upside": "Peers-only lower quartile of provider forward P/E: no durable moat and higher beta argue against the peer median"},
 "eps": {k: v["adj_eps"] for k, v in sm["cases"].items()},
}
w = out["eps"]["worst"]
out["downside_multiple_sensitivity"] = {"6.41x 2019-23 mean (lag-consistent conversion)": w * hist["mean"] / conv,
    "8.24x 2019-23 mean (provider-TTM conversion)": w * hist["mean"] / conv_provider_ttm,
    "peer minimum fwd P/E": w * peers["fwd_pe"]["min"], "today's multiple": w * current}
out["downside_multiple_sensitivity_vs_price"] = {k: v / price - 1 for k, v in out["downside_multiple_sensitivity"].items()}
out["upside_at_peer_median"] = out["eps"]["best"] * peers["fwd_pe"]["median"]
json.dump(out, open("calc/valuation_inputs.json", "w"), indent=1); print(json.dumps(out, indent=1))
