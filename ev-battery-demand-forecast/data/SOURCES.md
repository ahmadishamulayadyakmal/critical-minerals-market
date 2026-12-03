# Data sources

Access date for all sources: **3 December 2026** (refresh of the
2 December 2026 vintage). All sources are open and free to access; no
paywalled data is used. Where a number is derived rather than quoted,
the derivation is stated in the file's `note` column and in
`src/build_data.py`.

## Vintage log — what changed in this refresh (3 December 2026)

- **IEA Global EV Outlook 2026 (May 2026) added as a reported source
  for 2025** (see §1a below): EV sales exceeded 20 million in 2025
  (25% of all car sales); EV battery deployment 1.2 TWh in 2025
  (+almost 30% vs 2024, >7x 2020); LFP over 55% of deployment in 2025.
  These are new rows in `ev_sales.csv`, `battery_demand.csv` and
  `lfp_share_history.csv`. The 2025 BEV/PHEV split is not published in
  the open GEVO 2026 summary, so those cells are blank, not guessed.
- **STEPS anchor unchanged at 3,000 GWh in 2030.** GEVO 2025 said
  "more than 3 TWh" and GEVO 2026 says "almost 3 TWh" under STEPS
  (and under Current Policies); 3,000 GWh sits between the two
  wordings, so the anchor and every scenario output are unchanged.
  The model-vs-reported check: the model's 2025 value is 1,151 GWh
  against GEVO 2026's reported 1,200 GWh — the model runs 4.1% below
  the reported figure. That gap is recorded here and in the README,
  not hidden by re-fitting the anchor.
- **LFP warning, recorded not re-fitted:** LFP already exceeded 55%
  of deployment in 2025, which is the base scenario's 2030 mix
  (55%). The base scenario is therefore now conservative on LFP; the
  LFP-dominant scenario (65% by 2030) is closer to the observed
  trajectory. The scenario mixes are kept unchanged so the published
  2030 metal numbers stay comparable across vintages.
- **Indonesia context unchanged (2024 basis).** USGS Mineral
  Commodity Summaries 2026 reports 2025 estimates of world nickel
  mine output 3.9 Mt and Indonesia 2.6 Mt (67% of world, +13% vs
  2024) — but the repo's Indonesia comparison uses 2024 actuals
  (mined 2.31 Mt; MHP 0.29 Mt) because no 2025 MHP figure was
  verified, so the 2025 MCS figures are noted here, not swapped in.
  IEA Global Critical Minerals Outlook 2026 keeps Indonesia as the
  top nickel refiner in 2025, at roughly 43–46% of refined nickel
  (secondary summaries differ on the exact share); the repo keeps the
  GCMO 2025 figure of ~45% for 2024.
- **Editions checked and not available (3 December 2026):** IEA Global
  EV Outlook 2027, USGS Mineral Commodity Summaries 2027 and World
  Steel in Figures 2027 do not exist yet (each is published the
  following year: GEVO in May, MCS in January, WSIF in June). No
  2026 full-year data is used anywhere — 2026 is not over, so no
  2026 annual figure is invented.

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
- Post-publication check (now a reported input): IEA Global EV Outlook
  2026 reports 2025 EV battery deployment of 1.2 TWh, against this
  repo's modelled 2025 value of 1,151 GWh — the model is 4.1% below
  the reported figure (see the vintage log above).

## 1a. IEA Global EV Outlook 2026 (May 2026) — reported 2025 figures

- URL: https://www.iea.org/reports/global-ev-outlook-2026
- Battery chapter: https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries
- Licence: IEA reports are published under CC BY 4.0 (data and text
  cited with attribution).
- Used for:
  - `ev_sales.csv` — 2025: electric car sales exceeded 20 million,
    25% of all car sales (up from 17.1 million / over 20% in 2024).
    The BEV/PHEV split for 2025 is not in the open summary, so those
    cells are blank.
  - `battery_demand.csv` — 2025: EV battery deployment 1.2 TWh,
    +almost 30% vs 2024, more than 7x the 2020 level.
  - `lfp_share_history.csv` — 2025: LFP over 55% of global EV battery
    deployment, up from nearly 50% in 2024; LFP packs more than 40%
    cheaper per kWh than NMC on average in 2025.
  - 2030/2035 context (not an input): EV battery deployment reaches
    almost 3 TWh by 2030 under both STEPS and Current Policies, and
    around 5 TWh by 2035 under STEPS. The repo's 3,000 GWh STEPS
    anchor is kept (see vintage log).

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
- MCS 2026 also reports 2025 estimates: world nickel mine output
  3.9 Mt; Indonesia 2.6 Mt (67% of world, +13% vs 2024). Not used as
  the comparison basis — see the vintage log above.
- IEA Global Critical Minerals Outlook 2025 for Indonesia's ~45%
  share of world refined nickel in 2024 (see `battery-supply-chain-map`).
  The 2026 edition (July 2026) keeps Indonesia as the top nickel
  refiner in 2025 at roughly 43–46% (secondary summaries differ);
  the repo keeps the 2024 figure of ~45%.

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
