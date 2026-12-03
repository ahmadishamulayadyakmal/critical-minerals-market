# Data sources

Every number in `data/` traces to one of the sources below. Access date for
all sources: **3 December 2026**. All figures are for the data year **2025**
unless stated otherwise. The 2024 vintage (`*_2024.csv`,
`*_2024_raw.csv`) used USGS Mineral Commodity Summaries 2025, IEA Global
Critical Minerals Outlook 2025 and IEA Global EV Outlook 2025; those files
are retained unchanged for comparison, and the revisions the newer
editions made to the 2024 figures are logged at the end of this file.

## Primary sources

### 1. USGS Mineral Commodity Summaries 2026 (February 2026) — mining
Publisher: U.S. Geological Survey.
Used for: all mine-production tonnages in
`data/raw/mining_production_2025_raw.csv` and
`data/mining_production_2025.csv` (lithium, cobalt, nickel, natural
graphite), including the published world totals.

- Overview: https://www.usgs.gov/centers/national-minerals-information-center/mineral-commodity-summaries
- Lithium chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf
- Cobalt chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf
- Nickel chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf
- Graphite (Natural) chapter (PDF): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-graphite.pdf

Notes:
- Figures are USGS estimates for 2025 ("2025e"). The lithium world total
  (290,000 t) excludes US production, which USGS withholds.
- Namibia is absent from the 2025 lithium table: the chapter notes it
  was "temporarily removed from mine production owing to legal
  uncertainties". New Caledonia is absent from the 2025 cobalt table.
- USGS revises the previous year's figures in each new edition, so the
  2024 values in MCS 2026 differ from those in MCS 2025 — see the
  revision log below. This repository always uses the latest edition
  for a given year.
- USGS world totals are rounded. The listed countries therefore do not
  sum to exactly 100% (cobalt sums to ~101.4%, graphite to ~97.1%,
  lithium to ~99.4%, nickel to ~99.6%). Shares in the cleaned tables
  are computed against the published world total and the discrepancy
  is reported by `src/build_data.py`, not hidden. For graphite the
  residual (47,120 t) is unlisted production — the MCS 2026 graphite
  table has no "Other countries" row.

### 2. IEA Global Critical Minerals Outlook 2026 (May 2026) — refining
Publisher: International Energy Agency.
Used for: refining shares in `data/raw/refining_shares_2025_raw.csv`
and `data/refining_shares_2025.csv`, the average top-refiner share
(~72% in 2025, a record), and the cathode/anode shares in the
downstream file.

- Report: https://www.iea.org/reports/global-critical-minerals-outlook-2026
- PDF: read from the IEA site and from a mirrored copy of the full
  372-page report at
  https://elettricomagazine.it/wp-content/uploads/2026/07/GlobalCriticalMineralsOutlook2026_compressed.pdf
  (verified: IEA title page, "Global Critical Minerals Outlook 2026",
  May 2026)

Notes:
- The 2026 Annex publishes full supply tables by country (Annex,
  "Lithium supply", "Nickel supply", "Cobalt supply", "Graphite
  supply"), so the refining shares in this vintage are computed from
  the Annex tonnages against the published world totals, not typed
  from a single top-country percentage. Where the report text and the
  Annex table differ slightly, both are recorded: lithium chemicals —
  text says China's share rose from 70% (2024) to 75% (2025), the
  Annex table implies 235/319 kt = 73.7%, so 74% is used with a 74–75%
  range; cobalt — text says "more than 75%", the Annex table implies
  180/238 kt = 75.6%, so 76% is used with a 75–76% range; graphite —
  text says 94% in 2025, the Annex table implies 2,139/2,266 kt =
  94.4%, so 94.4% is used with a 94–95% range; nickel — text says
  Indonesia holds "just under half" of refined output, the Annex table
  implies 1,681/3,729 kt = 45.1%, so 45.1% is used with a 45–46% range.
- Refining HHI is still reported as a range in
  `data/concentration_2025.csv` (residual excluded vs residual treated
  as one block), but the range is now narrow because the second and
  third refiners are itemised.
- The 2024-vintage figure that Indonesian companies own only about
  10% of domestic nickel processing capacity is **not** repeated in
  GCMO 2026 and is not carried into the 2025 findings. What GCMO 2026
  does say is that Chinese firms hold major positions in Indonesian
  nickel processing and that virtually all refined-nickel supply
  growth in 2023–2025 came from the dominant supplier.
- Cathode shares are reported by chemistry in 2026 (LFP 98% China;
  nickel-based two-thirds China), citing GEVO 2026. There is no single
  blended cathode share for 2025, so the 2024 blended ~85% figure is
  not carried forward; the downstream file has two cathode stages
  instead (`cathode_lfp`, `cathode_nickel_based`).

### 3. IEA Global EV Outlook 2026 (May 2026, revised version) — cells and demand
Publisher: International Energy Agency.
Used for: downstream shares in
`data/raw/downstream_shares_2025_raw.csv` and
`data/downstream_shares_2025.csv`.

- Report: https://www.iea.org/reports/global-ev-outlook-2026
- PDF: https://iea.blob.core.windows.net/assets/857aa690-2a43-453f-9f12-147cc8f0a1dd/GlobalEVOutlook2026.pdf
- Batteries chapter: Chapter 5, "Trends in electric vehicle batteries";
  manufacturing chapter: Chapter 7, "Trends in manufacturing and trade"

Notes:
- EV battery deployment 1.2 TWh in 2025 (+~30% vs 2024); China 60%
  of global deployment, EU almost 15%, US 10%.
- Cell manufacturing capacity more than 4 TWh by end-2025 (+~30% vs
  2024), China over 80% of the total, EU and US 6–7% each. "Over 80%"
  is used as the conservative lower bound (80%) in the tables.
- China produced 80% of the world's battery cells in 2025 (GCMO 2026,
  citing GEVO 2026; GEVO 2026: "over 80% of the total").
- EV battery demand is projected to reach almost 3 TWh by 2030 in both
  the Current Policies and Stated Policies scenarios, up from 1.2 TWh
  in 2025; ~4 TWh (CPS) to almost 5 TWh (STEPS) by 2035.

## How the raw tables were made

The USGS and IEA publish these tables as PDF, not as downloadable
CSVs. The values in `data/raw/` were transcribed by hand from the PDFs
above on 3 December 2026. `src/build_data.py` re-checks every
transcription: it recomputes all shares from the tonnages, checks the
listed countries against the published world totals, and fails loudly
on any inconsistency. Run `python src/build_data.py --check-only` to
re-run the checks without writing files.

## Revision log (2025 vintage vs 2024 vintage)

### What changed in 2025 (data year 2025 vs 2024, MCS 2025 vintage)
- Lithium world mine production: 240,000 t (2024) → 290,000 t (2025e),
  +31% per the MCS 2026 text; Australia's share fell 36.7% → 31.7%
  while China rose 17.1% → 21.4%; Argentina 18,000 → 23,000 t, Mali
  0 → 9,400 t, Zimbabwe 22,000 → 28,000 t.
- Cobalt world mine production: 290,000 t → 310,000 t; Congo
  220,000 → 230,000 t (share 75.9% → 74.2%); Indonesia 28,000 →
  44,000 t (9.7% → 14.2%).
- Nickel world mine production: 3.7 Mt → 3.9 Mt; Indonesia 2.2 Mt →
  2.6 Mt (59.5% → 66.7%); Australia fell 110,000 → 45,000 t as mines
  went into care and maintenance; Philippines fell 330,000 → 270,000 t.
- Graphite world mine production: 1.6 Mt → 1.8 Mt; China 1.27 Mt →
  1.4 Mt (79.4% → 77.8%); Tanzania more than doubled, 25,000 →
  75,000 t.
- Refining: lithium China 70% → ~74% (75% per IEA text); cobalt China
  ~75% → ~76%; graphite China >90% → 94.4%; nickel Indonesia ~45% →
  45.1%, China ~35% → 31.1%.
- Downstream: cell capacity >3 TWh → >4 TWh, China ~85% → over 80%;
  EV battery demand 950 GWh → 1.2 TWh, China 60% in both years;
  cathode is now split by chemistry (LFP 98%, nickel-based 67%).

### Revisions to the 2024 figures themselves (MCS 2026 vs MCS 2025)
MCS 2026 revises several 2024 values. The retained `*_2024.csv`
files still carry the MCS 2025 vintage; the revisions below are
recorded so the two vintages are not mixed silently.
- Lithium 2024 world total: 240,000 t → 222,000 t. Argentina 18,000 →
  13,800 t; Australia 88,000 → 82,700 t; Chile 49,000 → 48,900 t;
  Zimbabwe 22,000 → 20,000 t; Mali 770 t (new producer, not listed in
  MCS 2025); Namibia removed.
- Cobalt 2024 world total: 290,000 t → 302,000 t. Indonesia 28,000 →
  35,000 t; Congo 220,000 → 226,000 t; Australia 3,600 → 4,780 t;
  Canada 4,500 → 3,350 t; Philippines 3,800 → 3,100 t; Russia 8,700 →
  8,000 t; China 2,000 t (not listed in the MCS 2025 table).
- Nickel 2024 world total: 3,700,000 t → 3,710,000 t. Indonesia
  2,200,000 → 2,310,000 t; Canada 190,000 → 125,000 t ("revised
  significantly based on a Government report"); Australia 110,000 →
  98,000 t; Brazil 77,000 → 67,500 t; Philippines 330,000 → 354,000 t;
  New Caledonia 110,000 → 116,000 t; China 120,000 → 115,000 t
  (estimate); Russia 210,000 → 205,000 t; US 8,000 → 7,490 t.
- Graphite 2024 world total: 1,600,000 t → 1,550,000 t. Mozambique
  75,000 → 39,000 t; India 27,800 → 17,600 t; Korea, Republic of 9,600
  → 1,000 t; Brazil 68,000 → 58,000 t; Canada 20,000 → 11,700 t;
  Madagascar 89,000 → 85,000 t; Tanzania 25,000 → 27,000 t; Vietnam
  2,000 → 500 t.

## Refresh log

- **2026-12-03** — Full vintage upgrade 2024 → 2025: USGS MCS 2026
  (Feb 2026), IEA GCMO 2026 (May 2026), IEA GEVO 2026 (May 2026,
  revised version). New raw files `*_2025_raw.csv`, new cleaned files
  `*_2025.csv`, `src/build_data.py` / notebook / app / README updated
  to the 2025 vintage; 2024 files retained. Monthly check from now on
  is `python src/refresh_data.py` (see `docs/REFRESH.md`).

## What is NOT in this dataset

- No plant-level coordinates. Map points in `data/supply_chain_nodes.csv`
  are approximate country centroids (integer degrees) for visualisation
  only, labelled `location_type = country_centroid` (or
  `region_centroid` for the European Union aggregate). They are not
  mine, refinery, or factory locations.
- No bilateral trade volumes. `data/supply_chain_flows.csv` describes
  the direction of material flow qualitatively; it carries no tonnages.
- No prices, no forecasts. All figures are 2025 observed/estimated
  production and shares, except the IEA 2030 demand projection quoted
  in the README, which is labelled as a projection.
