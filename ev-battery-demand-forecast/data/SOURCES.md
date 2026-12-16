# Data sources

Access date for all sources: **3 December 2026** (refresh of the
2 December 2026 vintage). All sources are open and free to access; no
paywalled data is used. Where a number is derived rather than quoted,
the derivation is stated in the file's `note` column and in
`src/build_data.py`.

## Vintage log — what changed in this refresh (3 December 2026)

- **Upgrade (3 December 2026): recycling, sodium-ion/LMFP and a
  regional split added** (see §5, §6, §7 below). The STEPS anchor
  (3,000 GWh in 2030) and the first three scenarios are unchanged,
  so their published 2030 metal numbers are unchanged. Two new
  scenarios add LMFP and sodium-ion; a recycling overlay splits
  2030 demand into secondary vs primary; a regional lens splits
  2030 demand into China / Europe / US / Rest of world. Every new
  number is either an IEA-published figure, a stoichiometric
  derivation stated in full, or an assumption labelled as a repo
  assumption in the CSV's `status`/`note` columns — nothing is
  presented as observed when it is assumed.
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
  Commodity Summaries 2026, read from the canonical table
  `../data/indonesia_nickel_production.csv` (mined nickel 2,310,000 t in 2024;
  MHP nickel 290,000 t in 2024). HPAL capacity and the refined-nickel share are
  not inputs of this repo; their canonical tables are `../data/indonesia_hpal.csv`
  (210,000 t Ni/yr for the 3 plants operating in 2023; other bases are listed
  there) and `../data/refining_shares.csv`.
- MCS 2026 also reports 2025 estimates: world nickel mine output
  3.9 Mt; Indonesia 2.6 Mt (67% of world, +13% vs 2024). Not used as
  the comparison basis — see the vintage log above.
- Indonesia's share of world refined nickel (not a model input): 45% for 2024
  (IEA GCMO 2025) and 45.1% for 2025 (IEA GCMO 2026, computed from the annex
  tonnes), both in `../data/refining_shares.csv`. The older text below is kept
  for the vintage record: the 2026 edition (16 July 2026) keeps Indonesia as the top nickel
  refiner in 2025 at roughly 43–46% (secondary summaries differ);
  the repo keeps the 2024 figure of ~45%.

## 5. Recycling — IEA Recycling of Critical Minerals (Dec 2025 rev.)

- URL: https://www.iea.org/reports/recycling-of-critical-minerals
- PDF: http://iea.blob.core.windows.net/assets/d041f616-2f49-4694-861c-97d489ed1856/RecyclingofCriticalMinerals.pdf
- Licence: IEA reports are published under CC BY 4.0 (data and text
  cited with attribution).
- Access date: 3 December 2026.
- IEA figures used (all from this report, STEPS/APS unless stated):
  - Manufacturing scrap still accounts for two-thirds of available
    battery recycling feedstock in 2030; end-of-life EV and storage
    batteries take over as the largest source only from 2035, and
    represent over 90% of available feedstock by 2050.
  - The share of secondary supply of lithium from EV and storage
    batteries (manufacturing scrap + end-of-life recycling) FALLS
    0.5 percentage points from 2024 to 2030, because lithium demand
    grows faster than recycling volumes.
  - Cobalt has the highest secondary share, reaching around 12% of
    global demand in both STEPS and APS in 2040; lithium and nickel
    reach only around 7% in the same scenarios in 2040. By 2050,
    secondary supply reaches almost 30% for cobalt and just over 20%
    for lithium and nickel in the APS (40% / 30% in NZE).
  - Recycled volumes from batteries could reach 20–30% of demand for
    lithium, nickel and cobalt by 2050 in the APS.
  - Announced global recycling capacity in 2030 could be over six
    times the available feedstock; China is on track to retain 80%
    of global pretreatment capacity and 75% of material recovery
    capacity in 2030.
  - Recycling reduces new mine development needs by 40% for copper
    and cobalt and close to 25% for lithium and nickel by 2050 in
    the APS.
- **What is NOT an IEA figure:** the IEA publishes no 2030
  secondary-supply share for battery metals, so the 2030 shares in
  `data/recycling_assumptions.csv` are REPO ASSUMPTIONS, labelled
  `repo_assumption`: lithium 2% (range 1–4%), nickel 3% (2–5%),
  cobalt 5% (3–8%). They are chosen to sit below the IEA's 2040
  anchors above and to be consistent with lithium's secondary share
  falling to 2030. Primary demand = total demand x (1 − share).
  Manganese and graphite have no recycling share in this repo.
- Context (not an input): EU Battery Regulation (EU) 2023/1542 sets
  material recovery targets of 90% for cobalt, copper, lead and
  nickel and 50% for lithium by 31 December 2027 (95% / 80% by
  2031). These are RECOVERY RATES for waste batteries sent to
  recycling — not shares of demand met by recycling — and are not
  used as inputs. Source:
  https://eur-lex.europa.eu/legal-content/SR/LSU/?uri=oj:JOL_2023_191_R_0001
  (accessed 3 December 2026).

## 6. Sodium-ion and LMFP

- IEA Global EV Outlook 2026 (May 2026), battery chapter:
  https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries
  (accessed 3 December 2026; CC BY 4.0). Used for: sodium-ion
  expected to account for less than 10% of EV batteries by 2030
  (IEA NZE-scenario projection); sodium-ion cell manufacturing
  capacity just over 1% of lithium-ion capacity today, announced
  2030 projects about 7%; latest cells up to 175 Wh/kg (LFP up to
  205, NMC up to 265 Wh/kg); sodium-ion is now being scaled up by
  CATL and BYD; at current lithium prices its lower energy density
  limits competitiveness with LFP.
- IEA, Batteries and Secure Energy Transitions (2024):
  https://www.iea.org/reports/batteries-and-secure-energy-transitions
  (accessed 3 December 2026; CC BY 4.0). Used for: sodium-ion
  production costs "can be 30% less than LFP batteries".
- IRENA, Sodium-ion batteries technology brief (2025), via
  https://www.thebatterymagazine.com/sodium-ion-batteries-to-surge-by-2030-but-lithium-ion-will-retain-dominance-irena/
  (accessed 3 December 2026). Used for: global sodium-ion
  manufacturing capacity 70 GWh in 2025, nearly 400 GWh by 2030,
  and less than 10% of global EV battery demand by 2030. (Secondary
  coverage of the IRENA brief; the <10% figure agrees with the IEA.)
- LMFP chemistry (LiMnₓFe₁₋ₓPO₄): 15–20% higher energy density than
  LFP, operating voltage ~3.7 V vs ~3.2 V for LFP, zero nickel and
  zero cobalt; CATL M3P LMFP cell at 192 Wh/kg in production since
  Q3 2024 (205 Wh/kg claimed) and BYD second-generation Blade
  battery using LMFP. Sources:
  https://evbattery.us/what-is-lmfp-battery-chemistry/ and
  https://www.faradexpartners.com/insights/insight-lmfp
  (both accessed 3 December 2026). These are industry write-ups,
  not IEA publications — the LMFP facts are used for the intensity
  derivation and the scenario story, not as IEA figures.
- LMFP metal intensity — stoichiometric derivation (same method as
  LFP/NMC in §2, stated in full so it can be checked): formula
  LiMn₀.₆Fe₀.₄PO₄, molar mass 157.21 g/mol → 44.1 g Li and 209.7 g
  Mn per kg of cathode; at 155 mAh/g and 3.7 V = 573.5 Wh per kg of
  cathode → 0.077 kg Li and 0.366 kg Mn per kWh, no Ni/Co. The
  method reproduces the repo's LFP intensity (0.086 kg Li/kWh from
  LiFePO₄ at 160 mAh/g, 3.2 V), which cross-checks the arithmetic.
  The manganese fraction (x = 0.6) and the 155 mAh/g practical
  capacity are assumptions, stated here.
- Sodium-ion metal intensity — modelled archetype: nickel-free
  (Prussian-blue / polyanionic cathode, hard-carbon anode), so
  0 kg/kWh for Li, Ni, Co, Mn and graphite. This is a modelling
  choice, not a measurement: layered-oxide sodium-ion variants DO
  contain nickel, so the repo's sodium-ion numbers are the
  low-nickel edge of the range. Sodium itself is not tracked as a
  metal in this repo (abundant, not a critical metal here).
- **Scenario shares are repo assumptions:** sodium-ion 5% / 10% in
  2030 (the 10% is the IEA's "<10% by 2030" ceiling, used as the
  upper bound); LMFP 10% / 13% in 2030. No published LMFP market-
  share forecast was found, so the LMFP shares are labelled
  `repo_assumption` in `data/scenarios_2030.csv`.

## 7. Regional split — China vs Europe vs US

- IEA Global EV Outlook 2025, battery chapter:
  https://www.iea.org/reports/global-ev-outlook-2025/electric-vehicle-batteries
  (accessed 3 December 2026; CC BY 4.0). Used for:
  - Demand shares 2024: China 60% of global EV battery demand;
    United States about 13%; emerging markets and developing
    economies other than China nearly 5%; US battery demand nearly
    matched the EU in 2024; EV battery demand grew over 30% in
    China, 20% in the US, and stalled in the EU in 2024.
  - STEPS 2030: China's share declines from 60% in 2024 to just
    under 50% by 2030; the US share declines from about 13% to less
    than 10%; EMDE ex-China doubles from nearly 5% to 10%; the EU
    and other advanced economies (UK, Canada, Japan, Korea) grow
    their share.
  - Chemistry by region 2024: LFP met nearly three-quarters of
    China's domestic battery demand (80% of batteries sold in
    November–December 2024); US LFP share slightly contracted,
    remaining below 10%; EU LFP over 10%; NMC remains the most
    widely used chemistry in the US and Europe; outside China,
    close to 80% of EV batteries used nickel-containing chemistries.
- IEA Global EV Outlook 2026, battery chapter (URL in §1a; accessed
  3 December 2026). Used for 2025 observed shares: China 60% of
  global EV battery deployment, EU almost 15%, US 10%; LFP over 55%
  globally; EU LFP more than 10% in 2025; US LFP share almost halved
  in 2025; LFP powered two-thirds of electric car sales in EMDE
  ex-China in 2025, double the 2023 share.
- **What is a repo assumption:** the 2024 EU share (~14%) and the
  Rest-of-world residual are repo estimates calibrated so the four
  regions sum to 100%; the 2030 EU share (18%) is a repo assumption
  ("EU and other advanced economies grow"); the 2030 regional
  chemistry mixes in `data/regional_mix_2030.csv` are repo
  assumptions calibrated to the IEA observations listed above. All
  are labelled `repo_estimate` / `repo_assumption` / `repo_residual`
  in the CSVs. The 2030 shares are modelled as China 49% ("just
  under 50%"), US 9% ("less than 10%"), Europe 18%, Rest of world
  24% (which includes EMDE ex-China at the IEA's 10%).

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
