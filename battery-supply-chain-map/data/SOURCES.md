# Data sources

Every number in `data/` traces to one of the sources below. Access date for
all sources: **2 December 2026**. All figures are for the data year **2024**
unless stated otherwise.

## Primary sources

### 1. USGS Mineral Commodity Summaries 2025 (January 2025) — mining
Publisher: U.S. Geological Survey.
Used for: all mine-production tonnages in
`data/raw/mining_production_2024_raw.csv` and
`data/mining_production_2024.csv` (lithium, cobalt, nickel, natural
graphite), including the published world totals.

- Overview: https://www.usgs.gov/centers/national-minerals-information-center/mineral-commodity-summaries
- Lithium chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-lithium.pdf
- Cobalt chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-cobalt.pdf
- Nickel chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-nickel.pdf
- Graphite (Natural) chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-graphite.pdf

Notes:
- Figures are USGS estimates for 2024 ("2024e"). The lithium world total
  (240,000 t) excludes US production, which USGS withholds.
- USGS revises the previous year's figures in each new edition, so these
  2024 values may differ slightly from the revised 2024 figures in
  Mineral Commodity Summaries 2026.
- USGS world totals are rounded. The listed countries therefore do not
  sum to exactly 100% (graphite sums to ~101.8%, lithium to ~98.2%,
  nickel to ~98.8%). Shares in the cleaned tables are computed against
  the published world total and the discrepancy is reported by
  `src/build_data.py`, not hidden.

### 2. IEA Global Critical Minerals Outlook 2025 (May 2025) — refining
Publisher: International Energy Agency.
Used for: refining shares in `data/raw/refining_shares_2024_raw.csv`
and `data/refining_shares_2024.csv`, and the concentration trend
(top-3 refining share 82% in 2020 → 86% in 2024; China the leading
refiner for 19 of 20 strategic minerals at an average share of ~70%).

- Report: https://www.iea.org/reports/global-critical-minerals-outlook-2025
- PDF: https://iea.blob.core.windows.net/assets/ef5e9b70-3374-4caa-ba9d-19c72253bfc4/GlobalCriticalMineralsOutlook2025.pdf

Notes:
- The IEA publishes top-country refining shares, not a full
  country-by-country breakdown. Refining HHI is therefore reported as
  a range in `data/concentration_2024.csv` (residual excluded vs
  residual treated as one block).
- Indonesia's ~45% share of refined nickel and the ~90% of refined
  nickel supply growth from 2020–2024 attributable to Indonesia are
  IEA findings from this outlook, as reported in the IEA's own
  summaries and in trade-press coverage of the report.
- The figure that Indonesian companies own only about 10% of domestic
  nickel processing capacity is an IEA estimate reported in 2026 IEA
  coverage of Southeast Asian nickel; it is not from the GCMO 2025
  refining table itself.

### 3. IEA Global EV Outlook 2025 (May 2025) — cells and demand
Publisher: International Energy Agency.
Used for: downstream shares in
`data/raw/downstream_shares_2024_raw.csv` and
`data/downstream_shares_2024.csv`.

- Report: https://www.iea.org/reports/global-ev-outlook-2025
- Batteries chapter: https://www.iea.org/reports/global-ev-outlook-2025/electric-vehicle-batteries

Notes:
- EV battery demand over 950 GWh in 2024 (+25% vs 2023); energy-sector
  battery demand 1 TWh; electric cars over 85% of EV battery demand.
- Cell manufacturing capacity more than 3 TWh in 2024, about 85% in
  China, over 75% owned by Chinese producers; China produced 80% of
  the world's battery cells in 2024.
- China's share of global battery demand 60% in 2024, projected to
  fall to just under 50% by 2030 under the Stated Policies Scenario;
  EV battery demand projected to exceed 3 TWh by 2030.
- Cathode (~85% China) and anode (>90% China) active-material shares
  are IEA figures as reported in published summaries of the 2025
  outlooks. They are marked confidence "medium" in the notebook
  because the IEA does not publish a single country table for these
  stages; 90% is used as a conservative lower bound for anode.

## How the raw tables were made

The USGS and IEA publish these tables as PDF, not as downloadable
CSVs. The values in `data/raw/` were transcribed by hand from the PDFs
above on 2 December 2026. `src/build_data.py` re-checks every
transcription: it recomputes all shares from the tonnages, checks the
listed countries against the published world totals, and fails loudly
on any inconsistency. Run `python src/build_data.py --check-only` to
re-run the checks without writing files.

## What is NOT in this dataset

- No plant-level coordinates. Map points in `data/supply_chain_nodes.csv`
  are approximate country centroids (integer degrees) for visualisation
  only, labelled `location_type = country_centroid` (or
  `region_centroid` for the European Union aggregate). They are not
  mine, refinery, or factory locations.
- No bilateral trade volumes. `data/supply_chain_flows.csv` describes
  the direction of material flow qualitatively; it carries no tonnages.
- No prices, no forecasts. All figures are 2024 observed/estimated
  production and shares, except the IEA 2030 demand projection quoted
  in the README, which is labelled as a projection.
