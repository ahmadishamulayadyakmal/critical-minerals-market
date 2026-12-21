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

## Results at a glance

Figures follow Springer Nature journal style (84 or 174 mm wide, Times-like serif 7 pt, Okabe-Ito colours, no in-figure title).
They are drawn only from the committed tables in `data/` and the chapter `outputs/`. Reproduce with `python figures/make_figures.py`
(writes `figures/png` at 600 dpi and `figures/pdf`; assert statements pin the plotted values to the numbers in this README).

### Fig. 1. Concentration of mining and refining, 2025

![Fig. 1](figures/png/fig01_hhi_mining_vs_refining_2025.png)

*Herfindahl-Hirschman index (HHI) of country shares, five metals. Mining: USGS MCS 2026 (n = 9 to 18 countries per metal).
Refining: IEA GCMO 2026 annex (16 July 2026), top refiners only; bar = lower bound, whisker = upper bound with the residual as one block. Source: `battery-supply-chain-map/data/concentration_2025.csv`.*
Reading: refining is more concentrated than mining for lithium, graphite and manganese, about equal for cobalt and lower for nickel. Caveat: refining HHI is a range because the IEA publishes only the top countries; the 2,500 line is the repo's "highly concentrated" threshold.

### Fig. 2. Top country, mining versus refining, 2025

![Fig. 2](figures/png/fig02_top_country_share_mining_vs_refining_2025.png)

*Share of the leading country in world mining (USGS MCS 2026) and in refining (IEA GCMO 2026). Whiskers on refining = repo range (`share_low`, `share_high`); manganese is a chart reading (90 to 96%). Canonical values: China lithium 74.0%, cobalt 76.0%, graphite 94.4%; Indonesia nickel refining 45.1%, mining 66.7%. Source: `data/refining_shares.csv`, `data/mine_production.csv`.*
Reading: China holds the refining step even where it does not mine (lithium: 31.7% Australia mining, 74.0% China refining). Caveat: the leading country differs between the stages for lithium and manganese.

### Fig. 3. EV battery demand, 2020 to 2030

![Fig. 3](figures/png/fig03_ev_battery_demand_scenarios.png)

*(a) Reported and derived demand with the five-scenario path (IEA GEVO 2025 and 2026; STEPS anchors 950 GWh in 2024 and 3,000 GWh in 2030). (b) 2030 chemistry mix by scenario. Source: `ev-battery-demand-forecast/outputs/scenario_forecast.csv`, `data/battery_demand.csv`, `data/steps_anchors.csv`.*
Reading: all five scenarios share one total (3 TWh) and differ only in chemistry. Caveat: these are scenarios, not forecasts with intervals; the repo reports no confidence interval for demand. 2020 and 2023 are derived estimates, 2024 is a floor.

### Fig. 4. 2030 metal demand from EV batteries versus 2025 world mine output

![Fig. 4](figures/png/fig04_metal_demand_2030_vs_mine_output_2025.png)

*Nickel, lithium (Li content) and cobalt demand in 2030 by scenario (n = 5), against 2025 world mine production (USGS MCS 2026: 3.9 Mt Ni, 290 kt Li, 310 kt Co). Source: `ev-battery-demand-forecast/outputs/metal_demand_2030.csv`, `data/mine_production.csv`.*
Reading: base-case EV demand in 2030 is 920,910 t Ni, 274,680 t Li and 123,330 t Co. Lithium demand is close to 2025 world output in every scenario; nickel is about a quarter of it. Caveat: demand is the repo's chemistry-share model before recycling; mine output is not a 2030 supply forecast.

### Fig. 5. Nickel price backtest

![Fig. 5](figures/png/fig05_nickel_price_backtest.png)

*IMF PNICK monthly (downloaded 2026-12-03). Four rolling 12-month windows, 48 test months; ensemble forecast with 80% interval versus the naive last-value baseline. Pooled MAPE: naive 10.05%, ARIMA 10.03%, ensemble 11.06%. Source: `commodity-price-forecasting/outputs/forecasts.csv`, `metrics_pooled.csv`.*
Reading: no model beats the naive baseline by a margin. Caveat: four windows only; a ranking can change with other windows.

### Fig. 6. Backtest error by model

![Fig. 6](figures/png/fig06_price_backtest_error_by_model.png)

*Pooled MAPE (%) per model for nickel, lithium metal and iron ore (IMF, 48 test months, 4 windows; GBM with drivers 36 months, 3 windows). Orange = naive baseline. Source: `commodity-price-forecasting/outputs/metrics_pooled.csv`.*
Reading: for lithium metal the ensemble (25.05%) and ETS (25.54%) cut the naive error (37.75%); for nickel nothing improves on naive. Caveat: lithium metal is not lithium carbonate.

### Fig. 7. Lithium metal price backtest

![Fig. 7](figures/png/fig07_lithium_metal_price_backtest.png)

*IMF PLITH, same windows as Fig. 5. Source: `commodity-price-forecasting/outputs/forecasts.csv`.*
Reading: the 80% interval is wide and covers the observed price (ensemble coverage 100%). Caveat: wide intervals are the cost of that coverage.

### Fig. 8. Indonesia nickel, from mine to product

![Fig. 8](figures/png/fig08_indonesia_nickel_mine_to_product.png)

*Processed nickel by product (USGS Minerals Yearbook 2024, `indonesia-nickel-downstream/data/nickel_processing.csv`, 2019 to 2024) and mined nickel (`data/indonesia_nickel_production.csv`, Yearbook values for 2020 to 2024). Open circles: first print in the MCS edition of that year where it differs (2020: 771 vs 767 kt; 2021: 1,040 vs 1,069 kt; 2022: 1,580 vs 1,579 kt; `data/indonesia_nickel_vintage_history.csv`).*
Reading: processed nickel rose from 0.48 Mt to 2.16 Mt in 2019 to 2024, led by nickel pig iron (1.6 Mt in 2024); mixed hydroxide from HPAL plants reached 0.29 Mt. Caveat: 2024 values are USGS estimates; the 2024 mining share is 62.3% (MCS 2026), not the 59.5% first published.

### Fig. 9. Indonesian smelter sites

![Fig. 9](figures/png/fig09_indonesia_smelter_sites.png)

*24 mapped smelters (14 RKEF, 7 HPAL, 3 matte) grouped by site, with mapped mining areas. Coordinates are place centroids from OpenStreetMap Nominatim (accessed 2026-12-03), not plant gates. Source: `indonesia-mining-smelter-map/data/smelters.csv`, `mines.csv`.*
Reading: 18 of the 24 facilities stand at three sites: Morowali (IMIP), Obi and Weda Bay (IWIP). Caveat: no coastline is drawn because the repo holds no boundary data.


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
