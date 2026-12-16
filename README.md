# Critical Minerals Market

[![CI](https://github.com/ahmadishamulayadyakmal/critical-minerals-market/actions/workflows/ci.yml/badge.svg)](https://github.com/ahmadishamulayadyakmal/critical-minerals-market/actions/workflows/ci.yml)

> Data as of 3 December 2026: USGS Mineral Commodity Summaries 2026, IEA Global Critical Minerals Outlook 2026
> (16 July 2026), IEA Global EV Outlook 2026 (May 2026), IMF prices through October 2026. Data year 2025 (estimates).

## Question

Who mines and refines the metals in electric-car batteries (nickel, lithium, cobalt, graphite, manganese),
how much of each will batteries need in 2030, what do prices do, and what changed in Indonesia, the largest nickel producer?

## Chapters

| Folder | What it answers | Main output |
|---|---|---|
| `battery-metals-market/` | Mining, reserves, prices and a supply-risk index for five metals | `data/risk_index_2025.csv`, notebook, Streamlit app |
| `battery-supply-chain-map/` | Where mining, refining and cell making concentrate; HHI per stage; trade flows | `data/concentration_2025.csv`, notebook, map app |
| `ev-battery-demand-forecast/` | 2030 metal demand by battery chemistry, five scenarios, recycling, regions | `outputs/metal_demand_2030.csv`, notebook, app |
| `commodity-price-forecasting/` | 12-month backtested price forecasts for nickel, lithium metal, iron ore | `outputs/metrics_pooled.csv`, notebook, app |
| `indonesia-nickel-downstream/` | What the 2020 ore export ban changed: output, processing, exports, price | notebook, app |
| `indonesia-mining-smelter-map/` | Where Indonesian nickel mines, smelters, parks and ports are | `data/smelters.csv`, notebook, map app |
| `data/` | One canonical table per quantity, with vintage and source (see `data/README.md`) | 8 tables, `CONFLICT_LOG.csv` |

The six chapters were separate repositories. Each was imported with its full git history into its folder
(`git log -- <folder>` shows the original commits). The old repositories carry a pointer to this one.

## Data

| Data | Source | Vintage | Licence / terms |
|---|---|---|---|
| Mine production, reserves, annual prices | USGS Mineral Commodity Summaries | 2025 and 2026 editions | US government work, public domain |
| Indonesia production, trade, smelter fleet | USGS Minerals Yearbook, Indonesia chapters | 2019, 2023, 2024 (Aug 2026) | US government work, public domain |
| Refining shares, downstream shares | IEA Global Critical Minerals Outlook | 2025 (May 2025), 2026 (16 Jul 2026) | IEA terms; repo records "CC BY 4.0" for IEA reports, check the report page before reuse |
| Battery demand anchors, chemistry shares | IEA Global EV Outlook, IEA Recycling of Critical Minerals | 2025, 2026 (May 2026) | as above |
| Monthly prices (nickel, lithium metal, iron ore, copper, Brent) | IMF Primary Commodity Price System | downloaded 2026-12-03, through Oct 2026 | IMF data terms: attribution; not re-checked |
| Dollar index | FRED (DTWEXBGS) | downloaded 2026-12-03 | public data; not re-checked |
| China crude steel monthly | worldsteel press releases | Jan 2022 - Oct 2026 | reuse terms not checked (unknown) |
| Facility geocodes | OpenStreetMap Nominatim | accessed 2026-12-03 | ODbL; coordinates are place centroids, not plant gates |
| Trade query list | UN Comtrade (queries only, no downloaded volumes) | accessed 2026-12-03 | n/a |

Code is MIT (see `LICENSE`). Full per-file sources are in each chapter's `data/SOURCES.md`.

## Results

| Result | Value | n | File |
|---|---|---|---|
| Indonesia share of world mined nickel, 2025e | 66.7% (2.6 Mt of 3.9 Mt) | 1 estimate year | `data/indonesia_nickel_production.csv` |
| Indonesia share, 2024 (MCS 2026) | 62.3% (2.31 Mt of 3.71 Mt) | 1 year | same |
| China share of lithium chemicals refining, 2025 | 74.0% (235 of 319 kt) | 1 year, IEA annex | `data/refining_shares.csv` |
| China share of refined cobalt / graphite, 2025 | 76.0% / 94.4% | 1 year | same |
| Indonesia share of refined nickel, 2025 | 45.1% (China 31.1%) | 1 year | same |
| Supply-risk score (0-100), 2025 | graphite 62.4 Critical; cobalt 52.0, manganese 47.0 High; nickel 36.4, lithium 32.6 Moderate | 5 metals | `battery-metals-market/data/risk_index_2025.csv` |
| 2030 nickel demand from EV batteries, base | 920,910 t (range 711,900 to 1,218,360 across scenarios) | 5 scenarios | `ev-battery-demand-forecast/outputs/summary.csv` |
| 2030 lithium demand, base | 274,680 t Li (1.46 Mt LCE) | 5 scenarios | same |
| Nickel 12-month price forecast, best MAPE | naive 10.05% (ARIMA 10.03%, no clear winner) | 48 test months, 4 windows | `commodity-price-forecasting/outputs/metrics_pooled.csv` |
| Lithium metal forecast, best MAPE | ensemble 25.05%, ETS 25.54%; 80% interval covers 100% | 48 test months, 4 windows | same |
| Indonesia mined nickel vs nickel price, annual log changes | correlation 0.56 | 6 changes (2019-2025) | `commodity-price-forecasting/outputs/indonesia_nickel_annual.csv` |
| Indonesia nickel pig iron output | 1.6 Mt Ni in 2024 (USGS estimate) | 6 years | `data/indonesia_nickel_production.csv` |
| Mapped Indonesian smelters | 24 facilities: 14 RKEF, 7 HPAL, 3 matte | 24 | `indonesia-mining-smelter-map/data/smelters.csv` |
| HPAL capacity | 210,000 t Ni/yr (3 plants, 2023); 330,000 (4, 2024); 390,000 (7 mapped, 5 with capacity, 2025) | 3 bases | `data/indonesia_hpal.csv` |

With n = 6 the Indonesia correlation cannot support a causal claim. Forecast errors are from four rolling windows.

## How to run

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python data/build_canonical.py          # rebuild canonical tables from data/inputs
.venv/bin/python -m pytest tests -q               # consistency tests
cd battery-metals-market && ../.venv/bin/python -m src.build_data       # risk index
cd ../battery-supply-chain-map && ../.venv/bin/python src/build_data.py # concentration
cd ../commodity-price-forecasting && ../.venv/bin/python -m src.forecast # about 40 s
cd ../indonesia-nickel-downstream && ../.venv/bin/python src/validate_data.py
cd ../indonesia-mining-smelter-map && ../.venv/bin/python src/validate_data.py
cd ../ev-battery-demand-forecast && ../.venv/bin/python src/forecast.py && ../.venv/bin/python src/validate_data.py
```

Run a notebook from its chapter folder, for example
`cd battery-metals-market && python -m jupyter nbconvert --to notebook --execute notebooks/01_market_monitor.ipynb --output 01_market_monitor.ipynb`.
Each chapter's app: `streamlit run app/app.py` from the chapter folder.

## Limits

- Data year 2025 values are USGS and IEA estimates; the 2027 editions will revise them.
- Refining shares for manganese are a chart reading (range 90-96%). Other metals use annex tonnes.
- 2024 mine-production country values other than nickel Indonesia and manganese are still MCS 2025 first prints
  (labelled in `data/mine_production.csv`).
- Lithium price: the IMF series is lithium metal, not carbonate. Carbonate is annual only (USGS).
- No price series exist for cobalt, graphite and manganese at monthly frequency in the open sources used.
- Forecast results come from four rolling windows; a model ranking can change with a different window.
- Indonesian facility coordinates are place centroids, not plant gates.
- The IEA July 2026 corrigendum was read but its corrected annex tables were not re-read.
- Not checked: reuse terms for worldsteel and IMF data; whether the deployed Streamlit apps are live.
