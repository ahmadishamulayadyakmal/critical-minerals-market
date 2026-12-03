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

SCENARIOS = {
    "base": "Base — LFP keeps gaining slowly (55% in 2030)",
    "lfp_dominant": "LFP-dominant — cost wins (65% in 2030)",
    "high_nickel_nmc": "High-nickel NMC — range wins (52% NMC in 2030)",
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
c4.metric("Nickel vs Indonesia MHP 2024",
          f"{row30['ni_2030_vs_indonesia_mhp_2024_x']:.1f}x")

st.subheader("Battery demand by chemistry (GWh)")
mix = f.set_index("year")[["lfp_gwh", "nmc_gwh", "nca_gwh"]]
mix.columns = ["LFP", "NMC", "NCA"]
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
           "scenarios. Lithium moves by only ~3%.")
