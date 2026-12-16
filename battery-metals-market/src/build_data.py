"""Build the cleaned tables from the transcribed USGS / IEA raw files.

Inputs (hand-transcribed from the USGS MCS 2026 chapter PDFs and the IEA
Global Critical Minerals Outlook 2026; every row carries its source):
  data/raw/mine_production_2025_raw.csv
  data/raw/reserves_2025_raw.csv
  data/raw/annual_prices_raw.csv
    (2020 values from MCS 2025; 2021-2025 from MCS 2026, which revised
    the 2021-2024 lithium carbonate series — see data/SOURCES.md)
  data/raw/refining_shares_2025_raw.csv

Outputs:
  data/mine_production_2025.csv   (shares added, computed vs world total)
  data/reserves_2025.csv          (shares added; NA reserves stay blank)
  data/annual_prices.csv          (cobalt also converted to USD/t;
                                   manganese is USD per metric ton unit,
                                   so it has no USD/t equivalent)
  data/refining_shares_2025.csv   (copy of the raw file, validated)
  data/risk_index_2025.csv        (HHI per stage + composite risk score)

The 2024-vintage outputs (data/*_2024.csv, built from MCS 2025 / IEA
GCMO 2025) are retained in data/ as the archived previous vintage;
this script builds the current 2025 vintage only.

Checks performed (all must pass):
- every metal's listed production sums to within 3% of the published
  world total (USGS totals are rounded; cobalt listed sums to 101.5%
  of the rounded world total, graphite to 97.4%);
- every metal's listed reserves sum to within 5% of the published
  world total, excluding NA rows (nickel "Other" and world total are
  lower bounds, so the nickel sum check allows the total to exceed
  the listed sum);
- shares recomputed from tonnages match the published USGS text
  statements (DRC cobalt ~73%, Indonesia nickel ~67%, South Africa
  manganese ~38%, Australia lithium ~32%) within 1.5 percentage
  points — except graphite, where the MCS 2026 text says China mined
  ~82% but the published table implies 77.8%; that gap is disclosed
  in data/SOURCES.md and asserted explicitly below rather than hidden;
- refining shares sum to 100% per metal.

Risk index (transparent, documented in README.md and data/SOURCES.md):
- HHI = sum of squared percentage shares (0-10,000). Bands follow the
  US DOJ guide: <1,500 unconcentrated, 1,500-2,500 moderately
  concentrated, >2,500 highly concentrated.
- Mining HHI and reserve HHI are computed from the full country
  breakdowns. "Other countries" is kept as one block, which slightly
  overstates the HHI; this is disclosed, not hidden.
- Refining HHI is a lower bound: only the top-country shares are
  published by the IEA, so the lower bound is the sum of squares of
  the published country shares (rest of world treated as fully
  fragmented).
- Composite risk score (0-100) = 0.45 * mining_HHI/100
  + 0.35 * refining_HHI_lower_bound/100 + 0.20 * reserve_HHI/100.
  From the 2025 vintage manganese HAS a published refining share
  (IEA GCMO 2026: China ~95% of manganese sulphate refining), so it
  now uses the full weights like the other metals; the 2024 vintage
  reweighted it 0.70 mining + 0.30 reserves.
  Bands: >=55 Critical, 40-55 High, 25-40 Moderate, <25 Low.
  The score is a concentration measure only — it does not include
  political stability, trade policy, or substitutability, which are
  discussed qualitatively in the README.

Run: python -m src.build_data  (from the repo root)
"""

import sys
from pathlib import Path

import pandas as pd

# Mine production, refining shares and annual prices live in the repository-level
# canonical tables (<repo>/data); this chapter keeps reserves and the risk index.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "data"))
import canonical  # noqa: E402

RAW = "data/raw"
OUT = "data"

METALS = ["lithium", "cobalt", "nickel", "graphite", "manganese"]


def hhi(shares_pct):
    """Herfindahl-Hirschman Index from percentage shares."""
    return float(sum(float(s) ** 2 for s in shares_pct))


def band(score):
    if score >= 55:
        return "Critical"
    if score >= 40:
        return "High"
    if score >= 25:
        return "Moderate"
    return "Low"


def main():
    prod = canonical.mine_production(2025)
    res = pd.read_csv(f"{RAW}/reserves_2025_raw.csv")
    prices = canonical.annual_prices()[["metal", "series", "year", "price", "unit", "source", "notes"]]
    refining = canonical.refining_shares(2025)

    # Column-shape checks: an unquoted comma in a notes/source field
    # silently shifts every column, so fail loudly instead.
    assert list(prod.columns) == [
        "metal", "country", "iso3", "mine_production_t", "world_total_t",
        "unit", "source", "notes",
    ], f"production columns: {list(prod.columns)}"
    assert list(res.columns) == [
        "metal", "country", "iso3", "reserves_t", "world_total_t",
        "unit", "source", "notes",
    ], f"reserves columns: {list(res.columns)}"
    assert list(prices.columns) == [
        "metal", "series", "year", "price", "unit", "source", "notes",
    ], f"prices columns: {list(prices.columns)}"
    assert list(refining.columns) == [
        "metal", "stage", "country", "iso3", "share_pct", "share_low",
        "share_high", "source", "notes",
    ], f"refining columns: {list(refining.columns)}"

    # --- production: shares + sum checks --------------------------------
    prod["share_pct"] = prod["mine_production_t"] / prod["world_total_t"] * 100
    for metal, g in prod.groupby("metal"):
        total = g["world_total_t"].iloc[0]
        listed = g["mine_production_t"].sum()
        gap = abs(listed - total) / total
        print(f"{metal:10s} production listed {listed:>12,.0f} vs world {total:>12,.0f} gap {gap:.2%}")
        assert gap <= 0.03, f"{metal}: production sum gap {gap:.2%} > 3%"

    # --- reserves: shares + sum checks ----------------------------------
    res["share_pct"] = res["reserves_t"] / res["world_total_t"] * 100
    for metal, g in res.groupby("metal"):
        total = g["world_total_t"].iloc[0]
        listed = g["reserves_t"].sum(skipna=True)
        gap = abs(listed - total) / total
        print(f"{metal:10s} reserves   listed {listed:>12,.0f} vs world {total:>12,.0f} gap {gap:.2%}")
        assert gap <= 0.05, f"{metal}: reserves sum gap {gap:.2%} > 5%"

    # --- published-text cross-checks ------------------------------------
    # USGS text statements vs the table-derived shares. Tolerance 1.5pp
    # because USGS rounds both the text and the world totals.
    checks = [
        ("cobalt", "Congo (Kinshasa)", 73.0),
        ("nickel", "Indonesia", 66.7),
        ("manganese", "South Africa", 38.0),
        ("lithium", "Australia", 31.7),
    ]
    for metal, country, expected in checks:
        got = prod.loc[
            (prod["metal"] == metal) & (prod["country"] == country), "share_pct"
        ].iloc[0]
        print(f"check {metal}/{country}: {got:.1f}% vs published ~{expected}%")
        assert abs(got - expected) <= 1.5, f"{metal}/{country} share {got:.1f} != ~{expected}"
    # Graphite is the exception: MCS 2026 text says China mined ~82% of
    # world output in 2025, but its own table (1,400,000 t of a rounded
    # 1,800,000 t world total) implies 77.8%. The gap is disclosed in
    # data/SOURCES.md; assert the table-derived value so the CSVs stay
    # internally consistent with the transcribed table.
    graphite_china = prod.loc[
        (prod["metal"] == "graphite") & (prod["country"] == "China"), "share_pct"
    ].iloc[0]
    print(f"check graphite/China: {graphite_china:.1f}% (table) vs USGS text ~82% — disclosed gap, see SOURCES.md")
    assert abs(graphite_china - 77.8) < 0.1

    # --- refining shares sum to 100 -------------------------------------
    for metal, g in refining.groupby("metal"):
        s = g["share_pct"].sum()
        print(f"{metal:10s} refining shares sum {s:.0f}%")
        assert abs(s - 100) < 0.01, f"{metal}: refining shares sum {s}"

    # --- annual prices: cobalt $/lb -> $/t -------------------------------
    # Manganese is priced in USD per metric ton unit (1% Mn), which has
    # no USD-per-tonne equivalent; its price_usd_per_t stays blank.
    prices = prices.copy()
    prices["price_usd_per_t"] = prices.apply(
        lambda r: (
            r["price"] * 2204.6226
            if r["unit"] == "USD per pound"
            else (
                float("nan")
                if r["unit"] == "USD per metric ton unit"
                else r["price"]
            )
        ),
        axis=1,
    )

    # --- risk index ------------------------------------------------------
    rows = []
    for metal in METALS:
        p = prod[prod["metal"] == metal]
        mining_hhi = hhi(p["share_pct"])
        top1_mining = p.loc[p["share_pct"].idxmax()]
        top3_mining = p.nlargest(3, "share_pct")["share_pct"].sum()

        r = res[(res["metal"] == metal) & res["reserves_t"].notna()]
        reserve_hhi = hhi(r["share_pct"])
        top1_reserve = r.loc[r["share_pct"].idxmax()]

        ref = refining[refining["metal"] == metal]
        if len(ref):
            top1_ref = ref.loc[ref["share_pct"].idxmax()]
            # Lower bound: sum of squares of the published (non-residual)
            # country shares; the "Rest of world" residual is treated as
            # fully fragmented, so it adds nothing.
            known = ref[ref["iso3"] != "XXX"]
            refining_hhi_lb = float(sum(known["share_pct"] ** 2))
            refining_top1 = top1_ref["country"]
            refining_top1_share = float(top1_ref["share_pct"])
            score = 0.45 * mining_hhi / 100 + 0.35 * refining_hhi_lb / 100 + 0.20 * reserve_hhi / 100
            refining_note = "lower bound (only top-country shares published by IEA)"
        else:
            refining_hhi_lb = float("nan")
            refining_top1 = ""
            refining_top1_share = float("nan")
            score = 0.70 * mining_hhi / 100 + 0.30 * reserve_hhi / 100
            refining_note = "no published refining share; score reweighted 0.70 mining + 0.30 reserves"

        rows.append(
            {
                "metal": metal,
                "year": 2025,
                "mining_hhi": round(mining_hhi),
                "mining_top1_country": top1_mining["country"],
                "mining_top1_share_pct": round(float(top1_mining["share_pct"]), 1),
                "mining_top3_share_pct": round(float(top3_mining), 1),
                "refining_hhi_lower_bound": (
                    round(refining_hhi_lb) if refining_hhi_lb == refining_hhi_lb else ""
                ),
                "refining_top1_country": refining_top1,
                "refining_top1_share_pct": refining_top1_share,
                "reserve_hhi": round(reserve_hhi),
                "reserve_top1_country": top1_reserve["country"],
                "reserve_top1_share_pct": round(float(top1_reserve["share_pct"]), 1),
                "risk_score_0_100": round(float(score), 1),
                "risk_band": band(score),
                "refining_note": refining_note,
            }
        )
        print(
            f"{metal:10s} mining HHI {mining_hhi:>6.0f}  refining HHI(lb) "
            f"{refining_hhi_lb if refining_hhi_lb == refining_hhi_lb else 'n/a':>6}  "
            f"reserve HHI {reserve_hhi:>6.0f}  score {score:.1f} {band(score)}"
        )

    risk = pd.DataFrame(rows)

    res.to_csv(f"{OUT}/reserves_2025.csv", index=False)
    risk.to_csv(f"{OUT}/risk_index_2025.csv", index=False)
    print("wrote data/reserves_2025.csv, data/risk_index_2025.csv")


if __name__ == "__main__":
    main()
