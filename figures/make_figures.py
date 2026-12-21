"""Reproduce every figure from the repo's own data/ tables and chapter outputs.

Run from the repository root:  python figures/make_figures.py
Writes figures/png/*.png (600 dpi) and figures/pdf/*.pdf. One visualisation per file.
Every plotted number is read from a committed CSV; assert statements pin the values reported in README.md.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import style  # noqa: E402
from style import OI, W1, W2, panel  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PNG, PDF = ROOT / "figures" / "png", ROOT / "figures" / "pdf"
PNG.mkdir(parents=True, exist_ok=True)
PDF.mkdir(parents=True, exist_ok=True)
style.apply()

METALS = ["lithium", "cobalt", "nickel", "graphite", "manganese"]
LABEL = {"lithium": "Lithium", "cobalt": "Cobalt", "nickel": "Nickel", "graphite": "Graphite", "manganese": "Manganese",
         "lithium_metal": "Lithium metal", "iron_ore": "Iron ore"}


def rd(p):
    return pd.read_csv(ROOT / p)


def save(fig, name):
    fig.savefig(PNG / f"{name}.png", dpi=600)
    fig.savefig(PDF / f"{name}.pdf")
    plt.close(fig)
    print("wrote", name)


# ---------------------------------------------------------------- Fig 1: HHI by stage
def fig01():
    c = rd("battery-supply-chain-map/data/concentration_2025.csv")
    mi = c[c.stage == "mining"].set_index("metal").loc[METALS]
    re = c[c.stage == "refining"].set_index("metal").loc[METALS]
    # values reported in README / risk_index_2025.csv
    assert re.loc["lithium", "top1_share_pct"] == 74.0 and mi.loc["nickel", "top1_share_pct"] == 66.7
    assert re.loc["graphite", "hhi_low"] == 8920 and mi.loc["cobalt", "hhi_low"] == 5730
    x = np.arange(len(METALS))
    w = 0.36
    fig, ax = plt.subplots(figsize=(W1, 2.4))
    ax.bar(x - w / 2, mi.hhi_low, w, color=OI["blue"], label="Mining")
    ax.bar(x + w / 2, re.hhi_low, w, color=OI["vermillion"], label="Refining")
    ax.errorbar(x + w / 2, (re.hhi_low + re.hhi_high) / 2, yerr=(re.hhi_high - re.hhi_low) / 2,
                fmt="none", ecolor="black", elinewidth=0.5, capsize=1.5, capthick=0.5)
    ax.axhline(2500, color=OI["grey"], lw=0.5, ls="--")
    ax.text(-0.45, 2600, "HHI 2,500", ha="left", va="bottom", fontsize=6, color=OI["grey"])
    ax.set_xticks(x, [LABEL[m] for m in METALS], rotation=30, ha="right")
    ax.set_ylabel("Herfindahl-Hirschman index, 2025")
    ax.set_ylim(0, 10500)
    ax.legend(loc="upper left", ncol=2, columnspacing=1)
    save(fig, "fig01_hhi_mining_vs_refining_2025")


# ---------------------------------------------------------------- Fig 2: top-country share mining vs refining
def fig02():
    c = rd("battery-supply-chain-map/data/concentration_2025.csv")
    mi = c[c.stage == "mining"].set_index("metal").loc[METALS]
    rs = rd("data/refining_shares.csv")
    rs = rs[(rs.year == 2025) & (rs.country != "Rest of world")]
    fig, ax = plt.subplots(figsize=(W1, 2.4))
    for i, m in enumerate(METALS):
        r = rs[(rs.metal == m)].sort_values("share_pct", ascending=False).iloc[0]
        assert r.country == c[(c.metal == m) & (c.stage == "refining")].top1_country.iloc[0]
        assert r.share_pct == c[(c.metal == m) & (c.stage == "refining")].top1_share_pct.iloc[0]
        ms = mi.loc[m, "top1_share_pct"]
        y = len(METALS) - 1 - i
        ax.plot([ms, r.share_pct], [y, y], color=OI["grey"], lw=0.8, zorder=1)
        ax.scatter(ms, y, s=22, color=OI["blue"], zorder=3, label="Mining, top country" if i == 0 else None)
        ax.scatter(r.share_pct, y, s=22, marker="s", color=OI["vermillion"], zorder=3,
                   label="Refining, top country" if i == 0 else None)
        ax.errorbar(r.share_pct, y, xerr=[[r.share_pct - r.share_low], [r.share_high - r.share_pct]], fmt="none",
                    ecolor=OI["vermillion"], elinewidth=0.6, capsize=1.5, capthick=0.5, zorder=2)
        ax.text(ms - 1.5 if ms < r.share_pct else ms + 1.5, y + 0.2, mi.loc[m, "top1_country"].replace(" (Kinshasa)", " (DRC)"),
                ha="right" if ms < r.share_pct else "left", va="bottom", fontsize=6, color=OI["blue"])
        ax.text(r.share_pct + (1.5 if ms < r.share_pct else -1.5), y - 0.2, r.country,
                ha="left" if ms < r.share_pct else "right", va="top", fontsize=6, color=OI["vermillion"])
    ax.set_yticks(range(len(METALS)), [LABEL[m] for m in METALS][::-1])
    ax.set_xlim(10, 105)
    ax.set_ylim(-0.8, len(METALS) - 0.3)
    ax.set_xlabel("Share of world output in 2025 (%)")
    ax.legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, columnspacing=0.8, handletextpad=0.2, fontsize=6.5)
    save(fig, "fig02_top_country_share_mining_vs_refining_2025")


# ---------------------------------------------------------------- Fig 3: EV battery demand
def fig03():
    sf = rd("ev-battery-demand-forecast/outputs/scenario_forecast.csv")
    bd = rd("ev-battery-demand-forecast/data/battery_demand.csv")
    an = rd("ev-battery-demand-forecast/data/steps_anchors.csv")
    base = sf[sf.scenario == "base"].sort_values("year")
    assert base.total_gwh.iloc[-1] == 3000.0 and base.total_gwh.iloc[0] == 950.0
    assert (sf.groupby("year").total_gwh.nunique() == 1).all()
    fig, (a, b) = plt.subplots(1, 2, figsize=(W2, 2.5), gridspec_kw={"width_ratios": [1, 1.25], "wspace": 0.28})
    a.plot(base.year, base.total_gwh / 1000, color=OI["blue"], label="Scenario path (all five scenarios)")
    st = {"estimate": ("o", "none"), "reported_floor": ("s", OI["vermillion"]), "reported": ("D", OI["vermillion"])}
    for s, (mk, fc) in st.items():
        d = bd[bd.status == s]
        lab = {"estimate": "Derived estimate", "reported_floor": "IEA reported (floor)", "reported": "IEA reported"}[s]
        a.scatter(d.year, d.ev_battery_demand_gwh / 1000, marker=mk, s=16, facecolor=fc, edgecolor=OI["vermillion"],
                  linewidth=0.7, label=lab, zorder=3)
    a.scatter(an.year, an.ev_battery_demand_gwh / 1000, marker="*", s=36, color=OI["black"], label="IEA STEPS anchors", zorder=4)
    a.set_xlabel("Year")
    a.set_ylabel("EV battery demand (TWh per year)")
    a.set_xlim(2019, 2031)
    a.set_ylim(0, 3.4)
    a.legend(loc="upper left", fontsize=6)
    panel(a, "a")
    # panel b: chemistry mix in 2030 by scenario (GWh)
    s30 = sf[sf.year == 2030].set_index("scenario")
    order = ["lfp_dominant", "base", "high_nickel_nmc", "sodium_lmfp", "sodium_lmfp_high"]
    names = ["LFP\ndominant", "Base", "High-Ni\nNMC", "Na-ion +\nLMFP", "Na-ion +\nLMFP high"]
    chem = [("lfp_gwh", "LFP", OI["green"]), ("nmc_gwh", "NMC", OI["vermillion"]), ("nca_gwh", "NCA", OI["orange"]),
            ("lmfp_gwh", "LMFP", OI["sky"]), ("naion_gwh", "Sodium-ion", OI["purple"])]
    bottom = np.zeros(len(order))
    for col, lab, colr in chem:
        v = s30.loc[order, col].values / 1000
        b.bar(range(len(order)), v, 0.62, bottom=bottom, color=colr, label=lab, linewidth=0)
        bottom += v
    assert np.allclose(bottom, 3.0, atol=0.01)
    b.set_xticks(range(len(order)), names)
    b.set_ylabel("2030 battery demand (TWh)")
    b.set_ylim(0, 3.0)
    b.legend(loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=5, columnspacing=1.0, handlelength=1.0, fontsize=6.5)
    panel(b, "b")
    save(fig, "fig03_ev_battery_demand_scenarios")


# ---------------------------------------------------------------- Fig 4: 2030 metal demand vs world mine output 2025
def fig04():
    md = rd("ev-battery-demand-forecast/outputs/metal_demand_2030.csv").set_index("scenario")
    sm = rd("ev-battery-demand-forecast/outputs/summary.csv").set_index("scenario")
    assert md.loc["base", "ni"] == 920910.0 == sm.loc["base", "ni_2030_t"]
    assert md.loc["base", "li"] == 274680.0 and md.loc["high_nickel_nmc", "ni"] == 1218360.0 and md.loc["sodium_lmfp_high", "ni"] == 711900.0
    mp = rd("data/mine_production.csv")
    world = {m: mp[(mp.metal == m) & (mp.year == 2025)].world_total_t.iloc[0] for m in ("nickel", "lithium", "cobalt")}
    assert world == {"nickel": 3900000, "lithium": 290000, "cobalt": 310000}
    order = ["lfp_dominant", "base", "high_nickel_nmc", "sodium_lmfp", "sodium_lmfp_high"]
    names = ["LFP dom.", "Base", "High-Ni", "Na+LMFP", "Na+LMFP high"]
    cols = [OI["green"], OI["blue"], OI["vermillion"], OI["sky"], OI["purple"]]
    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.5), gridspec_kw={"wspace": 0.42})
    for ax, (m, col, lab) in zip(axs, [("ni", "nickel", "Nickel"), ("li", "lithium", "Lithium (Li content)"), ("co", "cobalt", "Cobalt")]):
        v = md.loc[order, m].values / 1000
        ax.bar(range(5), v, 0.65, color=cols, linewidth=0)
        ax.axhline(world[col] / 1000, color="black", lw=0.7, ls="--")
        ax.text(4.4, world[col] / 1000 * 1.02, f"World mine output 2025: {world[col] / 1000:,.0f} kt", fontsize=6, ha="right", va="bottom")
        ax.set_xticks(range(5), names, rotation=40, ha="right")
        ax.set_ylabel(f"{lab}, 2030 EV-battery demand (kt)")
        ax.set_ylim(0, max(v.max(), world[col] / 1000) * 1.3)
        ax.set_xlim(-0.6, 4.6)
    for ax, l in zip(axs, "abc"):
        panel(ax, l)
    save(fig, "fig04_metal_demand_2030_vs_mine_output_2025")


# ---------------------------------------------------------------- Fig 5 / 9: price backtests
def backtest(commodity, name, ylabel, scale=1.0, unit_note=""):
    f = rd("commodity-price-forecasting/outputs/forecasts.csv")
    f = f[f.commodity == commodity].copy()
    f["date"] = pd.to_datetime(f["date"])
    fig, ax = plt.subplots(figsize=(W2, 2.4))
    ax.plot(f.date, f.actual * scale, color="black", lw=1.0, label="Observed (IMF)")
    for i, (w, g) in enumerate(f.groupby("window", sort=True)):
        ax.fill_between(g.date, g.ensemble_lo80 * scale, g.ensemble_hi80 * scale, color=OI["blue"], alpha=0.18, linewidth=0,
                        label="Ensemble 80% interval" if i == 0 else None)
        ax.plot(g.date, g.ensemble * scale, color=OI["blue"], lw=0.9, label="Ensemble" if i == 0 else None)
        ax.plot(g.date, g.naive * scale, color=OI["vermillion"], lw=0.9, ls="--", label="Naive baseline (last value)" if i == 0 else None)
        if i:
            ax.axvline(g.date.iloc[0] - pd.Timedelta(days=15), color=OI["grey"], lw=0.4, ls=":")
    ax.set_xlabel("Month")
    ax.set_ylabel(ylabel)
    ax.legend(loc="upper left", ncol=2, fontsize=6.5)
    ax.set_ylim(top=ax.get_ylim()[1] * 1.12)
    save(fig, name)


def fig05():
    mp = rd("commodity-price-forecasting/outputs/metrics_pooled.csv").set_index(["commodity", "model"])
    assert round(mp.loc[("nickel", "naive"), "mape_pct"], 2) == 10.05
    backtest("nickel", "fig05_nickel_price_backtest", "Nickel price (USD per tonne)")


def fig06():
    mp = rd("commodity-price-forecasting/outputs/metrics_pooled.csv")
    assert round(mp[(mp.commodity == "lithium_metal") & (mp.model == "ensemble")].mape_pct.iloc[0], 2) == 25.05
    assert round(mp[(mp.commodity == "nickel") & (mp.model == "arima")].mape_pct.iloc[0], 2) == 10.03
    models = ["naive", "arima", "ets", "gbm", "gbm_drivers", "ensemble"]
    mname = ["Naive", "ARIMA", "ETS", "GBM", "GBM+drivers", "Ensemble"]
    fig, axs = plt.subplots(1, 3, figsize=(W2, 2.4), gridspec_kw={"wspace": 0.3}, sharey=False)
    for ax, c in zip(axs, ["nickel", "lithium_metal", "iron_ore"]):
        d = mp[mp.commodity == c].set_index("model").loc[models]
        colr = [OI["vermillion"] if m == "naive" else OI["blue"] for m in models]
        ax.bar(range(6), d.mape_pct, 0.65, color=colr, linewidth=0)
        ax.axhline(d.loc["naive", "mape_pct"], color=OI["vermillion"], lw=0.5, ls="--")
        ax.set_xticks(range(6), mname, rotation=40, ha="right")
        ax.set_ylabel(f"{LABEL[c]}: MAPE (%)")
        n = int(d.loc["naive", "n_test_months"])
        ax.text(0.98, 0.97, f"n = {n} test months\n(GBM + drivers: 36)", transform=ax.transAxes, ha="right", va="top", fontsize=6)
        ax.set_ylim(0, d.mape_pct.max() * 1.3)
    for ax, l in zip(axs, "abc"):
        panel(ax, l)
    save(fig, "fig06_price_backtest_error_by_model")


def fig09():
    backtest("lithium_metal", "fig07_lithium_metal_price_backtest", "Lithium metal price (thousand USD per tonne)", scale=1 / 1000)


# ---------------------------------------------------------------- Fig 7: Indonesia nickel chain
def fig07():
    p = rd("indonesia-nickel-downstream/data/nickel_processing.csv").set_index("year")
    prod = rd("data/indonesia_nickel_production.csv")
    mined = prod[prod["product"] == "Mined nickel"].set_index("year")["value"]
    vh = rd("data/indonesia_nickel_vintage_history.csv").set_index("year")
    assert p.loc[2024, "processed_ni_t"] == 2160103 and mined[2024] == 2310000 and p.loc[2024, "mhp_ni_t"] == 290000
    assert vh.loc[2021, "first_print_production_t"] == 1040000 and mined[2021] == 1069000
    yrs = list(range(2019, 2025))
    comp = [("npi_ni_t", "Nickel pig iron", OI["blue"]), ("ferronickel_ni_t", "Ferronickel", OI["sky"]),
            ("matte_ni_t", "Nickel matte", OI["orange"]), ("mhp_ni_t", "Mixed hydroxide (HPAL)", OI["vermillion"])]
    fig, ax = plt.subplots(figsize=(W1, 2.6))
    bottom = np.zeros(len(yrs))
    for col, lab, colr in comp:
        v = p.loc[yrs, col].values / 1e6
        ax.bar(yrs, v, 0.65, bottom=bottom, color=colr, label=lab, linewidth=0)
        bottom += v
    ax.plot(yrs, mined.loc[yrs] / 1e6, color="black", marker="o", ms=3, lw=0.8, label="Mined nickel (MYB 2024)")
    fp = vh.loc[yrs]
    diff = fp[fp.diff_t != 0]
    ax.scatter(diff.index, diff.first_print_production_t / 1e6, s=16, facecolor="white", edgecolor="black", linewidth=0.6,
               zorder=5, label="Mined, first print (MCS)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Nickel content (Mt per year)")
    ax.set_ylim(0, 3.7)
    ax.legend(loc="upper left", fontsize=6)
    save(fig, "fig08_indonesia_nickel_mine_to_product")


# ---------------------------------------------------------------- Fig 8: smelter and mine locations
def fig08():
    s = rd("indonesia-mining-smelter-map/data/smelters.csv")
    m = rd("indonesia-mining-smelter-map/data/mines.csv")
    assert len(s) == 24 and (s.route == "RKEF").sum() == 14 and (s.route == "HPAL").sum() == 7 and (s.route == "matte").sum() == 3
    g = s.groupby("place_key").agg(n=("facility", "size"), lat=("latitude", "first"), lon=("longitude", "first"),
                                   rkef=("route", lambda r: (r == "RKEF").sum()), hpal=("route", lambda r: (r == "HPAL").sum()),
                                   matte=("route", lambda r: (r == "matte").sum()))
    nm = {"fatufia": "IMIP, Morowali", "lelilef": "IWIP, Halmahera", "morosi": "Morosi", "kolonodale": "North Morowali",
          "obi_island": "Obi Island", "pomalaa": "Pomalaa"}
    off = {"fatufia": (6, 2, "left"), "lelilef": (-7, 4, "right"), "morosi": (6, -6, "left"), "kolonodale": (-7, 3, "right"),
           "obi_island": (7, 0, "left"), "pomalaa": (-7, -3, "right")}
    fig, ax = plt.subplots(figsize=(W1, 2.9))
    mp = m.drop_duplicates("place_key")
    ax.scatter(mp.longitude, mp.latitude, marker="+", s=22, color=OI["grey"], linewidth=0.8, label="Mapped mining area", zorder=2)
    ax.scatter(g.lon, g.lat, s=g.n * 16, color=OI["vermillion"], alpha=0.75, edgecolor="black", linewidth=0.4, zorder=3,
               label="Smelter site (area = facilities)")
    for k, r in g.iterrows():
        dx, dy, ha = off[k]
        parts = [f"{int(r[c])} {t}" for c, t in (("rkef", "RKEF"), ("hpal", "HPAL"), ("matte", "matte")) if r[c]]
        ax.annotate(f"{nm[k]}: {int(r.n)}\n({', '.join(parts)})", (r.lon, r.lat), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va="center", fontsize=6)
    ax.set_xlabel("Longitude (deg E)")
    ax.set_ylabel("Latitude (deg)")
    ax.set_aspect("equal")
    ax.set_xlim(116.5, 132.5)
    ax.set_ylim(-5.5, 2.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.25), ncol=2, fontsize=6)
    save(fig, "fig09_indonesia_smelter_sites")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09):
        f()




