# Data sources

Every number in `data/` traces to one of the sources below. Access date
for all sources: **3 December 2026**. Data year is **2025** unless stated
otherwise. Nothing in this repository was invented or hand-edited after
transcription: `src/build_data.py` validates the transcriptions
(recomputed shares, sum checks against published world totals) and
`src/download_data.py` downloads the monthly prices directly from the
IMF API.

## Vintage and revision log (2024 edition → this edition)

This edition moves the data year from 2024 to 2025:

| Source | Previous vintage | This vintage |
|---|---|---|
| USGS Mineral Commodity Summaries | MCS 2025 (Jan 2025) | **MCS 2026 (Feb 2026)** |
| IEA Global Critical Minerals Outlook | GCMO 2025 (May 2025) | **GCMO 2026 (16 Jul 2026)** |
| IEA Global EV Outlook | GEVO 2025 (May 2025) | **GEVO 2026 (May 2026)** |
| IMF PCPS monthly prices | through Oct 2026 (downloaded 2 Dec 2026) | through Oct 2026 (re-downloaded 3 Dec 2026; Nov 2026 not yet published) |

The 2024-vintage outputs (`data/*_2024.csv`, built from MCS 2025 /
IEA GCMO 2025) are retained in `data/` as the archived previous
vintage. The current tables are the `*_2025.csv` files.

**MCS 2026 revised the 2024 figures** that the previous edition used.
The revisions are real and large in places — the previous edition
disclosed the manganese revision before it was applied; this edition
applies it:

- **Lithium:** 2024 production 240,000 t → 222,000 t; world reserves
  30,000,000 t → 37,000,000 t (Argentina reserves 4,400,000 t were
  already revised up in MCS 2025's own text; MCS 2026 raises them
  further and adds Mali). Lithium carbonate prices for 2021–2024 were
  revised down across the whole series — see the discrepancy note in
  §3.
- **Cobalt:** 2024 production 290,000 t → 302,000 t; world reserves
  11,000,000 t → 12,000,000 t; 2024 LME cash 12.00 → 11.84 USD/lb.
  New Caledonia is dropped from the MCS 2026 production table.
- **Nickel:** 2024 production 3,700,000 t → 3,710,000 t; world reserves
  ">130,000,000 t" → ">140,000,000 t"; 2024 LME cash 17,000 → 16,812
  USD/t.
- **Graphite:** 2024 production 1,600,000 t → 1,550,000 t; world
  reserves 290,000,000 t → 310,000,000 t; 2024 flake price 1,070 →
  1,050 USD/t.
- **Manganese:** 2024 production 20,000,000 t → 18,700,000 t
  (Australia 2,800,000 → 1,600,000 t; Ghana 820,000 → 1,280,000 t;
  Brazil 590,000 → 705,000 t; China 770,000 → 690,000 t; Gabon
  4,600,000 → 4,640,000 t; India 800,000 → 731,000 t; South Africa
  7,400,000 → 7,490,000 t; Côte d'Ivoire 360,000 → 340,000 t;
  Malaysia dropped from the table; Other 1,300,000 → 1,240,000 t).
  World reserves 1,700,000,000 t → 1,800,000,000 t (Australia 500 →
  580 Mt; Brazil 270 → 300 Mt; China 280 → 260 Mt; South Africa 560 →
  550 Mt). **Manganese gains a price series** (USD per metric ton
  unit, CRU Group via USGS) and a **refining share** (IEA GCMO 2026)
  — both absent from the previous edition.

**Structural changes in MCS 2026:** Namibia is removed from the
lithium production table (USGS cites legal uncertainties around its
lithium licences); Mali enters with 9,400 t in 2025 (from 770 t in
2024). US lithium mine production remains withheld in both editions.

## 1. USGS Mineral Commodity Summaries 2026 (February 2026) — mining and reserves

Publisher: U.S. Geological Survey.
Used for: all mine-production and reserve tonnages in
`data/raw/mine_production_2025_raw.csv` and
`data/raw/reserves_2025_raw.csv`, and the annual benchmark prices in
`data/raw/annual_prices_raw.csv`.

- Overview: https://www.usgs.gov/centers/national-minerals-information-center/mineral-commodity-summaries
- Lithium chapter: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf
- Cobalt chapter: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf
- Nickel chapter: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf
- Graphite (Natural) chapter: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf
- Manganese chapter: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-manganese.pdf

Notes:
- Figures are USGS estimates for 2025 ("2025e"). USGS revises the
  previous year's figures in each new edition (see the revision log
  above).
- USGS world totals are rounded, so listed countries do not sum to
  exactly 100%: production sums to 99.4% (lithium, US output withheld),
  101.5% (cobalt), 99.6% (nickel), 97.4% (graphite), 100.7%
  (manganese). Shares are computed against the published world total
  and the gap is reported by `src/build_data.py`, not hidden.
- Reserves are the USGS definition: the part of identified resources
  that could be economically extracted at the time of determination.
  Some reserve figures are lower bounds ("more than 9,100,000 t" for
  nickel "Other countries"; world nickel total "more than
  140,000,000 t") and some countries report NA (manganese:
  Côte d'Ivoire; graphite: Austria, Germany, Ukraine, United
  States — included in the world total with no separate figure).
- For Australia, the USGS table value is used (lithium 8,400,000 t;
  nickel 25,000,000 t; cobalt 1,700,000 t; manganese 580,000,000 t);
  the JORC-compliant subset is noted in the raw file (lithium
  5,100,000 t; nickel 11,000,000 t; cobalt 680,000 t; manganese
  110,000,000 t).
- Reserve life (world reserves ÷ 2025 production) is a snapshot, not a
  forecast: reserves are revised as deposits are proven and as prices
  and technology change. Lithium 128 years, nickel 36 years, cobalt
  39 years, graphite 172 years, manganese 90 years.

### Disclosed discrepancy: graphite chapter text vs its own table

The MCS 2026 graphite chapter text says China produced "an estimated
82%" of world graphite in 2025. Its own table gives China 1,400,000 t
of a rounded 1,800,000 t world total = 77.8%. This repo transcribes
the table (77.8%) and asserts it in `src/build_data.py`; the text
figure is recorded in the China row's notes. The 2024 edition had the
same shape of gap (text ~79%, table 79.4%).

## 2. IMF Primary Commodity Price System (PCPS) — monthly prices

Source: International Monetary Fund, dataflow `IMF.RES:PCPS`
(version 9.0.0, dataset updated 2026-11-10), SDMX 2.1 API at
`https://api.imf.org/external/sdmx/2.1`. Key order:
`COUNTRY.INDICATOR.DATA_TRANSFORMATION.FREQUENCY`. Downloaded
2026-12-03 with `src/download_data.py`. Latest month available is
**October 2026** for both series; November 2026 had not been published
as of 3 December 2026.

| File rows | IMF indicator | What it is | Unit |
|---|---|---|---|
| Nickel, Jan 2015–Oct 2026 | `PNICK` | Nickel, LME-based benchmark | USD per metric tonne |
| Lithium metal, Jan 2015–Oct 2026 | `PLITH` | Lithium **metal**, 99% battery grade, Shanghai Metals Market assessment | USD per metric tonne |

### Lithium: read this before using the series

`PLITH` is **lithium metal, 99%**, not lithium carbonate. Some
secondary sites label the same IMF series as "lithium carbonate"; that
is wrong — see CellsDesk ("The lithium series is the IMF's lithium, 99%
price from Shanghai Metals Market. It is not the same product as lithium
carbonate") and CommodityOrigins ("The series is lithium metal, not the
carbonate or hydroxide that battery makers buy").

Lithium metal is a further refining step beyond the chemicals and trades
at a large multiple of their price. For scale, battery-grade lithium
carbonate spot in China was about CNY 85,300/t in early December 2026
(Trading Economics, https://tradingeconomics.com/commodity/lithium),
roughly USD 12,000/t — against USD 132,771/t for IMF lithium metal in
October 2026. The carbonate price in this repo comes from a different,
clearly labelled source instead: the USGS annual average (Benchmark
Mineral Intelligence assessments, see below). A monthly carbonate
series with open access could not be found: the China carbonate
benchmark is published by CEIC/SMM/Benchmark Mineral Intelligence
behind paywalls, and the IMF, World Bank Pink Sheet and FRED carry no
lithium carbonate series. The metal series is therefore used here for
**direction, volatility and co-movement only** — never as a carbonate
contract reference.

### No monthly series for cobalt, graphite, manganese

Verified 3 December 2026: the IMF PCPS carries no monthly series for
cobalt (`PCOBALT` returns no data), manganese (`PMANG`, `PMANGORE`)
or graphite (`PGRAPHITE`), and FRED carries no cobalt mirror series.
Annual benchmark prices for cobalt, lithium carbonate and graphite
come from USGS MCS 2026 (below); manganese's annual price is in USD
per metric ton unit (see §3).

## 3. USGS MCS 2026 annual benchmark prices

From the "Salient Statistics — United States" table of each chapter
(see `data/raw/annual_prices_raw.csv` for the exact rows). 2020 values
are from MCS 2025 (MCS 2026 does not republish them); 2021–2025 are
from MCS 2026.

- Nickel: LME cash annual average, USD/t — 13,772 (2020), 18,476
  (2021), 25,815 (2022), 21,495 (2023), 16,812 (2024), 15,000 (2025e).
- Cobalt: LME cash annual average, USD/lb — 14.21 (2020), 23.17
  (2021), 28.83 (2022), 15.48 (2023), 11.84 (2024), 15.00 (2025e).
  Converted to USD/t in `data/annual_prices.csv` (× 2,204.6226).
- Lithium carbonate: battery-grade lithium carbonate annual average
  (US, real), USD/t — 10,100 (2020), 11,700 (2021), 63,700 (2022),
  39,000 (2023), 11,800 (2024), 9,000 (2025e). Price assessments by
  Benchmark Mineral Intelligence Ltd. **This is carbonate, not metal.**
- Graphite: flake graphite average unit value of US imports, USD/t —
  1,340 (2020), 1,330 (2021), 1,200 (2022), 1,080 (2023), 1,050 (2024),
  1,000 (2025e).
- Manganese: manganese ore average price, 44% Mn, CIF China, USD per
  metric ton unit — 5.27 (2021), 5.97 (2022), 4.80 (2023), 5.53 (2024),
  4.50 (2025e). Source: CRU Group. A metric ton unit is 1% Mn per
  tonne of ore, so 44%-grade ore is about USD 198/t at the 2025 price.
  `price_usd_per_t` is left blank for manganese in
  `data/annual_prices.csv` because a per-unit price has no USD/t
  equivalent. **New in MCS 2026** — no manganese price series was
  published in MCS 2025, and no 2020 value is given.

### Disclosed discrepancy: lithium carbonate series revised down

MCS 2026 revises the whole 2021–2024 lithium carbonate series
downwards versus MCS 2025: 2021: 14,200 → 11,700; 2022: 71,100 →
63,700; 2023: 41,300 → 39,000; 2024: 14,000 → 11,800 USD/t. This repo
transcribes the MCS 2026 series as published. Two consequences are
worth stating plainly: (a) the 2024 edition's headline "carbonate fell
80% from 2022 to 2024" becomes 86% from 2022 to 2025 on the revised
series; (b) the MCS 2026 chapter narrative says the 2025 price fell
"31%" versus 2024, but its own table implies −23.7% (9,000 vs 11,800)
— the narrative refers to fixed-contract prices only, while the table
covers spot plus long-term contracts. The table is transcribed as
published; the narrative figure is not used.

## 4. IEA Global Critical Minerals Outlook 2026 (16 July 2026) — refining

Publisher: International Energy Agency.
Used for: refining shares in `data/raw/refining_shares_2025_raw.csv`
and the concentration trend (average top-refiner share across strategic
minerals 72% in 2025, up from 70% in 2023; China the leading refiner
for 19 of 20 strategic minerals at an average share of ~70%).

- Report: https://www.iea.org/reports/global-critical-minerals-outlook-2026
- PDF: https://www.qualenergia.it/wp-content/uploads/2026/08/GlobalCriticalMineralsOutlook2026.pdf

Notes:
- The IEA publishes top-country refining shares, not a full
  country-by-country breakdown. Refining HHI is therefore reported as
  a lower bound in `data/risk_index_2025.csv` (top-1 share squared,
  rest of world treated as fully fragmented). The shares in the raw
  file carry a low/high range reflecting chart-reading uncertainty;
  the headline uses the central value.
- Lithium: China 75% of lithium chemical refining output in 2025
  (IEA lithium chapter: 70% in 2024 → 75% in 2025). The IEA overview
  cites 70% — that appears to be a capacity figure; the 75% output
  figure is used here and the difference is disclosed.
- Nickel: Indonesia ~46% of refined nickel output in 2025 (IEA: "just
  under half"), China ~32%, rest of world 22%. Secondary readings of
  the IEA chart put Indonesia at 43–46%; the range 43–49 is carried
  in the raw file.
- Cobalt: China ~75% of refined cobalt in 2025 (IEA overview);
  secondary chart readings 76–77%.
- Graphite: China more than 90% of battery-grade graphite production;
  94% per IEA chart readings (range 90–95).
- Manganese: China ~95% of manganese sulphate refining in 2025 (range
  90–96). **New in GCMO 2026** — no manganese refining share was
  published in the 2025 edition, so manganese now uses the full risk
  weights like the other metals (previously reweighted 0.70 mining +
  0.30 reserves).
- Context from the same report: lithium prices more than doubled
  January 2025–April 2026; cobalt prices rose ~130% after DR Congo
  banned cobalt exports in February 2025 (replaced by export quotas
  in October 2025: 18,125 t for the rest of 2025, up to 96,600 t/yr
  in 2026–2027). Top refiners (Indonesia for nickel, China for the
  rest) drove more than 75% of refined-supply growth in 2023–2025.

## 5. IEA Global EV Outlook 2026 (May 2026) — demand context

- Report: https://www.iea.org/reports/global-ev-outlook-2026
- Used for: EV battery deployment 1.2 TWh in 2025 (+~30% vs 950 GWh
  in 2024), ~60% of it in China; China produced more than 80% of the
  world's battery cells in 2025; LFP took more than 55% of EV
  batteries in 2025 (up from ~50% in 2024).
- Lithium end use: batteries were 88% of global lithium use in 2025
  (USGS MCS 2026, Lithium chapter; was 87% in 2024).
