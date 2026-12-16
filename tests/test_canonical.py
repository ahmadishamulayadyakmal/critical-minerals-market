"""Consistency tests for the canonical tables in data/ and the chapters that read them.

Run from the repository root:  python -m pytest tests -q
"""
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
TABLES = ["mine_production", "refining_shares", "annual_prices", "prices_monthly",
          "indonesia_nickel_production", "indonesia_nickel_vintage_history",
          "indonesia_hpal", "nickel_price_crosscheck"]


def read(name):
    return pd.read_csv(D / f"{name}.csv")


@pytest.mark.parametrize("name", TABLES)
def test_vintage_column_filled(name):
    d = read(name)
    vcols = [c for c in d.columns if "vintage" in c]
    assert vcols, f"{name}: no vintage column"
    main = [c for c in vcols if c == "vintage" or c.startswith("usgs_vintage")][0]
    assert d[main].notna().all() and (d[main].astype(str).str.len() > 0).all()


@pytest.mark.parametrize("name", ["mine_production", "refining_shares", "annual_prices",
                                  "indonesia_nickel_production"])
def test_source_column_filled(name):
    d = read(name)
    assert d["source"].notna().all()


def test_mine_production_keys_unique():
    d = read("mine_production")
    cur = d[~d.revision_status.isin(["superseded_by_mcs2026", "dropped_in_mcs2026"])]
    assert not cur.duplicated(["metal", "iso3", "year"]).any()


def test_refining_shares_sum_to_100():
    d = read("refining_shares")
    s = d.groupby(["metal", "year"])["share_pct"].sum()
    assert ((s - 100).abs() < 0.11).all(), s[(s - 100).abs() >= 0.11]


def test_one_publication_date_for_gcmo_2026():
    d = read("refining_shares")
    assert not d["source"].str.contains("May 2026").any()
    assert set(d[d.year == 2025]["source"]) == {"IEA Global Critical Minerals Outlook 2026 (16 Jul 2026)"}


def test_lithium_china_refining_is_computed_value():
    d = read("refining_shares")
    r = d[(d.metal == "lithium") & (d.iso3 == "CHN") & (d.year == 2025)].iloc[0]
    assert r.share_pct == 74.0 and r.method == "computed from IEA annex tonnes"


def test_indonesia_nickel_2024_agrees_across_tables():
    ind = read("indonesia_nickel_production")
    mined = ind[(ind["product"] == "Mined nickel")].set_index("year")["value"]
    mp = read("mine_production")
    cur = mp[(mp.metal == "nickel") & (mp.iso3 == "IDN") & (mp.year == 2024)
             & (mp.revision_status == "revised_in_mcs2026")]
    assert int(cur.mine_production_t.iloc[0]) == int(mined.loc[2024]) == 2310000
    cur25 = mp[(mp.metal == "nickel") & (mp.iso3 == "IDN") & (mp.year == 2025)]
    assert int(cur25.mine_production_t.iloc[0]) == int(mined.loc[2025])


def test_smelter_map_production_matches_canonical():
    prod = pd.read_csv(ROOT / "indonesia-mining-smelter-map/data/production_2019_2024.csv")
    ind = read("indonesia_nickel_production")
    for _, r in prod.iterrows():
        for y in range(2019, 2025):
            v = ind[(ind["product"] == r["product"]) & (ind.year == y)]["value"]
            assert len(v) == 1 and int(v.iloc[0]) == int(r[str(y)]), (r["product"], y)


def test_vintage_history_differs_only_where_logged():
    h = read("indonesia_nickel_vintage_history")
    assert set(h[h.diff_t != 0].year) == {2020, 2021, 2022}


def test_hpal_bases_named_and_2023_is_210kt():
    h = read("indonesia_hpal").set_index("basis")
    assert h.loc["operating_2023", "capacity_t_ni_per_year"] == 210000
    assert h.loc["operating_2023", "plants"] == 3
    assert h.loc["mapped_operating_through_2025", "plants_with_capacity"] < h.loc["mapped_operating_through_2025", "plants"]


def test_nickel_annual_price_sources_agree_within_2_percent():
    c = read("nickel_price_crosscheck")
    assert c["diff_pct"].abs().max() < 2.0


def test_no_duplicate_tables_left_in_chapters():
    gone = [
        "battery-metals-market/data/mine_production_2025.csv",
        "battery-metals-market/data/refining_shares_2025.csv",
        "battery-metals-market/data/annual_prices.csv",
        "battery-metals-market/data/prices_monthly.csv",
        "battery-supply-chain-map/data/mining_production_2025.csv",
        "battery-supply-chain-map/data/refining_shares_2025.csv",
        "commodity-price-forecasting/data/nickel_lme_monthly.csv",
        "commodity-price-forecasting/data/indonesia_nickel_annual.csv",
        "indonesia-nickel-downstream/data/nickel_mine_production.csv",
        "indonesia-nickel-downstream/data/nickel_price.csv",
        "ev-battery-demand-forecast/data/indonesia_context.csv",
    ]
    assert [g for g in gone if (ROOT / g).exists()] == []
