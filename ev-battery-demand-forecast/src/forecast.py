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
   base mix (LFP 48 / NMC 44 / NCA 8) to its 2030 mix. Only the mix
   differs between scenarios, so scenario differences are pure
   chemistry effects.
3. IMPLIED METAL DEMAND: GWh by chemistry x metal intensity
   (kg/kWh, from data/metal_intensity.csv). Lithium is elemental Li;
   LCE = Li x 5.323. Intensities are active-material minima, so the
   metal numbers are LOWER BOUNDS and are comparable across scenarios.
4. INDONESIA LENS: 2030 EV-battery nickel demand is compared with
   Indonesia's 2024 mined nickel (2.31 Mt) and MHP nickel (0.29 Mt).

Outputs (outputs/): scenario_forecast.csv (year x scenario, GWh by
chemistry), metal_demand.csv (year x scenario x metal, tonnes),
metal_demand_2030.csv (2030 summary), summary.csv (headline numbers).

Run: python -m src.forecast  (from the repo root)
"""

import csv
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
LCE_FACTOR = 5.323  # kg LCE per kg elemental Li (molar masses)
BASE_MIX = {"LFP": 48.0, "NMC": 44.0, "NCA": 8.0}
CHEM_TO_INTENSITY = {"LFP": "LFP", "NMC": "NMC811", "NCA": "NCA"}
METALS = ["li", "ni", "co", "mn", "graphite"]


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
        mix2030 = {"LFP": float(sc["lfp_pct_2030"]),
                   "NMC": float(sc["nmc_pct_2030"]),
                   "NCA": float(sc["nca_pct_2030"])}
        for y in years:
            w = (y - 2024) / 6  # 0 in 2024, 1 in 2030
            mix = {c: BASE_MIX[c] + w * (mix2030[c] - BASE_MIX[c])
                   for c in BASE_MIX}
            assert abs(sum(mix.values()) - 100) < 1e-9
            gwh = {c: total[y] * mix[c] / 100 for c in mix}
            row = {"year": y, "scenario": name,
                   "total_gwh": round(total[y], 1)}
            for c in mix:
                row[f"{c.lower()}_pct"] = round(mix[c], 2)
                row[f"{c.lower()}_gwh"] = round(gwh[c], 1)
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

    # 2024 implied metals (base mix) for the README
    m2024 = (md[(md.year == 2024) & (md.scenario == "base")]
             .set_index("metal")["tonnes"])
    ctx = pd.read_csv(DATA / "indonesia_context.csv", index_col="indicator")
    mined_ni = float(ctx.loc["mined_nickel", "value"])
    mhp_ni = float(ctx.loc["mhp_nickel", "value"])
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
        })
    pd.DataFrame(summary).to_csv(OUT / "summary.csv", index=False)

    print(piv.round(1).to_string())
    print(f"\n2024 implied EV-battery metals (base mix): "
          f"Ni {m2024['ni']:,.0f} t, Li {m2024['li']:,.0f} t "
          f"({m2024['li']*LCE_FACTOR:,.0f} t LCE), "
          f"Co {m2024['co']:,.0f} t")
    print("wrote outputs/scenario_forecast.csv, outputs/metal_demand.csv, "
          "outputs/metal_demand_2030.csv, outputs/summary.csv")


if __name__ == "__main__":
    main()
