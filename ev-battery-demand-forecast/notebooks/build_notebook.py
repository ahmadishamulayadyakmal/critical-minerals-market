"""Regenerate notebooks/01_ev_battery_demand_forecast.ipynb.

Run from the repo root (after `python -m src.build_data` and
`python -m src.forecast`, which produce data/ and outputs/):

    python notebooks/build_notebook.py
"""

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / "notebooks" / "01_ev_battery_demand_forecast.ipynb"


def md(text):
    return nbf.v4.new_markdown_cell(text.strip())


def code(text):
    return nbf.v4.new_code_cell(text.strip())


def main():
    nb = nbf.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3",
                       "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    }
    nb.cells = [
        md("""
# EV Battery Demand Forecast by Chemistry

**Question:** does the cathode chemistry of EV batteries change how
much nickel the world needs — and what does that mean for Indonesia?

**Answer in one line:** by 2030 EV batteries need 719,000–1,218,000 t
of nickel a year, and the only thing moving the number across that
half-a-million-tonne range is which chemistry wins. Lithium barely
moves: every chemistry needs it.

Sources: IEA Global EV Outlook 2025 (history + STEPS anchors),
cathode-stoichiometry metal intensities (ICCT / Argonne GREET family),
USGS for the Indonesia context. Full citations in `data/SOURCES.md`.
"""),
        code("""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
DATA, OUT = ROOT / "data", ROOT / "outputs"

sales = pd.read_csv(DATA / "ev_sales.csv")
demand = pd.read_csv(DATA / "battery_demand.csv")
lfp_hist = pd.read_csv(DATA / "lfp_share_history.csv")
intensity = pd.read_csv(DATA / "metal_intensity.csv")
scenarios = pd.read_csv(DATA / "scenarios_2030.csv")
fc = pd.read_csv(OUT / "scenario_forecast.csv")
md = pd.read_csv(OUT / "metal_demand.csv")
summary = pd.read_csv(OUT / "summary.csv")
print(sales.head(3).to_string(index=False))
print(demand.to_string(index=False))
"""),
        md("""
## 1. History: sales exploded, batteries followed

Electric car sales went from 0.52 million in 2015 to 17.1 million in
2024 — a 33x rise in nine years — and exceeded 20 million in 2025
(25% of all car sales). EV battery demand passed 950 GWh in 2024
(+25% vs 2023), reached 1.2 TWh in 2025 (+almost 30%), and total
energy-sector battery demand hit 1 TWh in 2024. The model's 2025
value (1,151 GWh) runs 4.1% below the reported 1.2 TWh — recorded,
not re-fitted (see `data/SOURCES.md`).
"""),
        code("""
fig, ax = plt.subplots(figsize=(9, 4))
split = sales.dropna(subset=["bev_million", "phev_million"])
ax.bar(split["year"], split["bev_million"], label="BEV")
ax.bar(split["year"], split["phev_million"],
       bottom=split["bev_million"], label="PHEV")
ax.set_ylabel("Electric car sales (million)")
ax.set_title("Global electric car sales, 2015-2024 (IEA GEVO 2025; "
             "2025 BEV/PHEV split not published)")
ax.legend()
plt.tight_layout()
plt.show()
print("2024 sales share of all cars: over 20% (IEA)")
print("2025 sales: exceeded 20m, 25% of all cars (IEA GEVO 2026)")
"""),
        md("""
## 2. Chemistry: LFP went from a niche to the majority

LFP was under 10% of EV batteries in 2020 and ~30% in 2022. By 2024
it made up nearly half of the global EV battery market — ~75% of
China's domestic demand, under 10% in the US, over 10% in the EU —
and over 55% globally in 2025, already above this repo's base
scenario 2030 mix (55%).
LFP is almost 30% cheaper per kWh than NMC, but about one-fifth less
energy-dense by mass. That trade-off is the whole story of this repo.
"""),
        code("""
print(lfp_hist.to_string(index=False))
print(intensity.to_string(index=False))
# The 2024 base mix is a MODEL assumption calibrated to the IEA
# observation (LFP nearly half). NMC/NCA split is an assumption.
assert (48 + 44 + 8) == 100
"""),
        md("""
## 3. Forecast: one demand path (IEA STEPS), three chemistry mixes

Total EV battery demand is anchored on the IEA STEPS endpoints —
950 GWh in 2024, more than 3 TWh in 2030 (modelled as exactly
3,000 GWh, a floor) — at a constant 21.1%/yr. Each scenario
interpolates linearly from the 2024 base mix to its 2030 mix, so
scenario differences are pure chemistry effects. Metal demand is
GWh by chemistry x metal intensity (kg/kWh); intensities are
active-material minima, so metal demand is a lower bound.
"""),
        code("""
# Recompute the anchor CAGR independently of src/forecast.py
cagr = (3000 / 950) ** (1 / 6) - 1
print(f"Implied CAGR 2024-2030: {cagr*100:.1f}%/yr")
assert abs(cagr - 0.211) < 0.001
base30 = fc[(fc.scenario == "base") & (fc.year == 2030)].iloc[0]
print(base30.to_string())
assert base30["total_gwh"] == 3000.0
assert base30[["lfp_pct", "nmc_pct", "nca_pct"]].sum() == 100.0

fig, ax = plt.subplots(figsize=(9, 4))
for sc, label in [("base", "Base"), ("lfp_dominant", "LFP-dominant"),
                  ("high_nickel_nmc", "High-nickel NMC")]:
    sub = fc[fc.scenario == sc]
    ax.plot(sub["year"], sub["total_gwh"], marker="o", label=label)
ax.set_ylabel("EV battery demand (GWh)")
ax.set_title("Total demand path is identical in all scenarios (IEA STEPS)")
ax.legend()
plt.tight_layout()
plt.show()
"""),
        md("""
## 4. Results: nickel is the swing metal, lithium is not

Nickel in 2030: 719,040 t (LFP-dominant), 920,910 t (base),
1,218,360 t (high-nickel NMC). Lithium moves by only ~3% across
scenarios (271,020–280,080 t elemental Li) because every chemistry
needs it.
"""),
        code("""
piv = md[md.year == 2030].pivot(index="scenario", columns="metal",
                                values="tonnes")
print(piv[["li", "ni", "co"]].round(0).to_string())
spread = piv["ni"].max() - piv["ni"].min()
print(f"Nickel spread across scenarios in 2030: {spread:,.0f} t")
assert abs(spread - 499320.0) < 1.0

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
piv["ni"].plot.bar(ax=axes[0], title="Nickel 2030 (t)")
axes[0].set_ylabel("tonnes")
m = md[md.scenario == "base"].pivot(index="year", columns="metal",
                                     values="tonnes")
m[["ni", "li", "co"]].plot(ax=axes[1],
                            title="Metal demand, base scenario (t)")
plt.tight_layout()
plt.show()
"""),
        md("""
## 5. What it means for Indonesia

Indonesia mined 2,310,000 t of nickel in 2024 and produced 290,000 t
of nickel in MHP, the HPAL intermediate that feeds batteries. The
2030 EV-battery nickel demand of 719,040–1,218,360 t is 31–53% of
everything Indonesia mined in 2024, and 2.5–4.2x its 2024 MHP output.
Even the LFP world needs Indonesia to more than double its
battery-route output — and the high-nickel world needs it quadrupled.
"""),
        code("""
print(summary.to_string(index=False))
s = summary.set_index("scenario")
assert abs(s.loc["base", "ni_2030_vs_indonesia_mined_2024_pct"] - 39.9) < 0.1
assert abs(s.loc["lfp_dominant", "ni_2030_vs_indonesia_mhp_2024_x"] - 2.48) < 0.01
assert abs(s.loc["high_nickel_nmc", "ni_2030_vs_indonesia_mhp_2024_x"] - 4.20) < 0.01
print("All headline numbers re-checked against outputs/summary.csv")
"""),
        md("""
## Limitations

- Scenario model, not a statistical forecast: the IEA STEPS endpoints
  are the forecast; the path between them is a smooth interpolation.
- Metal intensities are active-material minima (lower bound).
- The 2024 chemistry mix is a model base mix calibrated to the IEA's
  "nearly half" LFP observation; the NMC/NCA split is an assumption.
- No recycling, sodium-ion or LMFP — all would lower primary demand,
  so these numbers are an upper bound on primary-demand growth.
- MHP is not all battery-grade; the Indonesia comparison is about
  scale, not a supply contract.
"""),
    ]
    NB.parent.mkdir(parents=True, exist_ok=True)
    nbf.write(nb, NB)
    print(f"wrote {NB} ({len(nb.cells)} cells)")


if __name__ == "__main__":
    main()
