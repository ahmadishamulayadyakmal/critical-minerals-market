# Data sources

Access date for all sources: **2 December 2026**. All sources are open
and free to access; no paywalled data is used. Where a number is derived
rather than quoted, the derivation is stated in the file's `note` column
and in `src/build_data.py`.

## 1. IEA Global EV Outlook 2025 (May 2025)

- URL: https://www.iea.org/reports/global-ev-outlook-2025
- Battery chapter: https://www.iea.org/reports/global-ev-outlook-2025/electric-vehicle-batteries
- Licence: IEA reports are published under CC BY 4.0 (data and text
  cited with attribution).
- Used for:
  - `ev_sales.csv` — global electric car sales (BEV + PHEV) 2015–2024
    and sales share; 2024: exceeded 17 million, +25% vs 2023, over
    20% of all car sales. The annual series is the IEA Global EV Data
    Explorer series, cross-checked against its YCharts mirror
    (https://ycharts.com/indicators/world_electric_vehicle_sales_cars),
    which reproduces the same IEA values.
  - `battery_demand.csv` — EV battery demand anchors: over 950 GWh in
    2024 (+25% vs 2023); total energy-sector battery demand 1 TWh in
    2024; electric cars over 85% of EV battery demand.
  - `steps_anchors.csv` — STEPS: EV battery demand "more than 3 TWh"
    in 2030, up from about 1 TWh in 2024; China 60% of demand in 2024
    falling to just under 50% by 2030.
  - `chemistry_shares.csv`, `lfp_share_history.csv` — LFP "nearly half"
    of the global EV battery market in 2024; ~75% of China's domestic
    battery demand; below 10% in the US; over 10% in the EU; LFP
    "almost 30% cheaper per kWh" than NMC; LFP under 10% in 2020 and
    ~30% in 2022 (IEA Global Critical Minerals Outlook 2025).
- Post-publication check (not used as an input): IEA Global EV Outlook
  2026 reports 2025 EV battery deployment of 1.2 TWh, close to this
  repo's modelled 2025 value of 1,151 GWh (see README).

## 2. Metal intensities — cathode stoichiometry / ICCT–Argonne GREET

- Basis: per-kWh metal content worked out from cathode chemical
  formulae and practical specific capacities, as published in the
  ICCT battery-materials outlook built on Argonne National
  Laboratory's GREET model, and summarised in open technical
  write-ups that reproduce those numbers (e.g.
  https://evbattery.us/which-ev-battery-chemistry-uses-the-least-cobalt/
  for cobalt by chemistry; https://skill-lync.com/blogs/what-are-the-metals-used-in-lithium-ion-battery
  for the NMC811 worked example: ~98 g Li, ~661 g Ni, ~83 g Co per kWh).
- Values used (`metal_intensity.csv`): LFP 0.086 kg Li/kWh, no Ni/Co/Mn;
  NMC811 0.098 kg Li, 0.661 kg Ni, 0.083 kg Co, 0.080 kg Mn per kWh;
  NCA 0.100 kg Li, 0.78 kg Ni, 0.13 kg Co per kWh; graphite
  0.95 kg/kWh for all chemistries (published range 0.95–1.04).
- These are ACTIVE-MATERIAL MINIMA. Real cells hold somewhat more
  (electrolyte lithium, foils, manufacturing losses), so implied metal
  demand in this repo is a lower bound. The same intensities are used
  for every scenario, so scenario differences are unaffected.

## 3. USGS — Indonesia context

- Source: USGS Minerals Yearbook, Indonesia chapter, and Mineral
  Commodity Summaries 2026, as compiled in the sibling repos
  `indonesia-nickel-downstream` (mined nickel 2,310,000 t in 2024;
  MHP nickel 290,000 t in 2024) and
  `indonesia-mining-smelter-map` (HPAL capacity 210,000 t Ni/yr).
- IEA Global Critical Minerals Outlook 2025 for Indonesia's ~45%
  share of world refined nickel in 2024 (see `battery-supply-chain-map`).

## 4. Lithium labelling — read this first

- Lithium in this repo is ELEMENTAL lithium (t Li). LCE (lithium
  carbonate equivalent) = t Li x 5.323 (molar masses: Li2CO3 73.89
  g/mol, two Li atoms 13.88 g/mol).
- The IMF `PLITH` price series used in the sibling repo
  `commodity-price-forecasting` is lithium METAL, 99% (Shanghai Metals
  Market assessment) — NOT lithium carbonate. No price series is used
  in this repo, so no metal/carbonate confusion can arise in the
  numbers; the distinction is stated here because the two products
  trade at very different prices.
