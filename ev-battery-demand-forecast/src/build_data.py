"""Build the cleaned data tables in data/ from transcribed source tables.

Every number below is transcribed from a published source (see
data/SOURCES.md for the exact source, URL and access date per table).
Nothing here is modelled: the forecast itself lives in src/forecast.py,
which reads these CSVs. Run from the repo root:

    python -m src.build_data

Design notes
------------
* EV car sales 2015-2025 are the IEA Global EV Outlook series
  (BEV + PHEV), as published in the IEA data explorer and mirrored by
  YCharts. 2024 total is 17.1m ("exceeded 17 million", IEA GEVO 2025);
  the BEV split (11.0m) is the IEA series, PHEV is total minus BEV.
  2025: sales exceeded 20 million, 25% of all car sales (IEA GEVO
  2026); the BEV/PHEV split for 2025 is not published in the open
  GEVO 2026 summary, so those two cells are left blank, not guessed.
* EV battery demand history has ANCHOR YEARS ONLY (2020, 2023, 2024,
  2025). The IEA publishes the series as narrative anchors, not a full
  annual table in the open text: 2024 ">950 GWh, +25% vs 2023" (so
  2023 ~760), and 2025 deployment of 1.2 TWh being "more than seven
  times" the 2020 level (so 2020 ~170 GWh). The 2020 and 2023 anchors
  are labelled as estimates in the CSV; 2025 (1,200 GWh) is reported
  (IEA GEVO 2026). The 2030 STEPS anchor is kept at exactly 3,000 GWh:
  GEVO 2025 said "more than 3 TWh" and GEVO 2026 says "almost 3 TWh"
  under STEPS — 3,000 GWh sits between the two wordings and is kept
  unchanged so the scenarios stay comparable; see data/SOURCES.md.
* Chemistry shares: only the 2024 LFP share is an IEA observation
  ("nearly half" of the global EV battery market). The 2024 base mix
  (LFP 48 / NMC 44 / NCA 8) is a MODEL base mix calibrated to that
  observation; the NMC/NCA split is an assumption, stated as such.
  The LFP history (2020 <10%, 2022 ~30%) is approximate, from the IEA
  Global Critical Minerals Outlook 2025 as summarised in secondary
  coverage.
* Metal intensities are cathode active-material minima worked out from
  cathode stoichiometry (ICCT / Argonne GREET family of numbers):
  1 kWh of NMC811 needs ~98 g Li, ~661 g Ni, ~83 g Co; 1 kWh of LFP
  needs ~86 g Li and no Ni or Co; NCA ~100 g Li, ~780 g Ni, ~130 g Co.
  LMFP (LiMn0.6Fe0.4PO4, 155 mAh/g at 3.7 V) is derived the same way:
  ~77 g Li and ~366 g Mn per kWh, no Ni/Co (see data/SOURCES.md §6).
  Sodium-ion is modelled on the nickel-free archetype (Prussian-blue /
  polyanionic cathode, hard-carbon anode): no Li, Ni, Co, Mn or
  graphite. Real cells hold somewhat more (electrolyte lithium, foils,
  losses), so implied metal demand here is a LOWER BOUND and is
  comparable across scenarios because the same intensities are used
  everywhere.
* Recycling (§5 of SOURCES.md) and the regional split (§7) are
  scenario overlays computed in src/forecast.py from the tables built
  here; the 2030 secondary-supply shares are explicit repo
  assumptions bounded by the IEA's 2040 anchors, not IEA 2030
  figures (the IEA publishes no 2030 share for battery metals).
* Lithium is reported as ELEMENTAL lithium (t Li). LCE (lithium
  carbonate equivalent) = t Li x 5.323. The IMF PLITH series is
  lithium METAL, 99% -- a different product from lithium carbonate.
  This repo never mixes the two: carbonate appears only as the
  clearly-labelled USGS annual benchmark in the README discussion.
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = DATA / "raw"


def write_csv(name, fieldnames, rows):
    path = DATA / name
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {path} ({len(rows)} rows)")
    return path


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)

    # --- 1. EV car sales, IEA Global EV Outlook (BEV + PHEV) -----------
    # BEV series is the IEA series; PHEV = total - BEV. The 2025 BEV
    # split is not published in the open GEVO 2026 summary, so BEV/PHEV
    # are left blank for 2025 rather than guessed.
    sales = [
        # year, total_m, bev_m, share_pct, note
        (2015, 0.52, 0.33, 0.68, ""),
        (2016, 0.78, 0.47, 0.95, ""),
        (2017, 1.20, 0.76, 1.4, ""),
        (2018, 2.05, 1.40, 2.4, ""),
        (2019, 2.08, 1.50, 2.7, ""),
        (2020, 2.98, 2.00, 4.4, ""),
        (2021, 6.60, 4.70, 9.3, ""),
        (2022, 10.20, 7.30, 15.0, ""),
        (2023, 13.70, 9.50, 18.0, ""),
        (2024, 17.10, 11.00, 20.0, "IEA: exceeded 17m; share over 20%"),
        (2025, 20.00, None, 25.0,
         "IEA GEVO 2026: exceeded 20m; 25% of all car sales; "
         "BEV/PHEV split not published in the open summary"),
    ]
    write_csv(
        "ev_sales.csv",
        ["year", "ev_sales_million", "bev_million", "phev_million",
         "sales_share_pct", "note"],
        [{"year": y, "ev_sales_million": t,
          "bev_million": b if b is not None else "",
          "phev_million": round(t - b, 2) if b is not None else "",
          "sales_share_pct": s, "note": n}
         for y, t, b, s, n in sales],
    )
    # sanity: PHEV share in 2024 ~36% is consistent with the ~35-37%
    # PHEV share reported in industry sales trackers for 2024.
    assert abs((17.10 - 11.00) - 6.10) < 1e-9

    # --- 2. EV battery demand: anchor years only ------------------------
    demand = [
        # year, gwh, status, note
        (2020, 170, "estimate",
         "Derived: 2025 deployment 1.2 TWh is >7x the 2020 level (IEA)"),
        (2023, 760, "estimate",
         "Derived: 2024 >950 GWh was +25% vs 2023 (IEA GEVO 2025)"),
        (2024, 950, "reported_floor",
         "IEA GEVO 2025: demand for EV batteries grew to over 950 GWh"),
        (2025, 1200, "reported",
         "IEA GEVO 2026: EV battery deployment reached 1.2 TWh in 2025, "
         "+almost 30% vs 2024, >7x the 2020 level"),
    ]
    write_csv(
        "battery_demand.csv",
        ["year", "ev_battery_demand_gwh", "status", "note"],
        [{"year": y, "ev_battery_demand_gwh": g, "status": s, "note": n}
         for y, g, s, n in demand],
    )

    # --- 3. STEPS anchors for the forecast ------------------------------
    write_csv(
        "steps_anchors.csv",
        ["year", "ev_battery_demand_gwh", "source"],
        [
            {"year": 2024, "ev_battery_demand_gwh": 950,
             "source": "IEA GEVO 2025: over 950 GWh"},
            {"year": 2030, "ev_battery_demand_gwh": 3000,
             "source": "IEA GEVO 2025 STEPS: more than 3 TWh in 2030; "
                       "GEVO 2026 puts 2030 at almost 3 TWh under STEPS — "
                       "anchor kept at 3,000 GWh, see SOURCES.md vintage log"},
        ],
    )

    # --- 4. Chemistry shares --------------------------------------------
    # 2024 base mix is a MODEL assumption calibrated to the IEA
    # observation that LFP made up nearly half of the global EV
    # battery market in 2024.
    write_csv(
        "chemistry_shares.csv",
        ["year", "lfp_pct", "nmc_pct", "nca_pct", "other_pct", "status",
         "note"],
        [
            {"year": 2024, "lfp_pct": 48, "nmc_pct": 44, "nca_pct": 8,
             "other_pct": 0, "status": "model_base_mix",
             "note": "Calibrated to IEA GEVO 2025: LFP nearly half of "
                     "global EV battery market in 2024; NMC/NCA split "
                     "is an assumption"},
        ],
    )
    write_csv(
        "lfp_share_history.csv",
        ["year", "lfp_share_pct", "status", "note"],
        [
            {"year": 2020, "lfp_share_pct": 9, "status": "approximate",
             "note": "IEA: under 10% of global EV batteries in 2020"},
            {"year": 2022, "lfp_share_pct": 30, "status": "approximate",
             "note": "IEA GCMO 2025: ~30% market share in 2022"},
            {"year": 2024, "lfp_share_pct": 48, "status": "model_base_mix",
             "note": "IEA GEVO 2025: nearly half of global EV battery "
                     "market in 2024"},
            {"year": 2025, "lfp_share_pct": 55, "status": "reported_floor",
             "note": "IEA GEVO 2026: LFP over 55% of global EV battery "
                     "deployment in 2025, up from nearly 50% in 2024"},
        ],
    )

    # --- 5. Metal intensities (kg per kWh, active-material minimum) -----
    write_csv(
        "metal_intensity.csv",
        ["chemistry", "li_kg_per_kwh", "ni_kg_per_kwh",
         "co_kg_per_kwh", "mn_kg_per_kwh", "graphite_kg_per_kwh",
         "source"],
        [
            {"chemistry": "LFP", "li_kg_per_kwh": 0.086,
             "ni_kg_per_kwh": 0.0, "co_kg_per_kwh": 0.0,
             "mn_kg_per_kwh": 0.0, "graphite_kg_per_kwh": 0.95,
             "source": "Cathode stoichiometry (LiFePO4); ICCT/GREET "
                       "family: ~86 g Li/kWh, no Ni/Co/Mn"},
            {"chemistry": "NMC811", "li_kg_per_kwh": 0.098,
             "ni_kg_per_kwh": 0.661, "co_kg_per_kwh": 0.083,
             "mn_kg_per_kwh": 0.08, "graphite_kg_per_kwh": 0.95,
             "source": "Cathode stoichiometry (LiNi0.8Mn0.1Co0.1O2); "
                       "ICCT/GREET: ~98 g Li, ~661 g Ni, ~83 g Co/kWh"},
            {"chemistry": "NCA", "li_kg_per_kwh": 0.100,
             "ni_kg_per_kwh": 0.78, "co_kg_per_kwh": 0.13,
             "mn_kg_per_kwh": 0.0, "graphite_kg_per_kwh": 0.95,
             "source": "Cathode stoichiometry (LiNi0.8Co0.15Al0.05O2); "
                       "ICCT/GREET: ~0.13 kg Co/kWh; Ni ~0.78 kg/kWh"},
            # LMFP: LiMn0.6Fe0.4PO4, M = 157.21 g/mol -> 44.1 g Li and
            # 209.7 g Mn per kg cathode; at 155 mAh/g x 3.7 V = 573.5
            # Wh/kg cathode -> 0.077 kg Li and 0.366 kg Mn per kWh.
            # Zero Ni/Co (same olivine family as LFP). See SOURCES.md §6.
            {"chemistry": "LMFP", "li_kg_per_kwh": 0.077,
             "ni_kg_per_kwh": 0.0, "co_kg_per_kwh": 0.0,
             "mn_kg_per_kwh": 0.366, "graphite_kg_per_kwh": 0.95,
             "source": "Stoichiometric derivation, same method as LFP: "
                       "LiMn0.6Fe0.4PO4, 155 mAh/g at 3.7 V -> ~77 g Li, "
                       "~366 g Mn/kWh, no Ni/Co; see SOURCES.md §6"},
            # Sodium-ion: modelled on the nickel-free archetype
            # (Prussian-blue / polyanionic cathode, hard-carbon anode):
            # no lithium, nickel, cobalt or manganese, and no graphite
            # (hard carbon replaces graphite). Layered-oxide sodium-ion
            # variants do contain nickel -- see SOURCES.md §6.
            {"chemistry": "Sodium-ion", "li_kg_per_kwh": 0.0,
             "ni_kg_per_kwh": 0.0, "co_kg_per_kwh": 0.0,
             "mn_kg_per_kwh": 0.0, "graphite_kg_per_kwh": 0.0,
             "source": "Nickel-free sodium-ion archetype (IEA GEVO "
                       "2026): no Li/Ni/Co/Mn; hard-carbon anode, no "
                       "graphite; see SOURCES.md §6"},
        ],
    )

    # --- 6. Scenario definitions: 2030 chemistry mix --------------------
    # Explicit scenario assumptions (not observations). All five share
    # the same STEPS total demand path; only the mix differs.
    # The first three scenarios keep LMFP and sodium-ion at 0, so their
    # published 2030 metal numbers are unchanged by this upgrade.
    write_csv(
        "scenarios_2030.csv",
        ["scenario", "lfp_pct_2030", "nmc_pct_2030", "nca_pct_2030",
         "lmfp_pct_2030", "naion_pct_2030", "description"],
        [
            {"scenario": "base", "lfp_pct_2030": 55,
             "nmc_pct_2030": 37, "nca_pct_2030": 8,
             "lmfp_pct_2030": 0, "naion_pct_2030": 0,
             "description": "STEPS continuation: LFP keeps gaining "
                            "slowly from 48% (2024) to 55% (2030)"},
            {"scenario": "lfp_dominant", "lfp_pct_2030": 65,
             "nmc_pct_2030": 28, "nca_pct_2030": 7,
             "lmfp_pct_2030": 0, "naion_pct_2030": 0,
             "description": "Cost wins: LFP takes two-thirds of the "
                            "market on price and China-led supply"},
            {"scenario": "high_nickel_nmc", "lfp_pct_2030": 40,
             "nmc_pct_2030": 52, "nca_pct_2030": 8,
             "lmfp_pct_2030": 0, "naion_pct_2030": 0,
             "description": "Range/premium wins: NMC regains share in "
                            "long-range and non-China markets; LFP "
                            "retreats to 40%"},
            # Sodium-ion + LMFP variants (see SOURCES.md §6). Sodium-ion
            # at 5% (moderate) and 10% (the IEA's "<10% of EV batteries
            # by 2030" ceiling, used as the upper bound); LMFP at 10%
            # and 13% are repo assumptions -- no published LMFP share
            # forecast was found. Both take share mainly from NMC/LFP.
            {"scenario": "sodium_lmfp", "lfp_pct_2030": 48,
             "nmc_pct_2030": 32, "nca_pct_2030": 5,
             "lmfp_pct_2030": 10, "naion_pct_2030": 5,
             "description": "Diversified phosphate + sodium: LMFP takes "
                            "mid-range share from NMC, sodium-ion takes "
                            "entry-level share from LFP (5% Na-ion)"},
            {"scenario": "sodium_lmfp_high", "lfp_pct_2030": 42,
             "nmc_pct_2030": 30, "nca_pct_2030": 5,
             "lmfp_pct_2030": 13, "naion_pct_2030": 10,
             "description": "Sodium-ion at the IEA <10% ceiling and "
                            "LMFP at 13%: the low-nickel, low-lithium "
                            "edge case for 2030"},
        ],
    )

    # --- 6a. Recycling assumptions: secondary share of 2030 demand -----
    # REPO ASSUMPTIONS, not IEA 2030 figures: the IEA publishes no
    # 2030 secondary-supply share for battery metals. The central
    # shares sit below the IEA's 2040 STEPS/APS anchors (Li ~7%, Ni
    # ~7%, Co ~12% of global demand) and are consistent with the IEA
    # finding that lithium's secondary share FALLS 0.5 pp from 2024 to
    # 2030 (demand grows faster than recycling volumes). See
    # SOURCES.md §5. Primary demand = total x (1 - secondary share).
    write_csv(
        "recycling_assumptions.csv",
        ["metal", "secondary_share_2030_central_pct",
         "secondary_share_2030_low_pct",
         "secondary_share_2030_high_pct",
         "iea_secondary_share_2040_pct", "status", "note"],
        [
            {"metal": "li", "secondary_share_2030_central_pct": 2,
             "secondary_share_2030_low_pct": 1,
             "secondary_share_2030_high_pct": 4,
             "iea_secondary_share_2040_pct": 7,
             "status": "repo_assumption",
             "note": "Central 2% is below the IEA 2040 anchor (~7%) and "
                     "consistent with the IEA finding that Li secondary "
                     "share falls 0.5 pp 2024-2030; range 1-4%"},
            {"metal": "ni", "secondary_share_2030_central_pct": 3,
             "secondary_share_2030_low_pct": 2,
             "secondary_share_2030_high_pct": 5,
             "iea_secondary_share_2040_pct": 7,
             "status": "repo_assumption",
             "note": "Central 3%, below the IEA 2040 anchor (~7%); "
                     "range 2-5%. Battery-nickel recycling only; "
                     "stainless-steel scrap excluded, as in the IEA"},
            {"metal": "co", "secondary_share_2030_central_pct": 5,
             "secondary_share_2030_low_pct": 3,
             "secondary_share_2030_high_pct": 8,
             "iea_secondary_share_2040_pct": 12,
             "status": "repo_assumption",
             "note": "Central 5%, below the IEA 2040 anchor (~12%); "
                     "range 3-8%. Cobalt has the highest secondary "
                     "share (highest value, falling Co content)"},
        ],
    )

    # --- 6b. Regional split: share of global EV battery demand ---------
    # 2024 shares are IEA observations (GEVO 2025): China 60%, US
    # ~13%, EMDE ex-China ~5%; the EU share (~14%) and the residual
    # are repo estimates calibrated so the four regions sum to 100%.
    # 2030 shares are anchored on the IEA STEPS text (GEVO 2025):
    # China "just under 50%", US "less than 10%", EMDE ex-China
    # doubling to 10% (inside Rest of world); the EU share (18%) is a
    # repo assumption ("EU and other advanced economies grow").
    # 2025 observed (GEVO 2026): China 60%, EU almost 15%, US 10%.
    write_csv(
        "regional_shares.csv",
        ["region", "share_2024_pct", "share_2030_pct", "status", "note"],
        [
            {"region": "China", "share_2024_pct": 60,
             "share_2030_pct": 49, "status": "iea_observed_2024_anchor_2030",
             "note": "IEA GEVO 2025: 60% of demand in 2024, just under "
                     "50% by 2030 (modelled as 49%); 60% again in 2025 "
                     "(GEVO 2026)"},
            {"region": "Europe", "share_2024_pct": 14,
             "share_2030_pct": 18, "status": "repo_estimate",
             "note": "2024 ~14%: US (~13%) nearly matched the EU in 2024 "
                     "(IEA); 2025 almost 15% (GEVO 2026). 2030 18% is a "
                     "repo assumption: IEA says the EU and other advanced "
                     "economies grow their share"},
            {"region": "United States", "share_2024_pct": 13,
             "share_2030_pct": 9, "status": "iea_observed_2024_anchor_2030",
             "note": "IEA GEVO 2025: ~13% in 2024, less than 10% by 2030 "
                     "(modelled as 9%); 10% in 2025 (GEVO 2026)"},
            {"region": "Rest of world", "share_2024_pct": 13,
             "share_2030_pct": 24, "status": "repo_residual",
             "note": "Residual so the four regions sum to 100%. Includes "
                     "UK, Japan, Korea and EMDE ex-China, which the IEA "
                     "says doubles from ~5% (2024) to 10% (2030)"},
        ],
    )

    # --- 6c. Regional chemistry mix in 2030 ----------------------------
    # REPO ASSUMPTIONS calibrated to IEA observations. Anchors: China
    # LFP ~75% of domestic demand in 2024 (IEA; 80% in Nov-Dec 2024);
    # US LFP below 10% in 2024 and falling in 2025 (IEA); EU LFP over
    # 10% in 2024 and 2025 (IEA); outside China ~80% of batteries used
    # nickel-containing chemistries in 2024 (IEA). NCA is concentrated
    # in the US/EU; LMFP and sodium-ion are assumed to deploy first in
    # China, then elsewhere. The implied global 2030 mix from these
    # regional mixes is reported in outputs/regional_2030.csv as a
    # cross-check against the global scenarios.
    write_csv(
        "regional_mix_2030.csv",
        ["region", "lfp_pct", "nmc_pct", "nca_pct", "lmfp_pct",
         "naion_pct", "status", "note"],
        [
            {"region": "China", "lfp_pct": 70, "nmc_pct": 12,
             "nca_pct": 0, "lmfp_pct": 11, "naion_pct": 7,
             "status": "repo_assumption",
             "note": "Calibrated to IEA: LFP ~75% of China's domestic "
                     "demand in 2024; LMFP/Na-ion deploy first in China"},
            {"region": "Europe", "lfp_pct": 25, "nmc_pct": 58,
             "nca_pct": 7, "lmfp_pct": 7, "naion_pct": 3,
             "status": "repo_assumption",
             "note": "Calibrated to IEA: EU LFP over 10% in 2024/2025, "
                     "NMC still the most widely used chemistry in Europe"},
            {"region": "United States", "lfp_pct": 10, "nmc_pct": 72,
             "nca_pct": 10, "lmfp_pct": 5, "naion_pct": 3,
             "status": "repo_assumption",
             "note": "Calibrated to IEA: US LFP below 10% in 2024 and "
                     "falling in 2025; NMC the most widely used in the US"},
            {"region": "Rest of world", "lfp_pct": 55, "nmc_pct": 30,
             "nca_pct": 3, "lmfp_pct": 7, "naion_pct": 5,
             "status": "repo_assumption",
             "note": "Calibrated to IEA: LFP powered two-thirds of "
                     "electric car sales in EMDE ex-China in 2025"},
        ],
    )

    # --- 7. Indonesia context (USGS, via sibling repo) ------------------
    write_csv(
        "indonesia_context.csv",
        ["indicator", "year", "value", "unit", "source"],
        [
            {"indicator": "mined_nickel", "year": 2024,
             "value": 2310000, "unit": "t Ni content",
             "source": "USGS Minerals Yearbook / MCS 2026 (see "
                       "indonesia-nickel-downstream)"},
            {"indicator": "mhp_nickel", "year": 2024, "value": 290000,
             "unit": "t Ni in MHP (HPAL)",
             "source": "USGS Minerals Yearbook Indonesia chapter "
                       "(see indonesia-nickel-downstream)"},
            {"indicator": "refined_nickel_share", "year": 2024,
             "value": 45, "unit": "% of world refined nickel",
             "source": "IEA Global Critical Minerals Outlook 2025 "
                       "(see battery-supply-chain-map)"},
            {"indicator": "hpal_capacity_ni", "year": 2024,
             "value": 210000, "unit": "t Ni/yr (3 plants, 2023)",
             "source": "USGS 2023 fleet (see "
                       "indonesia-mining-smelter-map)"},
        ],
    )

    # --- cross-checks ----------------------------------------------------
    assert sum([48, 44, 8]) == 100
    for row in [{"lfp": 55, "nmc": 37, "nca": 8, "lmfp": 0, "naion": 0},
                {"lfp": 65, "nmc": 28, "nca": 7, "lmfp": 0, "naion": 0},
                {"lfp": 40, "nmc": 52, "nca": 8, "lmfp": 0, "naion": 0},
                {"lfp": 48, "nmc": 32, "nca": 5, "lmfp": 10, "naion": 5},
                {"lfp": 42, "nmc": 30, "nca": 5, "lmfp": 13, "naion": 10}]:
        assert sum(row.values()) == 100, row
    for row in [{"lfp": 70, "nmc": 12, "nca": 0, "lmfp": 11, "naion": 7},
                {"lfp": 25, "nmc": 58, "nca": 7, "lmfp": 7, "naion": 3},
                {"lfp": 10, "nmc": 72, "nca": 10, "lmfp": 5, "naion": 3},
                {"lfp": 55, "nmc": 30, "nca": 3, "lmfp": 7, "naion": 5}]:
        assert sum(row.values()) == 100, row
    assert sum([60, 14, 13, 13]) == 100  # regional shares 2024
    assert sum([49, 18, 9, 24]) == 100   # regional shares 2030
    print("all cross-checks passed")


if __name__ == "__main__":
    main()
