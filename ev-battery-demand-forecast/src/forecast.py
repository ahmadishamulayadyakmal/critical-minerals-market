"""Forecast EV battery demand to 2030 and implied metal demand.

Method
------
1. TOTAL DEMAND PATH (one path, shared by all scenarios): anchor on the
   IEA STEPS endpoints -- 950 GWh in 2024, more than 3 TWh in 2030
   (GEVO 2025). "More than 3 TWh" is modelled as exactly 3,000 GWh, a
   FLOOR. The path between the anchors is a constant CAGR:
   (3000/950)^(1/6) - 1 = 21.1%/yr. This is a scenario anchor, not a
   statistical forecast: there is no fitted time-series model here,
   because the IEA scenario is the forecast.
2. CHEMISTRY MIX: each scenario interpolates linearly from the 2024
   base mix (LFP 48 / NMC 44 / NCA 8 / LMFP 0 / sodium-ion 0) to its
   2030 mix. Only the mix differs between scenarios, so scenario
   differences are pure chemistry effects. The first three scenarios
   keep LMFP and sodium-ion at 0, so their published 2030 metal
   numbers are unchanged; the two sodium_lmfp scenarios add LMFP and
   sodium-ion (see data/SOURCES.md §6).
3. IMPLIED METAL DEMAND: GWh by chemistry x metal intensity
   (kg/kWh, from data/metal_intensity.csv). Lithium is elemental Li;
   LCE = Li x 5.323. Intensities are active-material minima, so the
   metal numbers are LOWER BOUNDS and are comparable across scenarios.
4. RECYCLING (2030 only): secondary supply is a share of each metal's
   2030 demand, from data/recycling_assumptions.csv. The shares are
   explicit repo assumptions bounded by the IEA's 2040 anchors (the
   IEA publishes no 2030 share); primary demand = total x (1 - share).
   See data/SOURCES.md §5.
5. REGIONAL SPLIT (2030 only): global 3,000 GWh is split by region
   (data/regional_shares.csv, IEA-anchored) and each region gets its
   own 2030 chemistry mix (data/regional_mix_2030.csv, repo
   assumptions calibrated to IEA observations). The implied global mix
   from the regional lens is reported as a cross-check. See §7.
6. INDONESIA LENS: 2030 EV-battery nickel demand is compared with
   Indonesia's 2024 mined nickel (2.31 Mt) and MHP nickel (0.29 Mt).

Outputs (outputs/): scenario_forecast.csv (year x scenario, GWh by
chemistry), metal_demand.csv (year x scenario x metal, tonnes),
metal_demand_2030.csv (2030 summary), summary.csv (headline numbers),
recycling_2030.csv (secondary vs primary by scenario/metal, 2030),
regional_2030.csv (demand and metals by region, 2030).

Run: python -m src.forecast  (from the repo root)
"""

import csv
from pathlib import Path

import sys

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT.parent / "data"))  # repository-level canonical tables
import canonical  # noqa: E402
OUT = ROOT / "outputs"
LCE_FACTOR = 5.323  # kg LCE per kg elemental Li (molar masses)
BASE_MIX = {"LFP": 48.0, "NMC": 44.0, "NCA": 8.0, "LMFP": 0.0,
            "NAION": 0.0}
CHEM_TO_INTENSITY = {"LFP": "LFP", "NMC": "NMC811", "NCA": "NCA",
                     "LMFP": "LMFP", "NAION": "Sodium-ion"}
CHEM_COLS = {"LFP": "lfp", "NMC": "nmc", "NCA": "nca", "LMFP": "lmfp",
             "NAION": "naion"}
METALS = ["li", "ni", "co", "mn", "graphite"]
RECYCLED_METALS = ["li", "ni", "co"]  # Mn/graphite: no recycling share


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    anchors = pd.read_csv(DATA / "steps_anchors.csv")
    d2024 = float(anchors.loc[anchors.year == 2024,
                              "ev_battery_demand_gwh"].iloc[0])
    d2030 = float(anchors.loc[anchors.year == 2030,
                              "ev_battery_demand_gwh"].iloc[0])
    cagr = (d2030 / d2024) ** (1 / 6) - 1
    print(f"STEPS anchor: {d2024:.0f} GWh (2024) -> {d2030:.0f} GWh "
          f"(2030); implied CAGR {cagr*100:.1f}%/yr")

    intensity = pd.read_csv(DATA / "metal_intensity.csv",
                            index_col="chemistry")
    scenarios = pd.read_csv(DATA / "scenarios_2030.csv")

    years = list(range(2024, 2031))
    total = {y: d2024 * (1 + cagr) ** (y - 2024) for y in years}
    total[2030] = d2030  # exact anchor, not the rounded CAGR value

    forecast_rows, metal_rows = [], []
    for _, sc in scenarios.iterrows():
        name = sc["scenario"]
        mix2030 = {c: float(sc[f"{CHEM_COLS[c]}_pct_2030"])
                   for c in BASE_MIX}
        for y in years:
            w = (y - 2024) / 6  # 0 in 2024, 1 in 2030
            mix = {c: BASE_MIX[c] + w * (mix2030[c] - BASE_MIX[c])
                   for c in BASE_MIX}
            assert abs(sum(mix.values()) - 100) < 1e-9
            gwh = {c: total[y] * mix[c] / 100 for c in mix}
            row = {"year": y, "scenario": name,
                   "total_gwh": round(total[y], 1)}
            for c in mix:
                row[f"{CHEM_COLS[c]}_pct"] = round(mix[c], 2)
                row[f"{CHEM_COLS[c]}_gwh"] = round(gwh[c], 1)
            forecast_rows.append(row)
            metals = {m: 0.0 for m in METALS}
            for c, g in gwh.items():
                inten = intensity.loc[CHEM_TO_INTENSITY[c]]
                for m in METALS:
                    # kg/kWh x GWh = kg/kWh x 1e6 kWh = 1e6 kg = 1,000 t
                    metals[m] += g * float(inten[f"{m}_kg_per_kwh"]) * 1000
            for m, tonnes in metals.items():
                metal_rows.append({"year": y, "scenario": name,
                                   "metal": m, "tonnes": round(tonnes, 1),
                                   "lce_tonnes": (round(tonnes * LCE_FACTOR, 1)
                                                  if m == "li" else "")})

    fc = pd.DataFrame(forecast_rows)
    fc.to_csv(OUT / "scenario_forecast.csv", index=False)
    md = pd.DataFrame(metal_rows)
    md.to_csv(OUT / "metal_demand.csv", index=False)

    # 2030 summary, wide form
    piv = (md[md.year == 2030]
           .pivot(index="scenario", columns="metal", values="tonnes"))
    piv = piv[["li", "ni", "co", "mn", "graphite"]]
    piv["li_lce_tonnes"] = (piv["li"] * LCE_FACTOR).round(1)
    piv.to_csv(OUT / "metal_demand_2030.csv")

    # --- Recycling: secondary vs primary demand in 2030 ---------------
    rec = pd.read_csv(DATA / "recycling_assumptions.csv",
                      index_col="metal")
    rec_rows = []
    for name in scenarios["scenario"]:
        for m in RECYCLED_METALS:
            total_t = float(piv.loc[name, m])
            central = float(rec.loc[m, "secondary_share_2030_central_pct"])
            low = float(rec.loc[m, "secondary_share_2030_low_pct"])
            high = float(rec.loc[m, "secondary_share_2030_high_pct"])
            rec_rows.append({
                "scenario": name, "metal": m,
                "total_demand_t": round(total_t, 1),
                "secondary_share_central_pct": central,
                "secondary_t_central": round(total_t * central / 100, 1),
                "primary_t_central": round(total_t * (1 - central / 100), 1),
                "secondary_t_low": round(total_t * low / 100, 1),
                "secondary_t_high": round(total_t * high / 100, 1),
                "primary_t_low_share": round(total_t * (1 - low / 100), 1),
                "primary_t_high_share": round(total_t * (1 - high / 100), 1),
            })
    pd.DataFrame(rec_rows).to_csv(OUT / "recycling_2030.csv", index=False)

    # --- Regional split in 2030 ---------------------------------------
    reg_shares = pd.read_csv(DATA / "regional_shares.csv",
                             index_col="region")
    reg_mix = pd.read_csv(DATA / "regional_mix_2030.csv",
                          index_col="region")
    assert abs(reg_shares["share_2030_pct"].sum() - 100) < 1e-9
    assert abs(reg_shares["share_2024_pct"].sum() - 100) < 1e-9
    reg_rows = []
    for region in reg_shares.index:
        share30 = float(reg_shares.loc[region, "share_2030_pct"])
        gwh30 = d2030 * share30 / 100
        mix = {c: float(reg_mix.loc[region, f"{CHEM_COLS[c]}_pct"])
               for c in BASE_MIX}
        assert abs(sum(mix.values()) - 100) < 1e-9
        metals = {m: 0.0 for m in METALS}
        for c in BASE_MIX:
            g = gwh30 * mix[c] / 100
            inten = intensity.loc[CHEM_TO_INTENSITY[c]]
            for m in METALS:
                metals[m] += g * float(inten[f"{m}_kg_per_kwh"]) * 1000
        row = {"region": region, "share_2030_pct": share30,
               "gwh_2030": round(gwh30, 1),
               "gwh_2024": round(d2024 * float(
                   reg_shares.loc[region, "share_2024_pct"]) / 100, 1)}
        for c in BASE_MIX:
            row[f"{CHEM_COLS[c]}_pct_2030"] = mix[c]
            row[f"{CHEM_COLS[c]}_gwh_2030"] = round(gwh30 * mix[c] / 100, 1)
        for m in METALS:
            row[f"{m}_t_2030"] = round(metals[m], 1)
        row["li_lce_t_2030"] = round(metals["li"] * LCE_FACTOR, 1)
        reg_rows.append(row)
    reg = pd.DataFrame(reg_rows)
    # Implied global mix from the regional lens (cross-check row).
    implied = {"region": "Implied global (regional lens)"}
    for c in BASE_MIX:
        implied[f"{CHEM_COLS[c]}_pct_2030"] = round(
            (reg[f"{CHEM_COLS[c]}_gwh_2030"].sum() / d2030 * 100), 2)
    for m in METALS:
        implied[f"{m}_t_2030"] = round(reg[f"{m}_t_2030"].sum(), 1)
    implied["li_lce_t_2030"] = round(reg["li_lce_t_2030"].sum(), 1)
    implied["gwh_2030"] = round(reg["gwh_2030"].sum(), 1)
    reg = pd.concat([reg, pd.DataFrame([implied])], ignore_index=True)
    reg.to_csv(OUT / "regional_2030.csv", index=False)

    # 2024 implied metals (base mix) for the README
    m2024 = (md[(md.year == 2024) & (md.scenario == "base")]
             .set_index("metal")["tonnes"])
    # Indonesia 2024 mined nickel and MHP nickel: repository-level canonical table.
    mined_ni = canonical.indonesia_value("Mined nickel", 2024)
    mhp_ni = canonical.indonesia_value("Mixed hydroxide precipitate", 2024)
    rec_piv = (pd.DataFrame(rec_rows)
               .set_index(["scenario", "metal"])["primary_t_central"]
               .unstack())
    summary = []
    for name in scenarios["scenario"]:
        ni2030 = float(piv.loc[name, "ni"])
        summary.append({
            "scenario": name,
            "ni_2030_t": round(ni2030, 1),
            "ni_2030_vs_indonesia_mined_2024_pct":
                round(ni2030 / mined_ni * 100, 1),
            "ni_2030_vs_indonesia_mhp_2024_x":
                round(ni2030 / mhp_ni, 2),
            "li_2030_t": round(float(piv.loc[name, "li"]), 1),
            "li_lce_2030_t": round(float(piv.loc[name, "li_lce_tonnes"]), 1),
            "co_2030_t": round(float(piv.loc[name, "co"]), 1),
            "ni_primary_2030_t_central_recycling":
                round(float(rec_piv.loc[name, "ni"]), 1),
            "li_primary_2030_t_central_recycling":
                round(float(rec_piv.loc[name, "li"]), 1),
            "co_primary_2030_t_central_recycling":
                round(float(rec_piv.loc[name, "co"]), 1),
        })
    pd.DataFrame(summary).to_csv(OUT / "summary.csv", index=False)

    print(piv.round(1).to_string())
    print(f"\n2024 implied EV-battery metals (base mix): "
          f"Ni {m2024['ni']:,.0f} t, Li {m2024['li']:,.0f} t "
          f"({m2024['li']*LCE_FACTOR:,.0f} t LCE), "
          f"Co {m2024['co']:,.0f} t")
    print("\nRegional 2030 (GWh / Ni t):")
    print(reg[["region", "gwh_2030", "ni_t_2030"]].round(1).to_string(
        index=False))
    print("wrote outputs/scenario_forecast.csv, outputs/metal_demand.csv, "
          "outputs/metal_demand_2030.csv, outputs/summary.csv, "
          "outputs/recycling_2030.csv, outputs/regional_2030.csv")


if __name__ == "__main__":
    main()
