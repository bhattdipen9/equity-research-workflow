"""Regression tests: every fixture is an answer key from the Guidance materials
(Learner Workbook, slides, reference cards). If these fail, the engine is wrong.
Run:  python3 -m pytest -q tests   (or: python3 tests/test_er_calc.py)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import er_calc as E  # noqa: E402


def close(a, b, tol=0.01):
    return abs(a - b) <= tol


# ---- Unit 1: materiality (workbook FDX FY2022, 10% threshold) -------------
def test_fdx_magic_number():
    r = E.materiality(eps=14.41, shares=265, threshold=0.10, tax_rate=0.22,
                      revenue=93512, operating_margin=6523 / 93512)
    assert close(r["delta_net_income"], 381.9, 0.5)          # workbook: $382
    assert close(r["magic_number_pretax"], 489.6, 0.5)       # workbook: $490
    assert close(r["price_test_pct_of_revenue"], 0.0052, 0.0002)  # workbook: 0.5%
    assert close(r["volume_test_revenue"], 7019, 5)          # workbook: $7,019
    m = r["magic_number_pretax"]
    assert E.classify_item(0.01 * 93512, m) == "MATERIAL"     # fuel surcharge +1pt
    assert E.classify_item(150, m) == "NOT MATERIAL"          # pension +$150m
    assert E.classify_item(1000 * 0.07, m) == "NOT MATERIAL"  # $1bn USPS volume


def test_slide_magic_number_5pct():
    # slides pp.26-30: EPS 0.88, 53.9m shares, 34% tax, 5% -> ~$3.6m; volume $24m; price 0.5%
    r = E.materiality(0.88, 53.9, 0.05, 0.34, revenue=698, operating_margin=0.15)
    assert close(r["magic_number_pretax"], 3.59, 0.02)
    assert close(r["volume_test_revenue"], 23.95, 0.15)
    assert close(r["price_test_pct_of_revenue"], 0.0051, 0.0002)


def test_materiality_rejects_negative_eps():
    try:
        E.materiality(-1, 100, 0.05, 0.2)
        assert False
    except E.InputError:
        pass


# ---- EPIC gate (DRC exhibit 2, FedEx 2006) ---------------------------------
def test_epic_gate_blocks_failing_element():
    rows = [
        {"factor": "Cost mgmt", "E": 5, "P": 4, "I": 4, "C": 5},
        {"factor": "Fuel surcharge", "E": 5, "P": 4, "I": 4, "C": 4},
        {"factor": "Acquisitions", "E": 5, "P": 3, "I": 2, "C": 5},   # total 15 but I fails
        {"factor": "GDP growth", "E": 5, "P": 3, "I": 2, "C": 3},
        {"factor": "Senior mgmt change", "E": 5, "P": 2, "I": 2, "C": 4},
    ]
    out = {r.factor: r for r in E.epic_rank(rows)}
    assert out["Cost mgmt"].total == 18 and out["Cost mgmt"].gate == "CRITICAL"
    assert out["Fuel surcharge"].gate == "CRITICAL"
    assert out["Acquisitions"].gate.startswith("DEPRIORITISE")
    assert out["GDP growth"].gate.startswith("DEPRIORITISE")
    assert out["Senior mgmt change"].gate.startswith("WATCH")


# ---- Catalyst score [4.4] --------------------------------------------------
def test_catalyst_fedex_high_and_unknown_timing_low():
    assert E.catalyst_score(5, 5, 5, 5, True)["grade"] == "HIGH"
    assert E.catalyst_score(5, 5, 5, 5, False)["grade"].startswith("LOW")


# ---- ADViCE template answer keys (workbook) --------------------------------
def test_advice_mcd():
    r = E.advice_target(96, 5.80, 6.20, 7.00, 15.0)
    assert close(r["C_current_multiple"], 16.55)
    assert close(r["E_premium_to_market"], 0.1034, 0.0005)
    assert close(r["O_price_target"], 115.86)
    assert close(r["P_return"], 0.207, 0.001)
    assert close(r["N_target_vs_current_multiple"], 0.0, 1e-9)
    assert "forecast" in r["verdict"]


def test_advice_sbux():
    r = E.advice_target(75, 2.70, 3.20, 2.85, 15.0, future_premium=0.60)
    assert close(r["M_target_multiple"], 24.0)
    assert close(r["O_price_target"], 68.40)
    assert close(r["J_analyst_vs_cons_Y2"], -0.109, 0.001)


def test_advice_cmg():
    r = E.advice_target(554, 13.00, 15.50, 16.00, 15.0, future_premium=2.00)
    assert close(r["O_price_target"], 720.0)
    assert close(r["P_return"], 0.2996, 0.001)
    # forecast only +3%: below 10% threshold; multiple +6%: below => not differentiated
    assert r["verdict"].startswith("NOT DIFFERENTIATED")


# ---- Four Scenarios waterfall (slides p.231-235) ---------------------------
def test_waterfall_scenarios():
    expect = {"A": (5.60, 10, 56.0, 6, 0, 0), "B": (6.00, 10, 60.0, 6, 4, 0),
              "C": (6.00, 11, 66.0, 6, 4, 6), "D": (6.60, 12, 79.20, 6, 10, 13.2)}
    for k, (eps, mult, tgt, t, f, v) in expect.items():
        r = E.waterfall(50, 5.00, 5.60, eps, mult)
        assert close(r["target"], tgt), k
        assert close(r["time_passage_effect"], t), k
        assert close(r["forecast_effect"], f), k
        assert close(r["valuation_effect"], v), k


def test_workbook_effect_attribution_mcd():
    r = E.waterfall(96, 5.80, 6.20, 7.00, 96 / 5.80)
    assert close(r["time_passage_effect"], 6.62)
    assert close(r["forecast_effect"], 13.24)
    assert close(r["valuation_effect"], 0.0)


# ---- Relative P/E (slides p.172) -------------------------------------------
def test_relpe_target():
    r = E.relpe_target(1.00, 1.10, 14, 1.00, 1.10)
    assert close(r["outside_view_target"], 14.00)
    assert close(r["inside_view_target"], 16.94)


def test_relpe_reverts_market_only_when_far_from_mean():
    r = E.relpe_target(1.0, 1.0, 18, 1.0, 1.0, market_mult_mean=14)
    assert r["future_market_multiple"] == 14
    r = E.relpe_target(1.0, 1.0, 14.5, 1.0, 1.0, market_mult_mean=14)
    assert r["future_market_multiple"] == 14.5


# ---- Scenarios (NDT slide p.323) -------------------------------------------
def test_ndt_scenarios():
    price = 14.17
    cases = [{"name": "Upside", "metric": 1.30, "multiple": 14.0},
             {"name": "Base", "metric": 1.20, "multiple": 14.1667},
             {"name": "Downside", "metric": 1.00, "multiple": 14.0}]
    r = E.scenarios(price, cases)
    by = {c["name"]: c for c in r["cases"]}
    assert close(by["Base"]["target"], 17.0)
    assert close(by["Base"]["price_return"], 0.20, 0.002)


def test_scenarios_require_all_three_and_valid_probs():
    for bad in ([{"name": "Base", "target": 10}],
                [{"name": "Base", "target": 10, "prob": 0.5},
                 {"name": "Upside", "target": 12, "prob": 0.3},
                 {"name": "Downside", "target": 8, "prob": 0.3}]):
        try:
            E.scenarios(10, bad)
            assert False
        except E.InputError:
            pass


# ---- DCF / reverse DCF consistency -----------------------------------------
def test_reverse_dcf_round_trip():
    fcff0, wacc, g, years = 100.0, 0.09, 0.025, 10
    growth = 0.06
    cfs = [fcff0 * (1 + growth) ** (i + 1) for i in range(years)]
    ev = E.dcf(cfs, wacc, g, 0.0, 1.0)["enterprise_value"]
    r = E.reverse_dcf(price=ev / 50, diluted_shares=50, net_debt=0, fcff0=fcff0,
                      wacc=wacc, terminal_growth=g, years=years)
    assert close(r["implied_fcff_cagr"], growth, 1e-6)


def test_dcf_rejects_g_above_wacc():
    try:
        E.dcf([1, 1, 1], 0.03, 0.04, 0, 1)
        assert False
    except E.InputError:
        pass


def test_ev_bridge():
    r = E.ev_bridge(ev=1000, debt=300, cash=50, diluted_shares=10, minorities=20)
    assert close(r["per_share"], 73.0)


def test_consensus_flags():
    r = E.consensus_quality(mean=2.0, low=1.5, high=2.6, n=2, our_estimate=2.3)
    assert any("THIN" in f for f in r["flags"])
    assert any("DISPERSION" in f for f in r["flags"])
    assert r["differentiated_forecast"] is True


# ---- Industry & competitive analysis (CFA L1 2027 Equities LM9 answer keys) ----
def test_lm9_woolworths_coles_share():
    # ABS food retail AUD170.45bn; segment revenue only (not total revenue)
    r = E.market_share([{"source": "ABS", "value": 170.45}],
                       [{"name": "WOW", "revenue": 50.741, "basis": "Australian Food segment"},
                        {"name": "COL", "revenue": 39.042, "basis": "Supermarkets segment"}])
    s = {p["name"]: p["share_mid_pct"] for p in r["participants"]}
    assert close(s["WOW"], 29.8, 0.05) and close(s["COL"], 22.9, 0.05)
    assert any("SINGLE SIZE" in f for f in r["flags"])


def test_lm9_beer_fragmentation():
    # BICS bottom-up USD250.87bn vs Euromonitor top-down USD750bn -> ~two-thirds outside listed brewers
    r = E.market_share([{"source": "Euromonitor", "value": 750}],
                       [{"name": "BICS listed brewers", "revenue": 250.87, "basis": "beer revenue"}])
    assert close(r["coverage_of_median"], 0.3345, 0.001)
    assert any("FRAGMENTED" in f for f in r["flags"])


def test_lm9_market_share_scope_mismatch():
    r = E.market_share([{"source": "A", "value": 100}, {"source": "B", "value": 120}],
                       [{"name": "X", "revenue": 110, "basis": "total revenue"}])
    assert any("BOTTOM-UP EXCEEDS" in f for f in r["flags"])
    assert close(r["participants"][0]["share_low_pct"], 91.67, 0.01)
    assert close(r["participants"][0]["share_high_pct"], 110.0, 0.01)


def test_lm9_hhi_merger():
    r = E.hhi([30, 20, 10, 10, 10, 10, 10], merge=(5, 6))
    assert close(r["hhi"], 1800) and close(r["hhi_post_merger"], 2000) and close(r["delta_hhi"], 200)
    assert r["merger_scrutiny_flag"] is True


def test_lm9_hhi_beer_bics_and_topdown():
    # The curriculum fixes the tail at 90 and 196 firms of 0.4%; its rounded named shares
    # do not sum exactly to the complement, so the count is passed explicitly.
    top = [21, 13.1, 5.8, 5.7, 4.7, 4.3, 3.3, 2.7, 2.1, 1.9]
    r1 = E.hhi(top, residual_unit_pct=0.4, residual_firms=90)
    assert close(r1["hhi"], 759.92)
    assert any("do not sum" in f for f in r1["flags"])            # 64.6% + 36% != 100%
    r2 = E.hhi([7, 4.4, 1.9, 1.9, 1.6, 1.4, 1.1, 0.9, 0.7, 0.6], residual_unit_pct=0.4,
               residual_firms=196)
    assert close(r2["hhi"], 114.33)
    r3 = E.hhi(top, residual_unit_pct=0.4)                        # derived tail: 35.4 / 0.4
    assert close(r3["residual_firms"], 88.5)


def test_lm9_hhi_unallocated_flag():
    r = E.hhi([40, 30])
    assert any("lower bound" in f for f in r["flags"])


def test_roic_spread():
    r = E.roic_spread([{"name": "A", "year": 2025, "wacc": 0.08, "ebit": 100, "tax_rate": 0.25,
                        "ic_begin": 600, "ic_end": 900},
                       {"name": "B", "year": 2025, "wacc": 0.10, "nopat": 30, "ic_begin": 500,
                        "ic_end": 500}])
    a = r["firm_years"][0]
    assert close(a["roic"], 0.10, 1e-9) and close(a["roic_to_wacc"], 1.25, 1e-9)
    ind = r["industry_by_year"]["2025"]
    assert close(ind["industry_roic"], 105 / 1250, 1e-9)          # (75+30)/(750+500)
    assert close(ind["ic_weighted_wacc"], (0.08 * 750 + 0.10 * 500) / 1250, 1e-9)


def test_industry_growth_classes():
    gdp = [100 * 1.03 ** k for k in range(10)]
    grow = [100 * 1.12 ** k for k in range(10)]
    assert E.industry_growth(grow, gdp)["indicative_class"].startswith("GROWTH")
    gdp2 = [100, 103, 101, 105, 108, 104, 109, 113, 110, 115]
    cyc = [100]
    for k in range(1, 10):
        cyc.append(cyc[-1] * (1 + 3 * (gdp2[k] / gdp2[k - 1] - 1)))
    r = E.industry_growth(cyc, gdp2)
    assert close(r["elasticity_beta"], 3.0, 1e-6) and r["indicative_class"].startswith("CYCLICAL")


# ---- Full-report front page (NVT run 2026-11-26 figures as the key) ----------
def test_key_data_nvt():
    r = E.key_data(103.71, 164.0, 2196.6, 1121.8, 184.64, 93.22, adv_shares=2.80, dividend_annual=0.84)
    assert close(r["market_cap"], 17008.4, 0.1)                   # report: $17,008m
    assert close(r["net_debt"], 1074.8, 0.01)                     # report: $1,074.8m
    assert close(r["dividend_yield"], 0.0081, 0.0001)             # report: 0.8%
    assert close(r["pct_below_52w_high"], 0.438, 0.001)           # report: 43.8% below the high
    assert not r["flags"]
    assert E.key_data(200, 10, 0, 0, 184.64, 93.22)["flags"]       # price outside range


def test_estimates_table():
    r = E.estimates_table(103.71, 19834, [
        {"label": "FY2027E", "ours": {"revenue": 7444.6, "ebitda": 1546.9, "eps": 6.81},
         "consensus": {"revenue": 7619.9, "ebitda": None, "eps": 7.03}}])
    y = r["years"][0]
    assert close(y["pe_ours"], 15.23, 0.01) and close(y["pe_consensus"], 14.75, 0.01)
    assert close(y["ev_ebitda_ours"], 12.82, 0.01)                # report: 12.82x
    assert close(y["eps_diff"], -0.0313, 0.0001)                  # report: -3.1%
    assert "FY2027E consensus ebitda" in r["gaps"] and "flag" in r


# ---- Company overview (NVT 10-K FY2025 / 10-Q Q3 2026 figures as the key) ----
def test_mix_check_nvt_segments_and_pct():
    r = E.mix_check([
        {"name": "Segments FY2025", "period": "FY2025", "unit": "value", "total": 3893.1, "source": "10-K",
         "rows": [{"name": "Systems Protection", "value": 2592.9}, {"name": "Electrical Connections", "value": 1300.2}]},
        {"name": "Vertical 9M 2026", "period": "9M 2026", "unit": "pct", "source": "10-Q Note 2",
         "rows": [{"name": "Infrastructure", "value": 57.8}, {"name": "Industrial", "value": 24.3},
                  {"name": "Commercial & residential", "value": 17.9}]}])
    assert r["verdict"] == "PASS"
    assert close(r["tables"][0]["shares_pct"]["Systems Protection"], 66.6, 0.05)


def test_mix_check_catches_missing_segment():
    r = E.mix_check([{"name": "Segments", "period": "FY2025", "unit": "value", "total": 3893.1, "source": "x",
                      "rows": [{"name": "A", "value": 2592.9}, {"name": "B", "value": 1000.0}]}])
    assert r["verdict"] == "FAIL" and close(r["tables"][0]["difference"], -300.2, 0.01)


def test_news_coverage():
    def it(i, g, topic, tier=3, d="2026-10-01"):
        return {"id": f"E{i}", "date_published": d, "outlet": "x", "tier": tier, "topic": topic,
                "headline": "h", "url": "https://x", "independence_group": g}
    topics = list(E.NEWS_TOPICS)
    items = [it(i, f"G{i}", topics[i % 5]) for i in range(8)]
    items.append(it(8, "G0", "deals"))                         # syndicated copy: same group
    r = E.news_coverage(items, "2026-11-27")
    assert r["verdict"] == "PASS" and r["independent_groups"] == 8 and r["items"] == 9
    r2 = E.news_coverage(items[:5], "2026-11-27")
    assert r2["verdict"] == "FAIL" and any("ONLY 5" in f for f in r2["flags"])
    r3 = E.news_coverage([x for x in items if x["topic"] != "legal_regulatory"], "2026-11-27", min_groups=5)
    assert r3["topics_missing"] == ["legal_regulatory"] and r3["verdict"] == "FAIL"
    r4 = E.news_coverage([x for x in items if x["topic"] != "legal_regulatory"], "2026-11-27", min_groups=5,
                         none_found=["legal_regulatory"])
    assert r4["verdict"] == "PASS"
    r5 = E.news_coverage(items + [it(20, "G20", "deals", d="2025-06-01")], "2026-11-27")
    assert r5["stale_or_future_items"] == ["E20"]


# ---- Management and governance -------------------------------------------
def test_guidance_track():
    rows = [{"period": f"FY{y}", "metric": "adj EPS", "kind": "initial", "low": 1.0, "high": 1.1, "actual": a}
            for y, a in zip(range(2021, 2025), (1.15, 1.2, 1.12, 1.05))]
    rows.append({"period": "FY2024", "metric": "adj EPS", "kind": "update", "low": 1.02, "high": 1.08, "actual": 1.05})
    r = E.guidance_track(rows)
    assert r["hit_rate"] == 1.0 and r["beat_rate"] == 0.75
    assert close(r["mean_surprise_vs_mid"], ((1.15 + 1.2 + 1.12 + 1.05) / 4) / 1.05 - 1, 1e-9)
    assert r["read"].startswith("CONSERVATIVE") and r["updates_lowered"] == 0 and r["updates_raised"] == 0
    bad = E.guidance_track([{"period": f"FY{y}", "metric": "rev", "low": 100, "high": 110, "actual": 90}
                            for y in range(4)])
    assert bad["read"].startswith("OPTIMISTIC")


def test_capital_allocation_nvt():
    # NVT 10-K FY2023-25 cash flow statement (continuing ops), $m
    yrs = [{"year": 2023, "cfo": 422.2, "capex": 65.6, "acquisitions": 1120.1, "buybacks": 60.8, "dividends": 116.8},
           {"year": 2024, "cfo": 501.0, "capex": 74.0, "acquisitions": 677.7, "buybacks": 100.0, "dividends": 126.8},
           {"year": 2025, "cfo": 649.0, "capex": 93.3, "acquisitions": 975.7, "divestitures": 1600.0,
            "buybacks": 253.1, "dividends": 130.4}]
    r = E.capital_allocation(yrs, 103.71, [{"name": "Maverick", "year": 2026, "price": 1750, "ebitda_at_deal": 152.2}])
    assert close(r["cumulative_fcf"], 1339.3, 0.01)
    assert close(r["net_acquisitions"], 1173.5, 0.01)
    assert any("ACQUISITIVE" in f for f in r["flags"]) and any("ABOVE FCF" in f for f in r["flags"])
    assert close(r["deals"][0]["entry_ev_ebitda"], 11.5, 0.05)
    r2 = E.capital_allocation([{"year": 1, "cfo": 100, "buybacks": 50, "buyback_shares": 0.5}], 80.0)
    assert close(r2["avg_buyback_price"], 100.0) and any("UNDER WATER" in f for f in r2["flags"])


def test_insider_summary():
    rows = [{"date": "2026-11-09", "name": "Dir A", "role": "Director", "type": "BUY", "shares": 3000, "price": 113.14},
            {"date": "2026-08-05", "name": "CEO B", "role": "Chief Executive Officer", "type": "SELL",
             "shares": 46261, "price": 164, "plan": "N"},
            {"date": "2026-11-01", "name": "Dir C", "role": "Director", "type": "BUY", "shares": 100, "price": 100},
            {"date": "2026-11-20", "name": "Dir D", "role": "Director", "type": "BUY", "shares": 100, "price": 100},
            {"date": "2024-01-01", "name": "Old", "role": "Director", "type": "SELL", "shares": 1, "price": 1}]
    r = E.insider_summary(rows, "2026-11-27")
    assert r["open_market_buys"] == 3 and r["sells"] == 1 and r["distinct_buyers"] == 3
    assert close(r["sell_value"], 46261 * 164)
    assert any("CLUSTER" in f for f in r["flags"]) and any("CEO/CFO" in f for f in r["flags"])


def test_accounting_quality_nvt_facts():
    rows = [{"period_end": "2023-12-31", "net_income": 567.1e6, "cfo": 528.1e6, "revenue": 2668.9e6, "sbc": 21.8e6,
             "eps_diluted": 3.37},
            {"period_end": "2024-12-31", "net_income": 331.8e6, "cfo": 643.1e6, "revenue": 3006.1e6, "sbc": 27.3e6,
             "eps_diluted": 1.97},
            {"period_end": "2025-12-31", "net_income": 710.2e6, "cfo": 465.2e6, "revenue": 3893.1e6, "sbc": 37.5e6,
             "eps_diluted": 4.31}]
    r = E.accounting_quality(rows, {"2025": 3.35})
    y25 = r["years"][-1]
    assert close(y25["cfo_to_ni"], 465.2 / 710.2, 1e-9) and close(y25["sbc_pct_revenue"], 37.5 / 3893.1, 1e-9)
    # CFO/NI: 2023 0.93, 2024 1.94, 2025 0.66 (NI includes the Thermal disposal gain) -> one weak year, no flag
    assert not any("WEAK CASH CONVERSION" in f for f in r["flags"])
    weak = [dict(x, cfo=x["net_income"] * 0.6) for x in rows]
    assert any("WEAK CASH CONVERSION" in f for f in E.accounting_quality(weak)["flags"])
    assert y25["adj_to_gaap_gap"] < 0                                 # GAAP incl. disposal gain exceeds adjusted


# ---- Sum of the parts (hand-checked arithmetic) ------------------------------
def _sotp_case(**kw):
    segs = [{"name": "A", "metric": "EBITDA FY27E", "value": 100, "multiple": 10, "low": 8, "high": 12,
             "peers": "peer set A"},
            {"name": "B", "metric": "EBITDA FY27E", "value": 50, "multiple": 6, "low": 5, "high": 7,
             "peers": "peer set B"}]
    args = dict(net_debt=300, shares=10, price=80, corporate={"value": -20, "multiple": 8},
                other_claims=[{"name": "NCI", "value": 40}], investments=[{"name": "JV stake", "value": 60}],
                group_metric=130)
    args.update(kw)
    return E.sotp(segs, **args)


def test_sotp_value_and_range():
    r = _sotp_case()
    # gross 1,000 + 300 = 1,300; corporate -160 -> EV 1,140; - 300 - 40 + 60 = 860 -> 86.0 per share
    assert close(r["gross_segment_ev"], 1300) and close(r["enterprise_value"], 1140)
    assert close(r["per_share"], 86.0) and close(r["upside"], 86 / 80 - 1, 1e-9)
    # low: 800 + 250 - 160 - 280 = 610 -> 61.0; high: 1,200 + 350 - 160 - 280 = 1,110 -> 111.0
    assert close(r["per_share_low"], 61.0) and close(r["per_share_high"], 111.0)
    assert close(r["implied_group_multiple"], 1140 / 130, 1e-9) and not r["flags"]
    b = r["bridge_per_share"]
    assert close(sum(b.values()), r["per_share"], 1e-9)


def test_sotp_flags_and_discount():
    r = _sotp_case(group_metric=150)                     # parts 130 vs group 150
    assert any("DON'T ADD UP" in f for f in r["flags"])
    r2 = _sotp_case(corporate=None, group_metric=None)
    assert any("NO CORPORATE" in f for f in r2["flags"])
    try:
        _sotp_case(discount=0.1)
        assert False, "discount without rationale must fail"
    except E.InputError:
        pass
    r3 = _sotp_case(discount=0.1, discount_rationale="no catalyst to separate; history of holdco discount")
    assert close(r3["enterprise_value"], 1140 * 0.9) and close(r3["per_share"], (1026 - 280) / 10)
    assert close(sum(r3["bridge_per_share"].values()), r3["per_share"], 1e-9)
    assert close(r3["bridge_per_share"]["discount"], -11.4, 1e-9)        # 10% of 1,140 over 10 shares



def test_wacc_capm_and_flags():
    r = E.wacc(rf=0.04, beta=1.5, erp=0.05, cost_of_debt=0.06, tax_rate=0.25, equity_value=800.0, debt=200.0)
    assert abs(r["re"] - 0.115) < 1e-12 and abs(r["rd_after_tax"] - 0.045) < 1e-12
    assert abs(r["wacc"] - (0.8 * 0.115 + 0.2 * 0.045)) < 1e-12 and not r["flags"]
    r = E.wacc(rf=0.04, beta=1.5, erp=0.05, cost_of_debt=0.03, tax_rate=0.25, equity_value=800.0, debt=200.0,
               re=0.12)
    assert any("RE MISMATCH" in f for f in r["flags"]) and any("BELOW RISK-FREE" in f for f in r["flags"])
    d = E.dcf([100, 110, 120], 0.09, 0.03, 0.0, 10.0)
    assert d["assumptions"]["wacc"] == 0.09

if __name__ == "__main__":
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print("PASS", name)
            except Exception as ex:  # noqa: BLE001
                fails += 1
                print("FAIL", name, repr(ex))
    sys.exit(1 if fails else 0)
