"""Streamlit dashboard: Global Battery Metals Market Monitor.

Run from the repo root:  streamlit run app/app.py
Data: USGS Mineral Commodity Summaries 2026, IMF PCPS, IEA GCMO/GEVO 2026.
See data/SOURCES.md. Lithium: IMF PLITH is lithium METAL 99%, not
lithium carbonate — labelled as such everywhere in this app.
"""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT.parent / "data"))  # repository-level canonical tables
import canonical  # noqa: E402

st.set_page_config(page_title="Battery Metals Market Monitor", layout="wide")
st.title("Battery Metals Market Monitor")
st.markdown(
    "Nickel, lithium, cobalt, natural graphite and manganese in 2025: "
    "who mines them, who refines them, how much is left, what happened "
    "to prices — and where supply risk is concentrated. "
    "Sources: USGS Mineral Commodity Summaries 2026, IMF PCPS, IEA 2026. "
    "Full citations in `data/SOURCES.md`."
)

prod = canonical.mine_production(2025)
prod["share_pct"] = prod["mine_production_t"] / prod["world_total_t"] * 100
res = pd.read_csv(DATA / "reserves_2025.csv")
risk = pd.read_csv(DATA / "risk_index_2025.csv")
monthly = canonical.prices_monthly()
annual = canonical.annual_prices()
refining = canonical.refining_shares(2025)

METALS = ["nickel", "lithium", "cobalt", "graphite", "manganese"]
metal = st.sidebar.selectbox("Metal", METALS, format_func=lambda m: m.capitalize())
st.sidebar.markdown("### About the risk score")
st.sidebar.markdown(
    "Composite 0–100 = 0.45 × mining HHI + 0.35 × refining HHI "
    "+ 0.20 × reserve HHI (each HHI/100). Bands: ≥55 Critical, "
    "40–55 High, 25–40 Moderate, <25 Low. Refining HHI is a lower "
    "bound (IEA publishes top-country shares only). The score measures "
    "concentration only — not politics, trade policy or substitutability."
)

# --- KPIs -----------------------------------------------------------------
p = prod[prod["metal"] == metal]
r = res[res["metal"] == metal]
rk = risk[risk["metal"] == metal].iloc[0]
top = p.loc[p["share_pct"].idxmax()]
top_res = r.loc[r["reserves_t"].notna() & (r["reserves_t"] > 0)].sort_values(
    "share_pct", ascending=False
).iloc[0]
world_prod = p["world_total_t"].iloc[0]
world_res = r["world_total_t"].iloc[0]
life = world_res / world_prod

c1, c2, c3, c4 = st.columns(4)
c1.metric("World mine production 2025", f"{world_prod:,.0f} t")
c2.metric(f"Top miner: {top['country']}", f"{top['share_pct']:.1f}% of world")
c3.metric("Reserve life at 2025 output", f"{life:.0f} years")
c4.metric("Supply-risk score", f"{rk['risk_score_0_100']:.1f} ({rk['risk_band']})")

st.subheader("Supply-risk index, 2025 — all metals")
st.dataframe(
    risk[
        [
            "metal", "mining_hhi", "mining_top1_country", "mining_top1_share_pct",
            "refining_top1_country", "refining_top1_share_pct",
            "reserve_top1_country", "reserve_top1_share_pct",
            "risk_score_0_100", "risk_band",
        ]
    ].sort_values("risk_score_0_100", ascending=False),
    width="stretch",
    hide_index=True,
)

# --- production / reserves -------------------------------------------------
st.subheader(f"{metal.capitalize()}: mine production by country, 2025")
st.bar_chart(p.sort_values("share_pct"), x="country", y="share_pct")
st.caption("Share of world mine production, % (USGS MCS 2026).")

st.subheader(f"{metal.capitalize()}: reserves by country, 2025")
rr = r[r["reserves_t"].notna()].sort_values("share_pct", ascending=False)
st.bar_chart(rr, x="country", y="share_pct")
st.caption(
    f"Share of world reserves, % (USGS MCS 2026). Top reserve holder: "
    f"{top_res['country']} ({top_res['share_pct']:.1f}%)."
)

ref = refining[refining["metal"] == metal]
if len(ref):
    st.subheader(f"{metal.capitalize()}: refining shares, 2025 (IEA)")
    st.bar_chart(ref[ref["iso3"] != "XXX"], x="country", y="share_pct")
    st.caption("IEA Global Critical Minerals Outlook 2026 (top-country shares).")
else:
    st.info("No refining share published for this metal in the IEA summary used here.")

# --- prices ----------------------------------------------------------------
st.subheader("Prices")
m = monthly[monthly["commodity"] == metal] if metal in ("nickel", "lithium") else pd.DataFrame()
if metal == "lithium":
    m = monthly[monthly["commodity"] == "lithium_metal"]
    st.warning(
        "The monthly lithium series below is lithium **metal, 99%** "
        "(IMF `PLITH`, Shanghai Metals Market assessment) — NOT lithium "
        "carbonate. It is shown for direction and volatility only. The "
        "carbonate price is in the annual table below."
    )
if len(m):
    st.line_chart(m.set_index("date")["price"])
    st.caption(f"Monthly average, USD per metric tonne (IMF PCPS, Jan 2015–"
               f"{m['date'].iloc[-1].strftime('%b %Y')}). "
               f"Latest ({m['date'].iloc[-1].strftime('%b %Y')}): USD {m['price'].iloc[-1]:,.0f}/t.")
else:
    st.info(
        "No monthly IMF price series exists for this metal "
        "(verified Dec 2026). See the annual USGS benchmarks below."
    )

st.subheader("Annual benchmark prices (USGS MCS 2026)")
a = annual[annual["metal"] == metal]
if len(a):
    st.dataframe(
        a[["series", "year", "price", "unit"]],
        width="stretch",
        hide_index=True,
    )
else:
    st.info("No open-access price series was found for this metal.")

st.markdown("---")
st.caption(
    "Data: USGS Mineral Commodity Summaries 2026; IMF Primary Commodity "
    "Price System; IEA Global Critical Minerals Outlook 2026 and Global EV "
    "Outlook 2026. See data/SOURCES.md for exact citations and limitations."
)
