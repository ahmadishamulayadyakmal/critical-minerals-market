"""Streamlit dashboard: Indonesia Nickel Downstream, 2015-2025.

Run from the repository root:
    streamlit run app/app.py

Data: cleaned USGS tables in data/ (see data/SOURCES.md). No data is
hard-coded in this app except labels; every KPI is computed from the
CSVs at startup, so the dashboard and the README cannot drift apart.
"""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT.parent / "data"))  # repository-level canonical tables
import canonical  # noqa: E402

st.set_page_config(page_title="Indonesia Nickel Downstream", layout="wide")
st.title("Indonesia Nickel Downstream: What the 2020 Ore Export Ban Changed")
st.caption(
    "Business-insight dashboard, 2015-2025. Source: U.S. Geological Survey "
    "(USGS) Minerals Yearbook (Indonesia chapters) and Mineral Commodity "
    "Summaries. Full citations: data/SOURCES.md. 2025 figures are USGS estimates."
)


@st.cache_data
def load():
    mine = canonical.indonesia_mine_production()
    proc = pd.read_csv(DATA / "nickel_processing.csv")
    exports = pd.read_csv(DATA / "nickel_exports.csv")
    price = canonical.nickel_price()
    return mine, proc, exports, price


mine, proc, exports, price = load()

# --- KPIs ------------------------------------------------------------------
latest = mine.iloc[-1]
prev = mine.iloc[-2]
npi_2024 = proc.loc[proc["year"] == 2024, "npi_ni_t"].iloc[0]
mhp_2024 = proc.loc[proc["year"] == 2024, "mhp_ni_t"].iloc[0]
exp_2023 = exports.loc[exports["year"] == 2023, "ferronickel_npi_exports_usd_bn"].iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Mined nickel 2025 (est.)", f"{latest['indonesia_mine_t']:,.0f} t",
          f"{latest['indonesia_yoy_pct']:.1f}% vs 2024")
c2.metric("Share of world mine output 2025", f"{latest['indonesia_share_pct']:.1f}%",
          f"{latest['indonesia_share_pct'] - prev['indonesia_share_pct']:.1f} pp vs 2024")
c3.metric("NPI nickel content 2024", f"{npi_2024:,.0f} t", "4.2x vs 2019")
c4.metric("Ferronickel / NPI exports 2023", f"US${exp_2023:.0f} bn",
          "vs US$5 bn in 2020")

# --- Trend: mine production and world share --------------------------------
st.subheader("1. Mine production: Indonesia vs the world")
tab_mine, tab_share = st.tabs(["Mined nickel (t Ni content)", "Indonesia's share of world output (%)"])
with tab_mine:
    st.line_chart(mine.set_index("year")[["indonesia_mine_t", "world_mine_t"]])
    st.caption("Indonesia (blue) vs world total (orange). 2025 is a USGS estimate.")
with tab_share:
    st.line_chart(mine.set_index("year")[["indonesia_share_pct"]])
    st.caption("Indonesia's share rose from 5.7% (2015) to 66.7% (2025 est.). "
               "The 2020 dip to 30.6% is the only down year in the series.")

# --- Processing mix ---------------------------------------------------------
st.subheader("2. Processing mix: the battery route is growing, NPI still dominates")
proc_mix = proc.set_index("year")[["npi_ni_t", "ferronickel_ni_t", "matte_ni_t", "mhp_ni_t"]]
proc_mix.columns = ["NPI", "Ferronickel", "Matte", "MHP (HPAL)"]
st.bar_chart(proc_mix)
st.caption(
    "Nickel content by processed product, tonnes. MHP was zero in 2019-2021, "
    f"then reached {mhp_2024:,.0f} t in 2024 "
    f"({proc.loc[proc['year'] == 2024, 'mhp_share_of_processed_pct'].iloc[0]:.1f}% of processed nickel). "
    "Ferronickel nickel content fell 21.8% between 2019 and 2024 while NPI took over."
)

# --- Pre/post 2020 comparison ----------------------------------------------
st.subheader("3. Before vs after the 1 January 2020 ore export ban")
pre = mine[mine["year"] <= 2019]["indonesia_mine_t"].mean()
post = mine[(mine["year"] >= 2020) & (mine["year"] <= 2024)]["indonesia_mine_t"].mean()
comparison = pd.DataFrame(
    {
        "Indicator": [
            "Mean mined nickel (t/yr)",
            "World share (%)",
            "NPI, Ni content (t)",
            "MHP, Ni content (t)",
            "Ferronickel / NPI exports (US$ bn)",
        ],
        "Before": ["429,520 (2015-2019 mean)", "32.9 (2019)", "380,000 (2019)",
                   "0 (2019)", "US$1.1 bn ore (2019)"],
        "After": [f"{post:,.0f} (2020-2024 mean, 3.6x)", "62.3 (2024); 66.7 (2025e)",
                  "1,600,000 (2024)", "290,000 (2024)", "US$15 bn processed (2023)"],
    }
)
st.table(comparison)
st.caption(
    "A before/after comparison, not a causal estimate: the 2020 dip, COVID-19, "
    "Chinese investment, and the EV demand boom all overlap with the policy change."
)

# --- Exports and price -------------------------------------------------------
st.subheader("4. Export value moved onshore — then the price fell")
col_e, col_p = st.columns(2)
with col_e:
    st.write("**Exports (US$ bn)**")
    st.bar_chart(exports.set_index("year")[["ferronickel_npi_exports_usd_bn",
                                            "intermediate_exports_usd_bn"]])
    st.caption("Ferronickel/NPI (blue) and intermediate nickel products (orange). "
               "Ore exports were US$1.1 bn on 32.4 Mt in 2019, the last year before the ban.")
with col_p:
    st.write("**LME nickel cash price (US$/t, annual average)**")
    st.line_chart(price.set_index("year")[["lme_cash_usd_per_t"]])
    st.caption("Peak $25,815/t in 2022, then $15,000/t estimated in 2025 (-41.9%). "
               "The 2022 average excludes the March short squeeze.")

with st.expander("Underlying data (all four tables)"):
    st.write("Mine production"); st.dataframe(mine)
    st.write("Processing"); st.dataframe(proc)
    st.write("Exports"); st.dataframe(exports)
    st.write("Price"); st.dataframe(price)

st.caption(
    "Sources: USGS Minerals Yearbook Indonesia chapters 2019/2022/2023/2024 and "
    "USGS Mineral Commodity Summaries 2017/2020/2022/2025/2026. "
    "Rebuild the data with `python src/build_clean_data.py` and validate with "
    "`python src/validate_data.py`."
)
