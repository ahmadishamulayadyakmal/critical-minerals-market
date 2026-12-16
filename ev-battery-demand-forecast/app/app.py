"""Streamlit dashboard: EV battery demand forecast by chemistry.

Run from the repo root:  streamlit run app/app.py
Data: IEA Global EV Outlook 2025 (STEPS anchors), cathode
stoichiometry intensities (ICCT/GREET family), USGS Indonesia context.
See data/SOURCES.md. Lithium is ELEMENTAL lithium (t Li); LCE = Li x 5.323.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"

st.set_page_config(page_title="EV Battery Demand Forecast by Chemistry",
                   layout="wide")
st.title("EV Battery Demand Forecast by Chemistry")
st.markdown(
    "EV battery demand triples to 3,000 GWh by 2030 (IEA STEPS) — but "
    "which chemistry wins decides how much nickel the world needs: "
    "719,000–1,218,000 t in 2030. Lithium barely moves. "
    "Sources: IEA Global EV Outlook 2025/2026; ICCT/GREET intensities; USGS. "
    "Full citations in `data/SOURCES.md`."
)

fc = pd.read_csv(OUT / "scenario_forecast.csv")
md = pd.read_csv(OUT / "metal_demand.csv")
summary = pd.read_csv(OUT / "summary.csv")
sales = pd.read_csv(DATA / "ev_sales.csv")
rec = pd.read_csv(OUT / "recycling_2030.csv")
reg = pd.read_csv(OUT / "regional_2030.csv")

SCENARIOS = {
    "base": "Base — LFP keeps gaining slowly (55% in 2030)",
    "lfp_dominant": "LFP-dominant — cost wins (65% in 2030)",
    "high_nickel_nmc": "High-nickel NMC — range wins (52% NMC in 2030)",
    "sodium_lmfp": "Sodium-ion + LMFP — diversified phosphate (5% Na-ion)",
    "sodium_lmfp_high": "Sodium-ion + LMFP (high) — Na-ion at IEA <10% ceiling",
}
scenario = st.sidebar.selectbox(
    "Scenario", list(SCENARIOS), format_func=lambda s: SCENARIOS[s])
st.sidebar.markdown(
    "### How to read this\n"
    "All three scenarios share the same total demand path (IEA STEPS: "
    "950 GWh in 2024 → 3,000 GWh in 2030). Only the chemistry mix "
    "differs, so differences between scenarios are pure chemistry "
    "effects. Metal intensities are active-material minima, so metal "
    "demand is a lower bound."
)

f = fc[fc["scenario"] == scenario]
row30 = summary[summary["scenario"] == scenario].iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("EV battery demand 2030", "3,000 GWh")
c2.metric("Nickel demand 2030", f"{row30['ni_2030_t']:,.0f} t")
c3.metric("Lithium demand 2030 (elemental)",
          f"{row30['li_2030_t']:,.0f} t")
c4.metric("Nickel after recycling 2030 (central)",
          f"{row30['ni_primary_2030_t_central_recycling']:,.0f} t")

st.subheader("Battery demand by chemistry (GWh)")
mix = f.set_index("year")[["lfp_gwh", "nmc_gwh", "nca_gwh", "lmfp_gwh",
                           "naion_gwh"]]
mix.columns = ["LFP", "NMC", "NCA", "LMFP", "Sodium-ion"]
st.bar_chart(mix, width="stretch")

st.subheader("Implied metal demand (tonnes)")
m = md[(md["scenario"] == scenario)]
piv = m.pivot(index="year", columns="metal", values="tonnes")
piv = piv[["ni", "li", "co", "mn"]]
piv.columns = ["Nickel", "Lithium (elemental)", "Cobalt", "Manganese"]
st.line_chart(piv, width="stretch")

st.subheader("What it means for Indonesia")
st.markdown(
    f"In the **{scenario}** scenario, EV batteries need "
    f"**{row30['ni_2030_t']:,.0f} t of nickel in 2030** — "
    f"{row30['ni_2030_vs_indonesia_mined_2024_pct']:.1f}% of everything "
    f"Indonesia mined in 2024 (2,310,000 t), and "
    f"{row30['ni_2030_vs_indonesia_mhp_2024_x']:.1f}x Indonesia's 2024 "
    f"MHP output (290,000 t Ni), the HPAL intermediate that feeds "
    f"batteries. Even the LFP world needs Indonesia to more than double "
    f"its battery-route output."
)

st.subheader("History: electric car sales (IEA)")
st.bar_chart(sales.set_index("year")["ev_sales_million"],
             width="stretch")
st.caption("Global electric car sales (BEV + PHEV), million. "
           "0.52m in 2015 → 17.1m in 2024. Source: IEA GEVO 2025.")

st.subheader("Scenario comparison, 2030")
st.dataframe(summary.set_index("scenario"), width="stretch")
st.caption("Nickel is the swing metal: 719,040–1,218,360 t across "
           "the original three scenarios. Lithium moves by only ~3% "
           "there — but sodium-ion cuts it to 241,590 t in the high "
           "sodium/LMFP case.")

st.subheader("Recycling in 2030: secondary vs primary demand")
st.markdown(
    "Secondary supply meets only a small share of 2030 demand — "
    "2% of lithium, 3% of nickel, 5% of cobalt in the central case "
    "(repo assumptions bounded by the IEA's 2040 anchors; the IEA "
    "publishes no 2030 share). The fleet is too young: manufacturing "
    "scrap is still two-thirds of recycling feedstock in 2030."
)
r = rec[rec["scenario"] == scenario].set_index("metal")
st.dataframe(r[["total_demand_t", "secondary_share_central_pct",
                "secondary_t_central", "primary_t_central"]],
             width="stretch")

st.subheader("Regional split, 2030: China vs Europe vs US")
st.markdown(
    "China builds 49% of 2030 EV batteries (1,470 GWh) but needs only "
    "18% of the nickel; Europe builds 18% and needs 36%. Regional "
    "chemistry mixes are repo assumptions calibrated to IEA "
    "observations — a cross-check on the global scenarios, not a "
    "revision of them."
)
regions = reg[reg["region"] != "Implied global (regional lens)"]
st.bar_chart(regions.set_index("region")[["gwh_2030", "ni_t_2030"]],
             width="stretch")
st.dataframe(reg.set_index("region")[["gwh_2030", "lfp_pct_2030",
                                      "nmc_pct_2030", "lmfp_pct_2030",
                                      "naion_pct_2030", "ni_t_2030",
                                      "li_t_2030"]], width="stretch")
st.caption("Implied global nickel from the regional lens: 662,292 t — "
           "below the global base scenario (920,910 t), because the "
           "regional mixes already embed LMFP/sodium-ion uptake.")
