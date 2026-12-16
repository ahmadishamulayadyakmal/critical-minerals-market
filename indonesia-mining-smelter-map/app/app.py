"""Interactive map of Indonesia's nickel mining areas, smelters, parks, and ports.

Run with:  streamlit run app/app.py

Data: USGS Minerals Yearbook 2024, Indonesia chapter (Table 1 production,
Table 2 facilities) plus post-2024 HPAL reporting. See data/SOURCES.md.

Map points are district-town, village, or island-centroid geocodes from
OpenStreetMap Nominatim — they are not mine, smelter, or factory
locations. Distances are straight-line to the nearest listed port.
"""

from pathlib import Path

import folium
import pandas as pd
import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

ROUTE_COLOURS = {"RKEF": "red", "HPAL": "green", "matte": "orange"}
TYPE_COLOURS = {
    "smelter": "red",
    "mine": "darkblue",
    "industrial park": "purple",
    "port": "cadetblue",
}


@st.cache_data
def load_data():
    """Load the cleaned tables built by src/build_data.py."""
    return {
        "smelters": pd.read_csv(DATA / "smelters.csv"),
        "mines": pd.read_csv(DATA / "mines.csv"),
        "parks": pd.read_csv(DATA / "parks.csv"),
        "ports": pd.read_csv(DATA / "ports.csv"),
        "production": pd.read_csv(DATA / "production_2019_2024.csv"),
        "fleet": pd.read_csv(DATA / "fleet_summary.csv"),
        "province": pd.read_csv(DATA / "province_summary.csv"),
        "distances": pd.read_csv(DATA / "distances.csv"),
    }


def folium_map(smelters, mines, parks, ports):
    """Marker map: smelters by route, mines, parks, ports."""
    m = folium.Map(location=[-1.5, 122.0], zoom_start=6,
                   tiles="CartoDB positron")
    for _, row in ports.iterrows():
        folium.Marker(
            [row["latitude"], row["longitude"]],
            popup=f"<b>{row['port']}</b><br>{row['regency']}, {row['province']}"
                  f"<br>Serves: {row['serves']}",
            icon=folium.Icon(color="cadetblue", icon="anchor",
                             prefix="fa"),
        ).add_to(m)
    for _, row in parks.iterrows():
        area = f"{int(row['area_ha']):,} ha" if pd.notna(row["area_ha"]) else "n/a"
        folium.Marker(
            [row["latitude"], row["longitude"]],
            popup=f"<b>{row['park']}</b><br>{row['regency']}, {row['province']}"
                  f"<br>Area: {area} · Est. {row['established']}",
            icon=folium.Icon(color="purple", icon="industry", prefix="fa"),
        ).add_to(m)
    for _, row in mines.iterrows():
        folium.CircleMarker(
            [row["latitude"], row["longitude"]], radius=7,
            color="darkblue", fill=True, fill_opacity=0.7,
            popup=f"<b>{row['mine']}</b><br>{row['regency']}, {row['province']}"
                  f"<br>Operator: {row['operator']}<br>Ore: {row['ore_type']}"
                  f"<br>Nearest port: {row['nearest_port_km']} km (straight-line)",
        ).add_to(m)
    for _, row in smelters.iterrows():
        cap = ""
        if pd.notna(row["capacity_kt_gross_per_year"]):
            cap = f"{int(row['capacity_kt_gross_per_year']):,} kt/yr gross"
        elif pd.notna(row["capacity_t_ni_per_year"]):
            cap = f"{int(row['capacity_t_ni_per_year']):,} t Ni/yr"
        folium.CircleMarker(
            [row["latitude"], row["longitude"]], radius=8,
            color=ROUTE_COLOURS[row["route"]], fill=True, fill_opacity=0.8,
            popup=f"<b>{row['facility']}</b><br>{row['site']}, {row['province']}"
                  f"<br>Route: {row['route']} · {row['product']}"
                  f"<br>Capacity: {cap or 'not published'}"
                  f"<br>Status: {row['status']}",
        ).add_to(m)
    return m


def main():
    st.set_page_config(page_title="Indonesia Nickel Mining & Smelter Map",
                       layout="wide")
    st.title("Indonesia Nickel Mining & Smelter Map")
    st.markdown(
        "Where Indonesia's nickel is mined and processed — Central Sulawesi, "
        "Southeast Sulawesi, and North Maluku. Points are district-town, "
        "village, or island-centroid geocodes (OpenStreetMap Nominatim), "
        "not plant-gate locations. Fleet data: USGS Minerals Yearbook 2024; "
        "fleet counts remain the 2023 vintage (MYB 2024 publishes no new ones)."
    )
    d = load_data()
    smelters, mines, parks = d["smelters"], d["mines"], d["parks"]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Facilities mapped", len(smelters))
    col2.metric("RKEF / HPAL / matte",
                f"{(smelters['route'] == 'RKEF').sum()} / "
                f"{(smelters['route'] == 'HPAL').sum()} / "
                f"{(smelters['route'] == 'matte').sum()}")
    col3.metric("HPAL Ni capacity",
                f"{int(smelters.loc[smelters['route'] == 'HPAL', 'capacity_t_ni_per_year'].sum(skipna=True)):,} t/yr")
    col4.metric("Max smelter-to-port",
                f"{d['distances'].loc[d['distances']['site_type'] == 'smelter', 'distance_km'].max()} km")

    st.sidebar.header("Filters")
    provinces = sorted(smelters["province"].unique())
    sel_provinces = st.sidebar.multiselect("Province", provinces, provinces)
    routes = sorted(smelters["route"].unique())
    sel_routes = st.sidebar.multiselect("Smelter route", routes, routes)
    show = st.sidebar.multiselect(
        "Show on map", ["Smelters", "Mines", "Parks", "Ports"],
        ["Smelters", "Mines", "Parks", "Ports"])

    f = smelters[smelters["province"].isin(sel_provinces)
                 & smelters["route"].isin(sel_routes)]
    m = folium_map(f if "Smelters" in show else f.iloc[0:0],
                   mines if "Mines" in show else mines.iloc[0:0],
                   parks if "Parks" in show else parks.iloc[0:0],
                   d["ports"] if "Ports" in show else d["ports"].iloc[0:0])
    components.html(m.get_root().render(), height=560)

    st.subheader("Facilities by province and route")
    st.dataframe(d["province"], width="stretch")
    fig = px.bar(
        d["province"].melt(id_vars="province",
                           value_vars=["n_rkef", "n_hpal", "n_matte"],
                           var_name="route", value_name="facilities"),
        x="province", y="facilities", color="route",
        title="Mapped facilities by province and route",
        labels={"n_rkef": "RKEF", "n_hpal": "HPAL", "n_matte": "matte"},
    )
    st.plotly_chart(fig, width="stretch")

    st.subheader("Production, 2019–2024 (tonnes of nickel content, USGS)")
    prod = d["production"].set_index("product")[
        ["2019", "2020", "2021", "2022", "2023", "2024"]]
    st.dataframe(prod, width="stretch")
    fig2 = px.line(prod.T.reset_index().melt(
        id_vars="index", var_name="product", value_name="tonnes"),
        x="index", y="tonnes", color="product",
        title="National nickel production by product",
        labels={"index": "year"})
    st.plotly_chart(fig2, width="stretch")

    st.subheader("Distance to the nearest port (straight-line, km)")
    st.dataframe(d["distances"].sort_values("distance_km", ascending=False),
                 width="stretch")

    st.subheader("Smelters")
    st.dataframe(f, width="stretch")
    st.subheader("Mines")
    st.dataframe(mines, width="stretch")


if __name__ == "__main__":
    main()
