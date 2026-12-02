"""Build the cleaned CSVs in data/ from transcribed USGS tables.

Why transcription instead of scraping: the source numbers live in
published USGS Minerals Yearbook production tables and Mineral Commodity
Summaries (MCS) tables, which are PDFs. This script records those tables
verbatim (values, units, edition) in one place, computes only derived
columns (world share, year-on-year change), and asserts the cross-checks
that the USGS chapters themselves state, so a revision or typo fails
loudly instead of silently entering the dashboard.

Run from the repository root:
    python src/build_clean_data.py

Outputs (overwritten): data/nickel_mine_production.csv,
data/nickel_processing.csv, data/nickel_exports.csv, data/nickel_price.csv

Primary sources (full citations in data/SOURCES.md):
- USGS Minerals Yearbook, Indonesia chapters 2019, 2023, 2024
  (production tables; data through Dec 2024 / Jan 2026 respectively).
- USGS Mineral Commodity Summaries (MCS) 2017, 2020, 2022, 2025, 2026,
  Nickel chapter (mine production by country, LME price, reserves).
- USGS Minerals Yearbook, Nickel chapter 2020, Table 1 (world mine
  production, revised series) and Table 10 (world mine production
  by country, data through Nov 2024).

Revision note: USGS revises earlier years between editions. Where two
editions disagree, this script uses the LATEST edition that covers the
year (e.g. the 2023 Indonesia chapter's revised 2019 NPI figure of
380,000 t Ni content supersedes the 2019 chapter's first estimate of
179,000 t). See data/SOURCES.md for the full revision log.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# ---------------------------------------------------------------------------
# 1. Mine production: Indonesia and the world, metric tons of Ni content.
# Indonesia series: USGS Minerals Yearbook Indonesia chapters
# (2019 ch. for 2015-2019; 2024 ch. for 2020-2024; MCS 2026 for 2025e).
# World series: MCS 2017 (2015); Nickel Yearbook 2020 Table 1 revised
# series (2016-2020); Nickel Yearbook Table 10, Nov 2024 vintage
# (2021-2023); MCS 2026 (2024-2025).
# Reserves: MCS 2020 (2019), MCS 2025 (2024), MCS 2026 (2025).
# Blank reserves = not taken from a citable edition for that year; the
# reserves series is heavily revised between editions, so only the
# three anchored values are carried.
# ---------------------------------------------------------------------------
MINE = [
    # year, indonesia_t, world_t, reserves_t
    (2015, 129_600, 2_280_000, None),
    (2016, 204_000, 2_000_000, None),
    (2017, 355_000, 2_190_000, None),
    (2018, 606_000, 2_380_000, None),
    (2019, 853_000, 2_590_000, 21_000_000),
    (2020, 767_000, 2_510_000, None),
    (2021, 1_069_000, 2_810_000, None),
    (2022, 1_579_000, 3_250_000, None),
    (2023, 2_030_000, 3_750_000, None),
    (2024, 2_310_000, 3_710_000, 55_000_000),
    (2025, 2_600_000, 3_900_000, 62_000_000),
]

# ---------------------------------------------------------------------------
# 2. Domestic processing, metric tons.
# USGS Minerals Yearbook Indonesia chapters, production tables:
# 2023 ch. Table 1 for 2019; 2024 ch. production table for 2020-2024.
# npi = nickel pig iron; mhp = mixed hydroxide precipitate (nickel
# cobalt hydroxide), Ni content; matte = nickel in matte, Ni content.
# MHP was zero / not reported before 2022 (table shows "--").
# ---------------------------------------------------------------------------
PROCESSING = [
    # year, npi_gross_t, npi_ni_t, ferronickel_gross_t, ferronickel_ni_t,
    #       matte_ni_t, mhp_ni_t, mined_cobalt_t, raw_steel_t
    (2019, 3_200_000, 380_000, 129_000, 25_713, 71_025, 0, 1_100, 8_565_000),
    (2020, 4_300_000, 600_000, 130_000, 25_970, 72_237, 0, 1_100, 12_871_371),
    (2021, 6_100_000, 850_000, 129_000, 25_818, 100_000, 0, 2_700, 14_834_811),
    (2022, 8_100_000, 1_100_000, 122_000, 24_334, 210_000, 90_000, 9_600, 15_567_858),
    (2023, 9_900_000, 1_390_000, 110_000, 21_473, 265_000, 180_000, 19_000, 16_845_719),
    (2024, 11_000_000, 1_600_000, 101_000, 20_103, 250_000, 290_000, 35_000, 17_000_000),
]

# ---------------------------------------------------------------------------
# 3. Exports, US$ billion unless stated.
# USGS Minerals Yearbook Indonesia chapters, Mineral Trade sections
# (which cite Badan Pusat Statistik, BPS): ferronickel/NPI exports and
# intermediate products of nickel metallurgy, 2020-2024; nickel ore
# exports 2019 (32.4 Mt, US$1.1 bn) from the 2019 chapter — the last
# full year before the ore export ban took effect on 1 Jan 2020.
# Blanks = not reported in the USGS edition used, not zero.
# ---------------------------------------------------------------------------
EXPORTS = [
    # year, ferronickel_npi_usd_bn, intermediate_usd_bn,
    #       nickel_ore_mt, nickel_ore_usd_bn
    (2019, None, None, 32.4, 1.1),
    (2020, 5.0, 0.8, None, None),
    (2021, 7.0, 1.3, None, None),
    (2022, 14.0, 6.0, None, None),
    (2023, 15.0, 7.0, None, None),
    (2024, 14.1, None, None, None),
]

# ---------------------------------------------------------------------------
# 4. LME nickel cash price, annual average, US$ per metric ton.
# USGS MCS Nickel chapters: MCS 2020 (2015-2016), MCS 2022 (2017-2019),
# MCS 2025 (2020), MCS 2026 (2021-2025; 2025 is an estimate).
# ---------------------------------------------------------------------------
PRICE = [
    (2015, 11_831),
    (2016, 9_594),
    (2017, 10_403),
    (2018, 13_114),
    (2019, 13_903),
    (2020, 13_772),
    (2021, 18_476),
    (2022, 25_815),
    (2023, 21_495),
    (2024, 16_812),
    (2025, 15_000),
]


def build_mine() -> pd.DataFrame:
    df = pd.DataFrame(
        MINE, columns=["year", "indonesia_mine_t", "world_mine_t", "indonesia_reserves_t"]
    )
    df["indonesia_share_pct"] = (
        df["indonesia_mine_t"] / df["world_mine_t"] * 100
    ).round(1)
    df["indonesia_yoy_pct"] = df["indonesia_mine_t"].pct_change() * 100
    df["indonesia_yoy_pct"] = df["indonesia_yoy_pct"].round(1)
    df["is_estimate"] = df["year"] == 2025
    return df


def build_processing() -> pd.DataFrame:
    df = pd.DataFrame(
        PROCESSING,
        columns=[
            "year", "npi_gross_t", "npi_ni_t", "ferronickel_gross_t",
            "ferronickel_ni_t", "matte_ni_t", "mhp_ni_t",
            "mined_cobalt_t", "raw_steel_t",
        ],
    )
    df["npi_ni_grade_pct"] = (df["npi_ni_t"] / df["npi_gross_t"] * 100).round(1)
    df["processed_ni_t"] = (
        df["npi_ni_t"] + df["ferronickel_ni_t"] + df["matte_ni_t"] + df["mhp_ni_t"]
    )
    df["mhp_share_of_processed_pct"] = (
        df["mhp_ni_t"] / df["processed_ni_t"] * 100
    ).round(1)
    # is_estimate follows the MCS convention used in the mine file: only
    # the latest year is an estimate. Note the 2024 processing values are
    # nevertheless USGS estimates (marked "e" in the source table) — see
    # data/SOURCES.md.
    df["is_estimate"] = False
    return df


def build_exports() -> pd.DataFrame:
    return pd.DataFrame(
        EXPORTS,
        columns=[
            "year", "ferronickel_npi_exports_usd_bn",
            "intermediate_exports_usd_bn", "nickel_ore_exports_mt",
            "nickel_ore_exports_usd_bn",
        ],
    )


def build_price() -> pd.DataFrame:
    df = pd.DataFrame(PRICE, columns=["year", "lme_cash_usd_per_t"])
    df["yoy_pct"] = (df["lme_cash_usd_per_t"].pct_change() * 100).round(1)
    df["is_estimate"] = df["year"] == 2025
    return df


def cross_checks(mine: pd.DataFrame, proc: pd.DataFrame) -> None:
    """Assertions against statements the USGS chapters themselves make."""
    share = dict(zip(mine["year"], mine["indonesia_share_pct"]))
    # Chapter statements: 33% in 2019, 48% in 2022, 54% in 2023, 62% in 2024.
    for year, stated in [(2019, 33), (2022, 48), (2023, 54), (2024, 62)]:
        assert abs(share[year] - stated) <= 1.0, (year, share[year], stated)
    # NPI nickel grade must stay in a plausible 10-16% band every year.
    assert proc["npi_ni_grade_pct"].between(10, 16).all(), proc["npi_ni_grade_pct"]
    # MHP doubled 2022 -> 2023 and cobalt doubled 2022 -> 2023 (2023 ch.).
    mhp = dict(zip(proc["year"], proc["mhp_ni_t"]))
    assert mhp[2023] == 2 * mhp[2022], mhp
    cobalt = dict(zip(proc["year"], proc["mined_cobalt_t"]))
    assert abs(cobalt[2023] / cobalt[2022] - 2.0) < 0.05, cobalt
    # Processed Ni must not exceed mined Ni by an implausible margin
    # (ore is also exported as feed / stock changes exist, so allow 15%).
    merged = mine.merge(proc, on="year", how="inner")
    ratio = merged["processed_ni_t"] / merged["indonesia_mine_t"]
    assert (ratio < 1.15).all(), ratio
    # 2025 is the only estimated year in the mine series.
    assert mine.loc[mine["year"] == 2025, "is_estimate"].all()
    assert mine.loc[mine["year"] < 2025, "is_estimate"].sum() == 0


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    mine = build_mine()
    proc = build_processing()
    exports = build_exports()
    price = build_price()
    cross_checks(mine, proc)
    mine.to_csv(DATA / "nickel_mine_production.csv", index=False)
    proc.to_csv(DATA / "nickel_processing.csv", index=False)
    exports.to_csv(DATA / "nickel_exports.csv", index=False)
    price.to_csv(DATA / "nickel_price.csv", index=False)
    print(f"Wrote {len(mine)} rows to nickel_mine_production.csv")
    print(f"Wrote {len(proc)} rows to nickel_processing.csv")
    print(f"Wrote {len(exports)} rows to nickel_exports.csv")
    print(f"Wrote {len(price)} rows to nickel_price.csv")
    print("Cross-checks passed.")


if __name__ == "__main__":
    main()
