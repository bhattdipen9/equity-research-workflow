"""Research view v3 (2026-11-29): server CPU growth set to management's 2026-11-03 guide that server revenue will "double year-over-year in 2027"
(primary S&P transcript via Capital IQ [E904]); v2 used the superseded ">70%" (Q2 call, Citi TMT [E802][E907]). Consensus-implied AI revenue now
uses the same server doubling. Also reports consensus-implied GW at the low end of the $15-20bn per GW range analysts attribute to AMD [E906].
v2 header follows. Research view v2 (after red team, 2026-11-28) for F1 (2027 Data Center revenue: AI GPU GW x $/GW + server CPU) and the secondary
Data Center margin view. Changes vs v1 (09_red_team.md): (1) no unsourced 0.3 GW slip haircut - GW = bottom-up midpoint 2.42 [E601-E626];
(2) server CPU from management's own guide: FY26 base $19.5bn (half of Counterpoint's '2x goal ~ $39bn' [E605]) x 1.70 ('more than 70%',
CFO, Citi TMT [E802]); FY26 AI = FY26E DC - server = $13.9bn; (3) contra-revenue charged 100% to operating income (it is a price
reduction), not at the segment margin [E810]; (4) EPS bridge = exact Data Center OI gap vs consensus-implied DC OI [E809].
$/GW: bottom-up $8.65 / $14.21 / $19.21bn per IT GW [E671]; contra $0.38bn per GW (illustrative even spread) [E707]."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cons = json.load(open(os.path.join(HERE, "consensus_implied_dc.json")))
DC26 = 21039.0 + round(8546.0 * 1.50, 1)      # v4: Q4 data center ~+50% q/q per the Q3-26 guide [E913]
SERVER26 = 19500.0
AI26 = DC26 - SERVER26
CONTRA = 380.0
CONS_DC_MARGIN = json.load(open(os.path.join(HERE, "consensus_implied_margin.json")))["implied_dc_margin"]   # v4: E753 method on the v4 proxy
MAGIC = json.load(open(os.path.join(HERE, "materiality.json")))["result"]["magic_number_pretax"]   # v4: quarterly NTM basis
SERVER_G_GUIDE = 1.00            # "double year-over-year in 2027" [E904]
cases = {"base": dict(gw=2.42, per_gw=14210.0, server_g=SERVER_G_GUIDE, m=0.3675),
         "best": dict(gw=3.2, per_gw=17500.0, server_g=1.20, m=0.39),
         "worst": dict(gw=1.4, per_gw=11000.0, server_g=0.70, m=0.335)}
out = {"inputs": dict(dc26_m=DC26, server26_m=SERVER26, ai26_m=AI26, contra_per_gw_m=CONTRA, consensus_dc27_m=cons["implied_dc27"],
                      consensus_dc_margin=CONS_DC_MARGIN), "cases": {}}
for k, c in cases.items():
    server = SERVER26 * (1 + c["server_g"])
    ai_gross = c["gw"] * c["per_gw"]
    contra = c["gw"] * CONTRA
    dc_gross = server + ai_gross
    dc_net = dc_gross - contra
    dc_oi = c["m"] * dc_gross - contra
    out["cases"][k] = dict(gw=c["gw"], rev_per_gw_m=c["per_gw"], server_m=round(server, 1), server_growth=c["server_g"],
                           ai_net_m=round(ai_gross - contra, 1), ai_growth=round((ai_gross - contra) / AI26 - 1, 4),
                           dc_rev_m=round(dc_net, 1), dc_growth=round(dc_net / DC26 - 1, 4), margin_pre_contra=c["m"],
                           dc_oi_m=round(dc_oi, 1), dc_margin=round(dc_oi / dc_net, 4),
                           dc_rev_vs_consensus_m=round(dc_net - cons["implied_dc27"], 1),
                           dc_rev_vs_consensus_pct=round(dc_net / cons["implied_dc27"] - 1, 4))
cons_ai = cons["implied_dc27"] - SERVER26 * (1 + SERVER_G_GUIDE)
out["consensus_implied"] = dict(server_m=SERVER26 * (1 + SERVER_G_GUIDE), gw_at_15bn_per_gw=round(cons_ai / (15000.0 - CONTRA), 2), ai_rev_m=round(cons_ai, 1), ai_growth=round(cons_ai / AI26 - 1, 4),
                                gw_at_base_net_per_gw=round(cons_ai / (14210.0 - CONTRA), 2), dc_margin=CONS_DC_MARGIN,
                                dc_oi_m=round(cons["implied_dc27"] * CONS_DC_MARGIN, 1))
b = out["cases"]["base"]
gap = b["dc_oi_m"] - out["consensus_implied"]["dc_oi_m"]
rev_only = (b["dc_rev_m"] - cons["implied_dc27"]) * CONS_DC_MARGIN
out["base_vs_consensus"] = dict(dc_oi_gap_pretax_m=round(gap, 1), of_which_volume_at_consensus_margin_m=round(rev_only, 1),
                                of_which_margin_m=round(gap - rev_only, 1),
                                eps_effect=round(gap * 0.87 / 1668, 3), magic_number_pretax_m=round(MAGIC, 1), vs_magic_number=round(gap / MAGIC, 2),
                                volume_only_vs_magic_number=round(rev_only / MAGIC, 2), margin_only_vs_magic_number=round((gap - rev_only) / MAGIC, 2),
                                eps_effect_pct_of_fy27_cons=round(gap * 0.87 / 1668 / 17.60696, 4))
# v4: consensus-implied GW across the uncertain FY2026 server base ($19.5bn is a single Counterpoint-derived figure [E605])
out["consensus_implied_gw_by_server_base"] = {f"{sb/1000:.1f}bn": dict(
    at_our_net_per_gw=round((cons["implied_dc27"] - sb * (1 + SERVER_G_GUIDE)) / (14210.0 - CONTRA), 2),
    at_15bn_per_gw=round((cons["implied_dc27"] - sb * (1 + SERVER_G_GUIDE)) / (15000.0 - CONTRA), 2)) for sb in (17500.0, 19500.0, 21500.0)}
json.dump(out, open(os.path.join(HERE, "critical_factor_build.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
