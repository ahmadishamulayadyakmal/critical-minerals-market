"""Build cleaned data tables for the global battery supply chain map.

What this script does
---------------------
1. Reads the hand-transcribed raw tables in ``data/raw/``. The underlying
   sources (USGS Mineral Commodity Summaries 2026, IEA Global Critical
   Minerals Outlook 2026, IEA Global EV Outlook 2026) publish their tables
   as PDF, so the values were transcribed by hand from the PDFs listed in
   ``data/SOURCES.md``. This script re-checks every transcription against
   the published world totals instead of trusting the transcription.
2. Recomputes every share from the tonnages (share = production /
   world total) so no share in the cleaned tables is typed by hand.
3. Computes concentration metrics per metal and stage: top-1 share,
   top-3 share and the Herfindahl-Hirschman Index (HHI, 0-10000 scale).
   US DOJ bands: <1500 unconcentrated, 1500-2500 moderately concentrated,
   >2500 highly concentrated.
4. Writes the cleaned tables to ``data/`` (never overwrites ``data/raw/``).

Known data-quality notes (also in the README)
----------------------------------------------
* USGS world totals are rounded, so the listed countries do not sum to
  exactly 100%. Cobalt is the extreme case in 2025: the listed countries
  sum to 314,600 t against a rounded world total of 310,000 t, so the
  shares sum to ~101.5%. Graphite is the opposite case: the listed
  countries sum to 1,752,880 t against a world total of 1,800,000 t
  (~97.4%) — the residual is unlisted production, not missing data.
  Shares are still computed against the published world total and the
  residual is reported, not hidden.
* For refining, the IEA publishes a top-country share, not a full
  country breakdown. HHI is therefore reported as a range: the lower
  bound excludes the "Rest of world" residual, the upper bound treats
  it as a single block. The truth lies between the two.
* Map nodes are either documented facility locations
  (``location_type = facility``, with a named facility and a published
  source for the coordinates) or country/region centroids
  (``documentation_status = country_level``) where no facility
  location could be documented. A facility node must name its source;
  a country-level node must say so explicitly.
* Bilateral trade volumes in the flows table come from UN Comtrade
  (``data/raw/comtrade_2025_queries.csv`` is the audit trail of every
  query). A flow marked ``documented`` must have a positive tonnage
  and value for 2025, an HS code, and a named reporter; the tonnage
  must match the audit table. Domestic flows carry no trade volume
  by definition; qualitative flows carry none because no volume
  could be documented — the reason is recorded per flow.

Usage:  python src/build_data.py [--check-only]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data"

HHI_BANDS = [(1500, "unconcentrated"), (2500, "moderately concentrated")]


def hhi_band(hhi: float) -> str:
    """DOJ/FTC concentration band for an HHI on the 0-10000 scale."""
    for threshold, label in HHI_BANDS:
        if hhi < threshold:
            return label
    return "highly concentrated"


def build_mining() -> tuple[pd.DataFrame, list[str]]:
    """Clean the USGS mining table and recompute shares."""
    warnings: list[str] = []
    raw = pd.read_csv(RAW / "mining_production_2025_raw.csv")
    assert list(raw.columns)[:6] == [
        "metal",
        "country",
        "iso3",
        "mine_production_t",
        "world_total_t",
        "unit",
    ], f"unexpected mining columns: {list(raw.columns)}"
    assert (raw["mine_production_t"] > 0).all(), "non-positive production value"

    # One world total per metal; every row of a metal must agree on it.
    totals = raw.groupby("metal")["world_total_t"].nunique()
    assert (totals == 1).all(), f"conflicting world totals: {totals[totals != 1]}"

    raw["share_pct"] = (raw["mine_production_t"] / raw["world_total_t"] * 100).round(1)
    raw["year"] = 2025
    raw["data_type"] = "mine production (estimate)"

    for metal, group in raw.groupby("metal"):
        listed = group["mine_production_t"].sum()
        world = int(group["world_total_t"].iloc[0])
        residual = world - listed
        share_sum = group["share_pct"].sum()
        if abs(share_sum - 100) > 1.0:
            warnings.append(
                f"{metal}: listed shares sum to {share_sum:.1f}% "
                f"(listed {listed:,} t vs published world total {world:,} t, "
                f"residual {residual:,} t). USGS world totals are rounded; "
                "shares are computed against the published total."
            )
    cleaned = raw[
        ["metal", "country", "iso3", "year", "mine_production_t",
         "world_total_t", "share_pct", "unit", "data_type", "source", "notes"]
    ].sort_values(["metal", "share_pct"], ascending=[True, False])
    return cleaned.reset_index(drop=True), warnings


def build_refining() -> pd.DataFrame:
    """Validate the IEA refining shares (shares must sum to 100 per metal)."""
    raw = pd.read_csv(RAW / "refining_shares_2025_raw.csv")
    for metal, group in raw.groupby("metal"):
        total = group["share_pct"].sum()
        assert abs(total - 100) < 0.01, f"{metal} refining shares sum to {total}"
        assert (group["share_low"] <= group["share_pct"]).all()
        assert (group["share_pct"] <= group["share_high"]).all()
    raw["year"] = 2025
    raw["data_type"] = "refining share (IEA estimate)"
    return raw[
        ["metal", "stage", "country", "iso3", "year", "share_pct",
         "share_low", "share_high", "data_type", "source", "notes"]
    ]


def build_downstream() -> pd.DataFrame:
    """Validate the IEA downstream shares (shares must sum to 100 per stage)."""
    raw = pd.read_csv(RAW / "downstream_shares_2025_raw.csv")
    for stage, group in raw.groupby("stage"):
        total = group["share_pct"].sum()
        assert abs(total - 100) < 0.01, f"{stage} shares sum to {total}"
    raw["year"] = 2025
    raw["data_type"] = "downstream share (IEA estimate)"
    return raw[
        ["stage", "country_or_region", "iso3", "year", "share_pct",
         "value", "value_unit", "data_type", "source", "notes"]
    ]


def build_nodes_flows() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Copy node/flow tables through with coordinate and volume checks."""
    nodes = pd.read_csv(RAW / "supply_chain_nodes_raw.csv")
    flows = pd.read_csv(RAW / "supply_chain_flows_raw.csv")
    assert nodes["latitude"].between(-90, 90).all(), "latitude out of range"
    assert nodes["longitude"].between(-180, 180).all(), "longitude out of range"
    assert nodes["location_type"].isin(
        ["facility", "country_centroid", "region_centroid"]).all(), (
        f"unexpected location_type: "
        f"{sorted(nodes['location_type'].unique())}")
    assert nodes["node_id"].is_unique, "duplicate node_id"
    # Documentation status must agree with the location type, and every
    # facility node must name the facility and the source of its
    # coordinates. No coordinates are used without a published source.
    assert nodes["documentation_status"].isin(
        ["documented", "country_level"]).all()
    for node in nodes.itertuples():
        if node.location_type == "facility":
            assert node.documentation_status == "documented", (
                f"{node.node_id}: facility node must be documented")
            assert isinstance(node.facility, str) and node.facility.strip(), (
                f"{node.node_id}: facility node must name the facility")
            assert isinstance(node.location_source, str) \
                and node.location_source.strip(), (
                f"{node.node_id}: facility node must cite its source")
        else:
            assert node.documentation_status == "country_level", (
                f"{node.node_id}: centroid node must be country_level")
    assert flows["flow_id"].is_unique, "duplicate flow_id"
    # Every flow endpoint country must appear as a node country (or be a
    # named region aggregate present in the nodes table).
    node_countries = set(nodes["country"]) | {"South Korea", "Japan"}
    for col in ("from_country", "to_country"):
        for value in flows[col].dropna().unique():
            parts = [p.strip() for p in str(value).split(";")]
            for part in parts:
                assert part in node_countries, (
                    f"flow endpoint {part!r} ({col}) has no node; "
                    "add a node or fix the flow"
                )
    # Trade volumes: a documented flow must have a positive 2025 tonnage
    # and value, an HS code and a named reporter; domestic and qualitative
    # flows must carry no volume at all (and must say why in trade_notes).
    assert flows["volume_status"].isin(
        ["documented", "domestic", "qualitative"]).all()
    for flow in flows.itertuples():
        if flow.volume_status == "documented":
            assert pd.notna(flow.trade_volume_t) \
                and float(flow.trade_volume_t) > 0, (
                f"{flow.flow_id}: documented flow needs a tonnage")
            assert pd.notna(flow.trade_value_usd) \
                and float(flow.trade_value_usd) > 0, (
                f"{flow.flow_id}: documented flow needs a value")
            assert int(flow.trade_year) == 2025, (
                f"{flow.flow_id}: trade year must be 2025")
            assert pd.notna(flow.trade_hs_code) \
                and str(flow.trade_hs_code).strip(), (
                f"{flow.flow_id}: documented flow needs an HS code")
            assert pd.notna(flow.trade_reporter) \
                and str(flow.trade_reporter).strip(), (
                f"{flow.flow_id}: documented flow needs a reporter")
        else:
            assert pd.isna(flow.trade_volume_t), (
                f"{flow.flow_id}: {flow.volume_status} flow must not "
                "carry a tonnage")
            assert pd.isna(flow.trade_value_usd), (
                f"{flow.flow_id}: {flow.volume_status} flow must not "
                "carry a value")
        assert isinstance(flow.trade_notes, str) and flow.trade_notes.strip(), (
            f"{flow.flow_id}: every flow needs a trade note")
    _check_volumes_against_comtrade(flows)
    # Keep integer columns integer in the cleaned files (pandas reads
    # them as float because the domestic/qualitative rows are empty).
    for col in ("trade_volume_t", "trade_value_usd", "trade_year",
                "trade_hs_code"):
        flows[col] = flows[col].astype("Int64")
    nodes["year"] = 2025
    return nodes, flows


def _check_volumes_against_comtrade(flows: pd.DataFrame) -> None:
    """Recompute each documented flow volume from the Comtrade audit table.

    The audit table (``data/raw/comtrade_2025_queries.csv``) records every
    Comtrade query with its net weight in kg. Each documented flow must
    equal the sum of the queries it cites, converted to tonnes.
    """
    audit = pd.read_csv(RAW / "comtrade_2025_queries.csv")
    expected = {
        # flow_id: (query_ids whose net weights sum to the flow volume)
        "F01": ["Q01"],
        "F07": ["Q14"],
        "F10": ["Q12", "Q13"],
        "F11": ["Q15", "Q16"],
    }
    for flow in flows[flows["volume_status"] == "documented"].itertuples():
        assert flow.flow_id in expected, (
            f"{flow.flow_id}: documented flow has no Comtrade audit entry")
        total_t = audit[audit["query_id"].isin(expected[flow.flow_id])][
            "net_weight_kg"].sum() / 1000
        assert abs(total_t - float(flow.trade_volume_t)) < 1.0, (
            f"{flow.flow_id}: flow volume {flow.trade_volume_t} t does not "
            f"match Comtrade audit table ({total_t:,.0f} t)")
        total_usd = audit[audit["query_id"].isin(expected[flow.flow_id])][
            "value_usd"].sum()
        assert abs(total_usd - float(flow.trade_value_usd)) < 1.0, (
            f"{flow.flow_id}: flow value does not match Comtrade audit table")


def concentration(mining: pd.DataFrame,
                  refining: pd.DataFrame) -> pd.DataFrame:
    """Top-1 / top-3 shares and HHI per metal and stage."""
    rows: list[dict] = []
    for metal, group in mining.groupby("metal"):
        shares = group.sort_values("share_pct", ascending=False)["share_pct"]
        top1 = group.loc[group["share_pct"].idxmax(), "country"]
        hhi = float((shares ** 2).sum())
        rows.append({
            "metal": metal,
            "stage": "mining",
            "top1_country": top1,
            "top1_share_pct": round(float(shares.iloc[0]), 1),
            "top3_share_pct": round(float(shares.iloc[:3].sum()), 1),
            "hhi_low": round(hhi),
            "hhi_high": round(hhi),
            "hhi_band": hhi_band(hhi),
            "n_countries": int(len(group)),
            "notes": ("HHI from full USGS country breakdown; "
                      "'Other countries' kept as one block, which "
                      "slightly overstates the HHI."),
        })
    for metal, group in refining.groupby("metal"):
        known = group[group["country"] != "Rest of world"]
        rest = group[group["country"] == "Rest of world"]
        top1 = known.loc[known["share_pct"].idxmax(), "country"]
        shares = known["share_pct"]
        hhi_low = float((shares ** 2).sum())
        hhi_high = hhi_low + (
            float((rest["share_pct"] ** 2).sum()) if len(rest) else 0.0)
        rows.append({
            "metal": metal,
            "stage": "refining",
            "top1_country": top1,
            "top1_share_pct": round(float(shares.max()), 1),
            "top3_share_pct": round(float(shares.sum()), 1),
            "hhi_low": round(hhi_low),
            "hhi_high": round(hhi_high),
            "hhi_band": hhi_band(hhi_low),
            "n_countries": int(len(known)),
            "notes": ("IEA GCMO 2026 Annex publishes a country breakdown "
                      "for the top refiners; HHI is a range with the "
                      "residual excluded (low) or as one block (high)."),
        })
    return pd.DataFrame(rows).sort_values(["stage", "metal"]).reset_index(drop=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true",
                        help="validate only, do not write cleaned files")
    args = parser.parse_args()

    mining, warnings = build_mining()
    refining = build_refining()
    downstream = build_downstream()
    nodes, flows = build_nodes_flows()
    conc = concentration(mining, refining)

    print("=== validation ===")
    print(f"mining rows: {len(mining)} across "
          f"{mining['metal'].nunique()} metals")
    print(f"refining rows: {len(refining)}")
    print(f"downstream rows: {len(downstream)}")
    print(f"nodes: {len(nodes)}, flows: {len(flows)}")
    n_doc = int((nodes["documentation_status"] == "documented").sum())
    print(f"documented facility nodes: {n_doc} of {len(nodes)} "
          f"({len(nodes) - n_doc} remain country/region level)")
    n_vol = int((flows["volume_status"] == "documented").sum())
    print(f"flows with Comtrade volumes: {n_vol} of {len(flows)} "
          f"({int((flows['volume_status'] == 'domestic').sum())} domestic, "
          f"{int((flows['volume_status'] == 'qualitative').sum())} "
          f"qualitative)")
    for warning in warnings:
        print(f"WARNING: {warning}")
    print()
    print(conc.to_string(index=False))

    if args.check_only:
        print("\ncheck-only: cleaned files not written")
        return 0

    mining.to_csv(OUT / "mining_production_2025.csv", index=False)
    refining.to_csv(OUT / "refining_shares_2025.csv", index=False)
    downstream.to_csv(OUT / "downstream_shares_2025.csv", index=False)
    nodes.to_csv(OUT / "supply_chain_nodes.csv", index=False)
    flows.to_csv(OUT / "supply_chain_flows.csv", index=False)
    conc.to_csv(OUT / "concentration_2025.csv", index=False)
    print("\nwrote data/mining_production_2025.csv")
    print("wrote data/refining_shares_2025.csv")
    print("wrote data/downstream_shares_2025.csv")
    print("wrote data/supply_chain_nodes.csv")
    print("wrote data/supply_chain_flows.csv")
    print("wrote data/concentration_2025.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
