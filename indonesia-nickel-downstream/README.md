# Indonesia Nickel Downstream: What the 2020 Ore Export Ban Actually Changed

> **Data as of 3 December 2026: USGS Minerals Yearbook Indonesia 2024 chapter and MCS 2026. Latest full year 2024; 2025 is an estimate.**

A business-insight analysis of Indonesia's nickel industry, 2015–2025.
It asks one question: **after Indonesia banned nickel ore exports on
1 January 2020, did the value move onshore — and what did it cost in
price?**

Short answer: yes, the volume and the export value moved onshore, and
the shift was very large. Mined nickel output rose 20-fold in a decade,
Indonesia went from one-third to two-thirds of world mine production,
and ferronickel / nickel pig iron (NPI) exports tripled in three years.
The same surge then pushed the world nickel price down 42% from its
2022 peak.

All numbers below come from the U.S. Geological Survey (USGS) Minerals
Yearbook Indonesia chapters and Mineral Commodity Summaries (MCS).
Full citations, per-file notes, and a revision log are in
[`data/SOURCES.md`](data/SOURCES.md). Nothing in this repository is
modelled or estimated by the author except the derived columns
documented in [`src/build_clean_data.py`](src/build_clean_data.py).

## Key findings

### 1. Indonesia now mines two-thirds of the world's nickel

- Mined nickel (nickel content) rose from **129,600 t in 2015** to
  **2,310,000 t in 2024** and an estimated **2,600,000 t in 2025**
  (USGS MCS 2026) — a **20.1× increase in ten years**, about
  **35.0% per year** compounded.
- Indonesia's share of world mine production rose from **32.9% in
  2019** to **62.3% in 2024** and **66.7% in 2025** (USGS MCS 2026).
  The next-largest producer in 2025, the Philippines, mined 270,000 t
  — roughly one-tenth of Indonesia's output.
- The only down year in the whole 2015–2025 series is 2020 itself:
  mined output fell **10.1%** to 767,000 t in the ban year, then grew
  every year after.

### 2. The ban moved processing onshore — NPI first, batteries second

- Mean mined output was **429,520 t per year in 2015–2019** and
  **1,551,000 t per year in 2020–2024**, a **3.6×** step change
  across the ban (USGS Minerals Yearbook, Indonesia chapters).
- Nickel pig iron (NPI, nickel content) rose from **380,000 t in
  2019** to **1,600,000 t in 2024** (4.2×); NPI gross weight rose
  from 3.2 Mt to 11.0 Mt over the same period.
- Total domestic processed nickel (NPI + ferronickel + matte + MHP,
  nickel content) rose from 476,738 t in 2019 to 2,160,103 t in 2024
  (4.5×).
- The battery route is real but still small: mixed hydroxide
  precipitate (MHP) from HPAL plants was zero in 2019–2021, then
  90,000 t Ni in 2022, 180,000 t in 2023, and **290,000 t in 2024**
  — **13.4%** of all processed nickel in 2024. Mined cobalt, the
  HPAL by-product, rose 31.8× over the same period, from 1,100 t in
  2019 to 35,000 t in 2024.
- The old route shrank in relative terms: nickel in ferronickel fell
  21.8%, from 25,713 t in 2019 to 20,103 t in 2024, while NPI took
  over the stainless-steel feed market.
- Raw steel output roughly doubled, from 8.6 Mt in 2019 to 17.0 Mt
  in 2024, consistent with the stainless-steel capacity built
  alongside the smelters.

### 3. Export value followed the processing, not the ore

- In 2019, the last full year before the ban, Indonesia exported
  **32.4 Mt of nickel ore worth US$1.1 billion** (USGS Minerals
  Yearbook 2019).
- Ferronickel / NPI exports were **US$5 billion in 2020** and
  **US$15 billion in 2023**, easing to US$14.1 billion in 2024
  (USGS Minerals Yearbook, Indonesia chapters; BPS data via USGS).
- Intermediate products of nickel metallurgy — the battery-chain
  intermediates — rose from US$0.8 billion in 2020 to nearly
  US$7 billion in 2023 (8.8×).
- The value captured per tonne moved up the chain: the same resource
  base that earned US$1.1 billion as raw ore in 2019 earned roughly
  US$22 billion as ferronickel/NPI plus intermediates in 2023.

### 4. The surge then cut the price

- The LME nickel cash price averaged **$25,815 per tonne in 2022**,
  then fell to $21,495 in 2023, $16,812 in 2024, and an estimated
  **$15,000 in 2025** — **41.9% below the 2022 peak** (USGS MCS
  2026). The 2022 annual average excludes the March 2022 short
  squeeze, when intraday prices briefly exceeded US$100,000/t and
  the LME cancelled trades.
- Indonesia's reserves anchor the story: **62,000,000 t at the end
  of 2025** (USGS MCS 2026), the world's largest, about 44% of the
  world total. Note the reserves series is heavily revised between
  editions (21 Mt in MCS 2020, 55 Mt in MCS 2025), so read it as a
  reclassification, not a discovery trend — see
  [`data/SOURCES.md`](data/SOURCES.md).

### 5. Where the processing sits: Morowali and Weda Bay

- As of 2023 the USGS counts **44 Class II (pyrometallurgical)
  nickel smelters** in Indonesia consuming 210 Mt/yr of saprolite
  ore, with 25 more under construction and 28 in planning, plus
  **3 HPAL plants** consuming almost 24 Mt/yr of limonite, with 6
  under construction and 10 in planning (USGS Minerals Yearbook
  2023, Indonesia chapter).
- The anchor parks are the Indonesia Morowali Industrial Park (IMIP)
  in Central Sulawesi and the Indonesia Weda Bay Industrial Park
  (IWIP) on Halmahera, North Maluku. As of 2022, IMIP covered about
  3,200 hectares and employed about 70,000 workers, and IWIP about
  35,000 workers (Xinhua, via Qiushi Theory, 18 Nov 2022 — secondary
  source, not USGS). USGS Table 2 lists Morowali facilities
  including the PT Huayue Nickel Cobalt HPAL plant and Tsingshan
  ferronickel operations.
- The first nickel sulfate plant — PT Halmahera Persada Lygend on
  Obi Island, 240,000 t/yr of nickel sulfate containing 54,000 t/yr
  of nickel — was completed in May 2023 (USGS Minerals Yearbook
  2023). It is the physical link between the HPAL route and EV
  battery cathodes.
- The government response to the surge is also on record: in 2024
  the Ministry of Energy and Mineral Resources (MEMR) considered a
  moratorium on new NPI and ferronickel smelters to control excess
  production (USGS Indonesia chapter 2024).

## Before vs after the ban

| Indicator | Before (2015–2019 mean, or 2019) | After (2020–2024 mean, or 2024) |
|---|---|---|
| Mined nickel, mean | 429,520 t/yr | 1,551,000 t/yr (3.6×) |
| World share | 32.9% (2019) | 62.3% (2024); 66.7% (2025e) |
| NPI, Ni content | 380,000 t (2019) | 1,600,000 t (2024) |
| MHP, Ni content | 0 t (2019) | 290,000 t (2024) |
| Ferronickel / NPI exports | US$1.1 bn ore (2019) | US$15 bn processed (2023) |
| LME nickel price | $13,903/t (2019) | $15,000/t (2025e), after a $25,815/t peak in 2022 |

## What's in this repository

| Path | Contents |
|---|---|
| `../data/indonesia_nickel_production.csv` (canonical, read via `../data/canonical.py`) | Indonesia + world mine production, world share, reserves, 2015–2025 |
| `data/nickel_processing.csv` | NPI, ferronickel, matte, MHP, mined cobalt, raw steel, 2019–2024 |
| `data/nickel_exports.csv` | Ferronickel/NPI and intermediate exports, nickel ore exports, 2019–2024 |
| `../data/annual_prices.csv` (nickel rows, canonical) | LME nickel cash price, annual average, 2015–2025 |
| `data/SOURCES.md` | Exact source, URL, access date, and licence note per file; revision log |
| `notebooks/01_eda_nickel_downstream.ipynb` | Executed EDA notebook with charts |
| `app/app.py` | Streamlit dashboard (KPIs, trends, pre/post-2020 comparison, processing mix) |
| `src/build_clean_data.py` | Rebuilds `data/` from the transcribed USGS tables, with cross-checks |
| `src/download_sources.py` | Downloads the source USGS PDFs into `data/raw/` |
| `src/validate_data.py` | Validates the CSVs and checks every README headline number against them |

## How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r app/requirements.txt

# Rebuild the cleaned data (with cross-checks) and validate it
python src/build_clean_data.py
python src/validate_data.py

# Dashboard
streamlit run app/app.py
```

The notebook was executed against the cleaned data in this repository
(`notebooks/01_eda_nickel_downstream.ipynb`); re-run it with
`jupyter nbconvert --to notebook --execute notebooks/01_eda_nickel_downstream.ipynb`.

## Data sources and limitations

- **Sources:** USGS Minerals Yearbook (Indonesia chapters 2019, 2022,
  2023, 2024; Nickel chapter 2020) and USGS Mineral Commodity
  Summaries 2017, 2020, 2022, 2025, 2026. Trade values are BPS
  (Statistics Indonesia) data as reported by USGS. All sources are
  public-domain U.S. government publications. Access date: 3 December
  2026 (monthly check script `src/refresh_data.py`, schedule in
  `docs/REFRESH.md`).
- **Latest data:** the latest complete year is 2024; 2025 figures are
  USGS estimates for mine production and price only. There is no
  2026 full-year data yet.
- **Revisions:** USGS revises earlier years between editions. This
  repository always uses the latest edition covering a given year and
  logs the material revisions in `data/SOURCES.md` (notably the 2019
  NPI figure and the reserves series).
- **Coverage gaps:** no smelter-level or company-level output series
  (USGS publishes capacity, not output); no provincial breakdown of
  mine output; no consistent annual series for employment, emissions,
  or ore grades. The export file has blanks where the USGS edition
  used does not report a value — blanks mean "not reported", not zero.
- **Causality:** the before/after comparison shows a step change
  coincident with the ban, not a causal estimate. The 2020 dip, the
  COVID-19 shock, Chinese investment, and the EV demand boom all
  overlap with the policy change, and this analysis does not separate
  them.

## Method note

This is a descriptive business-insight analysis, not a forecast and
not a causal study. Growth rates are compound annual growth rates on
the published annual totals; the pre/post comparison is a simple
mean comparison, with no statistical test, because the series is
short (11 annual observations) and the policy change is a single
event. The dashboard and notebook show the same numbers as the
README; `src/validate_data.py` checks that automatically.
