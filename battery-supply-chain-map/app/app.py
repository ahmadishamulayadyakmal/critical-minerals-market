"""Interactive map of the global battery supply chain (2025 data).

Run with:  streamlit run app/app.py

Data: USGS Mineral Commodity Summaries 2026 (mining) and IEA Global
Critical Minerals Outlook 2026 / Global EV Outlook 2026 (refining,
cells, demand). See data/SOURCES.md.

Map points are approximate country centroids for visualisation only —
they are not mine, refinery, or factory locations.
"""

from pathlib import Path

import folium
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

STAGE_COLOURS = {
    "mining": "green",
    "refining": "orange",
    "cell_manufacturing": "blue",
    "ev_assembly": "purple",
}


@st.cache_data
def load_data():
    """Load the cleaned tables built by src/build_data.py."""
    return {
        "mining": pd.read_csv(DATA / "mining_production_2025.csv"),
        "refining": pd.read_csv(DATA / "refining_shares_2025.csv"),
        "downstream": pd.read_csv(DATA / "downstream_shares_2025.csv"),
        "conc": pd.read_csv(DATA / "concentration_2025.csv"),
        "nodes": pd.read_csv(DATA / "supply_chain_nodes.csv"),
        "flows": pd.read_csv(DATA / "supply_chain_flows.csv"),
    }


def choropleth(df, title):
    """Country choropleth of shares; rows without an ISO code are dropped."""
    plot_df = df[df["iso3"] != "XXX"].copy()
    fig = px.choropleth(
        plot_df, locations="iso3", color="share_pct",
        hover_name="country", hover_data={"share_pct": True, "iso3": False},
        color_continuous_scale="Reds", title=title,
    )
    fig.update_layout(height=420, margin={"l": 0, "r": 0, "t": 40, "b": 0})
    return fig


def folium_map(nodes):
    """Marker map on approximate country centroids."""
    m = folium.Map(location=[20, 10], zoom_start=2, tiles="CartoDB positron")
    for node in nodes.itertuples():
        colour = STAGE_COLOURS.get(str(node.stage).split(";")[0].strip(), "gray")
        popup = (
            f"<b>{node.node_name}</b><br>"
            f"Stage: {node.stage}<br>"
            f"Metals: {node.metals}<br>"
            f"{node.notes}"
        )
        folium.CircleMarker(
            location=[node.latitude, node.longitude],
            radius=8, color=colour, fill=True, fill_color=colour,
            fill_opacity=0.7, popup=folium.Popup(popup, max_width=320),
            tooltip=node.node_name,
        ).add_to(m)
    return m


def sankey(metal, flows):
    """Qualitative flow diagram (equal weights — direction only, no volumes)."""
    stages = [("mining", "Mining"), ("refining", "Refining"),
              ("cell_manufacturing", "Cell manufacturing"),
              ("ev_assembly", "EV assembly")]
    labels = [f"{metal} — {display}" for _, display in stages]
    index = {(metal, key): i for i, (key, _) in enumerate(stages)}
    sources, targets, values, link_labels = [], [], [], []
    for flow in flows.itertuples():
        if flow.metal not in (metal, "battery cells"):
            continue
        if flow.metal == "battery cells":
            sources.append(index[(metal, "cell_manufacturing")])
            targets.append(index[(metal, "ev_assembly")])
        else:
            sources.append(index[(metal, flow.from_stage)])
            targets.append(index[(metal, flow.to_stage)])
        values.append(1)
        link_labels.append(f"{flow.from_country} → {flow.to_country}")
    fig = go.Figure(go.Sankey(
        node={"label": labels, "pad": 12, "thickness": 14},
        link={"source": sources, "target": targets, "value": values,
              "label": link_labels},
    ))
    fig.update_layout(
        title=f"{metal} supply chain — qualitative flow (equal weights, direction only)",
        height=380,
    )
    return fig


def main():
    st.set_page_config(page_title="Global Battery Supply Chain Map",
                       layout="wide")
    st.title("Global Battery Supply Chain Map")
    st.write(
        "Where does geographic concentration create the biggest supply risk "
        "— at the mine, at the refinery, or at the cell plant? "
        "All figures are for **2025** (USGS Mineral Commodity Summaries "
        "2026; IEA Global Critical Minerals Outlook 2026 and Global EV "
        "Outlook 2026). The 2024 vintage files are retained in `data/` "
        "for comparison."
    )

    data = load_data()
    mining, refining = data["mining"], data["refining"]
    conc, nodes, flows = data["conc"], data["nodes"], data["flows"]

    metal = st.sidebar.selectbox(
        "Metal", ["lithium", "cobalt", "nickel", "graphite"])
    stage = st.sidebar.radio("Stage", ["mining", "refining"])
    st.sidebar.markdown(
        "**About the map points:** markers sit on approximate country "
        "centroids. They show *which country* holds a stage of the chain, "
        "not where a plant is. See `data/SOURCES.md`."
    )

    # --- Concentration headline -------------------------------------------
    row = conc[(conc["metal"] == metal) & (conc["stage"] == stage)].iloc[0]
    c1, c2, c3 = st.columns(3)
    c1.metric("Top country", f"{row['top1_country']} ({row['top1_share_pct']:.0f}%)")
    c2.metric("Top-3 share", f"{row['top3_share_pct']:.0f}%")
    hhi = f"{row['hhi_low']:,.0f}–{row['hhi_high']:,.0f}" \
        if row["hhi_low"] != row["hhi_high"] else f"{row['hhi_low']:,.0f}"
    c3.metric("HHI", hhi, row["hhi_band"])

    # --- Choropleth ---------------------------------------------------------
    st.subheader("Share by country")
    if stage == "mining":
        sub = mining[mining["metal"] == metal]
        fig = choropleth(sub, f"{metal} mine production share by country, 2025")
    else:
        sub = refining[refining["metal"] == metal]
        fig = choropleth(
            sub, f"{metal} refining share by country, 2025 "
                 "(IEA Annex breakdown; Rest of world not mapped)")
    st.plotly_chart(fig, width="stretch")

    # --- Marker map ---------------------------------------------------------
    st.subheader("Supply-chain nodes")
    metal_nodes = nodes[nodes["metals"].str.contains(metal, na=False)]
    st.write(f"{len(metal_nodes)} nodes for {metal} (country centroids).")
    components.html(folium_map(metal_nodes).get_root().render(),
                    height=480, scrolling=False)

    # --- Flow view ------------------------------------------------------------
    st.subheader("Flow view")
    st.plotly_chart(sankey(metal, flows), width="stretch")
    st.caption("Flows are qualitative — the sources do not publish bilateral "
               "tonnages at this level, so every link has equal weight.")

    # --- Concentration table --------------------------------------------------
    st.subheader("Concentration by metal and stage")
    st.dataframe(
        conc[["metal", "stage", "top1_country", "top1_share_pct",
              "top3_share_pct", "hhi_low", "hhi_high", "hhi_band"]],
        width="stretch", hide_index=True,
    )
    st.caption("HHI bands (US DOJ): <1500 unconcentrated, 1500–2500 "
               "moderately concentrated, >2500 highly concentrated. "
               "Refining HHI is a range because the residual is treated "
               "two ways (excluded vs as one block); the GCMO 2026 Annex "
               "country breakdown narrows the range versus the 2024 vintage.")


if __name__ == "__main__":
    main()
