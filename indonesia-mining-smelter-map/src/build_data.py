"""Build the cleaned tables in data/ from the transcribed raw tables in data/raw/.

Run from the repository root:  python src/build_data.py

What it does:
- reads the hand-transcribed raw tables (USGS Minerals Yearbook 2024,
  Indonesia chapter, Table 1 production and Table 2 facilities;
  2019 production from the MYB 2023 edition, whose 2020-2023 values
  are identical in MYB 2024; plus post-2024 HPAL reporting)
- joins every site to its Nominatim/OSM geocode (district town, village or
  island centroid — never a plant gate coordinate; see data/SOURCES.md)
- computes, for every mine, smelter and park, the nearest listed port and
  the straight-line (haversine) distance to it
- writes the cleaned CSVs and the computed province summary

No coordinates are invented: a site is only mapped at the place whose
geocode is recorded in data/raw/geocodes.csv.
"""

import math
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DATA = ROOT / "data"

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1, lon1, lat2, lon2):
    """Straight-line distance between two points, in kilometres."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = (math.sin(dphi / 2) ** 2
         + math.cos(p1) * math.cos(p2) * math.sin(dlambda / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def load_geocodes():
    geo = pd.read_csv(RAW / "geocodes.csv")
    assert geo["place_key"].is_unique, "duplicate place_key in geocodes"
    assert geo["latitude"].between(-11, 6).all(), "latitude out of Indonesia range"
    assert geo["longitude"].between(95, 141).all(), "longitude out of Indonesia range"
    return geo.set_index("place_key")


def attach_coords(df, geo, name_col):
    """Join latitude/longitude/precision from geocodes onto a sites table."""
    out = df.merge(
        geo[["latitude", "longitude", "precision"]],
        left_on="place_key", right_index=True, how="left",
        validate="many_to_one",
    )
    missing = out.loc[out["latitude"].isna(), name_col].tolist()
    assert not missing, f"sites without a geocode: {missing}"
    return out


def nearest_port(df, ports, name_col):
    """Nearest listed port (straight-line) for every row of a sites table."""
    rows = []
    for _, site in df.iterrows():
        best, best_km = None, None
        for _, port in ports.iterrows():
            km = haversine_km(site["latitude"], site["longitude"],
                              port["latitude"], port["longitude"])
            if best_km is None or km < best_km:
                best, best_km = port["port"], km
        rows.append({
            "site": site[name_col],
            "site_type": df.attrs.get("site_type", ""),
            "province": site["province"],
            "nearest_port": best,
            "distance_km": round(best_km, 1),
        })
    return pd.DataFrame(rows)


def main():
    geo = load_geocodes()
    ports = attach_coords(pd.read_csv(RAW / "ports.csv"), geo, "port")

    facilities = pd.read_csv(RAW / "facilities.csv")
    facilities = attach_coords(facilities, geo, "facility")
    assert len(facilities) == 24, f"expected 24 facilities, got {len(facilities)}"
    assert facilities["route"].isin(["RKEF", "HPAL", "matte"]).all()
    # USGS 2023 anchor: the three HPAL plants operating in 2023 sum to
    # 210,000 t/yr of nickel in MHP (100k + 60k + 50k).
    hpal_2023 = facilities[
        (facilities["route"] == "HPAL")
        & (facilities["status"] == "operating_2023")
    ]["capacity_t_ni_per_year"].sum()
    assert hpal_2023 == 210000, f"HPAL 2023 Ni capacity {hpal_2023} != 210000"
    # USGS 2024 anchor: adding Huafei (120,000 t/yr, confirmed at IWIP
    # by MYB 2024) takes the four-plant vintage to 330,000 t/yr.
    hpal_2024 = facilities[
        (facilities["route"] == "HPAL")
        & (facilities["status"].isin(["operating_2023", "operating_2024"]))
    ]["capacity_t_ni_per_year"].sum()
    assert hpal_2024 == 330000, f"HPAL 2024 Ni capacity {hpal_2024} != 330000"

    mines = attach_coords(pd.read_csv(RAW / "mines.csv"), geo, "mine")
    parks = attach_coords(pd.read_csv(RAW / "parks.csv"), geo, "park")
    production = pd.read_csv(RAW / "production_2019_2024.csv")
    fleet = pd.read_csv(RAW / "fleet_2023.csv")

    # Distances to the nearest port (straight-line haversine).
    facilities.attrs["site_type"] = "smelter"
    mines.attrs["site_type"] = "mine"
    parks.attrs["site_type"] = "industrial park"
    distances = pd.concat([
        nearest_port(facilities, ports, "facility"),
        nearest_port(mines, ports, "mine"),
        nearest_port(parks, ports, "park"),
    ], ignore_index=True)
    facilities["nearest_port_km"] = distances.loc[
        distances["site_type"] == "smelter", "distance_km"].to_numpy()
    mines["nearest_port_km"] = distances.loc[
        distances["site_type"] == "mine", "distance_km"].to_numpy()
    parks["nearest_port_km"] = distances.loc[
        distances["site_type"] == "industrial park", "distance_km"].to_numpy()

    # Province summary (computed, not transcribed).
    rows = []
    for province in sorted(facilities["province"].unique()):
        f = facilities[facilities["province"] == province]
        rows.append({
            "province": province,
            "n_facilities": len(f),
            "n_rkef": int((f["route"] == "RKEF").sum()),
            "n_hpal": int((f["route"] == "HPAL").sum()),
            "n_matte": int((f["route"] == "matte").sum()),
            "class2_gross_capacity_kt_per_year": float(
                f["capacity_kt_gross_per_year"].sum(skipna=True)),
            "hpal_ni_capacity_t_per_year": float(
                f.loc[f["route"] == "HPAL",
                      "capacity_t_ni_per_year"].sum(skipna=True)),
            "n_mines": int((mines["province"] == province).sum()),
            "n_parks": int((parks["province"] == province).sum()),
        })
    province_summary = pd.DataFrame(rows)

    DATA.mkdir(exist_ok=True)
    facilities.to_csv(DATA / "smelters.csv", index=False)
    mines.to_csv(DATA / "mines.csv", index=False)
    parks.to_csv(DATA / "parks.csv", index=False)
    ports.to_csv(DATA / "ports.csv", index=False)
    production.to_csv(DATA / "production_2019_2024.csv", index=False)
    fleet.to_csv(DATA / "fleet_summary.csv", index=False)
    province_summary.to_csv(DATA / "province_summary.csv", index=False)
    distances.to_csv(DATA / "distances.csv", index=False)

    print(f"facilities: {len(facilities)} "
          f"({(facilities['route'] == 'RKEF').sum()} RKEF, "
          f"{(facilities['route'] == 'HPAL').sum()} HPAL, "
          f"{(facilities['route'] == 'matte').sum()} matte)")
    print(f"mines: {len(mines)}, parks: {len(parks)}, ports: {len(ports)}")
    print(province_summary.to_string(index=False))
    print(f"max mine-to-port distance: "
          f"{distances[distances['site_type'] == 'mine']['distance_km'].max()} km")
    print(f"max smelter-to-port distance: "
          f"{distances[distances['site_type'] == 'smelter']['distance_km'].max()} km")


if __name__ == "__main__":
    main()
