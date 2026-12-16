"""Read the canonical tables in data/ and hand them back in the column layout
each chapter was written against, so chapter code needs only a new data path.

Use from a chapter script or notebook:

    import sys; sys.path.insert(0, "<repo root>/data")   # or ../../data
    import canonical
    prod = canonical.mine_production(2025)
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent


def _read(name, **kw):
    return pd.read_csv(DATA / name, **kw)


def mine_production(year, current_only=True):
    """USGS mine production for one year, chapter layout.

    For 2024, rows superseded by the MCS 2026 revision are dropped when
    current_only is True; rows never re-checked stay (vintage MCS 2025).
    """
    d = _read("mine_production.csv")
    d = d[(d.year == year) & (d.iso3 != "WLD")]
    if current_only:
        d = d[~d.revision_status.isin(["superseded_by_mcs2026", "dropped_in_mcs2026"])]
    return d[["metal", "country", "iso3", "mine_production_t", "world_total_t",
              "unit", "source", "notes"]].reset_index(drop=True)


def refining_shares(year):
    """IEA refining shares for one year, chapter layout."""
    d = _read("refining_shares.csv")
    d = d[d.year == year]
    return d[["metal", "stage", "country", "iso3", "share_pct", "share_low",
              "share_high", "source", "notes"]].reset_index(drop=True)


def annual_prices():
    return _read("annual_prices.csv")


def prices_monthly():
    return _read("prices_monthly.csv", parse_dates=["date"])


def indonesia_mine_production():
    """Indonesia and world mined nickel, layout of the former
    nickel_mine_production.csv (adds year-on-year change)."""
    d = _read("indonesia_nickel_production.csv")
    d = d[d["product"] == "Mined nickel"].sort_values("year")
    out = pd.DataFrame({
        "year": d.year, "indonesia_mine_t": d.value,
        "world_mine_t": d.world_total_t.astype(int),
        "indonesia_reserves_t": d.reserves_t,
        "indonesia_share_pct": d.share_of_world_pct,
        "is_estimate": d.is_estimate,
    }).reset_index(drop=True)
    yoy = out["indonesia_mine_t"].pct_change() * 100
    out.insert(5, "indonesia_yoy_pct", yoy.round(1))
    return out


def nickel_price():
    """Annual LME nickel cash price (USGS), layout of the former nickel_price.csv."""
    d = annual_prices()
    d = d[d.metal == "nickel"].sort_values("year")
    out = pd.DataFrame({"year": d.year,
                        "lme_cash_usd_per_t": d.price.astype(int)}).reset_index(drop=True)
    out["yoy_pct"] = (out["lme_cash_usd_per_t"].pct_change() * 100).round(1)
    out["is_estimate"] = out["year"] == out["year"].max()
    return out


def indonesia_value(product, year):
    d = _read("indonesia_nickel_production.csv")
    return float(d[(d["product"] == product) & (d.year == year)].value.iloc[0])


def mining_with_year(year):
    """Mine production with year, rounded share and data_type columns
    (layout used by battery-supply-chain-map)."""
    d = mine_production(year)
    d["share_pct"] = (d["mine_production_t"] / d["world_total_t"] * 100).round(1)
    d["year"] = year
    d["data_type"] = "mine production (estimate)"
    return d[["metal", "country", "iso3", "year", "mine_production_t",
              "world_total_t", "share_pct", "unit", "data_type", "source",
              "notes"]].sort_values(["metal", "share_pct"],
                                    ascending=[True, False]).reset_index(drop=True)


def refining_with_year(year):
    """Refining shares with year and data_type columns
    (layout used by battery-supply-chain-map)."""
    d = refining_shares(year)
    d["year"] = year
    d["data_type"] = "refining share (IEA estimate)"
    return d[["metal", "stage", "country", "iso3", "year", "share_pct",
              "share_low", "share_high", "data_type", "source", "notes"]]
