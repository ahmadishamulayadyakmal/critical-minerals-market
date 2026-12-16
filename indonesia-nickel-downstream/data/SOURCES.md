# Data sources

All figures in `data/` are transcribed from the tables of the publications
below. Nothing is modelled, interpolated, or estimated by this repository
except the derived columns documented in `src/build_clean_data.py`
(world share, year-on-year change, NPI grade, processed-nickel totals).
Access date for every source: **3 December 2026** (first accessed
2 December 2026; re-verified 3 December 2026 — see Refresh log).

## Where the transcribed tables live now

The mine-production and nickel-price tables were moved to the repository-level canonical tables
`../data/indonesia_nickel_production.csv` (vintage and source per row) and `../data/annual_prices.csv`.
The file names below refer to the original transcriptions, kept as
`../data/inputs/ind__nickel_mine_production.csv` and `../data/inputs/ind__nickel_price.csv`.

## Primary sources

### 1. USGS Minerals Yearbook — Indonesia chapters (production tables)

| File | What it supports | URL |
|---|---|---|
| `nickel_mine_production.csv` 2015–2019, `nickel_processing.csv` 2019 | Indonesia production table 2015–2019 | https://pubs.usgs.gov/myb/vol3/2019/myb3-2019-indonesia.pdf |
| `nickel_processing.csv` 2019–2023, smelter fleet counts, nickel sulfate plant | Indonesia chapter 2023, Table 1 (production) and Table 2 (facilities); text pp. 12.1–12.3 | https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-indonesia.pdf |
| `nickel_mine_production.csv` 2020–2024, `nickel_processing.csv` 2020–2024, `nickel_exports.csv` 2024 | Indonesia chapter 2024, production table (data through 28 Jan 2026), Mineral Trade and Nickel sections | https://www.usgs.gov/centers/national-minerals-information-center/indonesia |
| `nickel_exports.csv` 2020–2023 | Indonesia chapters 2022 and 2023, Mineral Trade sections (BPS data via USGS) | https://pubs.usgs.gov/myb/vol3/2022/myb3-2022-indonesia.pdf and the 2023 chapter above |

U.S. Geological Survey publications are U.S. government works in the
public domain. The Yearbook chapters cite Badan Pusat Statistik (BPS,
Statistics Indonesia) for trade values; the trade figures are reproduced
here as reported by USGS.

### 2. USGS Mineral Commodity Summaries (MCS), Nickel chapter

| File | What it supports | URL |
|---|---|---|
| `nickel_mine_production.csv` world 2015, `nickel_price.csv` 2015–2016 | MCS 2017, Nickel chapter | USGS Mineral Commodity Summaries 2017 |
| `nickel_mine_production.csv` world 2016–2020, reserves 2019 | MCS 2020, Nickel chapter (data sheet) | https://pubs.usgs.gov/periodicals/mcs2020/mcs2020-nickel.pdf |
| `nickel_price.csv` 2017–2019 | MCS 2022, Nickel chapter | USGS Mineral Commodity Summaries 2022 |
| `nickel_mine_production.csv` world 2021–2023 | Nickel Yearbook 2020, Table 10 (world mine production by country, data through Nov 2024) and MCS 2025 | USGS Minerals Yearbook 2020, Nickel chapter |
| `nickel_mine_production.csv` 2024–2025, reserves 2024–2025, `nickel_price.csv` 2021–2025 | MCS 2026, Nickel chapter (Feb 2026; 2025 is an estimate) | USGS Mineral Commodity Summaries 2026 |
| `nickel_price.csv` 2020 | MCS 2025, Nickel chapter | USGS Mineral Commodity Summaries 2025 |

### 3. Secondary context (Morowali / Weda Bay industrial parks)

The smelter-fleet counts (44 Class II smelters, 3 HPAL plants in 2023)
and the first nickel sulfate plant (PT Halmahera Persada Lygend, Obi
Island, 240,000 t/yr nickel sulfate containing 54,000 t/yr Ni, completed
May 2023) are from the USGS Indonesia chapter 2023 cited above. Park-level
employment and area figures in the README (IMIP ~3,200 ha, ~70,000 workers;
IWIP construction from 2018, ~35,000 workers, both as of 2022) are from
Xinhua via Qiushi Theory (18 Nov 2022) and are labelled as such in the
README — they are not USGS figures and are not in the CSVs.

## Per-file notes

### `nickel_mine_production.csv` (now `../data/indonesia_nickel_production.csv`, product `Mined nickel`)
- Units: metric tons of nickel content. `is_estimate` is true only for
  2025 (USGS MCS 2026 estimate).
- `indonesia_reserves_t` is carried only for 2019 (21 Mt, MCS 2020),
  2024 (55 Mt, MCS 2025) and 2025 (62 Mt, MCS 2026). Reserves are
  revised heavily between editions, so no reserves series is interpolated.
- The 2023 world total (3.75 Mt) is the MCS 2025 vintage; the 2021–2022
  world totals are the Nickel Yearbook Table 10 vintage (Nov 2024).
  Shares computed from these totals reproduce the shares the USGS
  chapters state (33% in 2019, 48% in 2022, 54% in 2023, 62% in 2024)
  within 1 percentage point — see `src/build_clean_data.py`.

### `nickel_processing.csv`
- Units: metric tons; NPI, ferronickel, matte and MHP are shown both as
  gross weight (NPI, ferronickel) and nickel content.
- 2024 values are USGS estimates (marked "e" in the source table).
- MHP (mixed hydroxide precipitate, "nickel cobalt hydroxide") is 0 for
  2019–2021: the source table shows "--" (not produced / not reported)
  for those years; HPAL output starts in 2022.
- `processed_ni_t` = NPI Ni + ferronickel Ni + matte Ni + MHP Ni. It is
  a domestic-processing total, not a mine-output total, and it stays
  below mined output in every year (see the cross-check in
  `src/build_clean_data.py`).

### `nickel_exports.csv`
- Units: US$ billion. Blanks mean "not reported in the USGS edition
  used", not zero — except nickel ore after 2020, where the export ban
  (1 Jan 2020) ended the trade the 2019 chapter records (32.4 Mt,
  US$1.1 bn). Ferronickel/NPI and intermediate-product exports are not
  reported for 2019 in the USGS editions used; the pre-ban baseline for
  processed exports is therefore 2020 (US$5.0 bn ferronickel/NPI,
  US$0.8 bn intermediates).

### `nickel_price.csv` (now `../data/annual_prices.csv`, metal `nickel`)
- LME nickel cash price, annual average, US$ per metric ton (USGS MCS).
  2025 is a USGS estimate (US$15,000/t). The World Bank Pink Sheet
  publishes a slightly different annual average (US$15,162/t for 2025);
  the two series use different price definitions and must not be mixed.

## Revision log (why numbers differ between editions)

- **2019 NPI, Ni content:** the 2019 Indonesia chapter first estimated
  179,000 t; the 2023 chapter revises 2019 to 380,000 t (gross weight
  3.2 Mt). This repository uses the revised figure.
- **2023 mined nickel:** MCS 2025 reported 2,030,000 t; later MCS
  editions revise the 2023 figure. This repository uses 2,030,000 t,
  the figure in the USGS Indonesia chapters 2023 and 2024, for
  consistency across the 2019–2024 series.
- **World mine production 2021–2022:** MCS vintages differ by
  1–3% (e.g. 2.73 vs 2.81 Mt for 2021). This repository uses the
  Nickel Yearbook Table 10 vintage, which reproduces the chapter
  share statements.
- **Reserves:** Indonesia's stated reserves rose from 21 Mt (MCS 2020)
  to 55 Mt (MCS 2025) to 62 Mt (MCS 2026) as resources were reclassified,
  not because 40 Mt of new nickel was discovered in five years. Do not
  read the reserves column as a discovery trend.

## What is NOT in the data

- No smelter-level or company-level production series: USGS publishes
  plant capacity (Table 2), not plant output, and most operators do not
  publish comparable output figures.
- No 2026 full-year data: the latest complete year is 2024, with a
  2025 estimate for mine production and price only.
- No provincial breakdown of mine output: USGS reports national totals.
- No employment, emissions, or ore-grade series: not published in a
  consistent annual form by the sources above.

## Refresh log

- **2026-12-03** — Monthly check (`python src/refresh_data.py`, see
  `docs/REFRESH.md`): no newer edition exists. MCS 2026 (Feb 2026) is
  still the latest Mineral Commodity Summaries, and the Minerals
  Yearbook Indonesia chapter 2024 (production table data through
  28 Jan 2026) is still the latest Indonesia chapter — confirmed
  against the live USGS Indonesia centre page and the MCS 2026 Nickel
  chapter PDF, both read via the browser fetch (direct requests from
  this VM are blocked by USGS Cloudflare protection, HTTP 403, so the
  refresh script reports the probes as UNVERIFIABLE). The live
  Indonesia production table matches every 2024 value in `data/`
  (mined nickel 2,310,000 t; NPI Ni 1,600,000 t; MHP Ni 290,000 t;
  ferronickel Ni 20,103 t; raw steel 17,000,000 t; mined cobalt
  35,000 t). The next editions (MCS 2027, Yearbook Indonesia 2025)
  are not expected before early 2027. Re-running the build reproduced
  every `data/*.csv` byte for byte; `src/validate_data.py` passes.
